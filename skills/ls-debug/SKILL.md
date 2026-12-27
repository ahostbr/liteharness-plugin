---
name: ls-debug
description: LiteSuite runs but a panel, webview, bridge or IPC call does nothing - where the logs are and the known causes.
---

# LiteSuite at runtime

For faults the code alone doesn't show: a blank webview, a bridge that stays silent, a preload without its API, a process that doesn't start.

## Read what is already written

| Log | About |
| --- | --- |
| `~/.litesuite/ProjectData/userdata/logs/desktop-main.log` | the main process (under `LITESUITE_HOME` if that is set) |
| `~/.litesuite/pty-debug.log`, `pty-daemon.log` | terminals |
| `~/.litesuite/voice-debug.log` | speech |
| `~/.litesuite/llm/logs/` | the local engines |
| `%LOCALAPPDATA%/litesuite/codex-debug.log`, `setup-debug.log`, `auth-debug.log` | Codex, first start, licence |

They are big: read the end, or search. **No line is only a finding if the code that writes it really ran.** Look at that code first; some lines are only written after 500 ms, or only in a development build.

If the app can tell you the state (DOM, IPC answer, a file it writes), read it there instead of working it out.

## Known causes

| Sign | Log says | Cause |
| --- | --- | --- |
| blank webview | `Unable to load preload script: An object could not be cloned` | a Proxy or another uncloneable object given to contextBridge |
| endless spinner | `Invalid semantic version: undefined` | a field missing in the preload, such as `appVersion` |
| "Not Found" | `findExtension: null` | the search path is wrong |
| handshake runs out | `fatal-error` after 15 s, never `initialized` | wrong program (`.cmd` instead of `.exe`) or wrong start options |
| bridge silent | no `webview→bridge` line | the preload gave no API, or the channel name differs |

## Add a line where there is none

Log at each place where data changes sides: IPC in and out, bridge in and out, process start with its arguments, every caught error. The pattern to copy is `apps/desktop/src/litesuite/voice/debug-log.ts`. A preload can't write to disk; print with a prefix there and pass it on in the main process:

```typescript
view.webContents.on("console-message", (_e, level, message) => clog(`[webview] L${level}: ${message}`));
```

For a webview that fails before its own code runs, put an `error` listener that prints file, line and stack in front of the first script. Watch with a filtered `Monitor` or read the end of the file; every line of an unfiltered one lands in your context. Take the noisy lines out again when you are done; the error lines stay.

## Build and start

**Never stop Electron by name.** `taskkill /im electron.exe` closes the user's running LiteSuite with every terminal and agent in it. The only process you may stop is a copy you started yourself, by its process id.

```powershell
Set-Location <your worktree>
bunx turbo run build --filter=@litesuite/desktop --force
```

- **LiteSuite runs:** leave it alone. A second copy with the same profile closes itself at once. Tell the user the build is ready and what to try after the restart, which is theirs.
- **It doesn't run:** start your copy apart from your console and keep its id:

```powershell
$dev = Start-Process bun -ArgumentList 'run','start:desktop' -WorkingDirectory <your worktree> -WindowStyle Hidden -PassThru `
  -RedirectStandardOutput "$env:TEMP\litesuite-dev.log" -RedirectStandardError "$env:TEMP\litesuite-dev.err.log"
$dev.Id
taskkill /PID <that id> /T /F     # later, only this copy
```

If the change doesn't show after a restart, the code is wrong; don't ask whether they restarted. Prove that a fix ran before you believe that it didn't help, and change one thing per build. A timeout can have a shorter one inside it: look for `timeoutMs`, `Date.now() +` and the third argument of a test.
