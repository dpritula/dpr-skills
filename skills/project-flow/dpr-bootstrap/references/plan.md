# Plan: scope, plan file, self-check

Read at step 3 (and at step 1 for the plan file format).

## Scope

The standard bootstrap. Roadmap mode: phase 0's card limits it (take only what the card and the stack need, say what you add and why). Existing repository: only gaps and conflicts. Task groups run in this order; later groups use earlier ones.

| Group | Produces | Done when |
|---|---|---|
| A. Repository basics | `.gitignore`, `.gitattributes`, `.editorconfig`, `LICENSE`, runtime version file | files exist, ignore rules cover the stack's build and secret files |
| B. Layout and tooling | folder layout, one empty example module, formatter, linter, type checker, test runner, the one check command, pre-commit hooks | one command runs format check, lint, types, tests locally; hooks run the fast part |
| C. Local environment | config layer, `.env.example`, Docker Compose (if needed), seed (if needed) | a fresh copy starts with one documented command |
| D. OpenSpec | `openspec init` result, `openspec/config.yaml` with the project's rules, `.ignore` / `.rgignore` | `openspec instructions` shows the rules (step 6 of the skill) |
| E. Walking skeleton | the thin path through every layer, as the OpenSpec change `walking-skeleton` (`phases/propose.md`); without one (`SKILL.md` → The flow), what the plan lists and a baseline spec | the path works by hand; every scenario has a test in the one command |
| F. CI | workflow running the one command, caches, service containers, PR template | the workflow runs the same command; a syntax check passes (`actionlint` or the provider's validator if available) |
| G. Agent files and docs | `.claude/settings.json`, `README.md`, `CLAUDE.md` Commands / Stack, ADRs | every command named in the docs was run; links resolve |
| H. First deploy | only when the roadmap card asks | the card's own check |

Groups A–G may be merged or split to keep each subagent's task under about a dozen files; E stays on its own, after D. Lite mode: A (without LICENSE and PR template unless asked), B (no hooks unless asked), D, E (minimal, baseline spec instead of a change), G; C and F on request.

Groups A–D are the foundation, built in the plan session; E–H belong to the apply phase.

Status updates (`phases/finish.md`) are the conductor's own work, after the user accepts the result, not a group.

## Plan file

`plan.md` in the work folder. Keep it terse; one source per fact: link the roadmap card and ADRs instead of retelling them.

```markdown
# Bootstrap plan: <project>
Mode: roadmap | standalone | lite · Existing repo: yes | no · Phase 0 card: <link or none>
Status: grilling | planned | confirmed | foundation | proposed | accepted

## Inputs
- Sources read: <files>; user input in Audit.
## Inventory
| Item | State (present / add / conflict) | Decision |
## Decisions
- <block>: <decision> (source: ADR-NNNN | card | user | assumed [risk])
## Assumptions
1. <decided without asking>
## Git
- Base branch, prefix, bootstrap branch, root commit, commit series (messages), remote: <wanted? exists? url>
## Tasks
### A. <group>
> Model: <opus|sonnet|haiku> · Effort: <low|medium|high> · Check: <quiet command that proves the group>
- [ ] <task> -> <paths> · command: <...>
## Skeleton change
- <capability, or "none: <reason>", then the baseline spec's capability or "none: main specs exist">
- Scenario "<unique name>": WHEN <..> THEN <..>
## ADRs to write
- <title>: <the decision>. Why: <context and reason>. Rejected: <alternative: why>. Costs: <consequence>
## Installs
- <tool, version, command, scope> -> <asked at execution | installed | declined: what becomes manual>
## Built
- <after the foundation: what differs from the plan, the commands that work, the example module's path>
## Verification
- one command: `<...>` · setup: `<...>` · skeleton path: <how> · negative check: <what to break>
## Roadmap deviations
- <extra / dropped / moved vs card 0, and why>
## Status updates
- CLAUDE.md: <sections>; roadmap: <rows>; README
## Audit
### Raw input
### Decision trail
### Plan review
- <critic points; where you disagree, and why>
```

## Self-check

- The plan is all the propose and apply sessions get. Reading only it and the files it links, could they write the skeleton's artifacts, build groups E–H and write the ADRs and `CLAUDE.md` without guessing? Conventions settled in the grilling stand under Decisions.
- Every item of the roadmap card's scope and "Done when" has a task, or a recorded deviation.
- Every group has its model line, chosen by `~/.claude/dpr/shared/flow/models.md` → Writing.
- Every task names its files and (for mechanical ones) its command; none says "set up X" alone.
- Nothing the plan creates is unused by a task or the one command; nothing the one command needs is missing.
- The one command is the same locally and in CI; it fails when a check fails (exit codes, no `|| true`).
- Layout follows the architecture ADR: module and layer names match it.
- The skeleton's scenarios (2–4) describe observable behaviour that later features keep, and together touch every layer. Group E holds only: artifacts, implementation, coverage check; its inner tasks live in the change's `tasks.md`.
- Versions were checked and carry a date; runtime version file and CI use the same ones.
- No secrets, no real values; `.env` ignored; `.env.example` complete.
- Outward actions (installs, remote, push, commits) are listed and not performed by any group.
- Every command to be written into `CLAUDE.md` appears in a task that runs it.
- Lite mode: nothing beyond the lite scope without a reason.
