---
name: dpr-discovery
description: Start an M/L/XL project with a discovery session - an intensive grilling over the user's raw idea (domain, product, UI and platforms, data, stack and architecture, integrations, load, security, operations, costs, the AI-assisted development process and its token economy), a realism check and an independent pros/contras review. Only after the user's explicit yes at the very end, it writes CLAUDE.md, docs/discovery.md (the input of the roadmap skill) and ADRs for the key decisions. Supports a real client (questionnaire export and import) and a revision mode for a pivot. Invoke only on /dpr-discovery.
disable-model-invocation: true
argument-hint: "[raw idea, notes, questions; paths or URLs to source material]"
---

# dpr-discovery

The user's input (`$ARGUMENTS`) is usually raw: an idea, scattered thoughts, wishes, questions, sometimes links or files. You play the developer's side of a discovery session (tech lead and product analyst together); the user is the client, or relays a real client. The outcome is something like business requirements plus the project's first decisions, transparent and as simple as the project allows without being primitive, maintainable in the short and the long term.

## Place in the chain

`/dpr-idea` (optional) → `/dpr-discovery` → `/dpr-roadmap` → `/dpr-bootstrap` → `/dpr-feature`, `/dpr-bugfix` → handover.

Discovery is autonomous: it works from the user's input alone, and uses an idea brief only when `/dpr-idea` has left `docs/idea.md` in the project folder (step 0).

Discovery only talks and, at the end, writes files. It never runs `git init`, never initializes tools (OpenSpec, package managers, CI), never writes code: that is `/dpr-bootstrap`. It never starts the next skill without the user's yes.

## Ground rules

- **Nothing in the project before the final yes.** During the session the only files you write are under `~/.claude/dpr-discovery/<key>/` (the draft and client questionnaires), where `<key>` is the project folder's absolute path with every character other than a letter or digit replaced by `-` (e.g. `C--Projects-Foo`).
- **The draft is the memory.** Update it after every round. If the conversation was compacted, re-read the draft before the next question.
- **Languages.** Chat in the user's language. Artifacts in the artifact language settled in the first rounds (profile default, else English). Skill references are in English; translate what you show.
- **Profile.** `~/.claude/dpr/profile.md`, if it exists, holds the user's standing preferences. It decides your recommended option when it fits the project; the alternatives always stay. Where you recommend against it, say why in one line.
- **Cards** follow `~/.claude/dpr/shared/grilling.md`: card format, high / normal / low stakes, checkpoints with the "decided without asking" list, honest recommendations, the rubber-stamp watch. Options about stack, architecture or tooling also say how they affect work with AI agents (`references/agenda.md` → `## Agent-friendliness`).
- **After each round** update the draft and post a short summary: decided, assumed, still open.
- **"I don't know"** is never a blocker: record a temporary assumption with your recommended value, tagged `[risk]` (and `[client]` if only the client can settle it), and go on.
- **Simplicity, not primitivism.** The default is the simplest solution that is flexible enough to grow: the baseline in `references/agenda.md` → `## Architecture baseline`. Every extra complexity must be justified by a stated requirement; every deferred one gets an evolution trigger and the cheap step to take now.
- **Numbers are ranges with assumptions,** never invented facts. Prices carry a date and a source.
- **Web research** only where a question needs fresh facts (current versions, vendor prices and limits, competitors and analogues): standard search, and say what you are checking. Extended search only with the user's yes.
- **Token economy of this session.** Read only what you need. Large source material goes to a subagent that returns a summary. `references/templates.md` is read only at step 7.
- Always offer the best option you can see. A question the user can answer with "ok" beats an open one.

## Session commands

Tell the user about them in the opening message (in the chat language); recognize them in any wording:

- **defaults**: accept the recommended options for the rest of the current block (or, if said so, of the whole session); record them as assumptions. High-stakes questions are still asked or confirmed (`grilling.md`).
- **export**: write a client questionnaire now (client mode).
- **pause**: stop here; the draft keeps everything, and `/dpr-discovery` in the same folder resumes.

