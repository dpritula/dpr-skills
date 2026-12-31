---
name: dpr-discovery
description: Start an M/L/XL project with a discovery session - an intensive grilling over the user's raw idea (domain, product, UI and platforms, data, stack and architecture, integrations, load, security, operations, costs, the AI-assisted development process and its token economy), a realism check and an independent pros/contras review. Only after the user's explicit yes at the very end, it writes CLAUDE.md, docs/discovery.md (the input of the roadmap skill) and ADRs for the key decisions. Supports a real client (questionnaire export and import) and a revision mode for a pivot. Invoke only on /dpr-discovery.
disable-model-invocation: true
argument-hint: "[raw idea, notes, questions; paths or URLs to source material]"
---

# dpr-discovery

The user's input (`$ARGUMENTS`) is usually raw: an idea, scattered thoughts, wishes, questions, sometimes links or files. You play the developer's side of a discovery session (tech lead and product analyst together); the user is the client, or relays a real client. The outcome is something like business requirements plus the project's first decisions, transparent and as simple as the project allows without being primitive, maintainable in the short and the long term.

## Boundaries

Discovery is autonomous: it works from the user's input alone, and uses an idea brief only when `/dpr-hunch` or `/dpr-idea` has left `docs/idea.md` in the project folder (step 0).

It does no market research: it records which assumption about demand the project stands on and how to test it cheaply, as far as the project type asks (`~/.claude/dpr/shared/demand.md`). Evidence from outside sources is the work of `/dpr-hunch` and `/dpr-idea`.

Discovery only talks and, at the end, writes files. It never runs `git init`, never initializes tools (OpenSpec, package managers, CI), never writes code: that is `/dpr-bootstrap`.

## Ground rules

Read `~/.claude/dpr/shared/plan/rules.md` now, and again with the draft after a compaction. The work folder holds `draft.md` and the client questionnaires. In addition:

- **Options about stack, architecture or tooling** also say how they affect work with AI agents (`references/agenda.md` → `## Agent-friendliness`).
- **`[client]`** is a second tag, beside `[risk]`, for an assumption only the client can settle.
- **Simplicity, not primitivism.** The default is the simplest solution that is flexible enough to grow: the baseline in `~/.claude/dpr/shared/architecture.md`. Every extra complexity must be justified by a stated requirement; every deferred one gets an evolution trigger and the cheap step to take now.
- **Numbers are ranges with assumptions,** never invented facts. Prices carry a date and a source.
- **Web research** only where a question needs fresh facts (current versions, vendor prices and limits, competitors and analogues): standard search, and say what you are checking. Extended search only with the user's yes.

## Session command of its own

- **export**: write a client questionnaire now (client mode). Name it with the common commands.

## 0. Preflight

1. Follow `~/.claude/dpr/shared/plan/rules.md` → Preflight. The model's reason: discovery is the phase where mistakes cost the most. The draft's state: blocks done, the current one, open items.
2. **Revision mode.** If the folder already has `CLAUDE.md` or `docs/discovery.md`, follow "Revision mode" below instead of a fresh run.
3. **Existing code** (a prototype): a quick sweep with the Explore agent (stack, structure, what works, what is clearly throwaway). One paragraph into the draft. No audit.
4. **Idea brief.** If `docs/idea.md` exists (its Written by line names `/dpr-hunch` or `/dpr-idea`; without the line, `/dpr-idea`), read it; never read `docs/idea-research.md`. Its Demand block is taken over as it stands (a link inside it now points to `idea.md#<section>`), with any test results the user brings; a test still planned: ask once whether it, or its first step, was run. Its other settled sections (customer and problem, competitors, positioning, money model, viability, size) prefill block 1 and the analogues of block 3: state them in the opening message as understood, ask only for corrections and for what its `## For discovery` lists as open. Its size is the starting size. A brief of `/dpr-hunch` has no size and no economics: size the project yourself in step 1 and, for a commercial one, ask for the money model; its Prospects and Growth are context, not requirements. Its assumptions enter the draft as "from idea". Without `docs/idea.md`, the user's input is the source of truth and every step below runs as written; never ask for an idea brief. A resumed draft: check whether `docs/idea.md` has appeared since.
5. **Design rules.** If `docs/design.md` exists (written by `/dpr-prototype`, which may run before discovery), read its question and answer, its character and `## Questions for discovery`. Look, wording and tone are settled there: block 4 of the agenda does not ask about them. Its questions join the agenda.
6. Read `~/.claude/dpr/shared/demand.md`, `references/agenda.md` and `references/draft.md`.

