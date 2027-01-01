![Grown, not Guessed: a mechanical plant growing out of an opened seed](docs/assets/readme-header.jpg)

# Grown, not Guessed

`dpr-skills` is a software factory made of Claude Code skills: it takes a project from a raw idea to production and brings back what the live product says, for a solo developer or a small team working with AI agents.

Status: early. In daily use by the author; the table below says how far each skill has been tried on a real project. Built and tested with the Claude Code desktop app on Windows.

## Intent

AI agents write code fast, but on a project of any size they fail in predictable ways: they guess where requirements are vague, lose the thread in long sessions, praise their own work, let docs drift away from the code, and burn tokens re-reading context. These skills are a process built against those failures, while keeping the developer in charge of every decision that matters.

In short: clarity before code, one owner per question, evidence over plausibility, ceremony in proportion, and the user decides. When these conflict, quality comes first, then the user's attention, then tokens, then speed. The principles, the method and what each station owns are in [docs/principles.md](docs/principles.md); known gaps and plans are in [docs/backlog.md](docs/backlog.md).

## The project flow (`skills/project-flow/`)

```
/dpr-idea  →  /dpr-discovery  →  /dpr-roadmap  →  /dpr-bootstrap  →  /dpr-feature, /dpr-fix, /dpr-chore
 what to build   idea → requirements    plan          repo and tools       one change at a time

                                                       →  /dpr-release  →  back to /dpr-roadmap
                                                          a version in production, watched

/dpr-hunch, optional, instead of /dpr-idea when there is one thought to check: is there anything in it
/dpr-prototype, optional, before the roadmap: how the product looks, reads and feels
/dpr-spike, at any point: one question answered with evidence
/dpr-explain, at any point: a page that explains the project
```

| Skill | Status | In one line |
|---|---|---|
| `/dpr-hunch` | new, untried | Optional: one raw thought developed and checked against free sources; a verdict: take, not proven or reject. |
| `/dpr-idea` | new, untried | Optional: finds an idea worth building, with market evidence and go-to-market; economics for commercial projects. |
| `/dpr-discovery` | used once | From a raw idea to requirements, first decisions and a `CLAUDE.md`. |
| `/dpr-prototype` | new, untried | Optional, between discovery and roadmap: three directions for the look, texts and tone, simple prototypes, and design rules the features follow. |
| `/dpr-roadmap` | used once | From `docs/discovery.md` to milestones of small, checkable phases, each with the skill that does it. |
| `/dpr-bootstrap` | used once, reworked since | Repository, tooling, walking skeleton, CI and OpenSpec setup; phase 0 of the roadmap or standalone. |
| `/dpr-feature` | in use | One feature from grilling to pull request. |
| `/dpr-fix` | in use | One bug from a raw report to pull request, with a proven cause and a regression test. |
| `/dpr-chore` | new, untried | One change that is neither: infrastructure, CI, dependencies, tooling, refactoring, docs; live systems step by step. |
| `/dpr-spike` | new, untried | One question that blocks a decision, answered with evidence: research, the smallest experiment, a verdict. |
| `/dpr-retro` | new, untried | Reviews the skills themselves: findings of real projects become changes with a measure, and earlier changes are checked against theirs. |
| `/dpr-explain` | new, untried | How the project is built and why: one HTML page for a developer who has never seen it, checked against the code. |
| `/dpr-release` | new, untried | One version from readiness to production, watched over an agreed window, with a rehearsed way back and signals for the roadmap. |

Each skill is started by its slash command only; none starts the next one without the user's yes.

### `/dpr-hunch`

Optional, before discovery: is there anything in this one thought, and what is its strongest form? Lighter than `/dpr-idea`: no founder block, no long-list, no economics and no income threshold. It fits ideas that live on people's interest as well as those that solve a pain.

