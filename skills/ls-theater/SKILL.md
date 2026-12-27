---
name: ls-theater
description: Show the user a page inside LiteSuite (mockup, chart, report, pictures, prototype) or ask several things at once; the answers come to your inbox. Also for "visualize this" and uploads.
---

# Theater

You write one page as TSX. LiteSuite compiles it and opens it as a tab in one marked browser pane. What the human answers comes back to you, the agent that opened the page, as an ANSWER message.

**When not to use it.** One quick yes/no or pick-one: ask it in the chat, as the last line of your reply, with numbered choices. If the human may answer later: `ask decide`, it waits in their queue while you go on. An image, film or sound alone: `ask media`.

**Before you write a page, look for an old one** (skill `ls-theater-search`, if you have it). Reuse its parts, and never ask what a page already holds the answer to.

## The loop

1. Write `<cwd>/.litesuite/theater/<pageId>/page.tsx`. **Read `PAGE_KIT.md` beside this file first**: which imports work, the answer controls, the chart choices, how a diff is shown.
2. `ask open pageId=<id> title="<what you are asking>"` (MCP tool `ask`, or `lst run ask action=open ...`). Over HTTP MCP also pass `projectDir`, an absolute path, or the page lands in LiteSuite's own folder.
3. **Look at the page before you say it is done.** A page can build and still show `NaN` or an empty chart.
4. Go on working. The answer arrives through the inbox watcher you already run. If `open` prints `NO INBOX REACHABLE`, see the end of this file.
5. Read the answer, act on it, say in the chat that it landed, then `ask done pageId=<id>`.

**A page the human has open is frozen.** No edit, no banner, no second `open`: they may be typing in it. New content goes on a new page with a new id. (After an edit an open tab shows "This page has an update" and waits for their press.)

## Actions

| Action | Arguments | Does |
| --- | --- | --- |
| `open` | `pageId`, `title`, `source?`, `projectDir?`, `newPane?` | shows the page. Same `pageId`: the same tab. `newPane` only when a separate pane is asked for |
| `decide` | `title`, `text`, `options`, `projectDir?` | no page: one question with 2 to 4 buttons in the human's queue |
| `look` | `title`, `path` or `url`, `text?`, `projectDir?` | no page: something finished to see, when they want to |
| `done` | `pageId`, `projectDir?` | you acted on the answer. Until then it stays marked as open |
| `withdraw` | `pageId`, `why?`, `projectDir?` | your question no longer matters |
| `question` | `pageId`, `questionId`, `wait?`, `timeout?`, `projectDir?` | the answer so far; `wait=true` blocks (default 1800 s), only when you have nothing else to do |
| `media` | `path` or `url`, `title?` | shows an image, video or audio file |
| `status` | `pageId`, `projectDir?` | owner, revision, what is answered |

```json
{ "action": "decide", "title": "Remove the old export?", "text": "Nobody has used it since May.",
  "options": [{ "label": "Keep it", "does": "Nothing changes." },
              { "label": "Remove it", "does": "The button goes. Saved exports stay." }] }
```

`does` says in plain words what the click leads to. The first button is the gold one, so your recommendation goes first, and never something that cannot be undone. `decide` and `look` answer with the `pageId` that `done` and `withdraw` need.

## A good page

- Ask only what changes what you do next. Your recommendation stands above the question.
- Plain words and defaults, so that an unanswered page still makes sense.
- One page for one decision. Every page ends with `<AskSend session={session} />`: the human presses Send once and you get one message with everything. Without it every click sends its own.
- Dark only if the user's rules say so; the page follows LiteSuite's theme by itself.

## The answer

```
Theater SEND — <title>: <n> answer(s), <m> file(s)
<questionId>: <value, cut at 300 characters>
session: <absolute path of session.json>
```

Long answers are cut in the message; the whole text is in `session.json` beside the page (`answers`, `uploads`, `revision`). Uploads and pasted images are real files at absolute paths: open them. `AskReview` puts the reason into `<promptId>.note`. Nobody is called Theater, so a reply to it is refused. Whoever opened a page first keeps its answers, also when another agent opens it again.

## No inbox reachable

`open` finds its owner through your seat's registration (`~/.liteharness/agents/<id>.json`). A seat without one gets no mail. Then `open` prints `NO INBOX REACHABLE` and a finished Monitor command. Arm it exactly as printed. It is this loop; LiteSuite reads it from here, so don't reword it.

### Only when `open` printed it: arm the answer watcher before you hand over the page

```
Monitor({
  description: "<mockupId> answers",   // be specific — this text appears in every notification
  persistent: true,
  timeout_ms: 3600000,
  command: <the one-liner below>,
})
```

```bash
F=<MOCKUP_PROJECT_DIR>/.mockup-io/<mockupId>/session.json
last=""
while true; do
  cur=$(python -c "import json,sys;print(json.load(open(sys.argv[1]))['revision'])" "$F" 2>/dev/null || echo "-")
  if [ "$cur" != "$last" ]; then
    if [ -z "$last" ] && [ "$cur" != "-" ]; then
      # Armed against a file that ALREADY HAS ANSWERS. Do not seed silently:
      # the session file is created lazily BY the first answer, so a populated
      # file at arm time means answers are already waiting to be read.
      echo "<mockupId> ALREADY ANSWERED at arm time — revision $cur; read the file now, do not wait"
    elif [ -n "$last" ]; then
      echo "<mockupId> answered — revision $last -> $cur"
    fi
    last="$cur"
  fi
  sleep 3
done
```

It fires at once if answers were already there, and once for each new one. It compares `revision`, never the file time. Stop it when the page is finished.
