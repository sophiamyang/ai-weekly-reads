"""A Gemini outage must not spend the retry budget of every item it touches.

On 2026-11-28 Gemini's prepaid credits ran out: every YouTube item failed with
402, each failure counted as an attempt, and a billing problem pushed items
toward abandonment as if they could never be transcribed.
"""
from __future__ import annotations

from types import SimpleNamespace

import pytest

import pipeline
import unresolved
from sources import MediaItem
from transcription import gemini


def _item(item_id: str = "a", source_type: str = "youtube") -> MediaItem:
    return MediaItem(
        id=item_id,
        url=f"https://www.youtube.com/watch?v={item_id}",
        source_type=source_type,
        title=f"Video {item_id}",
        origin="https://www.youtube.com/@channel",
        published="2026-11-20",
    )


class _Status(Exception):
    def __init__(self, code: int, message: str = "") -> None:
        super().__init__(message or f"Error code: {code}")
        self.code = code


@pytest.fixture(autouse=True)
def _reset_gemini(monkeypatch):
    monkeypatch.setattr(gemini, "_outage", None)
    monkeypatch.setattr(gemini, "_consecutive_quota_failures", 0)
    monkeypatch.setattr(gemini.time, "sleep", lambda seconds: None)
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")


def _fake_genai(monkeypatch, exc: Exception) -> list[str]:
    calls: list[str] = []

    class _Interactions:
        def create(self, model, input):  # noqa: A002 - mirrors the SDK
            calls.append(input[1]["uri"])
            raise exc

    class _Client:
        def __init__(self, api_key):
            self.interactions = _Interactions()

    import google.genai

    monkeypatch.setattr(google.genai, "Client", _Client)
    return calls


SETTINGS = SimpleNamespace(youtube_transcription_provider="gemini", youtube_transcription_model="m")


def test_payment_required_stops_gemini_for_the_rest_of_the_run(monkeypatch) -> None:
    calls = _fake_genai(monkeypatch, _Status(402, "Your prepayment credits are depleted."))

    assert gemini.transcribe_youtube("https://youtu.be/1", SETTINGS) is None
    assert gemini.gemini_outage() is not None
    assert gemini.can_transcribe_youtube(SETTINGS) is False
    assert gemini.transcribe_youtube("https://youtu.be/2", SETTINGS) is None
    assert calls == ["https://youtu.be/1"]


def test_a_single_video_error_does_not_trip_the_breaker(monkeypatch) -> None:
    _fake_genai(monkeypatch, _Status(400, "Video is private"))

    assert gemini.transcribe_youtube("https://youtu.be/1", SETTINGS) is None
    assert gemini.gemini_outage() is None
    assert gemini.can_transcribe_youtube(SETTINGS) is True


def test_quota_streak_stops_gemini(monkeypatch) -> None:
    calls = _fake_genai(monkeypatch, _Status(429))

    for n in range(gemini.QUOTA_FAILURE_STREAK_BEFORE_GIVING_UP_RETRIES):
        gemini.transcribe_youtube(f"https://youtu.be/{n}", SETTINGS)
    assert gemini.gemini_outage() == "Gemini quota exhausted"
    before = len(calls)
    gemini.transcribe_youtube("https://youtu.be/late", SETTINGS)
    assert len(calls) == before


def test_deferred_failure_keeps_the_item_queued_without_an_attempt(tmp_path, monkeypatch) -> None:
    path = tmp_path / "unresolved.json"
    item = _item()
    unresolved.record_unavailable(item, "no transcript could be obtained", path)

    monkeypatch.setattr(gemini, "_outage", "Gemini account error (_Status 402)")
    unresolved.record_unavailable(item, pipeline._failure_reason(item), path)

    entry = unresolved.load_unresolved(path)[item.id]
    assert entry["attempts"] == 1
    assert entry["reason"].startswith(unresolved.DEFERRED_PREFIX)
    assert [e["id"] for e in unresolved.deferred_items(path)] == [item.id]
    assert [i.id for i in unresolved.retryable_items(path)] == [item.id]


def test_podcast_failures_still_count_during_a_gemini_outage(monkeypatch) -> None:
    monkeypatch.setattr(gemini, "_outage", "Gemini quota exhausted")

    assert pipeline._failure_reason(_item(source_type="podcast")) == "no transcript could be obtained"


def test_ordinary_failure_counts_as_an_attempt(tmp_path) -> None:
    path = tmp_path / "unresolved.json"
    item = _item()
    unresolved.record_unavailable(item, pipeline._failure_reason(item), path)
    unresolved.record_unavailable(item, pipeline._failure_reason(item), path)

    assert unresolved.load_unresolved(path)[item.id]["attempts"] == 2
