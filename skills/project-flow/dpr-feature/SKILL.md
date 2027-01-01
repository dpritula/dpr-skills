---
name: dpr-feature
description: Run a feature through its whole flow in three sessions - branch from a fresh base, a deep grilling session over the user's raw thoughts that ends in a compact spec-ready brief, then OpenSpec propose, apply (a Sonnet conductor; task groups and the review run as fresh subagents on the model each needs) with the user's check, and finish in the same session (archive, commit, push, PR). Grill, propose and apply each run in their own Claude Desktop session, started after the user's approval with a minimal brief. Invoke only on /dpr-feature.
disable-model-invocation: true
argument-hint: "[roadmap change name or #, or raw thoughts, ideas and questions about the feature]"
---

# dpr-feature

The user's input (`$ARGUMENTS`) is usually raw: thoughts, sketches of ideas, questions, sometimes only a roadmap change name. It may also say there are no particular thoughts or questions: then the initiative and the depth of the grilling are yours.

## The flow

Grill, propose and apply each run in their own session, so every session starts from a small, clean context. The files on disk (the brief, then the OpenSpec change) carry everything between phases. Every transition waits for the user's approval.

| Phase | Session | Instructions | Ends with |
|---|---|---|---|
| 1. Grill | this one | this file | branch + brief → approval |
| 2. Propose | new, model inherited | `phases/propose.md` | artifacts reviewed, committed → approval |
| 3. Apply | new, Sonnet, `acceptEdits` | `phases/apply.md` | task groups done by subagents on their header's model, review by a fresh Opus subagent, findings fixed, the user checked the result |
| 4. Finish | the apply session | `phases/finish.md` | archived, committed, pushed, PR, token audit with insights |

`phases/` is next to this file, in this skill's directory (given when the skill loads). This file covers phase 1 and the S path. Steps shared with the other flows live in `~/.claude/dpr/shared/flow/`, named below as `flow/<file>`; read each one when its step comes.

**Change size** decides how much of the flow runs (step 4 proposes it, the user confirms it):

- **S** (one module with its wiring and texts, up to about 1000 changed lines with tests; no migration, no new external contract, no tricky concurrency): the light path in "S path" below: one session, three stops, a mini-spec and tests, no handoffs.
- **M** (anything S excludes): the full flow above.
- **L** (several capabilities, or more than one apply session per area): propose a split into several changes, each of them S or M, with names, scope and order. Update the roadmap only with the user's approval. Then continue with the first change.

## Ground rules

Read `flow/rules.md` now; it applies to every phase. In addition: **planning only in this phase.** Never edit product code here (the S path is the exception, after its stop 2). No commits and no pushes.

## 1. Load the project's conventions

`flow/rules.md` → Load the conventions. A feature also reads now the conventions/workflow doc and the roadmap that `CLAUDE.md` links. Determine:

- **Roadmap**: the file and the table of planned changes, with their names, numbers, scope, order and status. A roadmap written by `/dpr-roadmap` has an overview table and a card per phase (`### <N>. <name>`): read the overview now, and at step 4 only the card of the matched change.
- **Other flows** that are not features: bug fixes go to `/dpr-fix`; infrastructure, CI, dependencies, tooling, refactoring and docs to `/dpr-chore`; UI improvement sets to whatever the project defines.
- Whether the project uses **OpenSpec**. If it does not, run steps 1–6 and end with the brief instead of the handoff.

## 2. Classify the request and pick the change name

- **Roadmap change.** The input names a planned change (its name, its number such as `#10`, or "the next one").
  - An exact match by name or number: use the roadmap's change name. Do not ask.
  - "The next one" in a `/dpr-roadmap` roadmap: by `~/.claude/dpr/shared/handoff.md` → The next phase of a roadmap; in another one, the first change that is not done, in its stated order.
  - A fuzzy match or "the next one": name the change you matched with its scope in one line and confirm it with `AskUserQuestion`.
  - A change already marked done or in progress: say so and ask how to proceed. Postponed or waiting for another phase: the same.
  - A phase whose skill is not `feature` (the same section of `handoff.md`, older roadmaps included): do not start it here. Name its command.
- **Not on the roadmap.** Derive a short kebab-case name in the project's style (look at existing change names: usually a noun phrase of 2–4 words, such as `backtest-runs`). Ask with `AskUserQuestion`: your name first, marked as recommended, plus one alternative. The user may type their own name instead; use it as given (normalised to kebab-case). Do not add the change to the roadmap.
- **Not a feature.** If the input describes a bug (the system departs from what was specified or clearly intended), offer `/dpr-fix`; if it changes no product behaviour (infrastructure, CI, dependencies, tooling, refactoring, docs), offer `/dpr-chore`; the user starts either. For a UI improvement set or anything else the project handles by its own flow, say which flow applies and why, and offer to switch to it. A diagnosis handed over by `/dpr-fix` (a bug whose cause needs a redesign) is a feature: read the brief it names and do not diagnose again. Continue here only if the user insists.

## 3. Create the branch from a fresh base

Follow `flow/start.md` with the prefix `feat/`: it checks the name, creates the branch and names the session.

## 4. Research before asking

