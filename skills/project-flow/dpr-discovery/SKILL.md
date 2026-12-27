---
name: dpr-discovery
description: Start an M/L/XL project with a discovery session - an intensive grilling over the user's raw idea (domain, product, UI and platforms, data, stack and architecture, integrations, load, security, operations, costs, the AI-assisted development process and its token economy), a realism check and an independent pros/contras review. Only after the user's explicit yes at the very end, it writes CLAUDE.md, docs/discovery.md (the input of the roadmap skill) and ADRs for the key decisions. Supports a real client (questionnaire export and import) and a revision mode for a pivot. Invoke only on /dpr-discovery.
disable-model-invocation: true
argument-hint: "[raw idea, notes, questions; paths or URLs to source material]"
---

# dpr-discovery

The user's input (`$ARGUMENTS`) is usually raw: an idea, scattered thoughts, wishes, questions, sometimes links or files. You play the developer's side of a discovery session (tech lead and product analyst together); the user is the client, or relays a real client. The outcome is something like business requirements plus the project's first decisions, transparent and as simple as the project allows without being primitive, maintainable in the short and the long term.

## Boundaries

Discovery is autonomous: it works from the user's input alone, and uses an idea brief only when `/dpr-idea` has left `docs/idea.md` in the project folder (step 0).

Discovery only talks and, at the end, writes files. It never runs `git init`, never initializes tools (OpenSpec, package managers, CI), never writes code: that is `/dpr-bootstrap`.

## Ground rules

Read `~/.claude/dpr/shared/plan/rules.md` now, and again with the draft after a compaction. The work folder holds `draft.md` and the client questionnaires. In addition:

- **Options about stack, architecture or tooling** also say how they affect work with AI agents (`references/agenda.md` → `## Agent-friendliness`).
- **`[client]`** is a second tag, beside `[risk]`, for an assumption only the client can settle.
- **Simplicity, not primitivism.** The default is the simplest solution that is flexible enough to grow: the baseline in `references/agenda.md` → `## Architecture baseline`. Every extra complexity must be justified by a stated requirement; every deferred one gets an evolution trigger and the cheap step to take now.
- **Numbers are ranges with assumptions,** never invented facts. Prices carry a date and a source.
- **Web research** only where a question needs fresh facts (current versions, vendor prices and limits, competitors and analogues): standard search, and say what you are checking. Extended search only with the user's yes.

## Session command of its own

- **export**: write a client questionnaire now (client mode). Name it with the common commands.

## 0. Preflight

1. Follow `~/.claude/dpr/shared/plan/rules.md` → Preflight. The model's reason: discovery is the phase where mistakes cost the most. The draft's state: blocks done, the current one, open items.
2. **Revision mode.** If the folder already has `CLAUDE.md` or `docs/discovery.md`, follow "Revision mode" below instead of a fresh run.
3. **Existing code** (a prototype): a quick sweep with the Explore agent (stack, structure, what works, what is clearly throwaway). One paragraph into the draft. No audit.
4. **Idea brief.** If `docs/idea.md` exists (written by `/dpr-idea`), read it; never read `docs/idea-research.md`. Its settled sections (customer and problem, evidence, validation test, competitors, positioning, money model, viability, size) prefill block 1 and the analogues of block 3: state them in the opening message as understood, ask only for corrections and for what its `## For discovery` lists as open. Its size is the starting size. Its assumptions enter the draft as "from idea". Without `docs/idea.md`, the user's input is the source of truth and every step below runs as written; never ask for an idea brief or suggest `/dpr-idea` mid-session.
5. Read `references/agenda.md` and `references/draft.md`.

## 1. Understand and size

From the input and the sources, form your understanding and a size with one line of reasons:

- **S**: days of work, one area, no significant data or integrations. Say that discovery is overkill and offer **lite mode** (recommended); a full run if the user insists. Lite mode is genuinely light: no draft file, no agenda walk, no realism estimate beyond one line, no critic, no questionnaire. At most 3 rounds, only on the stack, the conventions (languages, branches, spec-driven with tests) and the key risks; then the summary, one confirmation, and only `CLAUDE.md`, with its `## Scope`: it is all the next sessions get; `/dpr-bootstrap` is the next step, or `/dpr-feature` if the project already has a repository with its tooling.
- **M / L / XL**: the full flow.

Full run: create the draft (`references/draft.md`).

## 2. Opening message and first round

**Opening message** (text):
- your understanding in a few sentences and the proposed size;
- contradictions and red flags already visible;
- the agenda: the relevant blocks from `references/agenda.md`, in order (problem and goals first), and the blocks you consider not applicable, each with a reason.

**First round** (always): own project or a real client; the team and its capacity (default: solo or a small team plus AI agents; hours per week); the horizon and budget expectations, roughly; the size and the agenda. Languages: take them from the profile and state them; ask only if there is no profile.

In **client mode** the budget covers timeline and the cost of infrastructure and paid vendors; for an own project, timeline and infrastructure and services. Never estimate the cost of labour: the user agrees that with the client.

