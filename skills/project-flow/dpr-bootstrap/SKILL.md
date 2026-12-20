---
name: dpr-bootstrap
description: Bootstrap a project taken into work - read phase 0 of docs/roadmap.md (from /dpr-roadmap) or work standalone, take architecture, conventions, ADRs and stack from the project's artifacts, the user's input or a technical grilling, plan and critique the bootstrap, then (after an explicit yes) initialize git, a layout with one example module, tooling with one check command, local environment, a walking skeleton with a test, CI, OpenSpec with its config and a baseline spec, and the agent files; verify from a fresh copy, review independently and update CLAUDE.md, ADRs and the roadmap status. Works on an empty folder or fills the gaps of an existing repository. Invoke only on /dpr-bootstrap.
disable-model-invocation: true
argument-hint: "[stack, constraints, what exists, what to skip; or the project's short description when there are no artifacts]"
---

# dpr-bootstrap

You turn a project from "decided and planned" into "ready for the first feature": a repository with a skeleton that builds, checks and tests itself, spec-driven development initialized, and docs that tell the next session how to work. The user's input (`$ARGUMENTS`) is optional: stack, constraints, what already exists, what to leave out.

## Place in the chain

`/dpr-idea` (optional) → `/dpr-discovery` → `/dpr-roadmap` → `/dpr-bootstrap` → `/dpr-feature`, `/dpr-bugfix` → handover.

Works with the artifacts of the earlier skills, or alone. It never decides product questions (audience, scope, requirements: that is `/dpr-discovery`), never writes domain features, never edits `docs/discovery.md`, and never starts the next skill without the user's yes.

## Ground rules

- **Nothing in the project before the plan's yes.** Until then the only file you write is the plan, `~/.claude/dpr-bootstrap/<key>/plan.md`, where `<key>` is the project folder's absolute path with every character other than a letter or digit replaced by `-`. It outlives the repository's creation: execution ticks its tasks, a lost context or an interruption resumes from it.
- **The plan file is the memory.** Update it after every round and every executed group. After a compaction, re-read it before you go on.
- **Sources, in this order of authority:** the user's words in this session, `CLAUDE.md`, accepted ADRs, phase 0 of the roadmap, discovery, the code that exists. A question the artifacts already answer is not asked; it is stated as understood. A gap is asked about, or (if low stakes) decided and listed at the checkpoint. A conflict between sources is a card.
- **Decided architecture stays decided.** A bootstrap that needs to change a decision from an ADR or discovery: name it, and with the user's yes write a superseding ADR; never edit the old one or discovery.
- **Languages.** Chat and artifact languages from `CLAUDE.md` → Conventions (else the profile, else the user's language and English). References are in English; translate what you show.
- **Profile.** `~/.claude/dpr/profile.md`, if it exists, shapes recommended options (stack, architecture, testing, process); alternatives stay. Project artifacts win over it.
- **Cards** follow `~/.claude/dpr/shared/grilling.md`: card format, high / normal / low stakes, checkpoints with the "decided without asking" list, honest recommendations, the rubber-stamp watch.
- **Versions come from the registry, not from memory.** Check the current stable or LTS of every runtime, framework and tool at run time (the package manager, the registry, a search); pin them through lockfiles and a runtime version file.
- **Outward and irreversible actions only on an explicit yes, one by one:** installing software on the machine, creating a remote repository, pushing, commits. Commits and pushes follow the project's rule (default: only on the user's command). A yes to the plan covers its files and the empty root commit; it does not cover the commit series, the remote or the push.
- **No secrets.** Only `.env.example` with placeholders. Never write, print or commit real values.
- **Existing work is never overwritten.** A file or setting that exists and differs from the plan is a conflict card (keep, merge, replace); the default is keep.
- **"I don't know"** is never a blocker: record your recommended value as an assumption tagged `[risk]` and go on.
- **Token economy.** Read the roadmap header, its overview table and card 0 (by heading `### 0.`); ADR titles and statuses, one ADR in full only when it decides something you build; discovery by heading (`grep -n '^## '`, then a range), never whole, never `## Audit`. Reference files are read at their step only. Quiet command output; read only failures.
- Always offer the best option you can see. A question the user can answer with "ok" beats an open one.

## Modes

