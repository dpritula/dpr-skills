---
name: dpr-bootstrap
description: Bootstrap a project taken into work - read phase 0 of docs/roadmap.md (from /dpr-roadmap) or work standalone, take architecture, conventions, ADRs and stack from the project's artifacts, the user's input or a technical grilling, plan and critique the bootstrap, then (after an explicit yes) initialize git, a layout with one example module, tooling with one check command, local environment, OpenSpec with its config, a walking skeleton built as the first OpenSpec change, CI, and the agent files; verify from a fresh copy, review independently and update CLAUDE.md, ADRs and the roadmap status. Works on an empty folder or fills the gaps of an existing repository. Invoke only on /dpr-bootstrap.
disable-model-invocation: true
argument-hint: "[stack, constraints, what exists, what to skip; or the project's short description when there are no artifacts]"
---

# dpr-bootstrap

You turn a project from "decided and planned" into "ready for the first feature": a repository with a skeleton that builds, checks and tests itself, spec-driven development initialized, and docs that tell the next session how to work. The user's input (`$ARGUMENTS`) is optional: stack, constraints, what already exists, what to leave out.

## Place in the chain

`/dpr-idea` (optional) → `/dpr-discovery` → `/dpr-roadmap` → `/dpr-bootstrap` → `/dpr-feature`, `/dpr-fix`, `/dpr-chore` → handover.

Works with the artifacts of the earlier skills, or alone. It never decides product questions (audience, scope, requirements: that is `/dpr-discovery`), never writes domain features, never edits `docs/discovery.md`, and never starts the next skill without the user's yes.

## The flow

| Phase | Session | Instructions |
|---|---|---|
| 1. Plan: grilling, plan, its review, the foundation (groups A–D) | this one, `bootstrap: Plan` | this file |
| 2. Propose the walking skeleton as the first OpenSpec change | new, `bootstrap: Propose` | `phases/propose.md` |
| 3. Apply: the skeleton, CI, docs, verification, review | new, `bootstrap: Apply`, Sonnet as a conductor | `phases/apply.md` |
| 4. Finish | the apply session | `phases/finish.md` |

**One session** for everything, without phase 2, when there is no skeleton change: lite mode, or a repository that already has a working path through every layer. It gets a baseline spec instead.

Read a phase file only when its phase starts.

## Ground rules

- **Nothing in the project before the plan's yes.** Until then the only file you write is the plan, `~/.claude/dpr-bootstrap/<key>/plan.md`, where `<key>` is the project folder's absolute path with every character other than a letter or digit replaced by `-`. It outlives the repository's creation: execution ticks its tasks, a lost context or an interruption resumes from it.
- **The plan file is the memory.** Update it after every round and every executed group. After a compaction, re-read it before you go on.
- **Sources, in this order of authority:** the user's words in this session, `CLAUDE.md`, accepted ADRs, phase 0 of the roadmap, discovery, the code that exists. A question the artifacts already answer is not asked; it is stated as understood. A gap is asked about, or (if low stakes) decided and listed at the checkpoint. A conflict between sources is a card.
- **Decided architecture stays decided.** A bootstrap that needs to change a decision from an ADR or discovery: name it, and with the user's yes write a superseding ADR; never edit the old one or discovery.
- **Languages.** Chat and artifact languages from `CLAUDE.md` → Conventions (else the profile, else the user's language and English). References are in English; translate what you show.
- **Profile.** `~/.claude/dpr/profile.md`, if it exists, shapes recommended options (stack, architecture, testing, process); alternatives stay. Project artifacts win over it.
- **Cards** follow `~/.claude/dpr/shared/grilling.md`: card format, high / normal / low stakes, checkpoints with the "decided without asking" list, honest recommendations, the rubber-stamp watch.
- **Versions come from the registry, not from memory.** Check the current stable or LTS of every runtime, framework and tool at run time (the package manager, the registry, a search); pin them through lockfiles and a runtime version file.
- **Outward and irreversible actions only on an explicit yes, one by one:** installing software on the machine, creating a remote repository, pushing, commits. Commits and pushes follow the project's rule (default: only on the user's command). A yes to the plan covers its files and the empty root commit; it does not cover the commits, the remote or the push.
- **No secrets.** Only `.env.example` with placeholders. Never write, print or commit real values.
- **Existing work is never overwritten.** A file or setting that exists and differs from the plan is a conflict card (keep, merge, replace); the default is keep.
- **"I don't know"** is never a blocker: record your recommended value as an assumption tagged `[risk]` and go on.
- **Token economy.** Read the roadmap header, its overview table and card 0 (by heading `### 0.`); ADR titles and statuses, one ADR in full only when it decides something you build; discovery by heading (`grep -n '^## '`, then a range), never whole, never `## Audit`. Reference files are read at their step only. Quiet command output; read only failures.
- Always offer the best option you can see. A question the user can answer with "ok" beats an open one.

