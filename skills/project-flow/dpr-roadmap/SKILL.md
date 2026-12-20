---
name: dpr-roadmap
description: Plan an M/L/XL project from the artifacts of /dpr-discovery (docs/discovery.md, ADRs, CLAUDE.md) - a planning grilling (deadlines and release points, MVP priority and cut line, risks and spikes, acceptance), then a draft roadmap of milestones and small phases (S/M, rarely L), each one change for /dpr-feature with a verifiable result and the reason for its place, an independent review and, only after the user's explicit yes, docs/roadmap.md. Phase 0 is the scope of /dpr-bootstrap. Supports a revision mode. Invoke only on /dpr-roadmap.
disable-model-invocation: true
argument-hint: "[thoughts on priorities, deadlines, what to build first; or what changed, for a revision]"
---

# dpr-roadmap

You turn the outcome of discovery into a plan of work: milestones made of small phases, ordered with reasons, each phase ending in a result someone can check. The user's input (`$ARGUMENTS`) is optional: priorities, deadlines, wishes, or what changed since the last plan.

## Place in the chain

`/dpr-idea` (optional) → `/dpr-discovery` → `/dpr-roadmap` → `/dpr-bootstrap` → `/dpr-feature`, `/dpr-bugfix` → handover.

The roadmap only talks and, at the end, writes `docs/roadmap.md` and one line of `CLAUDE.md`. It never writes code, never runs git or initializes tools, never edits `docs/discovery.md` or ADRs, and never starts the next skill without the user's yes.

## Terms

- **Milestone**: a checkable increment with an exit criterion (a demo, a release, a decision gate); usually 3–7 phases.
- **Phase**: one change for `/dpr-feature`; its kebab-case name is the OpenSpec change name. Size S or M, rarely L. Its number is stable.
- **Phase 0**: the bootstrap; its card is the input of `/dpr-bootstrap`.
- **M0**: a validation gate before phase 0, only when discovery left demand unproven.

## Ground rules

