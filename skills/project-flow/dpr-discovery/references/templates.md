# Template of docs/discovery.md

Read at step 7 only. Write in the artifact language. Bullets and tables, no prose. Settled statements only: the discussion stays in the Audit. One source per fact: `docs/discovery.md` links to ADRs instead of retelling them.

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
