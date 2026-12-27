---
name: ls-local-lens
description: Give bulk reading or many equal judgements to the local model that is already loaded. Never loads one by itself.
---

# Local Lens: bulk work for the local model

Good for: thousands of lines of logs, transcripts or scraped pages that only need boiling down; the same small judgement a hundred times. Not for exact figures, legal text or anything somebody relies on: small models lose nuance and invent details.

## 1. Look what is loaded

```bash
curl -s --max-time 5 http://localhost:1234/api/v0/models     # LM Studio: state, type (vlm = sees pictures), loaded_context_length
"$USERPROFILE/.lmstudio/bin/lms.exe" ps
```

**Use what is loaded.** It is there on purpose. If nothing is loaded, or LM Studio is off, do the work yourself or with a helper, and say so.

**Never load, swap or unload a model without a yes for exactly that load**, from the user or the one who speaks for them. A request that names a model which is not loaded loads it. If it is worth asking: show what `lms ls` lists, ask for model and context length together, and look at the free memory with `nvidia-smi`. `lms ps` shows only the weights; the working memory grows with context times parallel slots. A 27B model shown as 17.7 GB really held 29 GB at 120k context. Afterwards put back what you displaced. Never `unload --all`.

No model is named here as the best one, on purpose: such a list is wrong within weeks.

## 2. Ask

`POST http://localhost:1234/v1/chat/completions`, `model` = the id from step 1, temperature 0.1 to 0.2. Build the request in a small Python file with `json.dumps`, never in shell quotes.

- **Give a big `max_tokens`.** Many local models think first, into `reasoning_content`. If the budget runs out while they think, `content` comes back empty with HTTP 200. One 14,000-token prompt needed far more than 14,000 tokens of answer room.
- **Check for the empty answer** before you use or save it:

```python
msg = resp["choices"][0]["message"]
text = (msg.get("content") or "").strip()
if not text:
    raise SystemExit(f"empty answer, finish_reason={resp['choices'][0].get('finish_reason')}: raise max_tokens")
```

- Longer than the model's context: cut it, summarise the parts, then the summaries, and say that you did.
- Tell it: only what stands in the text, "not in the text" if it is missing. If it answers with tool calls, add "Do not use any tools."

## 3. Many equal items

`${CLAUDE_SKILL_DIR}/../ls-local-batch-agent/run_batch.py <manifest.json> <out.json> --model <loaded id>` gives each item to its own hidden LiteTUI without any tools, checks that every answer has the fields you asked for, and writes the file only when all are done. How to write the manifest: `SKILL.md` in that folder.

## 4. Report

Name the model, its context, whether you cut the text, and that this is a local model's reading, not yours. Check a sample against the source. Verdicts from a batch are advice: look yourself before anything is merged or deleted.

Also in this folder: `litewatch.py` (LiteSuite's screen watcher opens it from here, so leave it) and `lms_switch.py` (its named profiles list old models; don't use them).
