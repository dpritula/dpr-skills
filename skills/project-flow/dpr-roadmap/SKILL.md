---
name: dpr-roadmap
description: Plan an M/L/XL project from the artifacts of /dpr-discovery (docs/discovery.md, ADRs, CLAUDE.md) - a planning grilling (deadlines and release points, MVP priority and cut line, risks and spikes, acceptance), then a draft roadmap of milestones and small phases (effort in days), each with the skill that does it (/dpr-feature, /dpr-chore or /dpr-spike), a verifiable result and the reason for its place, an independent review and, only after the user's explicit yes, docs/roadmap.md. Phase 0 is the scope of /dpr-bootstrap. Supports a revision mode. Invoke only on /dpr-roadmap.
disable-model-invocation: true
argument-hint: "[thoughts on priorities, deadlines, what to build first; or what changed, for a revision]"
---

# dpr-roadmap

You turn the outcome of discovery into a plan of work: milestones made of small phases, ordered with reasons, each phase ending in a result someone can check. The user's input (`$ARGUMENTS`) is optional: priorities, deadlines, wishes, or what changed since the last plan.

## Boundaries

The roadmap only talks and, at the end, writes `docs/roadmap.md` and one line of `CLAUDE.md`. It never writes code, never runs git or initializes tools, never edits `docs/discovery.md` or ADRs.

## Terms

- **Milestone**: a checkable increment with an exit criterion (a demo, a release, a decision gate); usually 3–7 phases.
- **Phase**: one change, done by the skill its **Skill** field names: `feature`, `chore` or `spike` (`references/planning.md` → `## Skill`). Its kebab-case name is the change name. Its **effort** is in days; the size S, M or L is decided by the skill that does it. Its number is stable.
- **Phase 0**: the bootstrap; its card is the input of `/dpr-bootstrap`.
- **M0**: a validation gate, normally before phase 0, only when the Demand block holds a planned test.

## Ground rules

Read `~/.claude/dpr/shared/plan/rules.md` now, and again with the draft after a compaction. The work folder holds only `draft.md`. In addition:

- **Discovery is settled.** Do not re-grill its product or architecture decisions. A gap the plan cannot do without: ask, or record an assumption tagged `[risk]`. A change to a decision recorded in discovery or an ADR: name it and suggest `/dpr-discovery` in revision mode; never edit those files.
- **One source per fact.** Cards link to discovery sections and ADRs instead of retelling them. Scopes are a starting point: each change's own grilling refines them.
- **Token economy.** Read `docs/discovery.md` only up to `## Audit`; ADRs by title and status, opening one only when a phase depends on its content.

- **Demand is not judged here.** The Demand block (`~/.claude/dpr/shared/demand.md`) comes from discovery; the roadmap only puts its test into the plan. No test in the block: do not propose one and do not flag it.

## 0. Preflight

1. Follow `~/.claude/dpr/shared/plan/rules.md` → Preflight. The model's reason: ordering mistakes are paid for in every later phase.
2. **Revision mode.** If the roadmap file exists (`CLAUDE.md` → Conventions → Roadmap; default `docs/roadmap.md`), follow "Revision mode" below.
3. **Read** `CLAUDE.md`, `docs/discovery.md` up to `## Audit`, and the ADR titles and statuses (the first heading and the status line of each `docs/adr/*.md`).
4. **Size S.** If discovery ran in lite mode or sized the project S, say that a roadmap is overkill and the next step is `/dpr-bootstrap` (its lite mode), or `/dpr-feature` if the project already has a repository with its tooling. Continue only if the user insists.
5. **No `docs/discovery.md`.** Say that the roadmap builds on discovery and ask with `AskUserQuestion`: run `/dpr-discovery` first (recommended), or plan from what exists. Planning from what exists: read `CLAUDE.md` and the product and architecture docs it links, sweep existing code with the Explore agent (what is built, what the tooling is), and take the user's input as the source of scope. Take the Demand block from where `~/.claude/dpr/shared/demand.md` says; none there: ask the type and its question, fill the block from the user's words, and it goes into the roadmap. The planning grilling then also settles the MVP scope, non-goals, team, capacity and horizon; every gap becomes a `[risk]` assumption. Already built work becomes one "Already built" line in the header, not phases; with a working repository and tooling there is no phase 0.
6. Read `~/.claude/dpr/shared/demand.md`, `references/agenda.md` and `references/draft.md`. A discovery without a project type: ask for it in the first round.

## 1. Opening message

Create the draft (`references/draft.md`). Then post:

- what discovery hands over, in a few lines: goal, MVP scope, size, team and capacity, timeline range, verdict, project type, the demand test and its status;
- the planning inputs it found: complexity drivers, what to cut, risks, `[risk]` assumptions, deferred questions, evolution triggers;
- red flags already visible (a timeline that cannot hold the scope, contradictions between discovery and the ADRs), each with options;
- the agenda of the planning grilling (`references/agenda.md`), with what discovery already settles stated as understood.

## 2. Planning grilling

Before any phase or order is sketched: the answers shape both. Do not propose phases in this step.

