---
name: ls-library
description: Find and read a skill, command or agent type that is not in this list - the library for local models, the thinkers, other projects. Also when the user asks what skills they have.
---

# Library

Your own list shows only part of what is on this machine. The rest is whole and in its place, just not listed: methods written for smaller local models, the thinkers' method files, and what belongs to other projects.

```bash
python "${CLAUDE_SKILL_DIR}/library.py"                    # every name, in three groups
python "${CLAUDE_SKILL_DIR}/library.py" react review       # best matches with description and path
python "${CLAUDE_SKILL_DIR}/library.py" --root <project>   # another project's .claude folder too
```

To use one, read the file at the printed path and follow it. `${CLAUDE_SKILL_DIR}` in its text means the folder that file is in.

- The library texts were written for weaker models. Take the facts, commands and scripts from them. Leave out orders that contradict the user's rules or your own tools.
- `ls-rebuild-release` deletes GitHub releases and names apps that no longer exist. Don't follow it.
- Agent types in the library can't be started as a subagent type. Give a helper the file to read, or use `liteharness spawn --cognitive <name>` for a thinker (skill `ls-consult-polymaths`).
