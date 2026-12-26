# Flow: the brief

Shared by `/dpr-feature`, `/dpr-fix` and `/dpr-chore` (installed at `~/.claude/dpr/shared/flow/brief.md`). Read when you start the brief. Its place is in `start.md` → Work folder.

One file, two parts. The top is all the next phase reads: settled statements, compact and complete, no discussion, nothing its pointers already say. The bottom, the **audit**, records where the decisions came from; no later phase reads it. Write it in the artifact language. If the conversation was compacted, re-read it before going on.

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
- `<code path>` → `<symbol>` — <touched by the change / the pattern to follow>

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

**Context anchors** are literal text found in the file: a heading (`## Runs`), a requirement (`### Requirement: Run preflight`), a symbol (`export function planRunData`). Not line numbers: they go stale with the first edit. Never a folder or a whole doc "for context"; a file that matters as a whole (a short ADR) gets its title as the anchor.

## Self-check

Before the handoff: could someone who reads only the brief and its Context do the next phase without guessing or repeating this one? List what they would still guess, settle each point (ask, or record an assumption), then trim. Then check the pointers from the project root and fix every line printed:

```bash
bash ~/.claude/dpr/shared/scripts/check_context.sh <brief path>
```
