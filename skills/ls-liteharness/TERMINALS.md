# Background seats and typing into terminals

The rarer ways. A seat of the fleet is a visible split (`SKILL.md`), and messages go by inbox.

### Explicit overnight/background PTY mode — not a visible fleet substitute

Only use headless `--pty` for explicitly approved overnight/background work that
nobody is watching. The legacy terminal/UIAutomation modes below are diagnostics,
not the launch path for the visible Fleet panel.

```bash
liteharness pty-daemon                              # start daemon first (port 7460)
liteharness spawn --pty --model haiku --name "Worker" --prompt "run the tests"
liteharness send-input <agent-id> "fix the auth bug" # send prompts
liteharness send-input <agent-id> "/compact"         # send slash commands
liteharness read-output <agent-id>                   # read agent's terminal output
liteharness pty-list                                 # list all PTY sessions
liteharness pty-kill <agent-id>                      # close a PTY session
```

The daemon auto-starts if needed. Token-authenticated — only processes that can read `~/.liteharness/pty_daemon.lock` can connect. Executable whitelist: only `claude`, `codex`, `python` can be spawned.

### Terminal Mode — visible tab, no stdin control

```bash
liteharness spawn --model opus --cwd <your-project-dir> --name "Recon" --prompt "fix the auth bug"
```

Opens a new Windows Terminal tab. You can see the agent work but cannot programmatically send it commands. Only use when the user explicitly asks for a visible terminal.

### Headed Mode — visible tab WITH programmatic control

```bash
liteharness spawn --model opus --name "Recon"        # spawns visible WT tab
liteharness wt-list-panes                            # find window handles + pane IDs
liteharness send-input --headed <handle:pane> "text"  # UIAutomation clipboard paste
liteharness read-output --headed <handle:pane>        # UIAutomation buffer read
liteharness wt-focus <handle> <pane-id>              # focus a pane
```

Uses Windows UIAutomation to read terminal buffers and inject keystrokes via **clipboard paste** (atomic, no race conditions). Handle:pane format is colon-separated (e.g., `35654038:2`).

**Python API for headed mode:**

```python
from liteharness.terminal_automation import (
    find_pane_by_buffer_markers,
    find_pane_by_title,
    list_panes,
    read_buffer,
    send_input,
)

# Find a pane
panes = list_panes()  # returns all WT windows with panes and shells
handle, pane_id = find_pane_by_title("Recon")  # convenience finder
target = find_pane_by_buffer_markers(["<full-agent-uuid>", "<thread-or-transcript-marker>"])

# Read and write
output = read_buffer(handle, pane_id)  # terminal buffer text
send_input(handle, pane_id, "/compact")  # auto-appends {ENTER}
send_input(handle, pane_id, "^c", auto_enter=False)  # Ctrl+C, no Enter
```

### 🔴 SPAWNED AGENTS LOSE THEIR TRANSCRIPT UNLESS YOU FORCE PERSISTENCE

**A spawning session almost always has `CLAUDE_CODE_CHILD_SESSION` set in its own environment. The
child inherits it, and Claude Code then suppresses transcript persistence _for the child_ while the
parent keeps writing its own.** Nothing in the child's session reports this beyond one status-line
warning, and the parent looks perfectly healthy — so the failure is invisible from the side that
spawned it.

**Measured 2026-08-16:** a spawned worker's session id resolved to a directory holding only
`tool-results/` — **no `.jsonl` at all** — while the spawner's transcript was 903 MB and still
growing.

The predicate, read out of the shipped binary rather than from the warning text (it names the
suppressed case `"persistence-suppressed"`):

```js
if (env.CLAUDE_CODE_FORCE_SESSION_PERSISTENCE) return false;   // ← not suppressed
if (!(env.CLAUDE_CODE_CHILD_SESSION && ...))    return false;
```

Any truthy value short-circuits it; `1` is the documented spelling.

✅ **`liteharness spawn` now sets `CLAUDE_CODE_FORCE_SESSION_PERSISTENCE=1` automatically** for both
PTY and terminal spawns (it rides `context_env`, so one assignment covers every path). It only sets
it when the caller has not already chosen a value, so deliberate suppression is still available.

**Spawning by any other route — `wt` directly, a shell script, a hand-opened tab — you must set it
yourself:**

```bash
CLAUDE_CODE_FORCE_SESSION_PERSISTENCE=1 claude
```

⚠️ **Why this is worse than a missing log file.** The transcript is the recovery store of last
resort. A file an agent wrote and then lost is reconstructable from its own `Write`/`Edit` chain —
but _only if that chain was recorded_. A transcript-less agent's artifacts are the **only copy that
will ever exist**, and it cannot tell you it is in that state. Treat any such seat as
unique-copy: make it commit early and often, and never rely on being able to reconstruct its work
after the fact.

**To check a running agent:** its transcript should be a `.jsonl` file, not a directory.

```bash
ls ~/.claude/projects/<project-slug>/<session-id>.jsonl
```

A directory at that id instead of a file means the transcript is not being written.

## UIAutomation Rules

- Default timeout is **60 seconds** — NEVER lower it. Only increase for very long messages.
- `send_input()` auto-appends `{ENTER}` — text is submitted automatically.
- Text is injected via **clipboard paste** (Ctrl+V), not keystroke-by-keystroke. This is atomic and prevents race conditions when multiple agents type simultaneously.
- Previous clipboard content is saved and restored after paste.
- Special keys (`{ENTER}`, `{TAB}`, `^c`, `%x`) use SendKeys directly — they bypass clipboard.
- Treat only `*TermControl*` elements as terminal panes. Generic `ControlType.Pane` elements are layout containers and can shift pane numbering.
- For agent routing, prefer buffer-marker matching over focus, pane title, shell name, or process ancestry. Focus is a UI state, not identity.
- If a saved headed target does not validate with `read_buffer()` against the intended agent markers, clear it and leave the message in the inbox instead of injecting.

## PTY Daemon

The ConPTY daemon (`pty_daemon.py`) runs headlessly (`CREATE_NO_WINDOW`) and auto-starts via `ensure_daemon()`. Key behaviors:

- **Headless by default** — no visible terminal window, fully invisible background process
- **Auto-shutdown** — kills itself after 2 hours idle with no active sessions
- **Token race protection** — `ensure_daemon()` checks if port 7460 is in use before spawning a new daemon
- **Prompt delivery** — initial prompt sent via stdin 8s after spawn (Claude Code needs time to init)
- **Per-session send queue** — FIFO queue with single consumer thread serializes concurrent writes to the same PTY

### Security

- **Bearer token** — generated at startup, stored in lock file, required on every request
- **Executable whitelist** — only `claude`, `codex`, `python` allowed
- **Shell metachar block** — `; & |` and `$` rejected in executable/flags (prompts exempt)
- **Agent ID validation** — alphanumeric/dash/underscore only, max 128 chars
- **CWD validation** — must be an existing directory (path traversal blocked)
- **Max 20 sessions** — prevents resource exhaustion
- **64KB recv cap** — prevents memory DoS
- **8KB input cap** — prevents stdin injection overflow
- **Dangerous control chars blocked** — null bytes, Ctrl+Z stripped
- **Error sanitization** — no file paths or PIDs leaked in responses
