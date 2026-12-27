---
name: ls-casestudy
description: Write a case study of a repo as a pattern reference - every claim with file and line, saved under Docs/CaseStudies.
---

# Case study

What a system does well and how, so that something else can be built from it. Not a review and not a bug hunt. The user names a folder, a repo or a part of one. If it is not clear what the study is for, ask: "What are you building that this should inform?"

The rule everything hangs on: **no claim without a file and line you opened yourself.** If the code doesn't show it, write "unclear from evidence". Numbers from a helper's report get checked before they go in. For a cloned repo note the commit, because lines move.

Save as `Docs/CaseStudies/<System>_CaseStudy_<Target>.md`, or where the user says:

```markdown
# Case Study: <System> Patterns for <Target>

Intent
- What this is a reference for. What is left out.

Scope and evidence sources
- <absolute path>:<line> — what this line shows        (every source used below; commit of the repo)

## 1) <What it does> (<what that teaches>)
- <Claim in plain words>. Evidence: <file:line>, <file:line>

## N) <Target>: what to take over
- Pattern takeaway: <what to copy and why>, resting on section <n>. What not to copy, and why.
```

Four to eight sections, named after what this system really does: what it is and its parts always; then entry points, the path of the data, settings, interfaces, errors, keys and login, streaming, adapters, storage, tests, only where there is something to learn.
