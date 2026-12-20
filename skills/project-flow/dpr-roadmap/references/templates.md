# Roadmap template

Read at step 7 only. Write in the artifact language. Bullets and tables, no prose; links to discovery sections and ADRs instead of retelling them.

Readers: `/dpr-feature` reads the overview table, then only the card of its phase (found by the heading `### <N>. <name>`); its finish phase sets the status in the overview. `/dpr-bootstrap` reads the header and the card of phase 0. Status lives in the overview only.

```markdown
# Roadmap: <project>

<date> · From: [discovery](discovery.md) · Team: <who, capacity> · Timeline: <optimistic> – <likely> (discovery: <range>)

Each phase is one change for `/dpr-feature` (the OpenSpec change of the same name); phase 0 is done by `/dpr-bootstrap`. Numbers are stable; the order of rows is the order of work. Scopes are a starting point: each change's grilling refines them.

## How this plan is ordered
- <3–6 bullets: the ordering logic of this project>
- Cut line: after #<N>, the MVP is still useful.
- <Already built: ..., only when planning an existing project>
- <Validation skipped by the user: risk ..., only when M0 was declined>

## Definition of done (every phase)
- <spec scenarios covered by tests; CI green; docs and ADRs updated; product rules of CLAUDE.md checked; ...>

## Overview
| # | Phase | Milestone | Goal | Size | Depends | Status |
|---|---|---|---|---|---|---|
| 0 | `bootstrap` | M1 | ... | M | — | |
| 1 | `<name>` | M1 | ... | S | 0 | |

Status: empty (planned) · In progress · Done (<date>) · Dropped: <reason> · Merged into #N

## M0 — Validation gate
- Test: ... · Threshold: ... · Kill criteria: ... → [discovery](discovery.md#validation)
- Pass: M1 starts. Fail: <stop | pivot through /dpr-discovery revision>.

## M1 — <name>
Exit: <what is shown or released, and to whom> · Timeline: <range>

### 0. bootstrap
Size: M · Check: technical
- Goal: ...
- Scope: ... · Out: ...
- Done when: ...
- Depends on: —
- Refs: [ADR-0001](adr/0001-<slug>.md), [discovery](discovery.md#architecture)
- Settles: <risks or deferred questions it retires, or —>
- Why here: ...

### 1. <name>
Size: S · Check: user · <Parallel with: #N, team only>
- ...

## Later
- **M<n> — <name>**: <goal>; scope: [discovery](discovery.md#scope) → <items>

## Risks and open questions
| Item | Source | Settled by |
|---|---|---|
| <[risk] assumption or deferred question> | discovery | #<N> / Later |

## Accepted exceptions
- #<N>: <no user-checkable result | size L>: <reason>; approved <date>

## Revisions
- <date>: <what changed and why>
```

Sections that do not apply (M0, Accepted exceptions, Revisions in a new plan) are left out.