Follow `flow/grill-session.md` → Research before asking. For a feature this also covers the roadmap row (scope, order, dependencies, what earlier changes already delivered) and, if the roadmap has cards, the card of this change (goal, scope, "Done when", refs, what it settles); the open-questions doc; and, in the code, both the files the change will touch and the existing code new code should follow.

**Design rules.** If `docs/design.md` exists (written by `/dpr-prototype`) and the change touches what people see or read, find its headings with `grep -n "^#"` and read the sections the change needs. Each one goes into the brief's Context, so that the tasks name its rules. No such file: there is nothing to follow or to check, and nothing to say about it.

- Its values still stand in the file: the change moves them into the product's theme file first, as the file itself says.
- The change needs something the rules do not cover, or departs from one: settle it in the grilling and put `docs/design.md` under "Docs and ADRs affected". A new direction is not a feature: name `/dpr-prototype`.

From this, prepare: your understanding of the feature, answers to the user's questions, the list of points that are genuinely open, and the size (S, M or L) with one line of reasons.

Start the **brief** now (below) with the raw input, verbatim, in its Audit part.

## 5. Grilling session

The goal: a deep, thorough session that leaves no question, contradiction, ambiguity or obvious edge case unresolved, so the OpenSpec artifacts can be written without guessing. For an S change, keep it short: only what changes scope or behaviour.

Run it by `flow/grill-session.md` (opening message, rounds). For a feature:

- **The opening** also gives the size you propose and the agenda. Choose the relevant topics: scope and non-goals, user scenarios, behaviour and states, data model and storage, API and contracts, UI, permissions and audit, errors and edge cases, settings and their defaults, limits and performance, recovery after restart or failure, migration and compatibility, testing and acceptance criteria, docs and ADRs to update, dependencies on other changes. Confirm the size in the first round.
- **Edge cases to probe:** the list in `~/.claude/dpr/shared/edge-cases.md`.
- **The project's product rules** (audit, progress feedback, confirmations, settings with hints, and whatever the conventions list): check the feature against each one and ask where it applies non-obviously.
- **Scope:** what is deliberately left out (non-goals), what belongs to another change on the roadmap.

### The brief

`flow/brief.md` gives its form, the common sections and the self-check. Keep it as `brief.md` in the work folder (`flow/start.md`) and update it after every round. Header line and own sections:

```markdown
Branch: <branch> (from <base> @ <hash>) · Size: <S|M> · Roadmap: <row reference or "not on the roadmap">

## Goal
<why, for whom, what changes for them: 2–4 sentences>

## Scope
- <what the change delivers>

## Decisions
- **<topic>**: <the decision as a statement>. Why: <reason, one line>.
```

## 6. Close the session

1. Post the final summary: scope, key decisions, edge cases, non-goals, assumptions, deferred items, docs and ADRs affected.
2. **Self-check the brief** by `flow/brief.md` → Self-check. For a feature the test is: could someone write the proposal, every requirement with its scenarios, the design decisions and the tasks from it?
3. Ask with `AskUserQuestion`: "The grilling session is over. Shall we move on to the OpenSpec proposal?" (in the chat language), with two options: move on (recommended), or "I have more" (continue grilling). Do not move on without this confirmation.
4. **M**: hand off to the propose phase (below). (An S change never gets here: it follows "S path".)

## Handoff to the next phase

Grill and propose end the same way: read `~/.claude/dpr/shared/handoff.md` when the phase is over and follow it, with `<skill>` = `dpr-feature`. After the grill the next phase is `propose`; prompt inputs: the brief's absolute path.

## S path

For an S change. One session, three stops; the spec and the tests stay, the ceremony goes. If the change turns out bigger on the way (anything the S definition excludes, or a real design decision), stop, say so, and offer the M flow.

1. Steps 1–3 as usual. Step 4 only for the code, the specs and the design rules the change touches. No brief: the approved plan goes into a file at step 3.
2. **Grilling:** one round at most (`grilling.md` applies), only on what changes behaviour or scope; everything else is an assumption.
3. **Stop 1.** On one screen: scope, behaviour and edge cases, the assumptions, the scenarios the delta spec will hold, the tests, the files to touch. Ask: go (recommended) or adjust. On go, write `plan.md` by `flow/brief.md` → The plan of an S change.
4. **Mini-spec** by `flow/mini-spec.md`. It ends with **stop 2**: the user reads the artifacts and corrects them or gives the go-ahead.
5. **Implement here,** without subagents: for each task, the tests for its scenarios first (each test title carries its scenario's name), then the code. Run the touched module's tests quietly while working, then the project's full quiet checks and the test coverage check of `phases/apply.md` step 3.
6. **Review** by `flow/review.md` with the subject, check list and limit of `phases/apply.md` step 4, but `model: "sonnet"`, `effort: "medium"`; `opus` only when the change touches money, concurrency or data-integrity logic.
7. **Archive and docs** as in `flow/finish.md` steps 2 and 3 with the roadmap rule of `phases/finish.md`, kept brief.
8. **Stop 3.** `phases/apply.md` step 5, a changed screen included.
9. Then the rest of `phases/finish.md`: commit, push and pull request on the user's command, token audit with insights. An S change goes into one commit: artifacts, code and archive together.