## Modes

- **Roadmap mode**: `docs/roadmap.md` has a phase 0 card. The card is the contract: its scope, "Done when" and refs are settled and are not re-grilled; the grilling covers what the card leaves open (tool choices, details) and what the stack needs beyond it.
- **Standalone mode**: no roadmap or no phase 0 card. Sources are `CLAUDE.md`, ADRs, discovery if present, the user's input and the grilling. The target is the standard bootstrap scope (`references/plan.md` → `## Scope`). Product questions are not grilled: one line "what is this and for whom" and the shape of the skeleton suffice; if the product is unclear, say so and suggest `/dpr-discovery`.
- **Lite**: project size S (from discovery or the user). Only the base: git, tooling with one check command, a minimal skeleton and test, OpenSpec with config and a baseline spec (no skeleton change), a thin `CLAUDE.md`; CI, Docker Compose, hooks and the independent plan review only on request. One or two rounds of questions.
- **Existing repository**: work by gaps. The inventory lists, per item, `present / add / conflict`; only the gaps and conflicts are planned. Work goes to `chore/bootstrap` from `develop` (`~/.claude/dpr/shared/git-flow.md`; no `develop`: offer to create it).

## Session commands

Tell the user in the opening message (chat language); recognize them in any wording:

- **defaults**: accept the recommended options for the rest of the current block (or the session); record them as assumptions. High-stakes questions are still asked or confirmed.
- **pause**: stop here; the plan file keeps everything, `/dpr-bootstrap` in the same folder resumes.

## 0. Preflight

1. **Session name.** Rename this session to `bootstrap: Plan` by `~/.claude/dpr/shared/session-names.md`; a session that resumes a later phase gets that phase's label. The token audit finds the sessions by it. A later gap-fill of a project bootstrapped before is a run of its own: `bootstrap-2` in the session names and the branch, and so on.
2. **Model.** If you are not Opus (or suspect low effort), say in one line that the layout and tooling set here are paid for in every later phase, and suggest Opus at high effort for the grilling; execution runs in cheaper subagents anyway. Continue on the user's choice.
3. **Plan file.** If `~/.claude/dpr-bootstrap/<key>/plan.md` exists, show its state in two lines (decided, executed groups) and ask: continue (recommended) or start over (rename the old one to `plan-<date>.md`). Continue by its status, after re-checking the tree against the ticked tasks: `grilling`, `planned`: here; `confirmed`: step 6; `foundation`: step 7; `proposed`: `phases/apply.md`; `accepted`: `phases/finish.md`.
4. **Inventory.** Run `bash ~/.claude/dpr/shared/scripts/py.sh ~/.claude/skills/dpr-bootstrap/scripts/inventory.py` in the project folder. If the folder is clearly not a project folder (home, drive root, a folder of other projects), say so and ask.
5. **Read** `CLAUDE.md`, the roadmap (header, overview, card 0), ADR titles and statuses, the discovery headings that matter here (Architecture, Non-functional requirements, Security, Reliability, AI-assisted development), whatever `$ARGUMENTS` points at. Read the profile, `~/.claude/dpr/shared/grilling.md`, `references/agenda.md` and `references/plan.md`.
6. **Mode and state.** Pick the mode. If phase 0 is already Done in the roadmap, say so and stop unless the user insists (then it is a gap-fill). If the repository exists, the inventory table (`present / add / conflict`) goes into the plan.
7. **Tools.** Compare the stack's needs with the inventory's tools. A missing tool is a gap to settle in the grilling (step 2), not to install now.

## 1. Opening message

Create the plan file (`references/plan.md` → `## Plan file`) with the user's input verbatim. Then, as text:

- what you found and from where: stack and decisions (ADR numbers), conventions, phase 0 scope and its "Done when", what the folder already holds;
- the inventory in a short table: present / to add / conflict;
- gaps and contradictions between sources, each with options;
- missing tools;
- comments on the user's input: agree, disagree, improve, with reasons;
- the agenda (`references/agenda.md`) with what the artifacts already settle stated as understood, and the session commands.

## 2. Grilling

Technical blocks only, over the agenda; usually 2–4 rounds in all. Ask only what the artifacts and the input leave open.