- **Input:** one thought, from a phrase to a long description. Without one there is nothing to check: that is `/dpr-idea`.
- **Course:** a short grilling; a quick scouting; the thought and 2–4 stronger variants, of which the user picks one or stops here; a deep search by up to four parallel subagents; a second grilling on what only the user can settle.
- **Bar:** one proven pillar of three: *money* (people already pay), *need* (what exists fails them) or *interest* (they give it their time). Proven means two independent signals of different kinds, a fresh one among them; for interest, at least one is about a similar product, not just the subject.
- **Sources:** free ones only: search demand, communities, stores and reviews, open source, social networks, ad libraries, prices, past attempts. The user may sign in to some of them in the built-in browser, or skip that; what could not be read is named, and never counts as "nobody needs it".
- **Verdict:** take, not proven (with the exact gap and one cheap test) or reject (with sources, what could change it and the nearest living variant). A fresh Opus subagent tries to overturn it in both directions.
- **Output:** a summary in the chat; only after an explicit yes, `docs/idea.md` and `docs/idea-research.md` in a project folder, in the form discovery reads. A rejected idea leaves a short note only if the user wants one.

### `/dpr-idea`

Optional, before discovery: what to build and why someone needs it. The project type (commercial, client work, public non-commercial, or internal, personal and learning) decides how much demand is researched; what follows is the full, commercial run. Discovery then decides how to build it. Both skills work alone: discovery uses the idea brief only when it finds `docs/idea.md` in its folder, and otherwise runs from the user's input.

