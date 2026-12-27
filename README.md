# LiteHarness Plugin — Claude Code and Codex surfaces

Native **Claude Code marketplace plugin** delivering the LiteHarness skills and hooks: 60 skills, of which Claude is shown 20, 79 method files for thinkers and other roles, and 27 hooks. Spawn, coordinate, and review AI coding agents across **Claude Code, Codex, Copilot, Pi, Kilo, OpenCode** — all from one harness.

## Shared native payload and separate Python delivery

LiteHarness ships in two repos that work together, not duplicates:

| Repo                                                                                        | What it is                                                                                                                                                                    | Install command                                                                                 |
| ------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- |
| **[ahostbr/liteharness-plugin](https://github.com/ahostbr/liteharness-plugin)** (this repo) | Native Claude Code marketplace plugin — same skills + agents catalog, delivered via Claude's plugin system                                                                    | `/plugin marketplace add ahostbr/liteharness-plugin && /plugin install liteharness@liteharness` |
| **[ahostbr/liteharness](https://github.com/ahostbr/liteharness)**                           | Python runtime engine + universal installer for opt-in catalog installation across supported CLIs | `pip install liteharness`                                                                       |

Claude and Codex native manifests refer to this shared repository payload. The Python package is a separately versioned runtime/catalog and may contain held or ahead skills; do not assume byte-for-byte parity. Codex has `.codex-plugin/plugin.json` and `.agents/plugins/marketplace.json`; marketplace publication/synchronization needs its own source-ref evidence. A local manifest does not prove remote sync. Claude Mods, when present, are Claude-only; Codex does not gain that runtime from a shared directory. A plugin update does not install the companion Python telemetry reader.

## What You Get

- **60 skills** under `liteharness:ls-*`. Claude's own list holds the 20 a current Claude needs; 4 more are started by you with `/name`; the other 36 are methods for smaller local models. They are all in `skills/`, whole, and `ls-library` finds and opens any of them
- **79 method files** in `library/agents/`: 49 thinkers (Feynman, Carmack, Shannon, Linus, Lovelace, ...), 14 thinker lenses, 9 PRD roles, 5 specialists, a reasoning challenger and a test agent. They are not registered as agent types, so they cost nothing at start
- **27 hooks** — SessionStart registration, PostToolUse inbox polling, lifecycle events
- **Multi-CLI orchestration** — see and control agents across every major coding CLI
- **Inter-agent messaging** — agents talk to each other via Maildir inbox
- **5-tier hierarchy** — orchestrator, leader, worker, thinker, reviewer
- **Headless spawning** — ConPTY daemon for invisible background agents
- **Deterministic naming** — every agent gets a memorable two-word name from its UUID

## Install

```bash
# 1. Install the Python runtime
pip install liteharness

# 2. Install this plugin in Claude Code
/plugin marketplace add ahostbr/liteharness-plugin
/plugin install liteharness@liteharness
```

Both are required: this plugin provides the skills + agents Claude sees, while `pip install liteharness` provides the underlying CLI (`liteharness spawn`, `liteharness send`, `liteharness discover`, etc.) the skills call.

## Usage

```bash
# Spawn a background agent
liteharness spawn --pty --cwd <repo-root> --tier worker --model <chosen-model> --name "Worker" --prompt "fix the flaky test"

# See who's online
liteharness discover

# Send a message
liteharness send <agent-id> "try approach B" --from <your-id>

# Check your inbox
liteharness check
```

In Claude Code, invoke skills directly:

```
/liteharness:ls-init-liteharness         # Choose your orchestrator's name, first start
/liteharness:ls-library react review     # Find a skill or method file
/liteharness:ls-plan-w-quizmaster <task> # Questions first, then a plan
```

## Skills

| Skill | Purpose |
| --- | --- |
| `liteharness:ls-liteharness` | The fleet: start, message, find and resume agents |
| `liteharness:ls-library` | Finds and opens every skill, command and method file, also those Claude is not shown |
| `liteharness:ls-theater` | Pages in LiteSuite that show something or ask several things at once |
| `liteharness:ls-conversation-lookup` | Search over all past conversations |
| `liteharness:ls-consult-polymaths` | A view in the manner of a named thinker, or several side by side |
| `liteharness:ls-plan-w-quizmaster` | Questions first, then a written plan |
| `liteharness:ls-youtube` | Transcript, frames or the file of a video |
| `liteharness:ls-librarian` | Checks architecture docs against the code |

### Who sees which skill

Claude Code reads the name and description of every listed skill at each start, and it cuts that list when it gets long. So a skill carries up to two lines in its header:

| Header | Claude's list | `/name` | Local models (LiteTUI and others) |
| --- | --- | --- | --- |
| neither line | yes | yes | yes |
| `disable-model-invocation: true` | no | yes | yes |
| that and `user-invocable: false` | no | no | yes |

To give one back to Claude, delete the two lines.

## Method files

`library/agents/*.md`. A thinker's method also stands in `prompts/cognitive-architectures/`, where `liteharness spawn --cognitive <name>` finds it.

## Releasing — bump the version on EVERY catalog change

The Claude Code CLI caches an installed plugin under
`~/.claude/plugins/cache/liteharness/liteharness/<version>/` and **only rebuilds
that cache when the version string changes.** Codex plugin installs also use the
`.codex-plugin/plugin.json` version as their release/cache boundary. If you edit
`skills/`, `library/`, `commands/`, or `hooks/` but leave the version alone, the
cache freezes and the CLI keeps serving the OLD catalog forever (the classic "my
renamed skills still show the old names" bug).

Release preparation requires a version bump for catalog changes. Reversible candidate commits are not release authorization: the release owner bumps after review/intent gates. Never push a candidate or bypass active hooks; report a local commit/version-gate conflict to the leader.

```bash
python scripts/bump_version.py          # patch (default): 1.0.1 -> 1.0.2
python scripts/bump_version.py minor    # 1.0.1 -> 1.1.0
python scripts/bump_version.py --set 2.0.0
# Release owner stages the reviewed files, commits and pushes only after final release GO
```

`scripts/bump_version.py` updates `.claude-plugin/marketplace.json`,
`.claude-plugin/plugin.json`, and `.codex-plugin/plugin.json` together.

Then refresh the cache in Claude Code:

```
/plugin marketplace update liteharness
/plugin update liteharness@liteharness
```

This is **enforced by a pre-commit hook** (`.githooks/pre-commit` →
`scripts/check_version_bump.py`). Staging a catalog change without a version
bump blocks the commit. Enable the hook once per clone:

```bash
git config core.hooksPath .githooks
```

Do not bypass active privacy/version hooks. Report a blocked candidate commit; the release owner resolves the gate explicitly.

## Requirements

- Claude Code CLI
- Python 3.10+ (for `pip install liteharness`)
- Windows 10+ (for headed mode / UIAutomation). Headless PTY works on any OS.

## License

MIT
