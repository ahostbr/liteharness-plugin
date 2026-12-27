---
name: ls-sentinel
description: Drive LiteSuite's canvas from outside - split, move, maximise, arrange, read and click panes, choose monitors (bridge on port 7423).
---

# LiteSuite's canvas from outside

The old name of this skill is a leftover: it is about the canvas, not about a role. The rules for an orchestrator are in `prompts/orchestrator-role.md`; starting and messaging agents is in `ls-liteharness`.

Everything goes to `http://127.0.0.1:7423` with the token from `~/.litesuite/bridge-token`. Your own place is in the environment: `LITESUITE_PANE_ID`, `LITESUITE_LEAF_ID`, `LITESUITE_SESSION_ID`.

```bash
B="$(cat ~/.litesuite/bridge-token)"
ls_post() { curl -s -X POST "http://127.0.0.1:7423$1" -H "Authorization: Bearer $B" -H "Content-Type: application/json" -d "$2"; }
ls_get()  { curl -s "http://127.0.0.1:7423$1" -H "Authorization: Bearer $B"; }
```

This is the user's screen. Move, resize or close only what you opened, or what they asked you to touch. Never take the focus away from them.

## What is open

- `GET /context`: `activeThread.activePanes[]`, each with `paneId`, `maximized`, `inViewport`, `monitorId`.
- `GET /canvas/leaves?paneId=<id>`: the splits inside a pane, with `leafId` and `sessionId`.
- `GET /displays`: the monitors. `workArea` leaves out the taskbar.

A hidden pane is kept layout, not a dead seat. Several leaves can show the same session.

## Panes

| You want | `POST` | Body |
| --- | --- | --- |
| full screen | `/canvas/maximize` | `{paneId}` |
| back from full screen | `/canvas/unmaximize` | `{paneId}`; without it, all of them |
| the view moves to a pane | `/canvas/focus-pane` | `{paneId}` |
| the pane moves | `/canvas/move-pane` | `{paneId, x, y}` |
| another size, in canvas units | `/canvas/pane/resize` | `{paneId, width, height}` |
| to another monitor | `/canvas/pane/move-to-monitor` | `{paneId, monitor, anchor?}`; `monitor` is 0, 1, 2, a display id or `"primary"` |
| several side by side | `/canvas/arrange` | `{paneIds, layout: "grid"\|"row"\|"column", monitor}` |
| the whole window to a monitor | `/window/move-to-monitor` | `{monitor}` |
| close it | `/canvas/remove-pane` | `{paneId}` |

- Only `focus-pane` moves the view. Arranging leaves the view where it is.
- `move-to-monitor` answers where the pane landed (`monitorId`, `onRequestedMonitor`). Read it.
- **Arranging has no undo.** Note the old places first if they matter.

## Splits and terminals

| You want | Call |
| --- | --- |
| split your pane | `POST /canvas/split` `{paneId, direction: "vertical"\|"horizontal"}` answers `newLeafId`, `newSessionId`. `side: "left"\|"right"\|"top"\|"bottom"` instead of `direction`; `size: 33` gives the new one a third; `cwd` |
| N at once | `POST /canvas/split-grid` `{paneId, count}` answers `leaves[]` |
| move a leaf | `POST /canvas/move-leaf` `{leafId, targetLeafId, mode}`: `left right top bottom tabs swap` |
| focus a leaf | `POST /canvas/focus` `{paneId, leafId}` |
| read a terminal | `POST /pty/read` `{session_id}` |
| run a command in a plain terminal | `POST /pty/talk` `{session_id, command}` |
| close a terminal | `DELETE http://127.0.0.1:7423/pty/<sessionId>` |

Agents are started with `liteharness spawn --split`, not by typing `claude` into a leaf, and they get messages by inbox, not through `/pty/talk`.

## Inside a pane: read, click, type

1. `POST /canvas/pane/read` `{paneId}`: numbered controls and the visible text.
2. `POST /canvas/pane/click` `{paneId, index}` (or `testid`, or `x`, `y` inside the pane). It answers with a screenshot.
3. `POST /canvas/pane/scroll` `{paneId, dy}`, or `{paneId, toIndex}` after a read.
4. `POST /canvas/pane/type` `{paneId, testid or index, text}`. It clicks the field first. Without a field it refuses, because the text would land wherever the focus is; `assumeFocus: true` only if you set the focus yourself.
5. `POST /canvas/pane/key` `{paneId, key, modifiers?}`, for example `"a"` with `["control"]`.

**A 409 is an answer, not a failure:** the pane is off the screen, the control is scrolled away or something lies on top, so a person could not have clicked it either. Bring it into view and try again.
