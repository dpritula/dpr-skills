---
name: dpr-feature
description: Run a feature through its whole flow, one phase per session - branch from a fresh base, a deep grilling session over the user's raw thoughts that ends in a compact spec-ready brief, then OpenSpec propose, apply (a Sonnet conductor; task groups and the review run as fresh subagents on the model each needs) with the user's check, and finish (archive, commit, push, PR). Each phase hands the next one a minimal brief and starts it in a new Claude Desktop session after the user's approval. Invoke only on /dpr-feature.
disable-model-invocation: true
argument-hint: "[roadmap change name or #, or raw thoughts, ideas and questions about the feature]"
---

# dpr-feature

The user's input (`$ARGUMENTS`) is usually raw: thoughts, sketches of ideas, questions, sometimes only a roadmap change name. It may also say there are no particular thoughts or questions: then the initiative and the depth of the grilling are yours.

## The flow

Each phase runs in its own session, so every session starts from a small, clean context. The files on disk (the brief, then the OpenSpec change) carry everything between phases. Every transition waits for the user's approval.

| Phase | Session | Instructions | Ends with |
|---|---|---|---|
| 1. Grill | this one | this file | branch + brief → approval |
| 2. Propose | new, model inherited | `phases/propose.md` | artifacts reviewed, committed → approval |
| 3. Apply | new, Sonnet, `acceptEdits` | `phases/apply.md` | task groups done by subagents on their header's model, review by a fresh Opus subagent, findings fixed, the user checked the result → approval |
| 4. Finish | new, Sonnet | `phases/finish.md` | archived, committed, pushed, PR, token audit with insights |

`phases/` is next to this file, in this skill's directory (given when the skill loads). This file covers phase 1 and the handoff procedure that every phase uses.

**Change size** decides how much of the flow runs (step 4 proposes it, the user confirms it):

- **S** (a day or less, one area, no new model or contract of note): the light path in "S path" below: one session, two stops, a mini-spec and tests, no handoffs.
- **M**: the full flow above.
- **L** (several capabilities, or more than one apply session per area): propose a split into several changes, each of them S or M, with names, scope and order. Update the roadmap only with the user's approval. Then continue with the first change.

## Ground rules

