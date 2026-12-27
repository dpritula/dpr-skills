# Planning grilling agenda

Read at step 0. The planning grilling runs before any phase is sketched. Ask only what `docs/discovery.md` and the user's input leave open; state the rest as understood.

**Settled by discovery, not asked again:** team and capacity, horizon, stack, architecture, the MVP / Later / non-goals lists, NFRs, costs. Without discovery (step 0.5), settle the MVP scope, non-goals, team, capacity and horizon first.

## 1. Deadlines and release points

- External dates (a demo, a launch, a contract, a season, an investor meeting) and how hard each one is.
- What a "release" means here: a deploy to production, a demo on staging, access for first users, a store listing.
- Who sees each milestone, and which environments must exist by when.
- Capacity changes over the horizon (vacations, part-time periods).

## 2. MVP priority and the cut line

- The one scenario that must work first: the core value path the first slice goes through.
- Ranking of the MVP scenarios (must / should / could); start from discovery's "what to cut".
- The cut line: the smallest set after which the MVP is still useful.
- Anything from Later wanted earlier, and why.

## 3. Risks and spikes

- Candidates from discovery: complexity drivers, Risks, `[risk]` assumptions, integrations with unknown APIs or limits, performance unknowns, LLM quality.
- Which need an early spike: the one question each answers, and what in the plan changes if the answer is no. Nothing changes: no spike.
- What result settles it; a day of effort or less.
- Tolerance for rework; which risks can wait until the phase that meets them.

## 4. Acceptance

- Who accepts phases and milestones: the user, a client, real users.
- The form: a demo scenario, staging access, screenshots, a test report.
- Demo or seed data needed for checks.
- Client mode: sign-off cadence and what the client must see.