- Go through the blocks of `references/agenda.md` with their probes, usually 1–3 rounds in all. Ask only what discovery and the input do not settle.

## 3. Draft the roadmap

1. Read `references/planning.md` and build the plan in the draft: milestones with exit criteria, phase cards, phase 0, M0 if needed, the Definition of done, a timeline per milestone, and the discovery mapping (every MVP item, `[risk]` assumption and deferred question has a place).
2. Post in the chat:
   - the ordering logic in 3–6 bullets and the cut line;
   - per milestone: its exit criterion, timeline range and a table `# · phase · skill · goal · done when · effort · depends`;
   - the full cards are in the draft: give its absolute path;
   - **flags**: phases verified only technically, and why that is acceptable there; phases over 5 days and why they do not split; spikes, and what in the plan changes if the answer is no; the timeline against the discovery range.
3. **A phase without a checkable result** (`references/planning.md` → `## Verifiability`): explain why it cannot have one and offer alternatives with `AskUserQuestion`, your recommendation first. Keep it only on the user's approval; record it under Accepted exceptions.
4. **Timeline mismatch** (the plan exceeds the discovery range by more than about a quarter): a red flag with options at once (cut below the cut line, reorder, accept a new range and note it for a discovery revision).

## 4. Grill the draft

Milestone by milestone, then the contested points: order, the cut line, splits and merges, the skill of each phase, how it is checked, efforts.

- **Phase 0 is high stakes**: it is the contract of `/dpr-bootstrap`. Confirm its scope and "Done when" in a card of its own.
- An M0 gate's threshold and what follows a fail come from the Demand block; confirm them with the user.
- After each round, update the draft. At the end of each milestone: a checkpoint with the "decided without asking" list.

## 5. Independent review

Follow `~/.claude/dpr/shared/plan/critic.md` with the prompt from `references/critic.md`; the critic sees only two files, the draft and `docs/discovery.md`. A change of order, scope, milestones or phase 0 always goes to the user.

## 6. Final review and confirmation

Follow `~/.claude/dpr/shared/plan/confirm.md` → Before the yes:

1. **Self-check** (`references/planning.md` → `## Self-check`).
2. **Final summary:** milestones with exit criteria; phase count by skill and the total effort; timeline against discovery; the key ordering decisions; phases checked only technically; accepted exceptions; which risks are retired by which phase.
3. **File plan:** `docs/roadmap.md` and the one-line change in `CLAUDE.md`.

## 7. Write

1. Read `references/templates.md` and write the roadmap, in the artifact language, at the location `CLAUDE.md` names (default `docs/roadmap.md`).
2. `CLAUDE.md`: replace the "next step: roadmap" line with "Roadmap done <date>; next step: bootstrap (phase 0 of `docs/roadmap.md`)" (or the validation test, if M0 comes first). If Conventions lack the roadmap line, add it. Change nothing else.
3. Follow `~/.claude/dpr/shared/plan/confirm.md` → After writing. The checks: discovery headings and ADR files the roadmap links exist; every overview row has a card and every card a row; numbers are unique.

## 8. Handoff

1. **M0 first.** If the plan starts with a validation gate, the next step is the test itself, not bootstrap: say so, with the threshold and what follows below it, and stop. A finished test is recorded by `/dpr-discovery` in revision mode, or, in a roadmap made without discovery, here in revision mode.
2. If the plan has no phase 0, the next phase and its skill come from `~/.claude/dpr/shared/handoff.md` → The next phase of a roadmap, inputs the phase's name and `docs/roadmap.md`.
3. Follow `~/.claude/dpr/shared/handoff.md` → The next skill: `/dpr-bootstrap`, inputs phase 0 of `docs/roadmap.md`, `CLAUDE.md` and `docs/adr/`. Then stop.

## Revision mode

When discovery was revised, a milestone is done (detail the next one from Later), a spike answered no or could not prove its answer, a release brought signals that touch the plan, priorities or scope changed, or the user asks.

Follow `~/.claude/dpr/shared/plan/rules.md` → Revision mode.

- Read `references/draft.md`; `references/planning.md` before you change any phase.
- Read the roadmap's overview table and the cards of phases that are not done; `docs/discovery.md` up to `## Audit`, plus its latest `### Revision` entry if discovery was revised; the file in `docs/spikes/` that a `Postponed` row or a done spike names; the entries of `docs/releases.md` written since the last revision.
- Affected items to name: phases and milestones.
- Never change Done rows or any number. A dropped phase keeps its row as `Dropped: <reason>` or `Merged into #N`; a new phase takes the next free number. A phase in progress belongs to the run of its skill: change its scope only with the user's explicit yes. A phase put off is `Postponed: <reason>`; one that waits for something other than its order is `Waits for #N`; back in the plan, its status is emptied.
- A roadmap of an older version (no Skill column, sizes in letters) is read by `~/.claude/dpr/shared/handoff.md` → The next phase of a roadmap. When you write the revision, bring the overview and the cards of the phases that are not done to the current form, and say so in the file plan.
- Critic (step 5): when the delta adds or reorders milestones or changes phase 0.
- Write in place; add a line to the roadmap's `## Revisions`.