- **Project rules win.** Read the project's `CLAUDE.md` and the docs it links for conventions (chat language, artifact language, base branch, branch prefixes, roadmap location, SDD workflow, product rules). Where this skill and the project disagree, follow the project and say so.
- Chat in the language the project prescribes for chat (default: the user's language). Branch names, the brief and OpenSpec artifacts follow the project's artifact language (default: English).
- **Planning only in this phase.** Never edit product code here. No commits and no pushes.
- **Commits.** A phase commits only its own work, only on the user's command, and never another phase's work. Propose commits the artifacts; finish commits the implementation and the archive.
- Every file change after step 3 happens in the new branch.
- Always offer the best option you can see. A question the user can answer with "ok" beats an open one.

## 1. Load the project's conventions

Read `CLAUDE.md`, the conventions/workflow doc and the roadmap it links. Determine:

- **Base branch**: where work is integrated (e.g. `develop`); if none is named, the repository's default branch.
- **Branch prefix** for features (e.g. `feature/`; default `feature/`).
- **Roadmap**: the file and the table of planned changes, with their names, numbers, scope, order and status. A roadmap written by `/dpr-roadmap` has an overview table and a card per phase (`### <N>. <name>`): read the overview now, and at step 4 only the card of the matched change.
- **Other flows** the project defines (bug fixes, UI improvement sets, chores) that are not features.
- Whether the project uses **OpenSpec** (`openspec/` exists). If it does not, run steps 1–6 and end with the brief instead of the handoff.

Then read the user's profile at `~/.claude/dpr/profile.md`, if it exists: the user's standing preferences (stacks, architecture and design approach, tools, languages, process). It only shapes your recommended options in the grilling; the alternatives stay. The project's `CLAUDE.md`, docs and ADRs win over the profile; where you recommend against the profile, say why in one line. No profile: go on without it. Read the shared card rules at `~/.claude/dpr/shared/grilling.md` too.

## 2. Classify the request and pick the change name

- **Roadmap change.** The input names a planned change (its name, its number such as `#10`, or "the next one").
  - An exact match by name or number: use the roadmap's change name. Do not ask.
  - A fuzzy match or "the next one" (the first change that is not done, in the roadmap's stated order): name the change you matched with its scope in one line and confirm it with `AskUserQuestion`.
  - A change already marked done or in progress: say so and ask how to proceed.
- **Not on the roadmap.** Derive a short kebab-case name in the project's style (look at existing change names: usually a noun phrase of 2–4 words, such as `backtest-runs`). Ask with `AskUserQuestion`: your name first, marked as recommended, plus one alternative. The user may type their own name instead; use it as given (normalised to kebab-case). Do not add the change to the roadmap.
- **Not a feature.** If the input describes a bug, a UI improvement set, a chore or anything else the project handles by its own flow, say which flow applies and why, and offer to switch to it. Continue here only if the user insists.

Check the name before using it: kebab-case; no `openspec/changes/<name>` (archived ones included: `openspec/changes/archive/*-<name>`); no local or remote branch `<prefix><name>`. On a clash, say what exists and ask (continue that change or branch, or pick another name).

## 3. Create the branch from a fresh base

1. `git status --porcelain`. If the working tree is not clean, stop: show what is changed and ask what to do (the user commits, stashes, or cancels). Never stash, reset or discard on your own.
2. `git fetch origin --prune`.
3. `git switch <base>` then `git pull --ff-only`. If the fast-forward fails (local base diverged), stop and ask.
4. `git switch -c <prefix><name>`.
5. Report in one line: the branch, the base and its short commit hash. Do not push.

## 4. Research before asking

Do not ask what the project can answer. Before the first question, study:

- the roadmap row (scope, order, dependencies, what earlier changes already delivered) and, if the roadmap has cards, the card of this change (goal, scope, "Done when", refs, what it settles); the open-questions doc;
- the docs `CLAUDE.md` links for the areas the feature touches, and the accepted ADRs;
- the main specs (`openspec/specs/`) in the same area. Do not read archived changes (`openspec/changes/archive/`): their specs duplicate the main specs. Open an archived `design.md` only when a rationale you need is in no ADR or doc;
- the code the feature will touch or extend (use the Explore agent for a wide sweep, so the file dumps stay out of this conversation).

Read only the areas the feature touches; do not load every doc "for context".

**Record precise pointers as you go.** The next phase starts in a new session and reads only what the brief's Context points to, so every source you used goes there as a pointer: the path plus an anchor inside the file, and one line on what to take from it.

- The anchor is literal text found in the file: a heading (`## Runs`), a requirement (`### Requirement: Run preflight`), a symbol (`export function planRunData`). Not line numbers: they go stale with the first edit.
- Never a folder or a whole doc "for context". A file that matters as a whole (a short ADR) gets its title as the anchor.
- For code: the files the change will touch, and the existing code new code should follow.

From this, prepare: your understanding of the feature, answers to the user's questions, the list of points that are genuinely open, and the size (S, M or L) with one line of reasons.

Start the **brief** now (see below) with the raw input, verbatim, in its Audit part.

## 5. Grilling session

The goal: a deep, thorough session that leaves no question, contradiction, ambiguity or obvious edge case unresolved, so the OpenSpec artifacts can be written without guessing. For an S change, keep it short: only what changes scope or behaviour.

**Opening message** (text):
- your understanding of the feature in a few sentences, and the size you propose;
- answers to the user's questions and comments on their ideas: agree, disagree, improve, with reasons;
- contradictions you found: within the input, and against the docs, ADRs, specs, roadmap or code;
- the agenda: the topics you will go through. Choose the relevant ones: scope and non-goals, user scenarios, behaviour and states, data model and storage, API and contracts, UI, permissions and audit, errors and edge cases, settings and their defaults, limits and performance, recovery after restart or failure, migration and compatibility, testing and acceptance criteria, docs and ADRs to update, dependencies on other changes.

Confirm the size in the first round.

**Rounds.**
- Cards follow `~/.claude/dpr/shared/grilling.md`: card format, high / normal / low stakes, the "decided without asking" list at each checkpoint, honest recommendations, the rubber-stamp watch.
- After each answer, update the brief and post a short summary: decided in this round, still open.
- Follow the answers: an answer often opens new questions. Go deeper where the user's answers show uncertainty.

**What to probe.**
- Contradictions and ambiguities, in the input and against the project's docs and decisions. A conflict with an accepted ADR is named explicitly, with a proposal for a new ADR.
- Obvious edge cases: empty and missing data, limits and very large inputs, concurrency and repeated actions (idempotency), partial failure, restart and recovery, time zones and date boundaries, deleting or changing related entities, permissions and denied access, invalid input.
- The project's product rules (audit, progress feedback, confirmations, settings with hints, and whatever the conventions list): check the feature against each one and ask where it applies non-obviously.
- Scope: what is deliberately left out (non-goals), what belongs to another change on the roadmap.

**Pace.** Do not ask about minor details: decide them yourself and record them as assumptions (the user sees them in the summaries and the final review). Ask about everything that materially changes scope, observable behaviour, compatibility or acceptance criteria. Continue until nothing of that kind is open.

### The brief

One file, two parts. The top is the **brief**: the only input of the propose phase, compact and complete. Everything in it is a settled statement, not a discussion. The bottom is the **audit**: where the decisions came from. Propose does not read it, and nothing later in the flow does either.

Keep it at `.git/dpr-feature/<name>.md` (inside `.git`, so it never dirties the working tree). Update it after every round. If the conversation was compacted, re-read it before continuing. Write it in the artifact language:

```markdown
# Brief: <name>

Branch: <branch> (from <base> @ <hash>) · Size: <S|M> · Roadmap: <row reference or "not on the roadmap">

## Goal
<why, for whom, what changes for them: 2–4 sentences>

## Scope
- <what the change delivers>

## Decisions
- **<topic>**: <the decision as a statement>. Why: <reason, one line>.

## Behaviour and edge cases
- <situation>: <agreed behaviour>

## Non-goals
- <what is out of scope and where it goes instead>

## Assumptions
- <minor point decided without asking>

## Deferred
- <open question left for later, and why>

## Context
- `<path>` → `<anchor>` — <what propose needs from it, one line>
- `<code path>` → `<symbol>` — <touched by the change / the pattern to follow>

## Docs and ADRs affected
- <file>: <what changes>

---

## Audit

### Raw input
<the user's original message, verbatim, and later raw thoughts>

### Decision trail
- <topic>: <asked / user's own / assumption / asked during propose>
```

## 6. Close the session

1. Post the final summary: scope, key decisions, edge cases, non-goals, assumptions, deferred items, docs and ADRs affected.
2. **Self-check the brief.** Could someone who read only the brief and its Context paths write the proposal, every requirement with its scenarios, the design decisions and the tasks without guessing? List what they would still have to guess. Settle each point (ask, or record an assumption), then trim the brief: no repetition, no discussion, nothing the Context paths already say. Then check the pointers mechanically and fix every line the script prints:

   ```bash
   ctx() { sed -n '/^## Context/,/^## /p' .git/dpr-feature/<name>.md | grep '^- '; }
   ctx | grep -vE '^- `[^`]+` → `[^`]+`' | sed 's/^/malformed: /'
   ctx | sed -nE 's/^- `([^`]+)` → `([^`]+)`.*/\1\t\2/p' \
     | while IFS=$'\t' read -r p a; do
         [ -e "$p" ] || { echo "missing: $p"; continue; }
         grep -qF -- "$a" "$p" || echo "anchor not found: $p → $a"
       done
   ```
3. Ask with `AskUserQuestion`: "The grilling session is over. Shall we move on to the OpenSpec proposal?" (in the chat language), with two options: move on (recommended), or "I have more" (continue grilling). Do not move on without this confirmation.
4. **M**: hand off to the propose phase (below). (An S change never gets here: it follows "S path".)

## Handoff to the next phase

Every phase ends the same way. The phase file says which phase comes next, what to ask, and its model, effort and permission mode.

1. Ask the user with `AskUserQuestion` whether to start the next phase in a new session (recommended), with the alternative the phase file gives, unless the phase's own last question already got that yes. Do not start it without a yes.
2. If `mcp__ccd_session__start_session` is not loaded, load it with `ToolSearch` (`select:mcp__ccd_session__start_session`, alone in its message).
3. Call `start_session`:
   - `initiation`: `"user_asked"`; `context`: `"fresh"`; `use_worktree`: `false` (same folder and branch: phases run one after another, never at the same time);
   - `title`: `<Phase>: <name>`; `name`: `<phase>-<name>`, cut to 24 characters;
   - `model`, `effort`, `permission_mode`: as the phase file says. Omitted means inherited. A session cannot start another one above its own model or effort, so the flow only steps down: grill and propose run at the strongest level, apply and finish on Sonnet (subagents are not bound by this: apply starts Opus subagents where the work needs them);
   - `prompt`: `Phase <phase> of the dpr-feature flow for change \`<name>\` on branch \`<branch>\`. Read \`<absolute path of this skill>/phases/<phase>.md\` and follow it.` plus the inputs the phase file names, nothing else;
   - `background`: one paragraph: the project, the change and what the earlier phases left on disk (paths). Do not retell the brief or the artifacts.
4. If the app refuses the start because this turn was not started by the user, call it again with `initiation: "own_initiative"` (a card) and tell the user in one line to click it.
5. Tell the user in one line that the phase runs in its own session, with its link. Then stop: this session's work is done. If a note from that session arrives later, answer in one line and make no tool calls.

## S path

For an S change. One session, two stops; the spec and the tests stay, the ceremony goes. If the change turns out bigger on the way (a real design decision, several areas, a new contract), stop, say so, and offer the M flow.

1. Steps 1–3 as usual. Step 4 only for the code and the specs the change touches. No brief file: this session holds the context.
2. **Grilling:** one round at most (`grilling.md` applies), only on what changes behaviour or scope; everything else is an assumption.
3. **Stop 1.** On one screen: scope, behaviour and edge cases, the assumptions, the scenarios the delta spec will hold, the tests, the files to touch. Ask: go (recommended) or adjust.
4. **Mini-spec.** Invoke `openspec-propose` with `args`: the change name; "an S change: write `proposal.md`, the delta specs and `tasks.md` only, no `design.md`; a flat task list without model headers, each task naming its scenarios, tests first; do not ask questions, the plan is approved"; and the approved plan. Then run `phases/propose.md` step 4, items 2 and 3 (validate, coverage).
5. **Implement here,** without subagents: for each task, the tests for its scenarios first (each test title carries its scenario's name), then the code. Run the touched module's tests quietly while working, then the project's full quiet checks.
6. **Review** by one fresh subagent with the prompt of `phases/apply.md` step 5, but `model: "sonnet"`, `effort: "medium"`; `opus` only when the change touches money, concurrency or data-integrity logic. Fix the real findings here and re-run the checks.
7. **Archive** as in `phases/finish.md` step 2, the docs and roadmap part kept brief.
8. **Stop 2.** Show the files changed (grouped), the checks and their results, the review findings fixed and left, and how to see the change working. Wait for the user's check; fix what they report.
9. Then `phases/finish.md` steps 3 and 4 (commit, push and pull request on the user's command; token audit with insights). An S change goes into one commit: artifacts, code and archive together.
