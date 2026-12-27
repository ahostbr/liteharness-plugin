---
name: ls-gen-image-or-video
description: Make a picture (Codex login, no extra cost, or local LiteImage) or a short video (Google Veo, costs money).
---

# Pictures and short videos

Take what the request says, work out the rest from its purpose, use the defaults for what is left, and name what you chose in your report. Ask only what nobody but the user can know, in one short message, never in a question dialog while you work without them.

**A video costs money.** Before the first paid call name the length, the model and the price, and wait for a yes. The same goes for extra versions. If it isn't clear whether they want a picture or a video, make the picture.

## Picture: through the Codex login

```bash
GEN="python ${CLAUDE_SKILL_DIR}/codex_image.py"
$GEN "SaaS dashboard, dark theme, wide 16:9 banner" --out ~/Pictures/gen-image/dashboard.png
$GEN "restyle this fox in watercolor, keep the pose" --image fox.png --out fox2.png      # change a picture; --image can repeat
$GEN "..." --backend images --quality xhigh --size 1536x1024 --out big.png               # exact size or quality
```

- Paid by the ChatGPT subscription, no key needed. It must have been logged in once with `codex login`. Takes 20 to 60 seconds.
- On the default route the shape stands in the words: "wide 16:9", "square", "tall 9:16". `--size` and `--quality` work only with `--backend images`.
- Text in the picture: write it out in quotes. For an icon add "a SINGLE emblem, ONE icon centered, NOT a sprite sheet".
- Answers in text instead of a picture ("stream ended without a completed image_generation_call"): once more, or `--backend images`.
- **About 50 pictures in a row are the limit of the account.** It begins silently: text instead of pictures, or wrong pictures that look like success. Then only waiting helps, 30 minutes to 2 hours; test with one picture now and then.
- Make one picture first and look at it before you make many.

**Without a background** (icons, logos, cut-outs, not photos or scenes): ask for "a perfectly flat solid #00ff00 background, no drop shadow", then

```bash
python "$USERPROFILE/.codex/skills/.system/imagegen/scripts/remove_chroma_key.py" --input raw.png --out final.png --auto-key border --soft-matte --despill --force
```

## Picture: local

When the user says local or offline: LiteImage inside LiteSuite, port 7426. `GET /status` first. If no model is loaded there, ask; a request loads one.

```bash
curl -s -X POST http://127.0.0.1:7426/generate -H "Content-Type: application/json" --max-time 300 \
  -d '{"prompt": "...", "width": 1024, "height": 576, "steps": 25, "guidance_scale": 7.5, "negative_prompt": "blurry"}'
```

The answer has `imagePath`.

## Video: Google Veo

Needs `GOOGLE_AI_API_KEY` and `pip install google-genai python-dotenv`.

```bash
VEO="python ${CLAUDE_SKILL_DIR}/gen_video.py"
$VEO out.mp4 "Slow orbit around floating app icons, dark background"          # 8 s, 720p, fast
$VEO i2v out.mp4 --image hero.png "Camera slowly pans across the scene"       # from a picture; --last-frame end.png
$VEO extend longer.mp4 --input clip.mp4 "Continue the camera movement"        # about 7 s more, 720p only
```

| 8 seconds | 720p or 1080p | 4K |
| --- | --- | --- |
| `--model fast` (default) | $1.20 | $2.80 |
| `--model standard` | $3.20 | $4.80 |

`--duration 4`, `6` or `8`; `--res 1080p` and `4k` only with 8. Shape 16:9 or 9:16. Say the camera movement, the thing, the background, and "nothing goes outside the frame". Prices are from September 2026: say so when you name one, or look them up.

## Always

**Look at every result yourself** before you show it; an exit code of 0 proves nothing. Then show it the way the user's rules say. Defaults: `~/Pictures/gen-image/`, `~/Videos/gen-video/`, or the project's own folder.

`DETAILS.md` beside this file: models and how they were measured, how the login is renewed, error messages, sizes, prompts by purpose, cutting a video into frames.
