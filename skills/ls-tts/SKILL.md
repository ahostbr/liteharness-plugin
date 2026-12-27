---
name: ls-tts
description: Spoken replies on or off, through the voice chosen in LiteSuite.
disable-model-invocation: true
---

# Spoken replies

The user typed: `$ARGUMENTS`

| Word | Do |
| --- | --- |
| `on` | create the file `~/AppData/Local/liteharness/tts_mode_enabled` |
| `off` | delete it |
| `timeout <sec>` | write the number into it; also with `on` |
| nothing | the other state than now |

The file is the switch: it exists, so speech is on. Its content is the time budget in seconds, empty means 15. Say what the state is now. The rest of this text counts for every reply from now on, as long as the file is there.

## Speaking

After writing a reply, send a short spoken version, one to three sentences, about 15 characters per second of budget. Run it in the background. What to say: the result in natural speech. No code, no paths, no tables. Not when the reply is a question that LiteSuite announces itself (`ask`), and not when the user wants silence.

```bash
python -c "
import json, urllib.request
body = {'text': 'Good news, the checks passed.', 'priority': 'normal', 'summarize': False}
r = urllib.request.Request('http://127.0.0.1:7438/v1/tts/speak', data=json.dumps(body).encode(),
    headers={'Content-Type': 'application/json', 'X-LiteSuite-Origin': 'ls-tts'}, method='POST')
print(urllib.request.urlopen(r, timeout=10).read().decode())
"
```

- This uses the engine and voice the user picked in LiteSuite (Voice > TTS), also a cloned one. Never swap it for another.
- `ok: true` means accepted, not heard. Never use `priority: interrupt` unless asked.
- Text only: a stage direction like "sadly" would be read aloud. Kokoro stutters on dotted numbers, so write "5 point 9" in the spoken text.
- Colour for the voice is optional: an `emotion` object, only what the chosen engine knows. The answer names what was `applied` and `ignored`. Leave it out for a neutral line.

**Only if the connection is refused** (LiteSuite is not running): `python "${CLAUDE_SKILL_DIR}/speak.py" "text"` speaks with the free Edge voice. Not after a timeout or an error, because then the line may already be playing. If `edge-tts` is missing, say so once and switch speech off; install nothing without a yes.

`ENGINES.md` beside this file: the exact request, the emotion fields of each engine, Chatterbox and Turbo, inline tags, Qwen instructions, and what was never tested by ear.
