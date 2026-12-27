# The sections of a page

Read before the readers start, and again only for the part you write. The form of a file is in the header of `scripts/explain.py`.

## The layers

Everything is folded when the page opens, so **the titles and summaries are the first layer: read in a row, they explain the system in a minute.** A summary states the fact ("Orders are paid through a queue, so a payment can arrive late"), never the topic ("About payments"). Up to 160 characters.

Opened, the first sections take ten minutes. Details stand in the inner blocks and in the modules.

## What the page holds

In this order; the number in a file's name sets it. **A section with nothing to say is left out,** and small ones are joined.

| File (`.md`) | What it answers |
|---|---|
| `10-overview` | What it is, for whom, which parts it has, what happens between them. The one diagram the rest of the page is read by |
| `20-first-steps` | The way in: what to run, what to open first and in which order, a safe first change |
| `30-glossary` | Words of the domain and of the project, each with the name it has in the code. One table |
| `40-scenarios` | Three to six main scenarios, an inner block each: from the user's action to the data and back, step by step, on one invented example |
| `50-data` | Entities, how they relate, where each is stored and who writes it |
| `60-decisions` | Technologies and patterns: five to ten decisions that would surprise a newcomer, an inner block each |
| `70-traps` | What works as intended and still breaks easily: hidden order, shared state, names that mislead |
| `80-modules` | One line per module in a table; a folder `80-modules/` holds a block for each module read in detail. Modules not analysed say so |
| `90-change` | "I want to change X": where to go, what else to touch, what to check. One table |
| `95-rules` | Borders between modules, conventions, tests, how it is run, checked and released |
| `99-debts` | Known debts and open questions **that the project itself has written down**, with the place. What you found yourself goes to `findings.md` |

A topic: overview, how it works step by step, decisions and traps, "I want to change X".

## Sources

The files a section stands on; a change in one of them marks it as out of date. Name what the text really depends on. A module block names its folder, so that new files count. An overview names entry points and manifests, not whole folders: otherwise every commit makes it stale.

## How to explain

- **A decision:** the problem → the solution → where it is in the code → what it costs. What was rejected and why, if a document says it.
- **A reason comes from an ADR, a spec, a document or the history,** and the text names it. None found: "The reason is not recorded".
- A term is explained where it first appears. Common knowledge (what HTTP or a class is) is not, at the reader's level.
- Say a thing once. Other places link to its block by its id, the file's name without the number: `#decisions`.
- **Code** only where words would be longer: up to 15 lines, taken by the script from the file (`` ```code <path> <first>-<last> ``).
- **Names of files, functions, settings and commands** as code, so that the script checks them. A place is `path/file.ts:functionName`, never a line number. Names from outside the project go without code marks.
- **Diagrams:** one idea each, up to nine boxes, names and arrow labels up to 24 characters. Two to four on a whole page: the system, the data, a scenario that branches.
- No praise and no verdicts: the page explains, it does not sell.
- Short sentences in the reader's language, plain words, no text about the page itself.
