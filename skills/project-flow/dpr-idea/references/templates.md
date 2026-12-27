# Artifact templates

Read at step 10. Write in the artifact language. Plain language throughout: a reader new to the domain must follow it. No feature list, MVP scope or stack: those belong to discovery. Founder facts appear as constraints, never as personal data (names, contacts, exact income). Sections and lines marked (commercial) or (researched) are left out when the project is not commercial or its demand was not researched.

## docs/idea.md

The brief: for the user and for `/dpr-discovery`, which reads only this file. Target 200–300 lines. Link to `docs/idea-research.md#<heading>` for evidence instead of repeating it.

```markdown
# Idea: <name>

## Summary
<one paragraph in plain words: what, for whom, the pain, why they need it (commercial: why they pay), how they find it>
Verdict: <viable | viable with caveats | not viable> · Size: <S|M|L|XL>
(commercial) Realistic net at month 12: <range> · Threshold reached: <month n | not within 12 months>
Next step: <discovery | validation test first>

## Demand
<the block of `~/.claude/dpr/shared/demand.md`, all six lines; with research, the Evidence line is a summary linking to the section below;
for a commercial idea the Test line names the economics assumptions it checks>

## Constraints
<the founder constraints that shaped the choice: capacity and allowed sizes, horizon, markets and languages,
hard no, (commercial) payment rails and the money threshold; a few lines>

## Domain primer
<how this market works for a newcomer: who the players are, (commercial) who pays whom and for what, the customer's
typical day around the problem, seasonality, regulation in one line; then a glossary of 5–15 terms>

## Customer and problem
<the first segment precisely; the problem in their words; how acute and how frequent it is;
how they solve it today, what it costs them, and why the current solutions fail them>

## Evidence of demand
(researched)
<the demand bar verdict: independent sources, the money or use signal, freshness, why it is still unsolved;
the strongest signals with numbers, each with a link to the research; what users ask for, ranked by frequency,
as demand and not as a feature list; what is proven, what is not yet, which sources could not be read>

## Competitors and niche
<table: competitor · price · strength · weakness; then the gap this idea takes and the dangerous competitor>

## Positioning
<value proposition in one sentence; why us over each alternative; platform and form (app, SaaS, bot, ...),
as a product decision, not a stack; what the first version must prove>

## Monetization
(commercial)
<model; price range and the reasoning; the payment path: rail, merchant of record, fees, payout constraints>

## Economics
(commercial)
<funnel table per channel for the realistic scenario; totals for the three scenarios at month 12;
the threshold month; the assumptions the realistic scenario hangs on; market size as context;
comparable products as a ceiling; the base rate; time to first money>

## Size
<S|M|L|XL with the reasons; what would push it up>

## Viability
<the verdict against the threshold with the reasons; why the evidence has its strength; the main uncertainty>

## Pros
<5–10 bullets>

## Contras
<5–10 bullets>

## Critique
<the pre-mortem; the critic's key points with fixes or cheap tests; where we disagree and why>

## Risks
<each: the risk, its likelihood and impact in words, the mitigation or the test; every [risk] assumption>

## Go-to-market
(commercial or researched; without money for a non-commercial project)
<channels table: channel · effort per week · cost · expected result · when it pays off;
the first 10 customers: named places and the exact approach; launch plan; pricing at launch>

### First 90 days
<weeks 1–4, 5–8, 9–12: actions and the metric to watch, with go / pivot / stop signals>

## For discovery
<settled here and not to be re-asked: the Demand block, customer, problem, competitors, positioning, (commercial) money model;
open for discovery: questions research could not settle, each one line>

## Assumptions
<numbered, with tags>
```

## docs/idea-research.md

The evidence. Not read by discovery.

```markdown
# Idea research: <name>

## Sources
<numbered list: title, URL, date read; the brief cites these numbers>

## Competitors
<the full table from the deep dive>

## Calculations
(commercial)
<the funnel tables for all three scenarios month by month or by quarter, with every rate and its source>

## Pain map
(researched)
<the table with scores, the user's marks and verdicts; sources that could not be read>

## Candidates
### Long-list
<the table with the user's marks>
### Shortlist
<the scorecard comparison>
### Rejected ideas
<each: the idea, its score, why it stopped; a backlog for a later run>

## Research reports
<the report files verbatim, concatenated by a shell command, each under its own heading>

## Audit
### Raw input
### Founder answers
<as constraints, no personal data>
### Decision trail
### Critic review
<verbatim>
```
