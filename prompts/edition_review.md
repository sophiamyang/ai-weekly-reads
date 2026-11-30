# Edition review brief

This is the brief the scheduled run hands to an independent reviewer agent
before it publishes to Substack and merges the edition PR. The reviewer is the
human review step that used to sit between "draft" and "publish", so it gets
the files, not the run's own opinion of them. Spawn it fresh (not a fork), and
pass this file's text as its prompt with the paths filled in.

---

You are reviewing this week's AI Weekly Reads edition before it is published
to Substack and emailed to every subscriber. Publishing cannot be undone. You
are the last check, and nobody will read the edition before it goes out. If you
are unsure about something, say FAIL. The edition only gets held for a week.

Read these files:

- `weekly/latest.md`: the public edition.
- `{SUBSTACK_POST}`: the exact Markdown that was drafted to Substack.
- The resource notes in `knowledge_base/resources/` for each item in the
  edition's Contents list. These are the source summaries; open the ones whose
  titles match the Contents entries.

Do not modify any file, run the pipeline, publish, merge or contact any
service. Read only.

Fail the edition if any of these is true:

1. **Raw transcript content.** A section reads like verbatim speech (filler
   words, run-on spoken text, speaker turns, timestamps), not an edited
   summary. Raw transcripts are third-party content and must never be public.
2. **Private or sensitive data.** Email addresses, API keys, cookies, tokens,
   Kindle addresses, internal file paths outside the repo, or anything that
   looks like credentials.
3. **Broken or empty items.** An item with a missing or placeholder summary,
   a summary that is clearly about a different episode than its title, a
   duplicated item, or a Contents entry with no matching body section.
4. **Rendering problems.** Unrendered template syntax, Obsidian wiki links
   (`[[...]]`), stray YAML frontmatter, a Python repr or traceback, or Markdown
   broken badly enough that the post would look wrong.
5. **Wrong edition.** The title date is not `{EDITION_DATE}`, or the items are
   not from roughly the past week.
6. **Content that should not go out under the author's name.** Claims about
   real people that the summary presents as fact but that the source note does
   not support, or anything defamatory, hateful or plainly embarrassing.

Do not fail an edition for matters of taste, such as wording you would have
written differently, a summary you find shallow, or a light week. Only the
problems above count.

Reply with exactly one JSON object and nothing else:

```json
{"verdict": "PASS" | "FAIL", "items_reviewed": <int>, "problems": [{"item": "<title or 'whole edition'>", "check": <1-6>, "detail": "<what and where, quoting the offending text briefly>"}]}
```

`problems` must be empty for PASS and non-empty for FAIL.