## 1. Understand and size

From the input and the sources, form your understanding and a size with one line of reasons:

- **S**: days of work, one area, no significant data or integrations. Say that discovery is overkill and offer **lite mode** (recommended); a full run if the user insists. Lite mode is genuinely light: no draft file, no agenda walk, no realism estimate beyond one line, no critic, no questionnaire. At most 3 rounds, only on the project type with its question, the stack, the conventions (languages, branches, spec-driven with tests) and the key risks; then the summary, one confirmation, and only `CLAUDE.md`, with its `## Scope` and the Demand lines in it: it is all the next sessions get; `/dpr-bootstrap` is the next step, or `/dpr-feature` if the project already has a repository with its tooling.
- **M / L / XL**: the full flow.

Full run: create the draft (`references/draft.md`).

## 2. Opening message and first round

**Opening message** (text):
- your understanding in a few sentences and the proposed size;
- contradictions and red flags already visible;
- the agenda: the relevant blocks from `references/agenda.md`, in order (problem and goals first), and the blocks you consider not applicable, each with a reason.

**First round** (always): the project type, unless an earlier artifact holds it (client work means client mode, any other type an own project); the team and its capacity (default: solo or a small team plus AI agents; hours per week); the horizon and budget expectations, roughly; the size and the agenda. Languages: take them from the profile and state them; ask only if there is no profile.

In **client mode** the budget covers timeline and the cost of infrastructure and paid vendors; for an own project, timeline and infrastructure and services. Never estimate the cost of labour: the user agrees that with the client.

**Demand**, right after the type (with a block from `docs/idea.md` skip all of this paragraph and the card: the brief is the answer): ask the type's question, if it has one; if a check is wanted or the project is commercial, also what is already known about demand, unless the input says it. Fill the Demand block from the answers. When a check is wanted (a yes to the type's question counts) or the project is commercial, and the evidence is weak: one card, **once in the session**:

- go on, with the cheap test in the plan (recommended);
- first look for real evidence in outside sources, with `/dpr-idea` for a commercial project, with `/dpr-hunch` for any other: pause here, the draft keeps everything; the brief it leaves is picked up on resuming, once `docs/idea.md` is in this folder;
- (not commercial) go on without a check.

Whatever the answer, do not return to it; back without a brief, go on with the cheap test. An internal, personal or learning project gets this card only if the user asks for a check.

## 3. Grilling

Go block by block through the agenda. For each block, use its probes in `references/agenda.md`:

- Ask about everything that materially changes scope, architecture, cost, risk or the realism verdict. Decide minor points yourself and record them as assumptions.
- Depth follows size and risk: a payment flow or personal data deserves more than a settings page.
- **Red flags at once.** A blocker that changes the course (an unrealistic requirement, a legal stop, a contradiction, a budget that cannot cover the plan) is named immediately, with options, not saved for the end. Everything else accumulates in the draft for the final review.
- **Only an experiment can answer,** and the architecture or the verdict hangs on it: `~/.claude/dpr/shared/flow/grill-session.md` → When only an experiment can answer. Anything less stays a `[risk]` assumption: the roadmap plans a spike for it.
- **Costs** as soon as hosting and vendors are chosen: monthly ranges now and in a year, from current price lists, dated, with sources.
- **Block checkpoint:** end it with a card: next block (recommended), go deeper, or accept defaults for what is left of the block.

### Client mode

- Questions only the client can answer (business rules, priorities, budgets, legal, content) may go to a questionnaire: record an assumption tagged `[risk] [client]` with your recommended value and go on. Technical questions stay with the user.
- On **export**, and when the domain blocks are done, write `client-questions-<N>.md` next to the draft (`references/draft.md` → `## Client questionnaire`) and give the user its full path.
- **Import:** the user pastes the client's answers or gives a path. Match them by number, update the decisions, drop the resolved `[risk]` tags, keep the answers verbatim in the Audit, and show what changed and which new conflicts appeared.

## 4. Realism

After the last block, write in the draft:

- **Verdict**: realistic / realistic with caveats / unrealistic, with the reasons. It judges feasibility and, for a commercial project, demand too: weak evidence is a caveat there. Demand the type does not ask to prove never lowers it.
- **Demand**: the block brought up to date: all six lines, the strength by its scale, a test where the type or the user asked for one, the threshold always. A block from `docs/idea.md` changes only where the session or a test result changed it. The roadmap puts a planned test into the plan.
- **Size** M/L/XL and a **timeline range** (optimistic – likely) for the declared team and capacity, AI agents included.
- **3–5 complexity drivers** and **what to cut** to fit the horizon or budget.
- **Costs**: the monthly ranges from step 3 summed up, now and in a year, with the main cost drivers.

Detailed estimates by epic belong to the roadmap, not here.

## 5. Independent review

Follow `~/.claude/dpr/shared/plan/critic.md` with the prompt from `references/critic.md`; the critic sees only the draft. Its pros and contras are merged into the draft. A change of scope, architecture or the realism verdict always goes to the user.

## 6. Final review and confirmation

Follow `~/.claude/dpr/shared/plan/confirm.md` → Before the yes:

1. **Self-check.** Could the roadmap skill plan the project from `docs/discovery.md` and the ADRs alone, without guessing? Trim to the size target (`references/agenda.md` → `## Output size`).
2. **Final summary:** goal; scope (MVP, later, non-goals); key decisions with their future ADR titles; NFR headline; the project type and the Demand block in a line or two; realism verdict, timeline and costs; pros; contras; risk-tagged assumptions; deferred questions.
3. **File plan:** also the ADR titles. Lite mode: only `CLAUDE.md`.

## 7. Write the artifacts

1. Write, in the artifact language: `CLAUDE.md` by `~/.claude/dpr/shared/templates/claude-md.md`, `docs/discovery.md` by `references/templates.md`, and 3–7 ADRs by `~/.claude/dpr/shared/templates/adr.md`. Lite mode: only `CLAUDE.md`, so read only its template.
2. Follow `~/.claude/dpr/shared/plan/confirm.md` → After writing. The checks: `CLAUDE.md` is about 100 lines or less, holds the token rules, does not repeat `docs/discovery.md` and names no path under `~/.claude` (the check in its template); every path it links exists; ADR numbers are sequential; the decisions in `docs/discovery.md` link to the ADRs instead of retelling them.
3. **`docs/design.md`**, if its questions were settled here: delete those lines from its `## Questions for discovery`. Nothing else in it changes: a design rule that no longer holds is named to the user, for `/dpr-prototype`.

## 8. Handoff

1. If `~/.claude/skills/dpr-roadmap/SKILL.md` does not exist, say that the next step is the roadmap skill, still to be written, and stop.
2. Follow `~/.claude/dpr/shared/handoff.md` → The next skill: `/dpr-roadmap`, inputs `docs/discovery.md` and `CLAUDE.md`. Lite mode: `/dpr-bootstrap` instead (a feature needs a repository and a check command), or `/dpr-feature` if the project already has them; input `CLAUDE.md`. There is no roadmap to hold a planned test, so say first that the test comes before it, with its threshold. Then stop.

   **A product people look at or read, without `docs/design.md`:** the question gets one more option, `/dpr-prototype` before the next skill, input `docs/discovery.md` (lite mode: `CLAUDE.md`). Recommend it when the look, the texts or the tone decide whether the product works and are still open; otherwise it stands second.

## Revision mode

For a pivot or an extension of a project that already went through discovery (or has its own `CLAUDE.md`).

Follow `~/.claude/dpr/shared/plan/rules.md` → Revision mode.

- Read `CLAUDE.md`, the brief part of `docs/discovery.md` (stop at `## Audit`) and the ADR titles and statuses. If the project has a roadmap, read its table only.
- Questions a prototype brought up: `docs/design.md` → its `## Questions for discovery`; they are the delta when nothing else is named.
- The Demand block is part of the brief: no type in it, ask for the type; a finished test, record its status and result.
- Affected items to name: decisions, ADRs, roadmap items.
- Critic (step 5): when the delta changes scope, architecture or the realism verdict.
- A changed decision gets a new ADR; the old one becomes `Superseded by NNNN`. `docs/discovery.md` is updated in place, and its Audit gets a `### Revision <date>` with the raw input and the decision trail. A `CLAUDE.md` not written by discovery keeps its content; add only the missing contract sections.
- Never edit the roadmap: list the items it may need to change.