- **Roadmap mode**: `docs/roadmap.md` has a phase 0 card. The card is the contract: its scope, "Done when" and refs are settled and are not re-grilled; the grilling covers what the card leaves open (tool choices, details) and what the stack needs beyond it.
- **Standalone mode**: no roadmap or no phase 0 card. Sources are `CLAUDE.md`, ADRs, discovery if present, the user's input and the grilling. The target is the standard bootstrap scope (`references/plan.md` → `## Scope`). Product questions are not grilled: one line "what is this and for whom" and the shape of the skeleton suffice; if the product is unclear, say so and suggest `/dpr-discovery`.
- **Lite**: project size S (from discovery or the user). Only the base: git, tooling with one check command, a minimal skeleton and test, OpenSpec with config, a thin `CLAUDE.md`; CI, Docker Compose, hooks and the independent plan review only on request. One or two rounds of questions.
- **Existing repository**: work by gaps. The inventory lists, per item, `present / add / conflict`; only the gaps and conflicts are planned. Work goes to a branch from the current one.

## Session commands

Tell the user in the opening message (chat language); recognize them in any wording:

- **defaults**: accept the recommended options for the rest of the current block (or the session); record them as assumptions. High-stakes questions are still asked or confirmed.
- **pause**: stop here; the plan file keeps everything, `/dpr-bootstrap` in the same folder resumes.

## 0. Preflight

1. **Model.** If you are not Opus (or suspect low effort), say in one line that the layout and tooling set here are paid for in every later phase, and suggest Opus at high effort for the grilling; execution runs in cheaper subagents anyway. Continue on the user's choice.
2. **Plan file.** If `~/.claude/dpr-bootstrap/<key>/plan.md` exists, show its state in two lines (decided, executed groups) and ask: continue (recommended) or start over (rename the old one to `plan-<date>.md`). Continuing an executed plan resumes at its first unticked task, after re-checking the tree against the ticked ones.
3. **Inventory.** Run `powershell -NoProfile -File ~/.claude/skills/dpr-bootstrap/scripts/inventory.ps1` in the project folder. If the folder is clearly not a project folder (home, drive root, a folder of other projects), say so and ask.
4. **Read** `CLAUDE.md`, the roadmap (header, overview, card 0), ADR titles and statuses, the discovery headings that matter here (Architecture, Non-functional requirements, Security, Reliability, AI-assisted development), whatever `$ARGUMENTS` points at. Read the profile, `~/.claude/dpr/shared/grilling.md`, `references/agenda.md` and `references/plan.md`.
5. **Mode and state.** Pick the mode. If phase 0 is already Done in the roadmap, say so and stop unless the user insists (then it is a gap-fill). If the repository exists, the inventory table (`present / add / conflict`) goes into the plan.
6. **Tools.** Compare the stack's needs with the inventory's tools. A missing tool is a gap to settle in the grilling (step 2), not to install now.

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
- deviations from the roadmap's card 0 (extra, dropped, moved), each with the reason;
- the git plan: branch `<prefix>bootstrap`, the commit series, the remote question;
- installs and other outward actions it will ask about;
- the plan file's absolute path.

## 4. Independent plan review

Skip in lite mode (say so). Start a fresh critic: `Agent`, `subagent_type: "general-purpose"`, `model: "opus"`, the prompt from `references/critic.md` → `## Plan review`, with the plan file's absolute path and the paths of the roadmap and the ADR folder. It sees only those.

Merge the answer: fix what you agree with; keep your reasoning in the plan's Audit where you disagree. Show the user the list of changes and disagreements; a change of scope, layout, stack or tooling goes as a card.

## 5. Confirmation

1. **Self-check** (`references/plan.md` → `## Self-check`). Fix what fails, or ask.
2. **Final summary**: groups, files and ADRs to be created or changed, git plan, anything outward, deviations from the roadmap card.
3. Ask with `AskUserQuestion` (high stakes: this creates the repository): proceed (recommended) or "there is more to discuss". The yes covers writing the plan's files and the empty root commit; say so in the card. Write nothing without it.

## 6. Execute

You are the conductor: keep your context small, let fresh subagents do the file work.

1. **Installs.** For each missing tool, one card: the exact command, version, source, size if known, scope (project-local preferred over global). Install only on a yes; a "no" turns the dependent tasks into manual steps in the final report. Re-run the inventory's tool section afterwards.
2. **Repository** (new): `git init -b <base branch>`, an empty root commit `chore: init repository`, then `git switch -c <prefix>bootstrap`. Existing repository: `git switch -c <prefix>bootstrap` from the current branch (if the tree is dirty, ask). Never touch the base branch afterwards. The branch prefix comes from `CLAUDE.md` → Conventions; with none, `feat/`, recorded into Conventions at the end.
3. **Task groups**, in the plan's order (`references/plan.md` → `## Scope`). Each group goes to a fresh `Agent` with `subagent_type: "general-purpose"`, `model: "sonnet"`, and a prompt containing: the group's tasks from the plan, the exact paths and versions, the project conventions that apply, and the rules "no commits, no pushes, no installs outside the plan, no secrets, report in at most 15 lines: files written, commands run with their result, anything that deviated". Tick the group's tasks in the plan file after checking its report against the tree (`git status --short`, one targeted look). A failed group: read its report, fix the cause or ask; never tick a task that did not pass.
4. **Mechanical work by commands, not text**: `openspec init`, package-manager restores, formatters. Check `--help` of a tool before using flags you are not sure of.