- **Input:** a ready idea, a domain, a few thoughts or nothing.
- **Grilling** on the founder's constraints (capacity and the project sizes it allows, horizon, budget, skills, markets and payment rails, hard no) and, unless an idea is given, on the domain and the founder's unfair advantage.
- **Pain search:** scouts look for acute, unserved pains in reviews of paid products, wishlists and request boards, communities and paid manual work, mainly in English plus a scout for local-language sites. The user picks pains from a scored map, and each is verified against a demand bar: three independent sources, a money signal, freshness, and a reason why it is still unsolved.
- **Funnel:** a long-list of 10–15 candidates (about 70% what the market asks for, 30% the skill's own ideas grown from the same pains and checked), marked by the user; a weighted scorecard with kill-gates; a shortlist of up to three researched by parallel subagents; the user picks one. A user's own idea is compared with up to two adjacent variants.
- **Deep dive** on the chosen idea: a domain primer for a non-expert, demand evidence, competitors, positioning, pricing and a payment path, bottom-up economics in three scenarios against a $500/month net threshold (market size as context only), go-to-market with a validation test and a 90-day plan.
- **Independent review:** a fresh Opus subagent writes a pre-mortem, pros and contras and cheap tests for the weak points.
- **Output, only after an explicit yes:** a new project folder the skill proposes (root and naming format from the profile; an English name that says what the product is), with `docs/idea.md` (the brief discovery reads) and `docs/idea-research.md` (sources, calculations, rejected ideas). Weak evidence leads to the validation test before discovery.

### `/dpr-discovery`

The start of an M/L/XL project: a discovery session like the one between a developer's and a client's representatives.

- **Input:** raw, unstructured thoughts about the idea; optionally files or links, or the brief `docs/idea.md` from `/dpr-hunch` or `/dpr-idea`, which settles the problem, demand and analogues. The client is the user, or a real client whose answers the user relays.
- **Grilling** over an agenda picked from a checklist of 14 blocks: the project type, problem and goals, demand as far as the type asks, users and domain, scope and analogues, UI/UX and platforms, data, architecture and stack, integrations, load, security (a lite threat model), reliability and operations, costs, the AI-assisted development process and its token economy, LLM use in the product, and an edge-case sweep. Blockers are named at once; an "I don't know" becomes an assumption flagged as a risk.
- **Demand:** no market research; the assumption the project stands on, its cheapest test and the threshold. If the user wants real evidence, `/dpr-idea` (commercial) or `/dpr-hunch` (any other type) is offered once, unless the brief already holds the result of such a search.
- **Realism:** a verdict on feasibility, for a commercial project on demand too, a size, a timeline range for the declared team, complexity drivers and what to cut, monthly costs of infrastructure and vendors (dated, with sources; never the cost of labour).
- **Independent review:** a fresh Opus subagent reads only the draft and writes the pros and contras (5–10 each); the session adds its own view and marks disagreements.
- **Output, only after an explicit yes at the very end:** `CLAUDE.md` (conventions the later skills read, stack, architecture and product rules), `docs/discovery.md` (the brief for the roadmap, with an audit trail of where each decision came from) and 3–7 ADRs for the decisions that are hard to reverse.
- **Modes:** a client questionnaire export and answer import; a lite mode for small projects (a few rounds, `CLAUDE.md` only); a revision mode for a pivot (only the delta is grilled; changed decisions supersede old ADRs).
- **Resilience:** a working draft outside the project survives context compaction and lets an interrupted session resume.

### `/dpr-prototype`

How does the product look, read and feel? Optional, usually between discovery and roadmap, or right after the idea. For anything people look at or read, a bot or a command-line tool included.

- **A question first:** what the prototype has to clear up. The work may stop at any step once it is answered.
- **Several directions, then a choice, then polish:** 5–6 ideas as text, three of them as versions of one key screen with real texts, built apart so they do not grow alike; you choose one or a mix; then 3–5 linked screens with their empty, loading, error and other states.
- **An existing design** (Google Stitch, Figma, screenshots) skips the directions: its rules are read off, checked and completed. A light path serves small tools and ready UI kits.
- **Checks:** a script computes the contrast and finds outside resources, broken links and stray colours; a fresh Opus critic goes through the screens.
- **Output, only after an explicit yes:** `docs/design.md` (checkable rules, wording, values, components, questions for discovery, rejected directions) and `docs/prototype/` (a snapshot of the chosen screens). `/dpr-feature` follows and checks the rules when the file exists. The prototype's code never goes into the product.
- **Not covered:** the product's name, and a judgment of demand; it can prepare the page a planned test needs.

### `/dpr-roadmap`

The plan of work after discovery: milestones made of small phases, each phase one change for the skill it names.

- **Input:** `docs/discovery.md` (up to its Audit), the ADRs and `CLAUDE.md`; optionally the user's priorities and deadlines. Without discovery it recommends running it, or plans from the project's docs and code with the gaps flagged as risks.
- **Planning grilling first,** before any phase is sketched: deadlines and release points, MVP priority and the cut line, risks and spikes, who accepts phases and how.
- **Ordering, balanced:** a validation gate (M0) when discovery planned a demand test, then phase 0 (the bootstrap scope for `/dpr-bootstrap`), risky unknowns early as small spikes, the core value scenario end-to-end as early as possible in vertical slices, the rest by value and dependency.
- **Phases:** each names its skill: `/dpr-feature`, `/dpr-chore` or `/dpr-spike`. Effort in days, usually up to 5; one capability each; a stable number and a kebab-case name that becomes the change name. Each ends in a checkable result: a user scenario, or a technical check for core work a user cannot see yet. A phase with no checkable result is kept only with the user's approval, after alternatives.
- **Draft, then grilling of the draft** milestone by milestone; a timeline per milestone checked against discovery's range; every MVP item, risk and deferred question mapped to the phase that settles it.
- **Independent review:** a fresh Opus subagent checks coverage, order, skills, efforts, checkability, phase 0 and the timeline.
- **Output, only after an explicit yes:** `docs/roadmap.md` (an overview table with statuses, a Definition of done, a card per phase: goal, scope, "Done when", refs, what it settles, why here; Later milestones in one line each) and one line of `CLAUDE.md` pointing to the next step.
- **Revision mode:** after a discovery revision, at a milestone boundary or on request; done rows and numbers never change.

### `/dpr-bootstrap`

Turns a decided and planned project into one ready for its first feature. Works from phase 0 of `docs/roadmap.md`, or alone.

- **Input:** phase 0's card, `CLAUDE.md`, ADRs and discovery where they exist; the user's input; otherwise a technical grilling. Architecture, conventions, stack and ADRs are found in the artifacts, taken from the input or settled in the grilling; product questions are never grilled.
- **Modes:** roadmap (the card is the contract), standalone, lite for size S, and gap-filling for an existing repository (an inventory of present / add / conflict; nothing is overwritten).
- **Grilling** over technical blocks: stack and current versions, layout and the architecture's dependency direction, tooling and the one check command, test wiring, local environment and secrets, the walking skeleton, CI, OpenSpec config, git and licence, docs and agent files, a cross-platform sweep.
- **Plan first, then a fresh Opus critic** reads only the plan, the roadmap card and the ADRs. The plan lives outside the project until the user's yes, so an interrupted run resumes.
- **Sessions:** `bootstrap: Plan` (grilling, plan, and the foundation: repository, tooling, local environment, OpenSpec) → `bootstrap: Propose` (the walking skeleton's artifacts) → `bootstrap: Apply` (the skeleton, CI, docs, checks, finish). Lite mode and a repository that already has a working path stay in one session. Task groups run in fresh subagents; installs, commits, remote creation and pushes each need a separate yes; the branch is `chore/bootstrap`, in a new repository from an empty root commit.
- **The walking skeleton is the first OpenSpec change:** its scenarios are approved with the plan, tests come first, and it is archived at the end. This tries the project's spec rules before the first feature, leaves the first main spec and an example change, and keeps the bootstrap plan in the archive. Repository, tooling and CI stay outside OpenSpec: they have no behaviour to specify. Lite mode and a repository that already has such a path get a baseline spec instead.
- **Verification:** the one command runs in a fresh copy of the tree, a deliberately broken check must turn it red, the skeleton path is shown, and a fresh Opus subagent reviews the result against the plan and the card; the user picks the findings to fix.
- **Output:** a repository with OpenSpec initialized (`openspec/config.yaml` carries the project's rules), tooling, a skeleton with its spec, tests and archived change, CI, a PR template, `.claude/settings.json` and `.ignore`; `CLAUDE.md` Commands and Stack, ADRs, `README.md` and the roadmap status brought up to date; a commit series only on the user's command; a token audit by phase, added to the pull request if there is one.

### `/dpr-feature`

One feature, from grilling to pull request, in three sessions:

| Phase | Session | Ends with |
|---|---|---|
| 1. Grill | the strongest model | a branch from a fresh base and a compact brief that settles scope, behaviour and edge cases |
| 2. Propose | the strongest model | OpenSpec artifacts (proposal, specs, design, tasks) reviewed once by the user and committed |
| 3. Apply | Sonnet as a conductor | task groups implemented by fresh subagents on the model each group needs, tests first; a fresh Opus review; the user checks the result |
| 4. Finish | the apply session | the change archived, commit, push and pull request on the user's command, then a token and cost audit with insights on what was efficient and what was overhead |

- **Sizes:** S (one module, up to about 1000 changed lines, no migration or new external contract) takes a light path in one session with three stops: the plan, the artifacts, the result (a mini-spec without a design doc, implementation and tests in place, a short review); M runs the full flow; L is split into several S or M changes first.
- **Measured:** a script reports the cost of each change by phase, model and subagent, and where it went (cache writes, reads, output, rebuilds, finished sessions woken by notes), and records it in a local log with the version of the skills.

### `/dpr-fix`

One bug, from a raw report to a pull request. Ceremony follows the size of the fix and the state of the spec:

| Case | Sessions |
|---|---|
| S, the default: clear cause, no risky change | one session for everything, with a mini-spec where the spec is wrong or silent |
| M, the spec is already right | diagnose → fix and finish |
| M, the spec is wrong or silent (OpenSpec) | diagnose → propose → fix and finish |
| L: the cause is the design | a stopgap here if a safe one exists; the redesign goes to `/dpr-feature` with the diagnosis |

- **Input:** a description, steps, screenshots, video or an issue link, in any order and detail. Gaps are closed by a grilling with likely answers as options; a complete report gets no questions.
- **Expected behaviour first:** what the user states is the base of the fix. If it is missing or unclear, the skill analyses what "correct" could mean and offers variants to confirm; no fix starts before the acceptance criteria are settled.
- **Diagnosis before any edit:** reproduction on a fresh `develop` by the cheapest means (a failing test, a script, the built-in browser), then a root cause proven by evidence. A bug that cannot be reproduced goes to the user with the hypotheses and their evidence.
- **Decided with the user:** the expected behaviour when the report leaves it open, the fix variant when several are equally good, OpenSpec or not, and the go-ahead.
- **The model follows the difficulty of the fix,** not the area: Haiku or Sonnet when the cause is clear, Opus where the fix itself is hard. Sensitive areas get a stronger review.
- **Fix:** regression test first, the smallest change at the cause, the same mistake fixed where it repeats, a fresh reviewer, the user's check.
- **Finish:** specs, docs, ADRs and the roadmap updated only where the fix made them untrue; commit, push and pull request on the user's command; the token audit.
- **Without git:** works in place with a backup of every changed file, if the user agrees.
- **Urgent, in production:** a `hotfix/` branch from `main`, so that nothing unfinished in `develop` is released with it; `/dpr-release` then takes it by its short path.

### `/dpr-chore`

One change to what the product stands on, with the product behaving as before: infrastructure, CI/CD, dependencies and runtimes, tooling, refactoring, docs and repository upkeep.

| Case | Sessions |
|---|---|
| S: one obvious way, easy to undo | one session for everything |
| M: a major version, several environments, downtime, a migration | plan → apply and finish |
| M that makes a spec untrue or adds a requirement (OpenSpec) | plan → propose → apply and finish |
| L: several results | split into S and M chores |

- **Current state first:** established by looking at the files and the live system, never assumed; a baseline is recorded to compare the result with. Versions and breaking changes come from official sources.
- **Done when, and must stay the same:** two short lists of checkable statements, confirmed by the user, take the place of a feature's scenarios.
- **Every step has a check and a way back.** Irreversible steps are marked and decided by the user. A refactoring of untested code starts with tests that record its behaviour.
- **Live systems** (servers, containers, cloud, repository settings): reading is free, each change needs its own yes after its commands, effect, backup and way back are shown. A failed check stops the work instead of starting a repair. Subagents never touch a live system.
- **Order by the way of delivery:** what a system gets from the repository is rolled out after the merge (`/dpr-chore <name>` again); what is changed by hand is applied and proven before the pull request.
- **Finish:** docs, ADRs, and a runbook for a procedure that will be repeated; one-off live steps are recorded in the pull request; the token audit.

### `/dpr-spike`

An answer to one question that talk cannot settle, with its evidence. At any point: a spike phase of the roadmap, a question raised by a discovery, a feature, a fix or a chore, or one of your own.

- **Kinds:** capability (can this API do it), choice (which library), limit (does it hold under the load), quality (is the model or the way of making content good enough), cost.
- **Criterion and limit first:** what means yes, what means no, and how many options, attempts and how much money, written down before the research. If every answer leads to the same action, there is no spike.
- **Research, then the smallest experiment** on the riskiest claim. What it installs, calls and pays is listed and approved beforehand. Live systems of the project and real people's data stay out. An answer found in a primary source takes a light path without an experiment.
- **Verdict:** yes, no or not proven, with the confidence and its reason; a fresh Opus critic when the decision is hard to reverse.
- **Output:** `docs/spikes/<date>-<name>.md`, readable from its first screen, with all that is needed to repeat the check. Product code never changes.
- **Afterwards:** a "no" holds back the roadmap phases that rested on it until `/dpr-roadmap` revises the plan; an ADR is written on your yes.
- **Place:** its own branch `chore/spike-<name>` and pull request, or, for work that waits, the branch and the pull request of that work.

### `/dpr-release`

Is this version ready, how does it reach its users, and is it healthy there? After merged changes, the first time as soon as there is somewhere to release to.

- **Setup, once:** eight questions about the way of delivery, the gates, the observation window and the thresholds for a rollback, written into `docs/release.md` so that any session can release from it. What is missing goes to `/dpr-chore`.
- **Readiness:** what changed, what is risky, and a list of gates closed by evidence. A risk can be accepted in writing, except for three: the artifact is the one that was checked, the data has a verified backup, the way back is known or its absence is named.
- **Rollout:** version and notes in a `release/` branch, a pull request into `main` that you merge, then a tag, the build checked once more, and the live steps, each with its own yes and its own check.
- **Observation:** a release is closed after its window, not after its deploy. A crossed threshold leads to the way back first and to the cause afterwards.
- **Record:** `docs/releases.md` holds the outcome of each version and its signals: the success criterion, errors, costs. `/dpr-roadmap` takes them into the plan.
- **Ways of delivery:** a server with containers is described; for others the same questions are answered from the official docs during the setup.
- **Light path:** a static site or a personal tool gets a short list and one check. The back-merge of `main` into `develop` stays yours.

### `/dpr-explain`

How is the project built, and why that way? One HTML page that works without a network, for a developer who has never seen the project: after a milestone, before handing the project over, after a long break. It works on any project, also one made without these skills, and changes nothing in it.

- **Modes:** the whole project, one topic, or an update that rewrites only the sections whose files changed.
- **Depth chosen after a free count:** a script counts modules and lines, then you choose between every module, the main scenarios or an overview, and see the size of each.
- **Folded page:** every block opens folded, with its title and a one-sentence summary, so the heads alone explain the system in a minute. Search, links to blocks, light and dark theme, and a print view that unfolds everything.
- **The code is the source;** ADRs, specs and history give the reasons. A reason nobody recorded is named as missing, not guessed.
- **Checked twice:** a script confirms that every file, name and command exists and takes the code fragments from the files itself; then a fresh agent that sees only the page answers questions written before the text.
- **Output:** `.dpr/explain/`, outside git: the page, its sections, and a list of places where documents and code disagree, each with the skill that settles it. Nothing is published. Accounts, keys and the change of owner are not covered.

### `/dpr-retro`

What must change in the factory itself, and did the last change help? Run in a clone of this repository, after a milestone or when a flow says that ten entries wait.

- **Input:** the journals of findings of one or more projects (`.dpr/journal.md`); later runs remember them. It takes only entries it has not seen, and never writes to a journal.
- **Sorting:** the cause is in the skills, in the project's own rules, or an accident. A change needs a repeat or one serious case; a single case waits for a second one.
- **Proposals** on cards: the fact, the place, the change, its risk, and a measure of its own: the finding does not come back, or a number of the token log stays under a target.
- **Earlier changes** get an answer: helped, failed (then a rollback is proposed), or too early to say.
- **Output:** new items in [docs/backlog.md](docs/backlog.md), without project names. It never edits a skill. Decisions stay on your machine, in `~/.claude/dpr/retro.jsonl`.

## Shared rules (`shared/`)

- `flow/`: the steps `/dpr-feature`, `/dpr-fix` and `/dpr-chore` have in common (`/dpr-bootstrap` uses some of them), one file per step, read when the step comes; the skills keep only what is their own:
  - `rules.md`: ground rules and loading the project's conventions; `start.md`: name, branch, and the work folder of a change (`.git/dpr/<name>/`);
  - `grill-session.md`: research, when to offer a spike, and the course of a grilling; `brief.md`: the form of the brief and its self-check, and the plan file of an S change;
  - `propose.md` and `mini-spec.md`: OpenSpec artifacts, in full and for an S change;
  - `models.md`: which model writes and which reviews; `implement.md`: this session, a subagent or a subagent per task group;
  - `review.md`: the independent review and the user's check; `finish.md`: archive, docs, commit, pull request, audit.
- `plan/`: what `/dpr-hunch`, `/dpr-idea`, `/dpr-discovery`, `/dpr-prototype`, `/dpr-roadmap` and `/dpr-bootstrap` have in common:
  - `rules.md`: ground rules, the draft and its work folder (`~/.claude/dpr/work/<project>/<skill>/`), session commands, the start of a session and the course of its rounds;
  - `critic.md`: starting the independent critic and settling its answer; `confirm.md`: the final yes, the steps after writing, the profile update;
  - `project-folder.md`: where `/dpr-hunch` and `/dpr-idea` put a new project, and the way on to discovery.
- `research/`: how `/dpr-hunch` and `/dpr-idea` start research subagents and the rules every one gets (`subagents.md`); the source groups and what does not count as evidence (`sources.md`).
- `demand.md`: the project types, what each has to prove about demand, and the one form of the Demand block that `/dpr-hunch`, `/dpr-idea`, `/dpr-discovery` and `/dpr-roadmap` hand over.
- `templates/`: the forms of files that more than one skill writes into a project: `claude-md.md` (the project's `CLAUDE.md`), `adr.md` and `idea.md` (the common sections of `docs/idea.md`).
- `live.md`: how `/dpr-chore` and `/dpr-release` touch live systems: reading is free, a change is one step with a backup, a yes, a check and a way back.
- `architecture.md`: the default architecture; `edge-cases.md`: what every plan and feature is checked against.
- `grilling.md`: card discipline for every grilling. High-stakes questions are marked and asked with their consequences, at most two per round; low-stakes points are decided and listed at checkpoints for a quick review; recommendations admit low confidence; a streak of accepted defaults triggers one warning before the next expensive decision.
- `handoff.md`: the only place that says how a session is started, for the next phase of a change and for the next skill of the chain, and the current model ids.
- `session-names.md`: one title rule for every session of a change: `<name>: Feature`, `<name>: Fix`, `<name>: Chore`, `<name>: Spike`, `<name>: Explain`, `release-<version>: Release` or `bootstrap: Plan` first, then the later phases (`<name>: Propose`, `<name>: Apply` and so on).
- `token-rules.md`: how sessions read and run things sparingly; the skills follow it, and new projects get it in their `CLAUDE.md`.
- `token-audit.md` with `scripts/token_audit.py`: the cost of a feature, a fix, a chore, a spike, a page of `/dpr-explain`, a release or a bootstrap by phase and model, insights, and one line per change in the local log `~/.claude/dpr/token-log.jsonl`, with four quality counters: review findings, the user's remarks, questions after the grilling, later fixes of the same change. `scripts/journal.py` writes what a run showed about the skills themselves, and the user's remarks about them as they are made, to `.dpr/journal.md` of the project, outside git.
- `git-flow.md`: fixed branch model for every dpr project: `main`, `develop`, `feat/`, `fix/`, `chore/`, `release/`, `hotfix/`; all work in its own branch, pull requests into `develop`, only those of `release/` and `hotfix/` into `main`; merging and the back-merge are the user's; what to do when a branch cannot be created, including projects without git.

## Profile

`~/.claude/dpr/profile.md` holds the user's standing preferences: team, process, languages, departures from the default architecture, stacks, how estimates are made. The skills use it to pick their recommended options; the alternatives always stay, and a project's own `CLAUDE.md` and ADRs win over it. `profile.example.md` is an example.

## Layout

```
skills/<group>/<name>/  one folder per skill (SKILL.md plus its references, phases, scripts), grouped:
  project-flow/         the project flow above
shared/                 rules and scripts shared by several skills
agents/                 subagent types the skills start (`dpr-worker`: file, search and shell tools only, so its context starts small)
docs/                   principles of the factory and the backlog
scripts/lint.py         checks the skills; run before each commit
profile.example.md      an example of the user's preferences file
scripts/test_scripts.py tests of the installer and the scripts
install.py              installs and updates: a copy of develop, linked into ~/.claude
```

## Install

```
python install.py
```

On macOS and Linux: `python3 install.py`. It clones `develop` into `~/.claude/dpr/repo` and links that copy into `~/.claude` (directory junctions on Windows, no admin rights needed; symlinks elsewhere):

- `~/.claude/skills/<name>` → `skills/<group>/<name>` for every skill (Claude Code's skills folder is flat, so skill names must be unique across groups; the script stops on a duplicate);
- `~/.claude/dpr/shared` → `shared`;
- `~/.claude/agents/dpr` → `agents`.

The copy keeps your work on the skills apart from the sessions that use them. **To update, run the same command again**, from any branch: it brings the copy to the current `develop`. Then start a new Claude Code session.

To try a branch before it is merged, run `python install.py --here`: the links point to this folder, and every edit takes effect at once in all sessions. `python install.py` goes back to the copy.

Optional: copy `profile.example.md` to `~/.claude/dpr/profile.md` and adjust it.

## Checking the skills

```
bash shared/scripts/py.sh scripts/lint.py
bash shared/scripts/py.sh scripts/test_scripts.py
```

The second runs the tests of the scripts; GitHub Actions runs both on Windows, macOS and Linux. The first finds broken paths and sections, personal data, paragraphs repeated between skills, a `SKILL.md` that is too long, a skill missing from the table above, and a profile example that lags behind the real profile. Words that must never appear here, such as names of private projects and clients, go one per line into `~/.claude/dpr/denylist.txt`, outside the repository. Known repeats are listed in `scripts/lint_exceptions.txt`.

## Requirements

- Windows, macOS or Linux, with git.
- Claude Code, preferably the desktop app: the skills use `AskUserQuestion` cards and start follow-up sessions with `start_session`.
- The OpenSpec CLI and its Claude Code skills `openspec-propose` and `openspec-sync-specs`, for `/dpr-feature`, and for `/dpr-fix` and `/dpr-chore` when they change a spec. `openspec init --tools claude` in the project adds the skills; `/dpr-bootstrap` runs it for you.
- Bash (Git Bash on Windows) for the small check scripts in `shared/scripts/`, and Python 3.8 or newer for the rest; `shared/scripts/py.sh` finds it under any of its names.
- Optional: `ffmpeg`, so `/dpr-fix` can read a video of a bug.

## License

[MIT](LICENSE)