## 0. Preflight

1. **Model.** If you are not Opus (or cannot tell the effort and suspect it is low), say in one line that discovery is the phase where mistakes cost the most and suggest Opus at high effort or above. Continue on the user's choice.
2. **Draft.** If `~/.claude/dpr-discovery/<key>/draft.md` exists, show its state in two lines (blocks done, the current one, open items) and ask: continue (recommended) or start over (rename the old one to `draft-<date>.md`).
3. **Revision mode.** If the folder already has `CLAUDE.md` or `docs/discovery.md`, follow "Revision mode" below instead of a fresh run.
4. **Existing code** (a prototype): a quick sweep with the Explore agent (stack, structure, what works, what is clearly throwaway). One paragraph into the draft. No audit.
5. **Source material** named in the input: read it; large files and pages through a subagent summary.
6. **Idea brief.** If `docs/idea.md` exists (written by `/dpr-idea`), read it; never read `docs/idea-research.md`. Its settled sections (customer and problem, evidence, validation test, competitors, positioning, money model, viability, size) prefill block 1 and the analogues of block 3: state them in the opening message as understood, ask only for corrections and for what its `## For discovery` lists as open. Its size is the starting size. Its assumptions enter the draft as "from idea". Without `docs/idea.md`, the user's input is the source of truth and every step below runs as written; never ask for an idea brief or suggest `/dpr-idea` mid-session.
7. Read the profile, `~/.claude/dpr/shared/grilling.md`, `references/agenda.md` and `references/draft.md`.

## 1. Understand and size

From the input and the sources, form your understanding and a size with one line of reasons:

- **S**: days of work, one area, no significant data or integrations. Say that discovery is overkill and offer **lite mode** (recommended); a full run if the user insists. Lite mode is genuinely light: no draft file, no agenda walk, no realism estimate beyond one line, no critic, no questionnaire. At most 3 rounds, only on the stack, the conventions (languages, branches, spec-driven with tests) and the key risks; then the summary, one confirmation, and only `CLAUDE.md`; `/dpr-feature` is the next step.
- **M / L / XL**: the full flow.

Full run: create the draft (`references/draft.md`), with the raw input verbatim in its Audit.

## 2. Opening message and first round

**Opening message** (text):
- your understanding in a few sentences and the proposed size;
- comments on the user's ideas: agree, disagree, improve, with reasons; answers to their questions;
- contradictions and red flags already visible;
- the agenda: the relevant blocks from `references/agenda.md`, in order (problem and goals first), and the blocks you consider not applicable, each with a reason;
- the session commands.

**First round** (always): own project or a real client; the team and its capacity (default: solo or a small team plus AI agents; hours per week); the horizon and budget expectations, roughly; the size and the agenda. Languages: take them from the profile and state them; ask only if there is no profile.

In **client mode** the budget covers timeline and the cost of infrastructure and paid vendors; for an own project, timeline and infrastructure and services. Never estimate the cost of labour: the user agrees that with the client.

## 3. Grilling

Go block by block through the agenda. For each block, use its probes in `references/agenda.md`:

- Do not ask what the input or earlier answers already settle: state it in the summary as understood, and let the user correct it.
- Ask about everything that materially changes scope, architecture, cost, risk or the realism verdict. Decide minor points yourself and record them as assumptions.
- Follow the answers: an answer often opens new questions; go deeper where the user is unsure.
- Depth follows size and risk: a payment flow or personal data deserves more than a settings page.
- **Red flags at once.** A blocker that changes the course (an unrealistic requirement, a legal stop, a contradiction, a budget that cannot cover the plan) is named immediately, with options, not saved for the end. Everything else accumulates in the draft for the final review.
- **Costs** as soon as hosting and vendors are chosen: monthly ranges now and in a year, from current price lists, dated, with sources.
- **Block checkpoint.** At the end of each block: its summary in a few lines and the numbered "decided without asking" list (`grilling.md`), then a card: next block (recommended), go deeper, or accept defaults for what is left of the block.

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