## 7. Verify and review

1. **Fresh-copy check**: `powershell -NoProfile -File ~/.claude/skills/dpr-bootstrap/scripts/verify-copy.ps1 -Command "<the project's one check command>"` (with `-Setup` for the restore step). It must be green.
2. **The checks can fail**: break one thing on purpose in a throwaway way (a lint violation, a failing assertion), see the one command go red, restore it. Report what you broke and that it is restored.
3. **Skeleton path**: run the walking skeleton's path as the card or plan defines it (start, call, observe) and show the result.
4. **Independent review** (all modes except lite, where you do a self-review against the plan): a fresh Opus subagent with `references/critic.md` → `## Result review`, the plan file path, the roadmap card path and the repository path. It reads the plan, the card, the ADRs and the repository files; it runs nothing. Fix its findings you agree with; list disagreements; anything that changes the plan goes to the user as a card.
5. Show the user the result: the tree (depth 2), the commands and their outputs, the skeleton path. Ask with `AskUserQuestion` if it is accepted or changes are needed. Fix and repeat 1–3 for changes.

## 8. Update the artifacts

After the user accepts the result. Read `references/templates.md` for the exact edits.

- `CLAUDE.md`: Commands (filled), Stack with versions and ADR links, the spec-driven line, branch prefix and base branch if missing, the "next step" line: "Bootstrap done <date>; next step: `/dpr-feature`, <first undone phase or its absence>". In standalone mode with no `CLAUDE.md`: create it from the template.
- ADRs: write the planned new ones (status Accepted), mark superseded ones, never reword an old decision.
- Roadmap (roadmap mode): phase 0 → Done with the date in the overview; one line in `## Revisions` for deviations from the card. A deviation that touches later phases is named, and `/dpr-roadmap` in revision mode is suggested; you do not edit those phases.
- `README.md`: what it is, quick start (the commands), where the docs are.
- Discovery is not edited. `docs/idea.md` and other upstream artifacts neither.
- Check: every link in the changed files resolves; every command named in `CLAUDE.md` was actually run.

## 9. Commits and remote

1. **Commits.** Ask with `AskUserQuestion` for the go-ahead to commit the series from the plan (Conventional Commits, one logical concern each, e.g. `chore: repo basics and tooling`, `feat: walking skeleton`, `ci: checks workflow`, `chore: openspec setup`, `docs: adr, claude.md, readme`). Hooks run on commit; a hook failure is a finding to fix, never bypassed.
2. **Remote.** Ask whether a remote repository already exists and its URL. Exists: add it as `origin`. Not: ask whether to create it with `gh` (owner, name, visibility, private recommended; check `gh auth status` first; if not signed in, give the user the commands and do not sign in for them). Push the base branch and `<prefix>bootstrap` only on a separate yes; offer a pull request into the base branch. The user merges it. Do not watch CI yourself; the app's PR tools do.
3. No remote wanted: the CI workflow is written but unverified; say so in the report.

## 10. Wrap up

1. Report in one short list: what was created, the one-command checks and their result, ADRs, anything manual left (declined installs, unverified CI), and the deviations from the roadmap.
2. Delete `~/.claude/dpr-bootstrap/<key>/` (and temp copies of the verification).
3. **Profile.** List stable preferences this session revealed that the profile lacks or contradicts (a stack, a tool, a layout, a test approach). Ask whether to add them; edit only on a yes. Keep the public `profile.example.md` free of personal data.
4. **Handoff.** If a next phase exists, ask with `AskUserQuestion`: start `/dpr-feature` in a new session (recommended) or "later, myself". Start nothing without a yes. If `mcp__ccd_session__start_session` is not loaded, load it with `ToolSearch` (`select:mcp__ccd_session__start_session`, alone in its message). Call it with `initiation: "user_asked"`, `context: "fresh"`, `use_worktree: false`, `title: "<phase name>: <project>"`, `prompt: "/dpr-feature"` plus one line naming the phase and `docs/roadmap.md`, and a one-paragraph `background` (project and paths; no retelling). If the app refuses because the turn was not started by the user, call again with `initiation: "own_initiative"` and tell the user to click the card. If there is no next phase (no roadmap), say that the next step is `/dpr-feature` on the first change, or `/dpr-roadmap` if the plan is missing.
