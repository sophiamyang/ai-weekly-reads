from __future__ import annotations

from datetime import date

import youtube_channels
from youtube_channels import _clearly_before, _parse_entries, recent_channel_video_urls


def test_parse_entries_reads_approximate_dates_and_tolerates_na() -> None:
    out = "1795219200\thttps://www.youtube.com/watch?v=a\nNA\thttps://www.youtube.com/watch?v=b\nnoise\n"

    assert _parse_entries(out) == [
        ("https://www.youtube.com/watch?v=a", date(2026, 11, 21)),
        ("https://www.youtube.com/watch?v=b", None),
    ]


def test_only_videos_clearly_before_the_cutoff_are_dropped() -> None:
    cutoff = date(2026, 11, 23)

    assert _clearly_before(date(2026, 11, 20), cutoff) is True
    # Inside the margin: the listing date is approximate, so keep it for the
    # exact check rather than risk dropping an in-window video.
    assert _clearly_before(date(2026, 11, 21), cutoff) is False
    assert _clearly_before(date(2026, 11, 25), cutoff) is False
    # No listing date: never pre-dropped; the full extraction decides.
    assert _clearly_before(None, cutoff) is False


def test_recent_channel_video_urls_counts_what_it_drops(monkeypatch) -> None:
    entries = [
        ("https://www.youtube.com/watch?v=new", date(2026, 11, 28)),
        ("https://www.youtube.com/watch?v=old", date(2026, 10, 1)),
        ("https://www.youtube.com/watch?v=undated", None),
    ]
    monkeypatch.setattr(youtube_channels, "_fetch_channel_entries", lambda url, count: entries)

    urls, skipped = recent_channel_video_urls([{"url": "https://www.youtube.com/@x"}], date(2026, 11, 23))

    assert urls == ["https://www.youtube.com/watch?v=new", "https://www.youtube.com/watch?v=undated"]
    assert skipped == 1
    assert youtube_channels.latest_channel_video_urls([{"url": "https://www.youtube.com/@x"}]) == [u for u, _ in entries]
