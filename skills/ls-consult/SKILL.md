---
name: ls-consult
description: Ask other models the same question and compare - Codex, the loaded local model, another Claude. Only when the user asks for it.
allowed-tools: Bash, Read
---

# Ask other models

For another way of thinking inside Claude use `ls-consult-polymaths`. This skill asks other models.

1. **The question.** Take the user's words. Add only what a stranger needs to answer: the code or numbers in question, not your own opinion. Everybody gets the same text. If the question is missing, ask for it.
2. **Whom.** The ones the user named. Otherwise Codex and the local model that is loaded. A second Claude only when asked, or when the others are not there.
3. **Ask them at the same time**, each in the background, and go on working.
4. **Report:** who answered, who did not and why; where they agree; where they differ, with names; what only one of them saw; then your own view. Check claims about the code yourself. A model that did not answer is no opinion: never fill it in.

## Claude

```bash
claude -p --model claude-opus-5-6 --tools "" --no-session-persistence --output-format text < question.txt > answer-claude.txt
```

Other ids: `claude-sonnet-5-6`, `claude-haiku-5-5`. If it refuses to run inside your session, unset `CLAUDECODE` for the call. It starts without any of your context, which is the point.

## Codex and local models, through a hidden LiteTUI

```bash
lms ps        # what is loaded in LM Studio right now
```

**A consult never loads a model.** LM Studio loads whatever a request names, without a word. So use exactly the id that `lms ps` prints. If nothing is loaded, skip the local model and say so. For Codex no graphics memory is involved.

```bash
OUT="$TEMP/consult-KEY.jsonl"
sleep 700 | env -u LITEHARNESS_AGENT_ID -u LITEHARNESS_AGENT_NAME -u LITEHARNESS_TIER -u LITETUI_SEAT_NAME \
  LITETUI_SPAWN_IDENTITY=1 LITEHARNESS_SPAWNED_BY="<your agent id>" LITEHARNESS_AGENT_NAME="consult-KEY" \
  LITETUI_BACKEND=<codex|lmstudio|llamacpp> litetui --rpc --tool-profile interactive \
  --model "<id from lms ps; leave this line out for codex>" --cwd "<an empty scratch folder>" \
  --prompt "<the question>" > "$OUT" 2> "$OUT.err"
```

Run it in the background, one per model. What matters here, all of it measured:

- `LITETUI_BACKEND` is the only way to choose the engine. Without it the child asks whatever its own settings say.
- The `sleep` keeps stdin open. With stdin closed the child ends without saying anything.
- The answer is the `text` of all lines with `"type": "text_delta"`, joined. `reasoning_delta` also has a `text`; leave it out. Don't rely on the order of lines, and Codex sends no reasoning at all.
- It is finished at `"type": "turn_end"`. `stopReason` `error` or `approval` means no answer: report the `error` text.
- Give up after 660 seconds and stop the background task.
- A child may ask you by inbox for leave to use a tool (`[APPROVAL appr-...]`). Answer `DENY appr-<id>`, unless the opinion really needs it.

`LITETUI_CHILD.md` beside this file explains the four environment lines, the approval messages and the traps in full.

If the project has `.claude/consult-config.json`, it holds the user's own panel and presets; follow it.
