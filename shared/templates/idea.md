# Template: the idea brief

Shared by `/dpr-hunch` and `/dpr-idea` (installed at `~/.claude/dpr/shared/templates/idea.md`): the sections both write. The skill's own template gives the order, adds its sections and says what it leaves out. Write in the artifact language, plainly: a reader new to the domain, who was not in the session, must follow it. No feature list, MVP scope or stack: those belong to discovery. Facts about the user appear as constraints, never as personal data (names, contacts, exact income).

## docs/idea.md

The brief: for the user and for `/dpr-discovery`, which reads only this file. Link to `docs/idea-research.md#<heading>` for evidence instead of repeating it.

```markdown
# Idea: <name>
Written by: <`/dpr-hunch` | `/dpr-idea`>, <date> <; what it did not research, e.g. no economics>

## Summary
<one paragraph in plain words: what, for whom, why they need or want it (commercial: why they pay), how they find it>
<the skill's lines: the verdict and what goes with it>
Next step: <discovery | the test first>

## Demand
<the block of `~/.claude/dpr/shared/demand.md`, all six lines; with research, the Evidence line is a summary
linking to the skill's section with the evidence>

## Customer and problem
<the first segment precisely; the problem, or what draws them, in their words; how acute or how lasting and how frequent it is;
how they solve it or satisfy it today, what it costs them, and where the current solutions fail them>

## Competitors and niche
<table: competitor · price · strength · weakness; then the gap this idea takes and the dangerous competitor>

## Positioning
<value proposition in one sentence; why us over each alternative; platform and form (app, SaaS, bot, ...),
as a product decision, not a stack; what the first version must prove>

## Risks
<each: the risk, its likelihood and impact in words, the mitigation or the test; every [risk] assumption>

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

## Research reports
<the report files verbatim, concatenated by a shell command, each under its own heading>

## Audit
### Raw input
### Decision trail
### Critic review
<verbatim>
```
