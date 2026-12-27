---
name: ls-draw
description: The user draws on a screenshot; you get the picture and what they marked. When one spot is not enough.
---

# Draw on the screen

```bash
python "${CLAUDE_SKILL_DIR}/draw.py" --note "circle the broken one"   # monitor 0, waits up to 600 s
python "${CLAUDE_SKILL_DIR}/draw.py" --mon 1                          # or --mon all
python "${CLAUDE_SKILL_DIR}/draw.py" --get <session>                  # read a finished one again
```

The same thing is `lst run draw mon=0` and the MCP tool `draw`, which hands you the picture directly. Say in the chat what you want drawn and on which monitor, then call it: it opens a window on their screen and waits for them.

One line comes back:

```json
{"session":"draw-1789-1","mon":0,"outcome":"OK","png":"...\\annotated.png","original":"...\\original.png",
 "text":"the middle one is wrong",
 "annotations":[{"tool":"ellipse","color":"#d4af37","mon_bbox":[820,410,240,180],"abs_bbox":[820,410,240,180]}]}
```

1. Open `png`, the shot with their marks on it. Then read `text`, which is usually the real instruction.
2. `annotations` give the places: `mon_bbox` inside that monitor, `abs_bbox` over all monitors (x is negative left of the main one). Text they typed on the picture comes with its font size.
3. `original` is the same shot without marks.

`CANCELLED`: ask what they wanted. `TIMEOUT`: perhaps they looked at another monitor; name it before you try again. In both cases `--get <session>` still has the screenshot. `LiteSuite is not running`: there is no other way, so say it and stop. Only one drawing at a time.

For exactly one spot use `ls-mark`; it is quicker for them.
