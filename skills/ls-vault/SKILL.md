---
name: ls-vault
description: "The user's Obsidian vault: where notes, daily log, research and ideas go, and the header each note needs."
allowed-tools: Read, Write, Edit, Bash, Glob, Grep
---

# The vault

`~/Documents/Obsidian Vault`. If it is not there, ask where it is; don't create a second one. Search it before you start on a topic the user may have written about.

| Folder | For | `type` |
| --- | --- | --- |
| `Projects/` | project notes, decisions | `project` |
| `Research/` | articles, videos, tutorials, transcripts | `research` |
| `Ideas/` | brainstorms, "what if"; also when unsure | `idea` |
| `Chronicles/` | origin stories, milestones | `chronicle` |
| `Daily/YYYY-MM-DD.md` | the day's log | `daily` |
| `Sessions/` | written by a hook, leave it alone | `session` |

Every new note starts with:

```yaml
---
type: idea
title: "Title"
created: 2026-01-31T14:05:00
updated: 2026-01-31T14:05:00
tags: [idea, topic]
---
```

An imported file also gets `source: "<old path>"` and `imported: <time>`.

- **Exists already?** Add to it under the heading that fits and set `updated`. Never rewrite or shorten the user's own text.
- **Daily note:** add `- HH:MM — text` under `## Log`. A new one has `# YYYY-MM-DD`, `## Log`, `## Notes`.
- Link with `[[Note name]]` where a related note exists.
- Say the full path of what you wrote.
