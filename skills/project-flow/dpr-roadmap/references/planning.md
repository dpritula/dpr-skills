# Planning rules

Read at step 3. How to cut and order the work; the self-check at step 6 uses `## Self-check`.

## Ordering

Balanced by default:

1. **M0 validation gate**, when the Demand block holds a test with the status `planned`, whatever the project type. Any other status, or no test: no M0, and nothing is said about missing evidence. Later milestones depend on its outcome. A test that needs something built first goes right after the phase that builds it, as the exit criterion of that milestone. The user may skip the gate; then the header records it, for a commercial project as a risk.
2. **Phase 0**, the bootstrap.
3. **Risky unknowns early**: a spike is a phase of a day or less with a checkable answer (does the API do it, benchmark numbers, which library). Only risks that can change the plan; the rest wait for the phase that meets them.
4. **The core value scenario end-to-end** as early as possible: vertical slices through every layer, thin first and thickened later, rather than one layer at a time.
5. **The rest** by value and dependency; mark the cut line.

A core phase (an engine, a domain library, a data pipeline) that a user cannot check directly is acceptable early: it gets a technical check (`## Verifiability`).

## Skill

Every phase names the skill that does it. Ask what the phase leaves behind:

| Skill | The phase leaves | Examples |
|---|---|---|
| `feature` | new or different behaviour of the product | a scenario, a screen, an API, a core engine |
| `chore` | the product behaving as before, on a better footing | a deploy pipeline, backups, a restore drill, monitoring, an upgrade, a refactoring |
| `spike` | an answer that can change the plan; its code is thrown away; done by `/dpr-spike` | a benchmark, a trial of an unknown API |
| `bootstrap` | the project's base | phase 0 only |

- Work of two kinds is two phases, unless one part is trivial beside the other.
- A spike answers one question; two questions are two phases. Its card gives `/dpr-spike` the question (Goal), the decision it blocks (Settles) and the result that means yes ("Done when": "`docs/spikes/` answers whether ..., by <the measure>"). The phases that fall with a "no" name it in Depends: that is how they are held back.

## Effort

Days of AI-assisted work for the declared team; calendar time = effort / capacity. Write `1d`, `3d` or a range, `2–4d`; "a day or less" is `1d`. No letters: S, M and L are sizes the skills give by scope and risk when the change starts, and a one-day phase with a migration is not small for `/dpr-feature`.

- Up to 5 days. More, up to about 10, only with a reason it does not split well.
- One capability per phase: one change.
- Small but complete: a phase leaves the product working (tests green, the base branch releasable). A feature flag only when declared in the card.
- A phase of a day or less with no result of its own merges into a neighbour.
- A milestone of more than about 7 phases splits.

## Verifiability

Every phase has "Done when" with one of two check types:

- **user**: a scenario the accepter runs (UI, CLI, API) with the expected result. Preferred.
- **technical**: tests, golden outputs, a CLI command, a benchmark. Acceptable for core and infrastructure phases; "Why here" says why a user check is not possible yet.

A phase with no checkable result is not planned silently. Offer, recommended first: merge it with the phase that consumes it; cut a thin vertical slice; add a small admin page or CLI command that makes it visible; reorder. Keep it only with the user's approval, recorded under Accepted exceptions.

## Milestones

- Each ends with something that matters to someone: a demo, a release, a decision gate. The exit criterion says what is shown and to whom.
- The MVP milestones are planned in full, with cards. Post-MVP milestones get one line each (goal and pointers into discovery's Later); revision mode details them when their time comes.

## Phase 0: bootstrap

The scope `/dpr-bootstrap` executes. Take only what the stack and the ADRs need:

- the repository structure of the architecture (modules and layers), with one empty module as an example;
- tooling: formatter, linter, type checker, test runner; one command to run all checks;
- OpenSpec initialized; CI running the checks and tests;
- local environment (e.g. Docker Compose) and config and secrets handling;
- a walking skeleton: one thin path through every layer (e.g. a health endpoint → the database → a UI page), with a test that runs in CI;
- a deploy to the first environment, only if an early milestone needs it.

Not in phase 0: domain features and anything a later phase can grow. Done when (technical): a fresh clone, one command, checks green, the skeleton path works. Usually 2–5 days.

A project with a working repository and tooling has no phase 0.

## Cross-cutting work

- **Definition of done** in the header, for every phase: spec scenarios covered by tests, CI green, docs and ADRs updated, the product rules of `CLAUDE.md` checked, the security items of discovery that apply.
- One-off cross-cutting work (a deploy pipeline, backups, monitoring, an i18n framework, a data migration) is a phase of its own, usually a `chore`, placed where it is first needed (before the milestone that releases to users).

## Timeline

- Per milestone: the sum of phase efforts turned into a calendar range (optimistic – likely) for the declared capacity.
- Compare the total with discovery's Realism timeline. More than about a quarter over: a red flag with options (cut below the cut line, reorder, accept a new range).

## Mapping discovery

- Every MVP scope item → one or more phases. Every Later item → a Later milestone. Non-goals → nowhere.
- Every `[risk]` assumption and deferred question → the phase that settles it (the card's "Settles") or Later.
- Evolution triggers → Later, or a phase when the trigger is expected within the horizon.
- ADRs → "Refs" of the phases that implement them. Product rules and NFRs → the Definition of done or specific phases.

## Names and numbers

- A kebab-case noun phrase of 2–4 words (e.g. `invoice-import`), unique; it is the change name and the branch name, without the prefix.
- Numbers are stable and start at 0 (phase 0). The order of rows is the order of work; a later reorder never renumbers.
- M0 has a gate, not phases.
- Team of more than one: mark phases that can run in parallel ("Parallel with"). Solo: none.

## Self-check

- The skill of any MVP phase could start it from its card and its refs alone; `/dpr-bootstrap` could start from phase 0.
- Every MVP item, `[risk]` assumption and deferred question is mapped.
- Every phase: a skill that fits what it leaves behind, effort in days, check type, "Done when" that someone can actually run; dependencies point only to earlier rows.
- Names and numbers unique; every milestone has an exit criterion and a timeline range.
- A planned demand test has its place; a plan without one has no M0.
- The timeline is compared with discovery; every accepted exception is recorded.