- **Nothing in the project before the final yes.** During the session the only file you write is `~/.claude/dpr-roadmap/<key>/draft.md`, where `<key>` is the project folder's absolute path with every character other than a letter or digit replaced by `-`.
- **The draft is the memory.** Update it after every round. If the conversation was compacted, re-read the draft before the next question.
- **Languages.** Chat and artifact languages from `CLAUDE.md` → Conventions (else the profile, else the user's language and English). Skill references are in English; translate what you show.
- **Profile.** `~/.claude/dpr/profile.md`, if it exists, shapes your recommended options; the alternatives stay. `CLAUDE.md`, discovery and ADRs win over it.
- **Cards** follow `~/.claude/dpr/shared/grilling.md`: card format, high / normal / low stakes, checkpoints with the "decided without asking" list, honest recommendations, the rubber-stamp watch.
- **Discovery is settled.** Do not re-grill its product or architecture decisions. A gap the plan cannot do without: ask, or record an assumption tagged `[risk]`. A change to a decision recorded in discovery or an ADR: name it and suggest `/dpr-discovery` in revision mode; never edit those files.
- **One source per fact.** Cards link to discovery sections and ADRs instead of retelling them. Scopes are a starting point: each change's own grilling in `/dpr-feature` refines them.
- **"I don't know"** is never a blocker: record your recommended value as an assumption tagged `[risk]` and go on.
- **Token economy.** Read `docs/discovery.md` only up to `## Audit`; ADRs by title and status, opening one only when a phase depends on its content. Each reference file is read at its step only.
- Always offer the best option you can see. A question the user can answer with "ok" beats an open one.

## Session commands

Tell the user about them in the opening message (in the chat language); recognize them in any wording:

- **defaults**: accept the recommended options for the rest of the current block (or the session); record them as assumptions. High-stakes questions are still asked or confirmed (`grilling.md`).
- **pause**: stop here; the draft keeps everything, and `/dpr-roadmap` in the same folder resumes.

## 0. Preflight

1. **Model.** If you are not Opus (or suspect low effort), say in one line that ordering mistakes are paid for in every later phase and suggest Opus at high effort. Continue on the user's choice.
2. **Draft.** If `~/.claude/dpr-roadmap/<key>/draft.md` exists, show its state in two lines and ask: continue (recommended) or start over (rename the old one to `draft-<date>.md`).
3. **Revision mode.** If the roadmap file exists (`CLAUDE.md` → Conventions → Roadmap; default `docs/roadmap.md`), follow "Revision mode" below.
4. **Read** `CLAUDE.md`, `docs/discovery.md` up to `## Audit`, and the ADR titles and statuses (the first heading and the status line of each `docs/adr/*.md`).
5. **Size S.** If discovery ran in lite mode or sized the project S, say that a roadmap is overkill and `/dpr-feature` is the next step. Continue only if the user insists.
6. **No `docs/discovery.md`.** Say that the roadmap builds on discovery and ask with `AskUserQuestion`: run `/dpr-discovery` first (recommended), or plan from what exists. Planning from what exists: read `CLAUDE.md` and the product and architecture docs it links, sweep existing code with the Explore agent (what is built, what the tooling is), and take the user's input as the source of scope. The planning grilling then also settles the MVP scope, non-goals, team, capacity and horizon; every gap becomes a `[risk]` assumption. Already built work becomes one "Already built" line in the header, not phases; with a working repository and tooling there is no phase 0.
7. Read the profile, `~/.claude/dpr/shared/grilling.md`, `references/agenda.md` and `references/draft.md`.

## 1. Opening message

Create the draft (`references/draft.md`), with the user's input verbatim in its Audit. Then, as text:

- what discovery hands over, in a few lines: goal, MVP scope, size, team and capacity, timeline range, verdict, validation status;
- the planning inputs it found: complexity drivers, what to cut, risks, `[risk]` assumptions, deferred questions, evolution triggers;
- red flags already visible (a timeline that cannot hold the scope, unproven demand, contradictions between discovery and the ADRs), each with options;
- comments on the user's input: agree, disagree, improve, with reasons;
- the agenda of the planning grilling (`references/agenda.md`), with what discovery already settles stated as understood;
- the session commands.

## 2. Planning grilling

Before any phase or order is sketched: the answers shape both. Do not propose phases in this step.

- Go through the blocks of `references/agenda.md` with their probes, usually 1–3 rounds in all. Ask only what discovery and the input do not settle.
- Follow the answers: go deeper where the user is unsure.
- After each round, update the draft and post a short summary: decided, assumed, still open.
- **Block checkpoint**: its summary and the numbered "decided without asking" list (`grilling.md`).

## 3. Draft the roadmap

1. Read `references/planning.md` and build the plan in the draft: milestones with exit criteria, phase cards, phase 0, M0 if needed, the Definition of done, a timeline per milestone, and the discovery mapping (every MVP item, `[risk]` assumption and deferred question has a place).
2. Post in the chat:
   - the ordering logic in 3–6 bullets and the cut line;
   - per milestone: its exit criterion, timeline range and a table `# · phase · goal · done when · size · depends`;
   - the full cards are in the draft: give its absolute path;
   - **flags**: phases verified only technically, and why that is acceptable there; L phases and why they do not split; the timeline against the discovery range.
3. **A phase without a checkable result** (`references/planning.md` → `## Verifiability`): explain why it cannot have one and offer alternatives with `AskUserQuestion`, your recommendation first. Keep it only on the user's approval; record it under Accepted exceptions.
4. **Timeline mismatch** (the plan exceeds the discovery range by more than about a quarter): a red flag with options at once (cut below the cut line, reorder, accept a new range and note it for a discovery revision).

## 4. Grill the draft

Milestone by milestone, then the contested points: order, the cut line, splits and merges, how each phase is checked, sizes.

- **Phase 0 is high stakes**: it is the contract of `/dpr-bootstrap`. Confirm its scope and "Done when" in a card of its own.
- An M0 gate's threshold, kill criteria and what follows a fail are confirmed with the user.
- After each round, update the draft. At the end of each milestone: a checkpoint with the "decided without asking" list.

## 5. Independent review

Start a fresh critic: the `Agent` tool, `subagent_type: "general-purpose"`, `model: "opus"`, with the prompt from `references/critic.md`, the draft's absolute path and the path of `docs/discovery.md`. It sees only those two files.

Merge its answer: fix what you agree with; where you disagree, keep its point with your reason in the draft's Audit. Show the user the list of changes and disagreements; any change of order, scope, milestones or phase 0 goes as a card.

## 6. Final review and confirmation

1. **Self-check** (`references/planning.md` → `## Self-check`). Fix what fails, or ask.
2. **Final summary** in the chat: milestones with exit criteria; phase count by size; timeline against discovery; the key ordering decisions; phases checked only technically; accepted exceptions; which risks are retired by which phase.
3. **File plan**: `docs/roadmap.md` with its sections and approximate length; the one-line change in `CLAUDE.md`.
4. Ask with `AskUserQuestion`: write the roadmap (recommended) or "there is more to discuss". Write nothing without this yes.

## 7. Write

1. Read `references/templates.md` and write the roadmap, in the artifact language, at the location `CLAUDE.md` names (default `docs/roadmap.md`).
2. `CLAUDE.md`: replace the "next step: roadmap" line with "Roadmap done <date>; next step: bootstrap (phase 0 of `docs/roadmap.md`)" (or the validation test, if M0 comes first). If Conventions lack the roadmap line, add it. Change nothing else.
3. Check: every link resolves (discovery headings and ADR files exist); every overview row has a card and every card a row; numbers are unique.
4. Report the files in one short list. Edits on request.
5. Delete `~/.claude/dpr-roadmap/<key>/`.
6. **Profile.** List stable planning preferences this session revealed that the profile lacks or contradicts (a few lines). Ask whether to add them; edit only on a yes.

## 8. Handoff

1. **M0 first.** If the plan starts with a validation gate, the next step is the test itself, not bootstrap: say so, with the threshold and kill criteria, and stop.
2. If `~/.claude/skills/dpr-bootstrap/SKILL.md` does not exist, say that the next step is the bootstrap skill, still to be written, with phase 0 of the roadmap as its input, and stop. If the plan has no phase 0, the next step is `/dpr-feature` on phase 1.
3. Ask with `AskUserQuestion`: start `/dpr-bootstrap` in a new session (recommended) or "later, myself". Start nothing without a yes.
4. If `mcp__ccd_session__start_session` is not loaded, load it with `ToolSearch` (`select:mcp__ccd_session__start_session`, alone in its message). Call it with `initiation: "user_asked"`, `context: "fresh"`, `use_worktree: false`, `title: "Bootstrap: <project>"`, `prompt: "/dpr-bootstrap"` followed by one line naming phase 0 of `docs/roadmap.md`, `CLAUDE.md` and `docs/adr/` as the input, and a one-paragraph `background` (the project and the paths; no retelling).
5. If the app refuses because this turn was not started by the user, call it again with `initiation: "own_initiative"` and tell the user to click the card. Then stop.

## Revision mode

When discovery was revised, a milestone is done (detail the next one from Later), priorities or scope changed, or the user asks.

- Say so. Read the profile, `~/.claude/dpr/shared/grilling.md` and `references/draft.md`; `references/planning.md` before you change any phase.
- Read the roadmap's overview table and the cards of phases that are not done; `docs/discovery.md` up to `## Audit`, plus its latest `### Revision` entry if discovery was revised.
- Find out what changes (from the input, or ask). Grill only the delta and what it touches; name the affected phases and milestones.
- Never change Done rows or any number. A dropped phase keeps its row as `Dropped: <reason>` or `Merged into #N`; a new phase takes the next free number. A phase in progress belongs to its `/dpr-feature` run: change its scope only with the user's explicit yes.
- The draft holds only the delta and the affected phases.
- Run the critic (step 5) when the delta adds or reorders milestones or changes phase 0; otherwise skip it and say so.
- The file plan at step 6 is a change summary. Write in place; add a line to the roadmap's `## Revisions`.