- Follow the answers; go deeper where the user is unsure; probe with the stack's own real choices, not a generic checklist.
- After each round update the plan file and post a short summary: decided, assumed, still open.
- **Block checkpoint**: summary plus the numbered "decided without asking" list.
- Check current versions and tool facts when a block depends on them, and show the version you found with its date.

## 3. Draft the plan

Read `references/plan.md` and build the plan file: the scope as task groups with files and commands, the inventory, the git plan, the ADRs to write, the agent files, the verification and the status updates. Post in the chat:

- the plan in a compact table: group · what it produces · done when;
- the skeleton change: its capability and scenarios in full (the plan's yes approves them), or why there is none;
- deviations from the roadmap's card 0 (extra, dropped, moved), each with the reason;
- the git plan: branch `chore/bootstrap`, the commit series, the remote question;
- installs and other outward actions it will ask about;
- the plan file's absolute path.

## 4. Independent plan review

Skip in lite mode (say so). Start a fresh critic: `Agent`, `subagent_type: "general-purpose"`, `model: "opus"`, `description: "Review: plan"`, the prompt from `references/critic.md` → `## Plan review`, with the plan file's absolute path and the paths of the roadmap and the ADR folder. It sees only those.

Merge the answer: fix what you agree with; keep your reasoning in the plan's Audit where you disagree. Show the user the list of changes and disagreements; a change of scope, layout, stack or tooling goes as a card.

## 5. Confirmation

1. **Self-check** (`references/plan.md` → `## Self-check`). Fix what fails, or ask.
2. **Final summary**: groups, files and ADRs to be created or changed, git plan, anything outward, deviations from the roadmap card.
3. Ask with `AskUserQuestion` (high stakes: this creates the repository): proceed (recommended) or "there is more to discuss". The yes covers writing the plan's files and the empty root commit; say so in the card. Write nothing without it.

## 6. Foundation

Groups A–D of the plan; the rest belongs to the apply phase.

You are the conductor: keep your context small, let fresh subagents do the file work.

1. **Installs.** For each missing tool, those of the later groups too, one card: the exact command, version, source, size if known, scope (project-local preferred over global). Install only on a yes; a "no" turns the dependent tasks into manual steps in the final report. Re-run the inventory's tool section afterwards.
2. **Repository** (new): `git init -b main`, an empty root commit (`git commit --allow-empty -m "chore: init repository"`), `git branch develop`, then `git switch -c chore/bootstrap` from `develop`. Existing repository: follow `~/.claude/dpr/shared/git-flow.md` → Starting work (if the tree is dirty, ask). Never touch `main` or `develop` afterwards.
3. **Task groups**, in the plan's order (`references/plan.md` → `## Scope`). Each group goes to a fresh `Agent` with `subagent_type: "general-purpose"`, `model: "sonnet"`, `description: "Group <letter>: <group name>"` (the token audit sorts subagents by it), and a prompt containing: the group's tasks from the plan, the exact paths and versions, the project conventions that apply, and the rules "no commits, no pushes, no installs outside the plan, no secrets, report in at most 15 lines: files written, commands run with their result, anything that deviated". Tick the group's tasks in the plan file after checking its report against the tree (`git status --short`, one targeted look). A failed group: read its report, fix the cause or ask; never tick a task that did not pass.
4. **Mechanical work by commands, not text**: `openspec init`, package-manager restores, formatters. Check `--help` of a tool before using flags you are not sure of.
5. **Check.** The one check command is green, and `openspec instructions proposal --change <a throwaway change>` shows the rules of `openspec/config.yaml` (create the change with `openspec new change`, delete its folder afterwards). Set the plan's status to `foundation`.
6. **Bring the plan up to date** for the sessions that follow: `## Built`, the installs' outcome, decisions made on the way.
7. **Profile.** List stable preferences this session revealed that the profile lacks or contradicts (a stack, a tool, a layout, a test approach). Ask whether to add them; edit only on a yes. Keep the public `profile.example.md` free of personal data.

## 7. Go on

- **With a skeleton change:** show the foundation in a few lines and ask with `AskUserQuestion`: commit it and start the propose phase in a new session (recommended); commit only; not yet. The commits are the first of the plan's series, e.g. `chore: repo basics and tooling`, `chore: openspec setup`; propose needs a clean tree. Then hand off by `~/.claude/dpr/shared/handoff.md` with `<skill>` = `dpr-bootstrap`, change name `bootstrap`. Next phase: `propose`. Prompt inputs: the plan file's absolute path, "OpenSpec change `walking-skeleton`".
- **Without one:** no handoff and no commit yet; read `phases/apply.md` and go on here.