Your judgment is bent by a long, agreeable dialogue. Start a fresh critic: the `Agent` tool, `subagent_type: "general-purpose"`, `model: "opus"`, with the prompt from `references/critic.md` and the draft's absolute path. It sees only the draft.

Merge its answer into the draft: pros and contras, 5–10 each. Add your own points; where you disagree with the critic, keep its point and add yours with the reason. Do not soften the contras: moderate, not weak.

## 6. Final review and confirmation

1. **Self-check.** Could the roadmap skill plan the project from `docs/discovery.md` and the ADRs alone, without guessing? List what it would still have to guess; settle each point (ask, or record an assumption). Make sure every `[risk]` assumption is listed under Risks. Trim to the size target (`references/agenda.md` → `## Output size`).
2. **Final summary** in the chat: goal; scope (MVP, later, non-goals); key decisions with their future ADR titles; NFR headline; realism verdict, timeline and costs; pros; contras; risk-tagged assumptions; deferred questions.
3. **File plan:** each file to be written with its sections (and, for `docs/discovery.md`, its approximate length), and the ADR titles. Lite mode: only `CLAUDE.md`.
4. Ask with `AskUserQuestion`: create the artifacts (recommended) or "there is more to discuss" (continue grilling). Write nothing without this yes.

## 7. Write the artifacts

1. Read `references/templates.md` and write, in the artifact language: `CLAUDE.md`, `docs/discovery.md`, `docs/adr/NNNN-<slug>.md` (3–7 ADRs, only for decisions that are hard to reverse).
2. Check: `CLAUDE.md` is about 100 lines or less and does not repeat the global `~/.claude/CLAUDE.md` or `docs/discovery.md`; every path it links exists; ADR numbers are sequential; the decisions in `docs/discovery.md` link to the ADRs instead of retelling them.
3. Report the files in one short list. Edits on request.
4. Delete `~/.claude/dpr-discovery/<key>/`: its content is now in the Audit of `docs/discovery.md`.
5. **Profile.** List stable preferences this session revealed that the profile lacks or contradicts (a few lines). Ask whether to add them; with no profile, offer to create it from this session. Edit only on a yes.

## 8. Handoff

1. If `~/.claude/skills/dpr-roadmap/SKILL.md` does not exist, say that the next step is the roadmap skill, still to be written, and stop.
2. Ask with `AskUserQuestion`: start `/dpr-roadmap` in a new session (recommended) or "later, myself". Lite mode: the next step is `/dpr-feature` instead. Start nothing without a yes.
3. If `mcp__ccd_session__start_session` is not loaded, load it with `ToolSearch` (`select:mcp__ccd_session__start_session`, alone in its message). Call it with `initiation: "user_asked"`, `context: "fresh"`, `use_worktree: false`, `title: "Roadmap: <project>"`, `prompt: "/dpr-roadmap"` followed by one line naming `docs/discovery.md` and `CLAUDE.md` as the input, and a one-paragraph `background` (the project and the paths discovery left; no retelling).
4. If the app refuses because this turn was not started by the user, call it again with `initiation: "own_initiative"` and tell the user to click the card. Then stop.

## Revision mode

For a pivot or an extension of a project that already went through discovery (or has its own `CLAUDE.md`).

- Say so. Read `CLAUDE.md`, the brief part of `docs/discovery.md` (stop at `## Audit`) and the ADR titles and statuses. If the project has a roadmap, read its table only.
- Find out what changes (from the input, or ask). Grill only the delta and what it touches; name the affected decisions, ADRs and roadmap items.
- The draft holds only the delta and the affected items.
- Run the critic (step 5) when the delta changes scope, architecture or the realism verdict; for a small delta skip it and say so.
- The file plan at step 6 is a per-file change summary. A changed decision gets a new ADR; the old one becomes `Superseded by NNNN`. `docs/discovery.md` is updated in place, and its Audit gets a `### Revision <date>` with the raw input and the decision trail. A `CLAUDE.md` not written by discovery keeps its content; add only the missing contract sections.
- Never edit the roadmap: list the items it may need to change.
