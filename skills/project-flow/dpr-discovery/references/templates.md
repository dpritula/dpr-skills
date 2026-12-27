# Artifact templates

Read at step 7 only. Write in the artifact language. Bullets and tables, no prose. Settled statements only: the discussion stays in the Audit. One source per fact: `docs/discovery.md` links to ADRs instead of retelling them; `CLAUDE.md` links to both and holds only what every session needs.

## docs/discovery.md

The input of `/dpr-roadmap`. It reads the brief part and stops at `## Audit`. A section that does not apply stays as one line `N/A: <reason>`, so the roadmap sees it was considered. Size: `agenda.md` → `## Output size`.

```markdown
# Discovery: <project>

<date> · Mode: own project | client: <client> · Size: <M|L|XL> · Team: <who, capacity> · Horizon: <...>

## Summary
<3–5 sentences: what, for whom, why it wins, the shape of the solution, the verdict>

## Problem and goals
- Problem: ... · Value: ...
- Success metrics: <MVP> · <in a year>
- Constraints: ...

## Demand
<the block of `~/.claude/dpr/shared/demand.md`, all six lines>

## Users and scenarios
| Role | Needs | Key scenarios |
|---|---|---|

## Domain
- Glossary: **<term>**: <meaning>
- Rules: <invariant, calculation, state machine>

## Scope
- MVP: ...
- Later: ...
- Non-goals: ...
- Build vs buy: ...

## UI/UX and platforms
- Platforms: ... · Languages and locales: ... · Accessibility: ...
- Product rules: <confirmations, progress, audit, settings with hints, ...>

## Data
- Entities: ... · Volume: <now> → <in a year> · Retention: ... · Personal data: ...

## Architecture
- Shape: <modular monolith, modules: ...> → [ADR-0001](adr/0001-<slug>.md)
- Stack: ... → [ADR-0002](adr/0002-<slug>.md)
- Evolution triggers:

| Trigger | Step | Prepared now by |
|---|---|---|

## Integrations
| Service | Purpose | Failure handling | Cost |
|---|---|---|---|

## Non-functional requirements
| Metric | Now | In a year | Note |
|---|---|---|---|

## Security and privacy
- Assets and threats: ...
- AuthN / AuthZ: ... · Secrets: ... · Personal data: ... · Abuse: ...

## Reliability and operations
- Availability: ... · RPO/RTO: ... · Backups: ... · Environments and deploy: ... · Observability: ...

## AI-assisted development and token economy
- Workflow: spec-driven with tests, ... · Models per phase: ...
- Testing strategy: <layers and test kinds, real services vs mocks, scenario → test mapping, convention tests>
- Structure for small contexts: ...
- Project-specific rules (in CLAUDE.md): ...

## LLM in the product
<or N/A: reason>

## Costs
Prices as of <date>.
| Item | Now / month | In a year / month | Source |
|---|---|---|---|
- Main cost drivers: ...

## Realism
- Verdict: <realistic | realistic with caveats | unrealistic>: <why>
- Timeline: <optimistic> – <likely> for <team, capacity>
- Complexity drivers: ...
- To fit the horizon or budget, cut: ...

## Pros
- <5–10>

## Contras
- <5–10: gaps, blind spots, bottlenecks, feasibility and worth>

## Risks
- <risk> → <mitigation>; every `[risk]` assumption is here

## Assumptions
- <statement> [risk] [client]

## Deferred
- <open question, why it can wait, who answers it>

---

## Audit

### Raw input
<verbatim>

### Client answers
<verbatim, per questionnaire, or N/A>

### Decision trail
- <topic>: asked | user's own | assumption [risk] | from client | from critic

### Critic review
- <points where the main session disagreed with the critic, and why>
```

## CLAUDE.md

About 100 lines or less. Read by every session and by the dpr skills (`/dpr-feature` step 1 reads the Conventions section). It must work for anyone who clones the project, so it relies on nobody's own `~/.claude/CLAUDE.md`. Never retell `docs/discovery.md`.

Lite mode writes only this file, so it must hold what the next sessions need: "Size: S (lite)" and "next step: bootstrap" in the first line, the `## Scope` section, no ADR links, no `docs/` lines and no roadmap line.

```markdown
# <Project>

<one line: what it is and for whom>. Discovery done <date>; next step: roadmap.

## Scope
<lite mode only, 5–10 lines: what the first version does and for whom, the key scenarios, non-goals, key risks>
- Project type: <..> · Demand: <strength> · Test: <what, status | not needed> · Threshold: <..>

## Conventions
- Chat language: <..> · Artifact language (code, docs, specs, commits): <..>
- Branches: main, develop; prefixes feat/, fix/, chore/, release/; PRs into develop
- Roadmap: docs/roadmap.md (written by /dpr-roadmap)
- Spec-driven workflow: <OpenSpec, initialized by /dpr-bootstrap | none>
- Commits and pushes: <e.g. only on the user's command>

## Stack
- <layer>: <technology, version line> (ADR-NNNN)

## Commands
<build, test, lint, run: filled in by /dpr-bootstrap>

## Architecture rules
- <modules and their boundaries; layers; ports at the external boundaries; OOP core, idioms at the edges>
- <what never to do: e.g. no cross-module table access>

## Testing
- <test kinds per layer; every spec scenario has a test; tests ship with each change; quiet runs per module>

## Product rules
- <confirmations, progress feedback, audit trail, settings with hints, ...>

## Working with AI agents
- <the list from `~/.claude/dpr/shared/token-rules.md`, copied>
- <project-specific: e.g. where the specs live>

## Docs
- docs/discovery.md: requirements, scope, NFR, costs, risks (read the brief, not the Audit)
- docs/adr/: accepted decisions
```

## docs/adr/NNNN-<slug>.md

Only for decisions that are hard to reverse: architecture shape, language and framework, database, hosting, authentication, and a few more at most. Short: half a page.

```markdown
# NNNN. <Decision as a title>

Status: Accepted · Date: <date>

## Context
<the forces: requirements, constraints, NFR numbers that matter>

## Decision
<what we do>

## Alternatives
- <option>: <why not, one line>

## Consequences
- <what gets easier, what gets harder; agent impact>

## Evolution triggers
- <when to revisit> → <the step> · prepared now by <...>
```

A superseded ADR keeps its text; its status becomes `Superseded by NNNN`.
