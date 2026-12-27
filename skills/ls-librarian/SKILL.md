---
name: ls-librarian
description: Check a project's architecture docs, indexes and links against the real code and correct what drifted. The nightly run and "are the docs still true?".
---

# The librarian

The docs are the claim, the code is the truth. You measure, you correct the docs, you commit. When docs and code disagree, the code wins, however old and respected the document is.

**What you may write:** `docs/architecture/**` and the skill or tool catalogs of the project. **What you never touch:** the memory tree (`~/.claude/projects/*/memory/`), which is a frozen archive, CLAUDE.md, code, and other people's notes.

## 1. Test the checker first

```bash
python tests/librarian_selftest.py
```

It plants three false claims (an invented commit, a dead file and line, a false "this works" on a real commit). All three must be refused. **If it ends with 1, stop the whole run and report that.** A checker that lets a planted lie through proves nothing about a real note.

## 2. Measure

Do these yourself or with one or two read-only helpers; scripts beat reading.

- **Architecture docs:** every path in backticks or a table exists; every counted thing ("16 panels") is counted again.
- **Catalogs:** what is on the disk and not listed, what is listed and gone, whose description no longer fits.
- **Links:** every `[text](path)` in the project's .md files leads somewhere.
- **Daily notes** are a list of claims, not a source: `python -m liteharness.librarian_checks --notes <glob> --days 2`, the glob from `librarian.notes_glob` in the config (default `.liteharness/notes/*.md`). Work only with its verdicts and never raise one.

Search for something you know is there before you believe an empty result.

## 3. Correct

| Found | Do |
| --- | --- |
| a wrong count | put in the number you counted |
| something new without an entry | add path and one line |
| a path that moved, or is gone | correct it, or take it out |
| a dead link | take it out |
| a note the checker **proved** (a commit touches a file, a module exists) | put exactly that fact into the document that owns it (`docs/architecture/INDEX.md`), not the prose around it |
| a note that says "fixed" or "works" | never into the docs. It goes on the list "waits for a human"; their yes becomes an attestation (`liteharness verify-pattern --level human ...`), and the next run takes it over |
| refuted, or not checkable | only into the report |

An entry is a path and one line. These documents are for finding things, not for reading.

## 4. Commit and report

Stage the files you changed by name, never everything. Commit body: what drifted and how you measured it, with `Task-id: librarian-<unix time>`, your agent trailers and `Complexity:`. Record what is worth remembering with `python -m liteharness.cli record-pattern --outcome success --task "librarian: ..."`.

Report in a few lines: what was checked with counts, what you corrected, what waits for a human, what you could not check. If a part was clean, say clean; don't look for something to change.
