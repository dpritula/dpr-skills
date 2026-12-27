---
name: dpr-chore
description: Run one change that is neither a feature nor a fix - infrastructure, CI/CD, dependencies, tooling, refactoring, docs and repository upkeep - from raw thoughts to a pull request. Research the current state, grill, settle what counts as done and what must stay the same, plan steps with a check and a rollback each, do the work, review, update docs and runbooks, and commit, push and open a PR on command, with a token audit. Changes live systems (servers, containers, cloud, repository settings) only step by step on the user's yes, before the PR or after its merge by the way changes reach them. A small chore stays in one session; a larger one goes to a new session. Works without git too. Invoke only on /dpr-chore.
disable-model-invocation: true
argument-hint: "[what to change and why, in any form | the name of a chore whose rollout is waiting]"
---

# dpr-chore

The user's input (`$ARGUMENTS`) describes work on what the product stands on: servers, pipelines, dependencies, tools, code structure, docs. It may be a precise task or a loose thought. The result is the new state, proven by checks, with the product behaving as before and a record of what was done.

## The flow

| Phase | Session | Instructions | Runs |
|---|---|---|---|
| 1. Plan | this one | this file | always |
| 2. Propose | new, model inherited | `phases/propose.md` | only M with OpenSpec |
| 3. Apply | S: this one; M: new, model by difficulty | `phases/apply.md` | always |
| 4. Finish | the apply session | `phases/finish.md` | always |
| 5. Rollout | after the user merged the pull request | `phases/rollout.md` | only when live steps wait for the merge |

So: **S** is one session. **M without OpenSpec** is two: plan, then apply and finish. **M with OpenSpec** is three. **L** is split into several chores first.

`phases/` and `references/` are next to this file. Read a phase file only when its phase starts. Steps shared with the other flows live in `~/.claude/dpr/shared/flow/`, named below as `flow/<file>`; read each one when its step comes.

## Ground rules

Read `flow/rules.md` now; it applies to every phase. In addition:

- **The product behaves as before.** If the work turns out to change what users or clients of the product can observe, stop and say so: that part goes to `/dpr-feature` or `/dpr-fix`, or stays out.
- **State before change.** What is there now is established by looking (files, versions, the live system), never assumed from the docs or from memory.
- **Every step has a check and a way back.** A step that cannot be undone is marked so in the plan and decided by the user as a high-stakes question.
- **Live systems by `references/live.md` only.** Read it before the first command that touches one, a reading command included. A live system is anything outside the working tree that others or the product depend on: a server, containers on a host, a cloud account, a database, DNS, settings of the repository host.
- **Secrets** are never asked for, typed, printed or committed. Name the variable and its place; the user puts the value there.
- **This phase changes nothing** outside the work folder and the new branch.

## 1. Load the conventions

`flow/rules.md` → Load the conventions.

If the input names a chore whose work folder (`flow/start.md` → Work folder) holds `rollout.md`, this is its rollout: read `phases/rollout.md` and follow it instead of the steps below.

If the input names a phase of the roadmap (its name or number), or asks for the next one, read the overview and that phase's card: its scope and "Done when" are the request. Which phase is next, whether it can start and whether it is a chore: `~/.claude/dpr/shared/handoff.md` → The next phase of a roadmap. Another skill's phase, a spike or one in progress or done: say so and stop unless the user insists.

## 2. Read the request

State in a few lines: what changes, why now, what prompted it. Find its kind; it decides what to research and what proves the result:

| Kind | Examples |
|---|---|
| Infrastructure | servers, containers, deployment, networking, environments, secrets handling, monitoring, backups |
| CI/CD | pipelines, checks, build and release automation, repository settings |
| Dependencies and runtimes | libraries, language runtimes, databases and other services, base images |
| Tooling | linters, formatters, build tools, scripts, local environment |
| Refactoring | structure of the code with the behaviour unchanged, dead code |
| Docs and repository | docs, ADRs, `CLAUDE.md`, agent files, folder layout |

Then check what this is:

- **Not a chore.** New or different product behaviour: `/dpr-feature`. Something works wrongly and the cause is unknown, a broken pipeline or server included: `/dpr-fix`, which starts from a diagnosis. The first setup of a project: `/dpr-bootstrap`. Say which and why; the user starts it. Go on here only if the user insists.
- **Several chores.** One per branch: list them, propose an order, take one. Work that must land together is one chore.
- **An incident in progress** (data at risk, an open hole, a full disk): say at once what to do right now to contain it, before any planning.

## 3. Name and branch

Derive a kebab-case name of 2–4 words from the result (`postgres-17-upgrade`, `ci-cache`, not `update-stuff`). Do not ask; the user can rename it. A roadmap change keeps its roadmap name. Then follow `flow/start.md` with the prefix `chore/`.

If the work plainly touches no file of the repository, create the work folder but no branch; create the branch when the plan shows a file to change, a runbook included.

## 4. Research the current state

