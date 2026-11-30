"""Deterministic pre-publish gate for the weekly edition.

The scheduled run publishes to Substack and merges its own pull request with no
human in the loop, so this is the last mechanical check before anything goes
public. It complements, and does not replace, the independent reviewer agent
described in prompts/edition_review.md: this script catches the failures a
regex can catch reliably, the reviewer catches the ones that need judgement.

Exit code 0 means every check passed. Anything else means: do not publish, do
not merge, leave the Substack post as a draft and notify the user.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from datetime import date
from pathlib import Path

from project_paths import ROOT
from substack import latest_substack_post
from utils import read_text, split_frontmatter

KB = ROOT / "knowledge_base"
WEEKLY = ROOT / "weekly" / "latest.md"
TOP_LEVEL = ROOT / "latest.md"

# Transcripts are scanned in windows of this many words, stepping by half a
# window, so any verbatim run of 1.5x this length (60 words) is always caught.
# Summaries quote short phrases legitimately; a paragraph is a leak.
LEAK_WINDOW_WORDS = 40

SECRET_ENV_VARS = (
    "SUBSTACK_SID",
    "MISTRAL_API_KEY",
    "GEMINI_API_KEY",
    "KINDLE_EMAIL",
    "KINDLE_SENDER_EMAIL",
    "GMAIL_CREDENTIALS_JSON_B64",
    "GMAIL_TOKEN_JSON_B64",
)
SECRET_PATTERNS = (
    re.compile(r"substack\.sid=", re.I),
    re.compile(r"\bsk-[A-Za-z0-9]{20,}"),
    re.compile(r"\bAIza[0-9A-Za-z_\-]{30,}"),
    re.compile(r"[A-Za-z0-9._%+-]+@kindle\.com", re.I),
    re.compile(r"\"refresh_token\"\s*:"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--min-items", type=int, default=3, help="Fewest items an edition may ship with (default 3).")
    parser.add_argument("--date", default=date.today().isoformat(), help="Expected edition date, YYYY-MM-DD (default today).")
    parser.add_argument("--json", action="store_true", help="Print the result as JSON.")
    args = parser.parse_args()

    failures: list[str] = []
    info: dict = {}

    if not WEEKLY.exists():
        failures.append("weekly/latest.md is missing")
        return _finish(failures, info, args.json)

    weekly = read_text(WEEKLY)
    post_path = latest_substack_post()
    post = read_text(post_path) if post_path and post_path.exists() else ""
    if not post:
        failures.append("no generated Substack post in output/substack/")
    info["substack_post"] = str(post_path) if post_path else None

    # 1. The edition is this week's, and the public copies agree.
    fields, _body = split_frontmatter(weekly)
    title = str(fields.get("title") or "").strip()
    if title != f"AI Weekly Reads - {args.date}":
        failures.append(f"weekly/latest.md is not the {args.date} edition (title {title!r})")
    if post and not post.startswith(f"# AI Weekly Reads - {args.date}"):
        failures.append(f"Substack post is not dated {args.date}")
    if TOP_LEVEL.exists() and read_text(TOP_LEVEL) != weekly:
        failures.append("latest.md differs from weekly/latest.md")

    # 2. Enough items, and the table of contents matches the body.
    items = _contents_items(weekly)
    info["items"] = items
    if len(items) < args.min_items:
        failures.append(f"only {len(items)} item(s); minimum is {args.min_items}")
    takeaways = weekly.count("## One-Sentence Takeaway")
    if takeaways != len(items):
        failures.append(f"contents lists {len(items)} items but body has {takeaways} reading notes")

    # 3. No raw transcript text in anything public.
    public = {"weekly/latest.md": weekly, "substack post": post}
    for name, text in public.items():
        if re.search(r"full transcript", text, re.I):
            failures.append(f"{name} mentions a full transcript section")
    leaks = _transcript_leaks(public)
    if leaks:
        failures.extend(leaks)

    # 4. No secrets or private delivery data.
    for name, text in public.items():
        for var in SECRET_ENV_VARS:
            value = os.environ.get(var, "").strip().strip("“”‘’\"'").strip()
            if len(value) >= 8 and value in text:
                failures.append(f"{name} contains the value of {var}")
        for pattern in SECRET_PATTERNS:
            if pattern.search(text):
                failures.append(f"{name} matches secret pattern {pattern.pattern!r}")

    # 5. Nothing left half-rendered.
    for name, text in public.items():
        for marker in ("{{", "}}", "Traceback (most recent call last)", "[[raw_transcripts/"):
            if marker in text:
                failures.append(f"{name} contains {marker.strip()!r}")

    return _finish(failures, info, args.json)


def _contents_items(text: str) -> list[str]:
    match = re.search(r"^## Contents\n(.*?)(?=^## )", text, re.M | re.S)
    if not match:
        return []
    return [line.split(". ", 1)[1].strip() for line in match.group(1).splitlines() if re.match(r"^\d+\. ", line)]


def _transcript_leaks(public: dict[str, str]) -> list[str]:
    """Flag any LEAK_WINDOW_WORDS-word run shared with a recent raw transcript."""
    transcripts = KB / "raw_transcripts"
    if not transcripts.exists():
        return []
    public_norm = {name: " ".join(_words(text)) for name, text in public.items()}
    # Only transcripts behind resources in this edition matter; the edition is
    # built from the newest resources, so the newest transcripts cover it.
    recent = sorted(transcripts.glob("*.md"), key=lambda p: p.stat().st_mtime, reverse=True)[:120]
    found: list[str] = []
    for path in recent:
        _fields, body = split_frontmatter(read_text(path))
        words = _words(body)
        step = LEAK_WINDOW_WORDS // 2
        for start in range(0, max(len(words) - LEAK_WINDOW_WORDS, 0), step):
            window = " ".join(words[start : start + LEAK_WINDOW_WORDS])
            for name, text in public_norm.items():
                if window in text:
                    found.append(f"{name} contains a long passage verbatim (a transcript leak) from {path.name}")
                    break
            else:
                continue
            break
    return found


def _words(text: str) -> list[str]:
    return re.findall(r"[a-z0-9']+", text.lower())


def _finish(failures: list[str], info: dict, as_json: bool) -> int:
    if as_json:
        print(json.dumps({"ok": not failures, "failures": failures, **info}, indent=2))
    else:
        print(f"Edition items: {len(info.get('items', []))}")
        for item in info.get("items", []):
            print(f"  - {item}")
        if failures:
            print("EDITION CHECK FAILED:")
            for failure in failures:
                print(f"  - {failure}")
        else:
            print("Edition check passed.")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
