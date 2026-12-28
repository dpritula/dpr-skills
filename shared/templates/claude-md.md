# Template: the project's CLAUDE.md

Shared by `/dpr-discovery` and `/dpr-bootstrap` (installed at `~/.claude/dpr/shared/templates/claude-md.md`). Read when the file is written or completed.

- About 100 lines or less, in the artifact language. Every session reads it, and the dpr skills take the conventions from it.
- **It must work for anyone who clones the project.** It never names a path under `~/.claude`: a rule that lives there is written out in the file itself. Check: `grep -nF "~/.claude" CLAUDE.md` finds nothing.
- One source per fact: link to `docs/discovery.md` and the ADRs, do not retell them. The table below decides which lines stay; a section with nothing to say is left out.
- `## Working with AI agents` starts with the list of `~/.claude/dpr/shared/token-rules.md`, copied, without its introduction.

What depends on the writer:

| Part | `/dpr-discovery` | `/dpr-discovery`, lite | `/dpr-bootstrap`, no `CLAUDE.md` yet |
|---|---|---|---|
| Status in the first paragraph | `Discovery done <date>; next step: roadmap.` | `Size: S (lite). Discovery done <date>; next step: bootstrap.` | `Bootstrap done <date>; next step: /dpr-feature.` |
| `## Scope` | no | yes: this file is all the next sessions get | no |
| Roadmap line | yes | no | only if the file exists |
| Spec-driven workflow | `OpenSpec, initialized by /dpr-bootstrap`, or `none` | the same | `OpenSpec (openspec/, config in openspec/config.yaml)` |
| `## Stack` | version lines, ADR numbers | version lines, no ADR numbers | installed versions, ADR numbers |
| `## Commands` | `Filled in by /dpr-bootstrap` | the same | only commands that were run |
| `## Docs` | discovery and ADRs | no | ADRs and specs |
| Design line in `## Docs` | only if `docs/design.md` exists | the same | the same |

```markdown
# <Project>

<one line: what it is and for whom>. <status>

## Scope
<5–10 lines: what the first version does and for whom, the key scenarios, non-goals, key risks>
- Project type: <..> · Demand: <strength> · Test: <what, status | not needed> · Threshold: <..>

## Conventions
- Chat language: <..> · Artifact language (code, docs, specs, commits): <..>
- Branches: main, develop; prefixes feat/, fix/, chore/ (PRs into develop), release/, hotfix/ (PRs into main)
- Roadmap: docs/roadmap.md (written by /dpr-roadmap)
- Spec-driven workflow: <..>
- Commits and pushes: <e.g. only on the user's command>

## Stack
- <layer>: <technology, version> (ADR-NNNN)

## Commands
- All checks: `<one command>` · fast: `<..>` · run: `<..>` · one module's tests: `<..>` · format: `<..>`

## Architecture rules
- <modules and their boundaries; layers and dependency direction; ports at the external boundaries; OOP core, idioms at the edges>
- <what never to do: e.g. no cross-module table access>

## Testing
- <test kinds per layer; every spec scenario has a test; tests ship with each change; quiet runs per module>

## Product rules
- <confirmations, progress feedback, audit trail, settings with hints, ...>

## Working with AI agents
- <the token rules, copied>
- <project-specific: e.g. where the specs live>

## Docs
- docs/discovery.md: requirements, scope, NFR, costs, risks (read the brief, not the Audit)
- docs/design.md: design rules, wording and tone; read its sections before any change of what people see or read
- docs/adr/: accepted decisions
- openspec/specs/: requirements as specs
```
