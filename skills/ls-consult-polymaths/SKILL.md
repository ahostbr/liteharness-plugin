---
name: ls-consult-polymaths
description: Get a view in the manner of a named thinker (Feynman, Carmack, Rams, 49 in all), or several side by side. Use when the user names one or asks for expert opinions.
---

# Consult the thinkers

Each thinker is a method file: how that person took a problem apart. The files are in `${CLAUDE_SKILL_DIR}/../../prompts/cognitive-architectures/pure/<name>.md`. A name without a file has no method; say so instead of playing the person.

| For | Thinkers |
| --- | --- |
| Finding a fault | feynman, holmes, poirot, newton |
| Systems, speed, code | carmack, linus, tesla, wozniak, dijkstra, knuth, unclebob |
| Structure, interfaces | shannon, gamma, helm, johnson, vlissides, turing, vonneumann |
| Product, look, feel | jobs, rams, ive, matas, victor, miyamoto, vangogh, disney, abloh, kubrick |
| Decisions, strategy | munger, bezos, thiel, gates, suntzu, andreessen, musk, graham, aurelius |
| Against the plan | moriarty, socrates, munger |
| New angles | davinci, lovelace, einstein, tao, archimedes, euler |
| Words, audience | ogilvy, godin, mrbeast |
| Children, learning | montessori |

1. If the user named thinkers, take those. Otherwise pick two or three whose methods would disagree about this question, and say in one line why. Don't ask for a confirmation first.
2. Run them side by side and independent of each other:
   - **Helper of your own** (an answer, no lasting seat): one per thinker, read-only. Tell it to read its method file first, then give it the user's question word for word, the paths that matter, and what is already ruled out.
   - **Seat of its own** (longer work, or the user wants to watch): `liteharness spawn --split --tier thinker --cognitive <name> ...`, see `ls-liteharness`. In a managed fleet this is the way; follow its rules on who may start seats.
   - **One short view:** read the file and answer yourself. Say that it was you.
3. Give the user the result, not the transcripts: where they agree, where they disagree and why, what only one of them saw, and what you would do. Check a claim about the code before you pass it on.
