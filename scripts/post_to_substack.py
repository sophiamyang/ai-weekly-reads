"""Create a Substack draft over HTTP, without a browser.

Substack sits behind Cloudflare, which challenges headless browsers from
datacenter IPs — GitHub Actions runners included — so browser automation cannot
reach the editor from CI. The JSON API is not challenged, so drafting goes
through it instead.

Authentication is the `substack.sid` session cookie in SUBSTACK_SID. It grants
full account access, so it is read from the environment at run time and never
logged or written to disk.

By default this creates a DRAFT and records its id in
output/_metadata/substack_draft.json. Publishing is a separate, explicit step,
`--publish`, which the scheduled run takes only after the edition has passed
scripts/check_edition.py and an independent reviewer agent
(prompts/edition_review.md). Publishing emails every subscriber and cannot be
undone, so it never happens as a side effect of drafting.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from contextlib import contextmanager
from pathlib import Path

from config import load_settings
from project_paths import METADATA, ROOT, ensure_dirs
from substack import latest_substack_post
from utils import load_dotenv

DRAFT_RECORD = METADATA / "substack_draft.json"


@contextmanager
def _load_substack_api():
    """Yield python-substack's `Api`, not this repo's scripts/substack.py.

    Both are importable as `substack`, and the repo's own module wins because
    scripts/ leads sys.path when a script in it runs. Drop that directory (and
    any cached module) for the duration of the block.

    The swap has to span every call made on the Api, not just the import:
    python-substack defers `from substack.post import Post` and `from substack
    import mdrender` to draft-creation time, and those resolve through
    sys.modules when they run. Restoring the repo module too early makes them
    fail. On exit the repo module is put back, so a later `import substack`
    elsewhere in the pipeline still gets scripts/substack.py.
    """
    script_dir = str(Path(__file__).resolve().parent)
    removed = [p for p in list(sys.path) if p in ("", ".", script_dir)]
    for path in removed:
        sys.path.remove(path)
    shadowed = {name: sys.modules.pop(name) for name in list(sys.modules) if name == "substack" or name.startswith("substack.")}
    try:
        from substack import Api  # noqa: PLC0415 - deliberately late, see docstring

        yield Api
    finally:
        # Evict the library from the module cache, otherwise a later
        # `import substack` elsewhere in the pipeline resolves to it instead of
        # this repo's scripts/substack.py.
        for name in [n for n in sys.modules if n == "substack" or n.startswith("substack.")]:
            sys.modules.pop(name, None)
        sys.modules.update(shadowed)
        sys.path[:0] = removed


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a Substack draft from the generated post.")
    parser.add_argument("post", nargs="?", help="Post Markdown path. Defaults to the newest file in output/substack/.")
    parser.add_argument(
        "--no-email-fallback",
        action="store_true",
        help="Do not email the post when drafting fails.",
    )
    parser.add_argument(
        "--publish",
        metavar="DRAFT",
        help=(
            "Publish an existing draft instead of creating one: a draft id, a "
            "/publish/post/<id> URL, or 'latest' for the draft this script last "
            "created. Sends the post to subscribers. Run only after the edition "
            "has passed check_edition.py and the reviewer agent."
        ),
    )
    args = parser.parse_args()

    ensure_dirs()
    load_dotenv(ROOT / ".env")
    settings = load_settings()

    if args.publish:
        try:
            url = publish_draft(args.publish, settings)
        except Exception as exc:
            # No email fallback here: the draft still exists, and a failed
            # publish must reach the user as a failure, not as a mailed copy.
            print(f"Substack publish failed: {exc}", file=sys.stderr)
            return 1
        print(f"Substack post published: {url}")
        return 0

    post = Path(args.post) if args.post else latest_substack_post()
    if not post or not post.exists():
        print("No Substack post found. Build the weekly digest first.", file=sys.stderr)
        return 1

    try:
        url = create_draft(post, settings)
    except Exception as exc:
        print(f"Substack draft failed: {exc}", file=sys.stderr)
        if not args.no_email_fallback:
            _email_fallback(post, settings)
        return 1

    print(f"Substack draft created: {url}")
    return 0


def create_draft(post: Path, settings) -> str:
    cookie = os.environ.get("SUBSTACK_SID", "").strip()
    if not cookie:
        raise RuntimeError("SUBSTACK_SID is not set; cannot authenticate to Substack.")

    publication_url = str((settings.substack or {}).get("publication_url") or "").rstrip("/")
    if not publication_url:
        raise RuntimeError("Missing substack.publication_url in config/settings.json.")

    # Forget the previous draft first. If this one fails, `--publish latest`
    # must find nothing rather than last week's draft: re-publishing a held
    # edition, or reporting "already published" for the wrong week.
    DRAFT_RECORD.unlink(missing_ok=True)
    title, subtitle, body = _split_post(post.read_text(encoding="utf-8"))
    print(f"Creating draft: {title!r} ({len(body)} chars)")

    with _load_substack_api() as api_cls:
        api = api_cls(publication_url=publication_url, cookies_string=f"substack.sid={cookie}")
        # Pass everything by keyword: create_draft_from_markdown takes
        # (title, markdown, ...), so a positional body silently lands in title.
        result = api.create_draft_from_markdown(
            title=title,
            markdown=body,
            subtitle=subtitle,
            publish=False,
        )

    # The draft is returned alongside the tag/prepublish/publish results.
    draft_id = (result.get("draft") or {}).get("id")
    if not draft_id:
        raise RuntimeError(f"Substack accepted the request but returned no draft id: {result}")
    url = f"{publication_url}/publish/post/{draft_id}"
    DRAFT_RECORD.write_text(
        json.dumps({"draft_id": draft_id, "url": url, "title": title, "post": post.name}, indent=2) + "\n",
        encoding="utf-8",
    )
    return url


def publish_draft(target: str, settings) -> str:
    """Publish an existing draft and email it to subscribers.

    Idempotent: a draft that is already published is reported, not re-sent,
    so re-running a failed scheduled run cannot email subscribers twice.
    """
    cookie = os.environ.get("SUBSTACK_SID", "").strip()
    if not cookie:
        raise RuntimeError("SUBSTACK_SID is not set; cannot authenticate to Substack.")
    publication_url = str((settings.substack or {}).get("publication_url") or "").rstrip("/")
    if not publication_url:
        raise RuntimeError("Missing substack.publication_url in config/settings.json.")

    draft_id = _resolve_draft_id(target)
    with _load_substack_api() as api_cls:
        api = api_cls(publication_url=publication_url, cookies_string=f"substack.sid={cookie}")
        draft = api.get_draft(draft_id)
        if draft.get("is_published") or draft.get("post_date"):
            print(f"Draft {draft_id} is already published; not sending again.")
            return _post_url(publication_url, draft)

        prepublish = api.prepublish_draft(draft_id) or {}
        errors = prepublish.get("errors") if isinstance(prepublish, dict) else None
        if errors:
            raise RuntimeError(f"Substack prepublish check failed: {errors}")

        published = api.publish_draft(draft_id, send=True, share_automatically=False)
    return _post_url(publication_url, published if isinstance(published, dict) else draft)


def _resolve_draft_id(target: str) -> int:
    if target == "latest":
        if not DRAFT_RECORD.exists():
            raise RuntimeError(f"No recorded draft at {DRAFT_RECORD}; pass the draft id or URL.")
        record = json.loads(DRAFT_RECORD.read_text(encoding="utf-8"))
        current = latest_substack_post()
        if not current or record.get("post") != current.name:
            raise RuntimeError(
                f"The recorded draft is for {record.get('post')!r}, not the current post "
                f"{current.name if current else None!r}; refusing to publish a stale draft."
            )
        target = str(record["draft_id"])
    tail = target.rstrip("/").rsplit("/", 1)[-1]
    if not tail.isdigit():
        raise RuntimeError(f"Not a Substack draft id or URL: {target!r}")
    return int(tail)


def _post_url(publication_url: str, post: dict) -> str:
    if post.get("canonical_url"):
        return str(post["canonical_url"])
    if post.get("slug"):
        return f"{publication_url}/p/{post['slug']}"
    return f"{publication_url}/publish/post/{post.get('id', '')}"


def _split_post(text: str) -> tuple[str, str, str]:
    """Split the generated post into title, subtitle, and body.

    Substack stores the title and subtitle as their own fields, so leaving the
    leading heading in the body would duplicate it in the published post.
    """
    lines = text.splitlines()
    title = ""
    subtitle = ""
    start = 0
    for index, line in enumerate(lines):
        if line.startswith("# "):
            title = line[2:].strip()
            start = index + 1
            break
    for index in range(start, len(lines)):
        candidate = lines[index].strip()
        if candidate:
            subtitle = candidate
            start = index + 1
            break
    body = "\n".join(lines[start:]).strip()
    return title or "AI Weekly Reads", subtitle, body


def _email_fallback(post: Path, settings) -> None:
    try:
        from email_substack_post import send_substack_post

        print(send_substack_post(post, settings))
    except Exception as exc:
        print(f"Email fallback also failed: {exc}", file=sys.stderr)


if __name__ == "__main__":
    sys.exit(main())
