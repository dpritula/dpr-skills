# Artifact templates and edits

Read in the finish phase (and when a group needs a template). Artifacts are in the artifact language. Adapt to the stack; keep every file short.

## CLAUDE.md edits

Existing file: change only these, keep everything else.

- `## Conventions`: the line `- Git flow: ~/.claude/dpr/shared/git-flow.md` (branches `main`, `develop`, `feat/`, `fix/`, `chore/`, `release/`; PRs into `develop`); the line `- Spec-driven workflow: OpenSpec (openspec/, config in openspec/config.yaml)`; the commit rule if missing.
- `## Stack`: each layer with the pinned version line and the ADR link (versions as installed, not as hoped).
- `## Commands`: the one check command, the fast variant, run, test one module, format, and what each prints on success; only commands that were run.
- `## Working with AI agents`: if it has no token rules, add the list from `~/.claude/dpr/shared/token-rules.md`.
- First paragraph: replace the "next step" sentence with `Bootstrap done <date>; next step: /dpr-feature, <phase N: name | first change>.`

No `CLAUDE.md` (standalone mode): create it, about 60–100 lines; it must work for anyone who clones the project:

```markdown
# <Project>

<one line: what it is and for whom>. Bootstrap done <date>; next step: /dpr-feature.

## Conventions
- Chat language: <..> · Artifact language (code, docs, specs, commits): <..>
- Branches: main, develop; prefixes feat/, fix/, chore/, release/; PRs into develop
- Spec-driven workflow: OpenSpec (openspec/, config in openspec/config.yaml)
- Commits and pushes: <only on the user's command>

## Stack
- <layer>: <technology, version> (ADR-NNNN)

## Commands
- All checks: `<one command>` · fast: `<..>` · run: `<..>` · one module's tests: `<..>`

## Architecture rules
- <modules, layers, dependency direction, ports at external boundaries; what never to do>

## Testing
- <kinds per layer; every spec scenario has a test; tests ship with each change; quiet runs>

## Working with AI agents
- <the list from `~/.claude/dpr/shared/token-rules.md`, copied>
- <project-specific>

## Docs
- docs/adr/: accepted decisions
- openspec/specs/: requirements as specs
```

## ADR

Same form as discovery's: `docs/adr/NNNN-<slug>.md`, next free number, Status Accepted, half a page.

```markdown
# NNNN. <Decision as a title>

Status: Accepted · Date: <date>

## Context
## Decision
## Alternatives
- <option>: <why not, one line>
## Consequences
## Evolution triggers
```

A superseded ADR keeps its text; only its status line becomes `Superseded by NNNN`.

## Roadmap edits (roadmap mode)

- Overview row of phase 0: Status → `Done (<date>)`.
- `## Revisions` (create if absent): `- <date>: phase 0 done by /dpr-bootstrap; deviations: <extra / dropped / changed, one line each, or "none">. Affects later phases: <#N ... or "none">.`
- Nothing else: not card 0's text, not other phases.

## openspec/config.yaml

Check the CLI's current schema after `openspec init` (it creates the file); fill, do not replace the structure.

```yaml
schema: spec-driven
context: |
  <Project: one line.> Stack: <short>. Architecture and decisions: docs/adr/. Conventions and commands: CLAUDE.md.
  Language of artifacts: <English>. Tests: every scenario has a test; tests ship with the change.
rules:
  proposal:
    - Small change, one capability; name in the project's style (kebab-case noun phrase).
  specs:
    - Every requirement has at least one scenario; scenario names are unique and used in test names.
    - <project-specific rules>
  design:
    - Link ADRs instead of retelling them; a new hard-to-reverse decision gets an ADR.
  tasks:
    - Tests first; each task names the scenarios it covers; group tasks by the model that should do them.
```

## Baseline spec

Only when there is no skeleton change (`SKILL.md` → The flow).

`openspec/specs/<capability>/spec.md`, one small capability: the observable behaviour of the path that exists (e.g. `system-health`). Form (verify with `openspec validate --specs`):

```markdown
# <capability> Specification

## Purpose
<one sentence>

## Requirements

### Requirement: <name>
The system SHALL <behaviour>.

#### Scenario: <unique name>
- **WHEN** <action>
- **THEN** <observable result>
```

Its scenarios have matching tests in the skeleton, named after the scenario.

## .ignore and .rgignore

```
openspec/changes/archive/
```

(Claude Code's Grep and Glob do not read these; the file serves `rg` and editors. Say so in the report once.)

## .claude/settings.json

Allow only: the project's check, test, format and run commands exactly as in `CLAUDE.md` → Commands; read-only git (`git status`, `git diff`, `git log`); the OpenSpec CLI's read-only commands (`openspec list`, `openspec validate`, `openspec status`). No deny rules, no mode overrides, no hooks. Show the final list in the plan.

```json
{
  "permissions": {
    "allow": ["Bash(<check command>:*)", "Bash(git status:*)", "Bash(git diff:*)", "Bash(git log:*)", "Bash(openspec validate:*)", "Bash(openspec list:*)"]
  }
}
```

## PR template

`.github/pull_request_template.md`:

```markdown
## What and why
<one paragraph; link the OpenSpec change or roadmap phase>

## Checklist
- [ ] Spec scenarios covered by tests; the one check command is green
- [ ] ADR added or updated if a hard-to-reverse decision changed
- [ ] Docs and `CLAUDE.md` updated where behaviour or commands changed
```

## README.md

What it is and for whom (one line), quick start (clone, restore, the one command, run), project layout in five lines, where the docs live (`CLAUDE.md`, `docs/`, `openspec/`), how to contribute (branch prefixes, the check command). No retelling of discovery or ADRs.

## Final report

A short list: created (by group), ADRs, the one command and its result, negative check result, skeleton path, CI status (unverified without a remote), declined installs and other manual steps, roadmap deviations, files changed in upstream artifacts.