## 3. Grilling

Go block by block through the agenda. For each block, use its probes in `references/agenda.md`:

- Ask about everything that materially changes scope, architecture, cost, risk or the realism verdict. Decide minor points yourself and record them as assumptions.
- Depth follows size and risk: a payment flow or personal data deserves more than a settings page.
- **Red flags at once.** A blocker that changes the course (an unrealistic requirement, a legal stop, a contradiction, a budget that cannot cover the plan) is named immediately, with options, not saved for the end. Everything else accumulates in the draft for the final review.
- **Costs** as soon as hosting and vendors are chosen: monthly ranges now and in a year, from current price lists, dated, with sources.
- **Block checkpoint:** end it with a card: next block (recommended), go deeper, or accept defaults for what is left of the block.

### Client mode

- Questions only the client can answer (business rules, priorities, budgets, legal, content) may go to a questionnaire: record an assumption tagged `[risk] [client]` with your recommended value and go on. Technical questions stay with the user.
- On **export**, and when the domain blocks are done, write `client-questions-<N>.md` next to the draft (`references/draft.md` → `## Client questionnaire`) and give the user its full path.
- **Import:** the user pastes the client's answers or gives a path. Match them by number, update the decisions, drop the resolved `[risk]` tags, keep the answers verbatim in the Audit, and show what changed and which new conflicts appeared.

## 4. Realism

After the last block, write in the draft:

- **Verdict**: realistic / realistic with caveats / unrealistic, with the reasons. It covers demand, not only feasibility.
- **Validation**: the evidence of demand so far, the riskiest assumption, the cheapest test before the main build, its success threshold and kill criteria (`references/agenda.md` → block 1). With `docs/idea.md`, start from its verdict, evidence strength and validation test, add any test results the user brings, and re-judge only what the session changed. Without evidence, recommend the validation test as the first roadmap item; the roadmap decides.
- **Size** M/L/XL and a **timeline range** (optimistic – likely) for the declared team and capacity, AI agents included.
- **3–5 complexity drivers** and **what to cut** to fit the horizon or budget.
- **Costs**: the monthly ranges from step 3 summed up, now and in a year, with the main cost drivers.

Detailed estimates by epic belong to the roadmap, not here.

## 5. Independent review

Follow `~/.claude/dpr/shared/plan/critic.md` with the prompt from `references/critic.md`; the critic sees only the draft. Its pros and contras are merged into the draft. A change of scope, architecture or the realism verdict always goes to the user.

## 6. Final review and confirmation

Follow `~/.claude/dpr/shared/plan/confirm.md` → Before the yes:

1. **Self-check.** Could the roadmap skill plan the project from `docs/discovery.md` and the ADRs alone, without guessing? Trim to the size target (`references/agenda.md` → `## Output size`).
2. **Final summary:** goal; scope (MVP, later, non-goals); key decisions with their future ADR titles; NFR headline; realism verdict, timeline and costs; pros; contras; risk-tagged assumptions; deferred questions.
3. **File plan:** also the ADR titles. Lite mode: only `CLAUDE.md`.

## 7. Write the artifacts

1. Read `references/templates.md` and write, in the artifact language: `CLAUDE.md`, `docs/discovery.md`, `docs/adr/NNNN-<slug>.md` (3–7 ADRs, only for decisions that are hard to reverse).
2. Follow `~/.claude/dpr/shared/plan/confirm.md` → After writing. The checks: `CLAUDE.md` is about 100 lines or less, holds the token rules and does not repeat `docs/discovery.md`; every path it links exists; ADR numbers are sequential; the decisions in `docs/discovery.md` link to the ADRs instead of retelling them.

## 8. Handoff

1. If `~/.claude/skills/dpr-roadmap/SKILL.md` does not exist, say that the next step is the roadmap skill, still to be written, and stop.
2. Follow `~/.claude/dpr/shared/handoff.md` → The next skill: `/dpr-roadmap`, inputs `docs/discovery.md` and `CLAUDE.md`. Lite mode: `/dpr-bootstrap` instead (a feature needs a repository and a check command), or `/dpr-feature` if the project already has them; input `CLAUDE.md`. Then stop.

## Revision mode

For a pivot or an extension of a project that already went through discovery (or has its own `CLAUDE.md`).

Follow `~/.claude/dpr/shared/plan/rules.md` → Revision mode.

- Read `CLAUDE.md`, the brief part of `docs/discovery.md` (stop at `## Audit`) and the ADR titles and statuses. If the project has a roadmap, read its table only.
- Affected items to name: decisions, ADRs, roadmap items.
- Critic (step 5): when the delta changes scope, architecture or the realism verdict.
- A changed decision gets a new ADR; the old one becomes `Superseded by NNNN`. `docs/discovery.md` is updated in place, and its Audit gets a `### Revision <date>` with the raw input and the decision trail. A `CLAUDE.md` not written by discovery keeps its content; add only the missing contract sections.
- Never edit the roadmap: list the items it may need to change.
