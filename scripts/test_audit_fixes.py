"""Regression tests for defects found in the 2026-11-30 project audit."""
from __future__ import annotations

import json
import zipfile
from datetime import date
from pathlib import Path
from types import SimpleNamespace

import pytest

import check_edition
import pipeline
import post_to_substack
import resources
import summarize
from sources import MediaItem
from utils import split_frontmatter, yaml_value


def _item(item_id: str = "a") -> MediaItem:
    return MediaItem(
        id=item_id,
        url=f"https://example.com/{item_id}",
        source_type="podcast",
        title=f"Episode {item_id}",
        origin="https://feed.example.com/rss",
        published="2026-11-25",
    )


# --- A failed summary must leave the item queued, not silently dropped -------

def test_placeholder_summary_records_the_item_and_does_not_clear_it(tmp_path, monkeypatch) -> None:
    summary = tmp_path / "a.summary.md"
    summary.write_text("# Episode\n\nMistral summary failed: 429\n", encoding="utf-8")
    recorded, cleared = [], []
    monkeypatch.setattr(pipeline, "record_unavailable", lambda item, reason: recorded.append((item.id, reason)))
    monkeypatch.setattr(pipeline, "clear_resolved", lambda item_id: cleared.append(item_id))

    stats = pipeline.RunStats()
    pipeline._write_resource_metadata(_item(), summary, tmp_path / "t.md", "cached", {}, [], stats)

    assert stats.placeholder_summaries == 1
    assert cleared == []
    assert recorded and recorded[0][0] == "a"
    assert recorded[0][1].startswith(pipeline.DEFERRED_PREFIX)


def test_written_resource_clears_the_item(tmp_path, monkeypatch) -> None:
    summary = tmp_path / "a.summary.md"
    summary.write_text("# Episode\n\n## Short Summary\n\nReal.\n", encoding="utf-8")
    cleared = []
    monkeypatch.setattr(pipeline, "clear_resolved", lambda item_id: cleared.append(item_id))
    monkeypatch.setattr(pipeline, "write_resource", lambda *args: tmp_path / "a.resource.md")

    pipeline._write_resource_metadata(_item(), summary, tmp_path / "t.md", "cached", {}, [], pipeline.RunStats())

    assert cleared == ["a"]


# --- --publish latest must never pick up a stale draft ------------------------

def test_publish_latest_refuses_a_draft_recorded_for_another_post(tmp_path, monkeypatch) -> None:
    record = tmp_path / "substack_draft.json"
    record.write_text(json.dumps({"draft_id": 1, "post": "ai-weekly-reads-2026-11-21.md"}), encoding="utf-8")
    monkeypatch.setattr(post_to_substack, "DRAFT_RECORD", record)
    monkeypatch.setattr(post_to_substack, "latest_substack_post", lambda: Path("ai-weekly-reads-2026-11-28.md"))

    with pytest.raises(RuntimeError, match="stale"):
        post_to_substack._resolve_draft_id("latest")


def test_publish_latest_uses_the_matching_draft(tmp_path, monkeypatch) -> None:
    record = tmp_path / "substack_draft.json"
    record.write_text(json.dumps({"draft_id": 42, "post": "ai-weekly-reads-2026-11-28.md"}), encoding="utf-8")
    monkeypatch.setattr(post_to_substack, "DRAFT_RECORD", record)
    monkeypatch.setattr(post_to_substack, "latest_substack_post", lambda: Path("ai-weekly-reads-2026-11-28.md"))

    assert post_to_substack._resolve_draft_id("latest") == 42


# --- A failed EPUB build must not ship last week's EPUB -----------------------

def _epub(path: Path, title: str) -> None:
    with zipfile.ZipFile(path, "w") as epub:
        epub.writestr("EPUB/content.opf", f"<package><dc:title>{title}</dc:title></package>")


def test_stale_epub_is_a_gate_failure(tmp_path, monkeypatch) -> None:
    weekly_epub = tmp_path / "weekly.epub"
    _epub(weekly_epub, "AI Weekly Reads - 2026-11-21")
    monkeypatch.setattr(check_edition, "WEEKLY_EPUB", weekly_epub)
    monkeypatch.setattr(check_edition, "TOP_LEVEL_EPUB", tmp_path / "missing.epub")

    problems = check_edition._epub_problems("AI Weekly Reads - 2026-11-28")

    assert problems and "different edition" in problems[0]


def test_current_epub_passes(tmp_path, monkeypatch) -> None:
    weekly_epub = tmp_path / "weekly.epub"
    _epub(weekly_epub, "AI Weekly Reads - 2026-11-28")
    monkeypatch.setattr(check_edition, "WEEKLY_EPUB", weekly_epub)
    monkeypatch.setattr(check_edition, "TOP_LEVEL_EPUB", tmp_path / "missing.epub")

    assert check_edition._epub_problems("AI Weekly Reads - 2026-11-28") == []


# --- Boundary-day items must not ship in two editions -------------------------

def test_previously_shipped_resources_ignores_todays_book(tmp_path) -> None:
    (tmp_path / "kindle-digest-2026-11-21.md").write_text("- [[resources/Old Episode|Old]]\n", encoding="utf-8")
    (tmp_path / "kindle-digest-2026-11-28.md").write_text("- [[resources/New Episode|New]]\n", encoding="utf-8")

    assert resources.previously_shipped_resources(date(2026, 11, 28), tmp_path) == {"Old Episode"}


# --- Frontmatter survives Unicode line separators ----------------------------

@pytest.mark.parametrize("separator", [" ", " ", "\u0085"])
def test_title_with_line_separator_round_trips(separator) -> None:
    title = f"Big news{separator}Part 2"
    fields, _body = split_frontmatter(f"---\ntitle: {yaml_value(title)}\n---\nbody")

    assert fields["title"] == title


# --- Summarization -----------------------------------------------------------

def test_publisher_transcript_is_not_sent_twice() -> None:
    transcript = "Speaker one says hello. " * 50
    description = "Great episode about agents.\n\nTranscript:\n" + transcript

    assert summarize._prompt_description(description, transcript) == "Great episode about agents.\n\nTranscript:"


def test_long_show_notes_are_capped() -> None:
    assert len(summarize._prompt_description("x" * 10_000, "unrelated")) == summarize.DESCRIPTION_PROMPT_CHARS


def test_direct_summary_with_missing_headings_becomes_a_placeholder(monkeypatch) -> None:
    class _Response:
        def raise_for_status(self) -> None:
            pass

        def json(self) -> dict:
            return {"choices": [{"message": {"content": "Too short."}}]}

    monkeypatch.setattr(summarize, "_post_mistral_summary", lambda item, transcript, settings: _Response())
    monkeypatch.setattr(summarize, "_local_summary", lambda item, transcript, settings, note: f"# x\n\n{note}\n")

    result = summarize._mistral_summary(_item(), "transcript", SimpleNamespace())

    assert summarize.is_placeholder_summary(result)
