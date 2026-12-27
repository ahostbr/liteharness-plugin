---
name: ls-sessions
description: Save, restore, list or show the Windows Terminal windows with Claude, Codex and Copilot sessions.
disable-model-invocation: true
---

# Terminal sessions

Run `python -m liteharness.cli sessions <verb>` with what the user typed after the command: `$ARGUMENTS`. Without anything: `status`. Show its output as it is.

| Verb | Does |
| --- | --- |
| `status` | the terminal agent sessions running now |
| `save [name]` | keeps the layout and the session ids under that name, or the time |
| `list` | the saved ones |
| `restore [name]` | opens the windows again and resumes each session; the newest without a name |

`restore --layout windows|tabs|panes` picks the shape and `--dry-run` only prints the commands. A restore opens windows on the user's screen, so run it only when they asked for it, and use `--dry-run` first if sessions of that snapshot may still be running: one conversation must not run twice. Snapshots are in `~/.liteharness/sessions/snapshots/`.
