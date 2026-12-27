# Changelog

User-facing changes are grouped by version using [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
Historical source landing dates below are not reconstructed publication timestamps.

## [1.0.31] — 2026-12-27

A current Claude reads a much shorter list at every start. Nothing was thrown away: what it no longer sees is still in
the plugin, whole, for smaller local models and for you.

### Changed
- Of the 60 skills, Claude's own list holds the 20 it needs. 4 more run when you type `/name`. The other 36 carry two
  lines in their header that hide them from Claude only. Delete the lines to get one back. The README has the table.
- The texts of the listed skills are rewritten for Claude Opus 5.6 and Sonnet 5.6: shorter, facts and commands first.
  Long reference parts moved into a file beside the skill (`DETAILS.md`, `ENGINES.md`, `PAGE_KIT.md`).
- `ls-library` is a search over every skill and method file, also the hidden ones, instead of a list to read.
- `ls-plan-w-quizmaster` plans with Quizmaster v10. v9 and older are still there; name the version to use one.
- `ls-youtube` reads the transcript through LiteSuite's browser first, because YouTube refuses the other tools more and
  more often. Without LiteSuite it works as before.
- The 79 agent files moved from `agents/` to `library/agents/`. **They are no longer agent types:**
  `subagent_type: liteharness:polymathic-<name>` stops working. Use the skill `ls-consult-polymaths`, or
  `liteharness spawn --cognitive <name>` for a seat of its own.

## [1.0.30] — 2026-12-27

Three skills lose an order that could do harm. No hook, command or program changed.

### Fixed
- `ls-debug` told the agent to stop every `electron.exe` before a build. That closes a running LiteSuite with all its
  terminals and agents, and other Electron apps too. Now it may stop only a copy it started itself, by its process id.
- `ls-litewatch` loaded a vision model by itself when none was loaded, which can push out the model you are working
  with. Now it looks what is loaded, and asks.
- `ls-gen-image-or-video` opened every call with a question dialog, even for values that have a default. Now it uses the
  defaults, asks in one short message for what only you can know, and waits for a yes before a video that costs money.

## [1.0.29] — 2026-12-26

A licence clean-up. No hook, command or program changed.

### Removed
- The skill `ls-pdf`. Its licence does not allow passing it on.
- The skill `ls-typescript-react-reviewer` and the agent types `meta-agent`, `mp-builder`, `mp-validator` and
  `pentest-*` (nine). They hold text from projects without a licence or under one that does not fit this plugin.

### Added
- `THIRD_PARTY.md` names every part of the plugin that came from another project. The authors' licence texts now
  stand beside `ls-taste`, `ls-caveman-mode`, `ls-find-skills` and `ls-design-huashu`; `ls-gauntlet` and
  `ls-canvas-design` name their source, its licence and that they were changed.

## [1.0.28] — 2026-11-28

### Changed
- The canvas display doctrine every tier receives inside LiteSuite (`prompts/canvas-display.md`)
  opens with one rule: with LiteSuite running, media the human should see is shown through it
  (`ask action=media`), and a bare file path in chat is not shown. liteharness 0.4.12 puts the
  same rule in the startup cheatsheet and on the role card printed after a compaction.

## [1.0.26] — Unreleased

### Removed
- The `agent.spawn` hook and its `spawnDenial` cwd check are gone. Native `Agent()` subagents
  are not hooked at all. Claude Code refuses Code Mode while a plugin registers `agent.spawn`
  (or `agent.offer`, `session.send`, `tool.*` and the tool-checking `classic.*` events), and the
  check was never meant to gate subagents. A test now fails if any of those events is
  registered again.

## [1.0.25] — Unreleased

### Changed
- Fourteen skill files and three new ones are brought up to the liteharness 0.4.10
  catalog, the copy the package ships, which had moved ahead of the plugin since
  October: `ls-conversation-lookup` (memory and LiteTUI sources, lookup events), `ls-theater`
  (the Send button, `AskSend`), `ls-youtube`, `ls-gauntlet`, `ls-eval-gate` and
  `ls-init-liteharness` (the role words), and `ls-tts` (versions spoken as "point").
  `ls-liteharness` goes the other way: the plugin's copy was the newer one and the catalog
  now ships it.
- The shipped prompts carry the current doctrine. All 51 prompt files that had fallen behind
  the maintained copy are brought up to it: release approval and the human look follow the
  HITL mode (with HITL off there is no human look); a separate reviewer seat is used only
  when the user's own words on the card ask for a review; the standalone leader and worker
  preambles say each page is a tab of the one agent browser pane; and the canvas pointer is
  in every leader and worker bundle.
- `scripts/generate_role_wrappers.py` renders the leader and worker bundles with their
  shorter browser line, keeps a CRLF checkout's line endings, and no longer touches the
  orchestrator template.
- The shipped leader doctrine names no person and no particular orchestrator: the "owners
  message each other directly" lines say "the user's ruling" and "the orchestrator holds the
  gates" (leader preamble and the 11 leader bundles).

### Removed
- The rule "close a terminal only when the human asks" is dropped everywhere: the "Fleet
  lifecycle safety" block and "or self-retire" in the prompts, and the matching lines in the
  `ls-liteharness`, `ls-init-liteharness` and `ls-sentinel` skills. `liteharness pty-kill`
  and `DELETE /pty/<sessionId>` stay documented as plain commands.

### Fixed
- The canvas pointer is back in the shipped prompts. `bootstrap-harness.md` and the worker
  and leader preambles each say, scoped to a seat inside a LiteSuite pane, to show finished
  results with the canvas tool and name `canvas-display.md`. `canvas-display.md` shipped all
  along, but nothing a standalone seat is given pointed at it.

## [1.0.24] — Unreleased

### Fixed
- Native `Agent()` subagents run. The `agent.spawn` hook lets any model through (the
  host passes `sonnet`, `opus`, `haiku`, `fable` or none) and has no `Agent-Tier` /
  `Agent-Role` line requirement. The cwd check stays, widened to the session's own
  directory or anything inside it, so an `isolation: "worktree"` under the repo runs;
  a foreign path or a sibling that only shares the prefix is refused. Visible named
  `liteharness spawn --split` seats stay the rule for tier seats (builders, scouts,
  critics); `Agent()` is for in-session helpers.
- Preserve human-only terminal closure and leader-owned named resume instructions
  while removing contradictory native-Agent/default-headless examples.
- The PowerShell `liteharness spawn --split` launch example in the orchestration
  skill is preserved.
- The deliberately removed native tool guard stays removed. No installation,
  active-session reload, or publication is implied by this source candidate.

## [1.0.22] — Unreleased

### Removed
- The native tool guard mod: its backend and front half in `hooks/mods/`, its
  `tool.call` / `tool.check` hook-up in `hooks/register.mjs`, its document and its
  tests. The plugin no longer pins a package version or policy hashes. The fleet,
  usage, paste-history and inbox mods are unchanged. The mod documents no longer
  describe a guard that runs first.

## [1.0.21] — Unreleased

### Changed
- Remove active `retire` / `ack-idle` directives from canonical role prompts,
  generated wrappers and mirrored orchestration skills. Close terminals only on
  explicit human instruction; preserve cognitive method bodies, named-seat identity
  and unrelated host safeguards. The 1.0.20 entry below is historical guidance.
- Already-running seats retain their old preambles until they start again.
  Publication does not rewrite live sessions or authorize any restart or reload.
- Pair the guard with package **0.4.6** and the exact verified LF-normalized policy
  hashes. Other package versions or altered source bytes refuse; no guard bypass
  or installed-cache patch is included.
- Synchronize Theater shared-pane/tab-reuse and Original/Turbo speech-capability
  guidance from the selected package catalog. Live host behavior and audible effects
  remain unverified; existing hook runtime files and public identities are retained.

## [1.0.20] — Historical source entry

Candidate changes relative to the published 1.0.19 source. No publication date is assigned.

### Changed
- **Cooperative retirement guidance.** Role preambles, generated wrappers and bundled
  orchestration skills now direct the spawning leader to `liteharness retire <agent-id>`
  and the retiring seat to `liteharness ack-idle --handoff <path>`. Explicit spawner-only
  force is not an automatic fallback; refusal stops the workflow. Persistent names,
  host-specific first-run identity and unconfirmed-leaf reporting remain explicit.
  This requires the paired package and compatible bridge, not raw live-seat pane close.
- **`ls-tts` guidance follows the selected LiteSuite voice backend.** Concise spoken replies
  preserve the selected voice and saved engine controls. Edge fallback is reserved for a
  definitive Voice API connection refusal, rather than replacing the app's selected voice.
  [Source landed 2026-10-04](https://github.com/ahostbr/liteharness/commit/49dd6da115a7233c94b5075decd0c11e65f726ce).
- **Per-line emotion and queue guidance.** Instructions document nested emotion fields,
  engine-specific controls, validation limits and applied/ignored response reports. Accepted
  or queued speech is not proof of audible completion; queued playback can use a subsequently
  selected engine. This requires the matching deployed Voice API; older-deployment behavior
  and audible effects remain unverified. The neighboring `speak.py` helper remains Edge-only.
  [Final guidance landed 2026-10-05](https://github.com/ahostbr/liteharness/commit/9623e40fc0cfc051eae5861bdb2f18af7d53bc35).
- **Explicit package pairing for native guards.** This plugin candidate requires package
  **0.4.5** and the verified canonical policy bytes from
  [the immutable package candidate](https://github.com/ahostbr/liteharness/commit/fba17c7c40a83584283418c6499467a1a8805196).
  Missing distributions, altered policy bytes and other versions, including 0.4.4, fail closed.
  The underlying policy hashes are unchanged from the published package reference; this is
  a deliberate compatibility binding, not a newly invented security guarantee.

### Compatibility and verification
- Portable identity, lifecycle safeguards, public-content wording, native-hook resources and
  independent plugin support are retained from the published baseline. They are not relisted
  as new features. The plugin is not a wholesale replacement with the smaller package catalog.
- Source and synthetic guard validation do not prove current installed package/plugin pairing,
  Claude-host activation, voice-server parity, latency or audible playback. Publication and
  local installation remain separate operations.

## [1.0.19] — 2026-10-04 (historical source landing)

Backfilled from the [published source baseline](https://github.com/ahostbr/liteharness-plugin/tree/605b5f8c007d5775f8fd3d382c9a5c7cc97435f5).
The date records that commit's landing, not a registry or marketplace publication event.

### Fixed
- Canonical bounded read-only Git exemptions are retained in the paired command-policy floor.
- Release payload reconciliation preserves existing conversation evidence, supervised-consult,
  Theater and source-clause guidance rather than discarding newer catalog capabilities.

### Notes
- These baseline capabilities already occur in 1.0.19; their appearance in another repository's
  history does not make them new 1.0.20 changes. Historical installed-cache state is not used
  as the publication baseline.

## Changelog maintenance

Compare final content against the actual published baseline before grouping changes. Reuse
reviewed evidence and avoid duplicate merge/checkpoint bullets. Record actual source landing
commits separately from evidenced publication dates. New versions remain **Unreleased** without
a date until publication is approved and evidenced. Package and plugin versions are independent;
matching version strings alone do not prove matching payloads, installation or runtime behavior.