Follow `flow/grill-session.md` → Research before asking, and read the section of the kind in `references/kinds.md` (only that one; two for mixed work). In addition:

- **Baseline.** Record in the work folder (`baseline.md`) the values the result will be compared with: versions, check results and their duration, sizes, running services, settings, whatever the kind names. A check that already fails is written down now, not discovered later.
- **Who depends on it:** what reads this configuration, imports this module, runs this pipeline, connects to this service.
- **Facts from outside** (current versions, breaking changes, end of support, vendor limits, prices): from the official source, looked up now, with its link. Not from memory.
- **Live state** by reading commands, following `references/live.md`. What needs an access you do not have goes to the user as an exact command to run.

## 5. Grill

Follow `flow/grill-session.md` → Opening message and Rounds. The input is often thin here: then the initiative is yours, and the opening offers what the research suggests. Topics, only those that apply:

- the aim and the trigger; the simplest change that reaches it; whether doing nothing is acceptable;
- scope: what is deliberately left as it is;
- environments touched, and in which order;
- downtime, its time window, who must know;
- data: what could be lost, where the backup is, whether a restore was ever tried;
- security: access, exposure, secrets;
- cost: new monthly spending, vendor lock-in;
- compatibility during the transition: old and new side by side, other branches in work;
- the way back, and until when it stays open.

### Settle what counts as done

The base of the plan, the checks and the review. Two short lists of checkable statements, confirmed by the user:

- **Done when** (one to five): the observable new state and how it is seen, e.g. "`docker compose ps` shows Postgres 17 healthy, and the integration tests pass against it".
- **Must stay the same**: what could break and the check that shows it did not, e.g. "the API contract tests pass unchanged", "a restore of last night's backup succeeds".

Stated clearly in the input: turn them into the lists and show them, no card. Missing or open to more than one reading: offer variants, recommended first. "It is cleaner now" is not checkable; find what would show it.

## 6. Plan and route

Read `references/routing.md` and `flow/models.md`, and settle: the size, OpenSpec or not, when the live steps run, the commits, the model and effort, and whether there are several good ways to do it.

Write the plan as numbered steps in the order they run:

```markdown
### <N>. <action> [repo | live: <target>] [irreversible]
- Do: <files and what changes in them, or the exact commands>
- Check: <command and the expected output>
- Back: <how to undo, or "irreversible: <what protects us>">
- Live only: downtime <none | how long>, backup <what, where, how it is verified>, runs <before the PR | after the merge>
```

A step is the smallest unit that leaves everything working. Prefer steps that keep the old way alive until the new one is proven (add the new, switch, remove the old).

## 7. Decide with the user

Post, on one screen: the aim; the current state in a few lines; Done when and Must stay the same; the steps with their checks and ways back, live and irreversible ones marked; docs, ADRs and runbooks to update; what stays out; the size, the route and the model with one-line reasons; the "decided without asking" list.

Then one round of cards (`grilling.md`), only those that apply:

- **An irreversible step or a real risk to data or availability:** high stakes, first, with the consequences and the alternative.
- **The way to do it,** when two or more are genuinely good: what each changes, risk, cost, what it leaves behind. One clearly best way: no card, name it and why.
- **OpenSpec:** only when `references/routing.md` points to it.
- **Go-ahead:** start (recommended), adjust, or stop with the plan only.

The go-ahead covers the repository steps. It does not cover live steps: each of those gets its own yes when it runs.

**Size L.** Propose a split into chores that each leave the system working, with names, scope and order, and continue here with the first. Record the rest where the user chooses: the roadmap, the issue tracker, or only this chat.

## 8. Hand over

- **S:** no brief, but the plan with live steps goes to `plan.md` in the work folder. Go on with `phases/apply.md` here.
- **M:** write the brief, check it, then hand off by `~/.claude/dpr/shared/handoff.md` with `<skill>` = `dpr-chore`; the go-ahead of step 7 is the yes.
  - With OpenSpec: next phase `propose`.
  - Without: next phase `apply`; its model and effort, chosen by `flow/models.md`, stand in the brief's header line.
  - Prompt inputs: the brief's absolute path.

### The brief

`flow/brief.md` gives its form, the common sections and the self-check: could someone who reads only the brief and its Context carry out the plan without repeating the research? Header line and own sections:

```markdown
Branch: <chore/name (from develop @ hash) | in place, backup at path | none, live only> · Kind: <kind> · Size: <S|M> · OpenSpec: <yes|no: reason> · Work: <model>, <effort> · Commits: <one | series> · Issue: <#n | none>

## Goal
<why, what prompted it, what is better afterwards: 2–4 sentences>

## Current state
- <fact, and how it was seen>; baseline in `<work folder>/baseline.md`

## Done when
Source: <stated in the input | confirmed by the user>
- <checkable statement>

## Must stay the same
- <what> — <the check that shows it>

## Approach
<the chosen way and why; ways rejected, one line each>

## Plan
<the steps of step 6>
```
