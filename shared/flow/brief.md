# Flow: the brief

Shared by `/dpr-feature`, `/dpr-fix` and `/dpr-chore` (installed at `~/.claude/dpr/shared/flow/brief.md`). Read when you start the brief. Its place is in `start.md` → Work folder.

One file, two parts. The top is all the next phase reads: settled statements, compact and complete, no discussion, nothing its doc and spec pointers already say. The bottom, the **audit**, records where the decisions came from; no later phase reads it. Write it in the artifact language. If the conversation was compacted, re-read it before going on.

## Form

The skill gives the header line and the sections in place of the first comment; the rest is common:

```markdown
# Brief: <name>

<header line of the skill>

<!-- the skill's own sections -->

## Behaviour and edge cases
- <situation>: <agreed behaviour>

## Non-goals
- <what stays as it is or is out of scope, and where it goes instead>

## Assumptions
- <minor point decided without asking>

## Deferred
- <open question left for later, and why>

## Context
- `<path>` → `<anchor>` — <what to take from it, one line>
- `<code path>` → `<symbol>` — edit: <what changes there>
- `<code path>` → `<symbol>` — as is: `<quoted from the file>`, <what it means for the change>

## Docs and ADRs affected
- <file or spec>: <what changes>

---

## Audit

### Raw input
<the user's original message, verbatim, and later raw thoughts>

### Decision trail
- <topic>: <asked / user's own / assumption / asked during propose>
```

An empty section is left out.

**What a code line says.** `edit`: the next phase reads that place itself. `as is`: the change only uses or imitates the code, so the line carries the fact the next phase needs (a signature, a shape, a rule), exact enough to write a task without opening the file. Later phases take it as true, so **quote, do not retell**: what stands in backticks is copied from that file, and the script below looks for it there. Your own words only say what the quote means (`savePlan(id: string, patch: Patch): Promise<Plan>`, the route checks the role before it). A fact that no short quote proves, or that you have not seen in the code: no `as is`, leave a pointer and say what to look up.

**Context anchors** are literal text found in the file: a heading (`## Runs`), a requirement (`### Requirement: Run preflight`), a symbol (`export function planRunData`). Not line numbers: they go stale with the first edit. Never a folder or a whole doc "for context"; a file that matters as a whole (a short ADR) gets its title as the anchor.

## Self-check

Before the handoff: could someone who reads only the brief and its Context do the next phase without guessing or repeating this one? List what they would still guess, settle each point (ask, or record an assumption), then trim. Then check the pointers from the project root and fix every line printed:

```bash
bash ~/.claude/dpr/shared/scripts/check_context.sh <brief path>
```

## The plan of an S change

An S change has no brief, but its plan is handed on the same way: from a file, never retold from memory. When the user gives the go-ahead, before anything else, write `plan.md` in the work folder:

```markdown
# Plan: <name>

<the plan as the user approved it, word for word and in its language, with the corrections from the answers>

## Context
- <lines in the form above, for the code, specs and docs the plan relies on>
```

Run the script of the self-check above on it and fix every line printed; a fact of the plan that proves wrong goes back to the user if it changes behaviour or scope. From here on:

- The session that wrote the plan does not read it again; a resumed one starts from it.
- With OpenSpec, `mini-spec.md` comes next, its stop included, before any product code.
- A subagent, the mini-spec and the review get the path of this file, not a summary of it.
- Existing code that differs from what the plan says: stop, look, and correct the plan and every artifact that repeats it. Behaviour or scope changes: ask the user first.
