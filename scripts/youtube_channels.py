from __future__ import annotations

import subprocess
import sys
from datetime import date, datetime, timedelta, timezone
from typing import Any

from utils import ytdlp_js_runtime_args, ytdlp_player_client_args


# Listing dates come from YouTube's relative labels ("1 week ago" covers 7-13
# days), which round toward now, so an approximate date is never older than the
# real one. Only drop a video before its full metadata fetch when even that
# optimistic date is this far before the cutoff; anything closer still gets the
# exact upload_date from the full extraction.
APPROXIMATE_DATE_MARGIN = timedelta(days=2)


def latest_channel_video_urls(channels: list[dict[str, Any]]) -> list[str]:
    urls, _skipped = recent_channel_video_urls(channels, cutoff=None)
    return urls


def recent_channel_video_urls(channels: list[dict[str, Any]], cutoff: date | None) -> tuple[list[str], int]:
    """Channel video URLs, minus those the listing already shows are too old.

    Each URL returned costs a full yt-dlp metadata extraction (~2.5 s) just to
    learn its exact date, and most of a 50-video lookback falls outside a 7-day
    window. The flat listing's approximate dates let those be dropped for free.
    Returns the URLs and how many were dropped.
    """
    urls: list[str] = []
    skipped = 0
    seen_channels: set[str] = set()
    for channel in channels:
        channel_url = str(channel.get("url", "")).strip()
        if not channel_url or channel_url in seen_channels:
            continue
        seen_channels.add(channel_url)
        lookback_count = _lookback_count(channel, default=50)
        for url, approximate in _fetch_channel_entries(channel_url, lookback_count):
            if cutoff is not None and _clearly_before(approximate, cutoff):
                skipped += 1
                continue
            urls.append(url)
    return _dedupe(urls), skipped


def _clearly_before(approximate: date | None, cutoff: date) -> bool:
    return approximate is not None and approximate < cutoff - APPROXIMATE_DATE_MARGIN


def _lookback_count(channel: dict[str, Any], default: int) -> int:
    value = channel.get("lookback_count", channel.get("latest_count", default))
    return int(value)


def _fetch_channel_entries(channel_url: str, lookback_count: int) -> list[tuple[str, date | None]]:
    feed_url = _channel_feed_url(channel_url)
    command = [
        sys.executable,
        "-m",
        "yt_dlp",
        *ytdlp_js_runtime_args(),
        *ytdlp_player_client_args(),
        # A tab-extractor option, not a player client: the single ios client
        # pin above is unchanged. It fills `timestamp` from the listing's
        # relative date, without fetching each video.
        "--extractor-args",
        "youtubetab:approximate_date",
        "--flat-playlist",
        "--playlist-end",
        str(lookback_count),
        "--print",
        "%(timestamp)s\t%(url)s",
        feed_url,
    ]
    try:
        result = subprocess.run(command, check=True, capture_output=True, text=True)
    except Exception as exc:
        print(f"Could not fetch YouTube channel {channel_url}: {exc}")
        return []
    return _parse_entries(result.stdout)


def _parse_entries(stdout: str) -> list[tuple[str, date | None]]:
    entries: list[tuple[str, date | None]] = []
    for line in stdout.splitlines():
        stamp, _, url = line.strip().rpartition("\t")
        if not url.startswith("http"):
            continue
        approximate = None
        if stamp.isdigit():
            approximate = datetime.fromtimestamp(int(stamp), tz=timezone.utc).date()
        entries.append((url, approximate))
    return entries


def _channel_feed_url(channel_url: str) -> str:
    channel_url = channel_url.rstrip("/")
    explicit_tabs = ("/videos", "/streams", "/shorts", "/playlists", "/featured")
    if "playlist?list=" in channel_url or channel_url.endswith(explicit_tabs):
        return channel_url
    return f"{channel_url}/videos"


def _dedupe(values: list[str]) -> list[str]:
    seen: set[str] = set()
    unique: list[str] = []
    for value in values:
        if value not in seen:
            seen.add(value)
            unique.append(value)
    return unique
