---
name: ls-mark
description: The user puts a ring on the spot they mean; you get position, note and picture. When you cannot tell which thing they mean.
---

# Mark a spot

```bash
python "${CLAUDE_SKILL_DIR}/mark.py"                  # waits up to 180 s
python "${CLAUDE_SKILL_DIR}/mark.py" --timeout 300 --color lime
```

Say in the chat first what they should mark: a ring appears in the middle of their main monitor and takes their attention. They drag it onto the thing, can write a note, and press send (Ctrl+Enter). The call waits for that, so don't use it when nobody is at the screen.

One line comes back:

```json
{"x": 1745, "y": 724, "mon": 0, "mon_x": 1745, "mon_y": 724, "png": "C:\\...\\mark.png", "text": "This field loses focus when I type."}
```

1. Open the `png`: the ring in it shows what they mean. Read `text` with it.
2. `x`, `y` count over all monitors; `mon`, `mon_x`, `mon_y` inside one monitor.

`CANCELLED`: they closed it, so ask instead of starting it again. `TIMEOUT`: perhaps they never saw it; tell them where it appears before you try once more.

For more than one spot, arrows or handwriting use `ls-draw`.
