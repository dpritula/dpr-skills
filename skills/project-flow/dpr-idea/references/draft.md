# Draft format

`~/.claude/dpr-idea/<key>/draft.md`, next to the `research/` folder of report files. The working memory of the session: it survives compaction and lets `/dpr-idea` resume in a new session. Write it in the artifact language. Every statement in the Brief is settled or tagged; the discussion lives in the Audit.

```markdown
# Idea draft: <working name or "(none yet)">

## Session state
Folder: <current folder> · Project folder: <chosen at step 9 | not yet> · Path: own idea | domain | blank · Languages: chat <..>, artifacts <..>
Phase: [x] Founder · [>] Domain · [ ] Pain map · [ ] Verification · [ ] Long-list · [ ] Shortlist · [ ] Deep dive · [ ] Grilling · [ ] Critique · [ ] Final
Round: <n> · Threshold: ≥ $<n>/month net, realistic scenario, ≤ <n> months after launch

## Founder
Capacity: <h/week, for how long> · Allowed sizes: <..> (<reason>) · Horizon: <..> · Budget: <..>
Skills: <enjoys / avoids> · Markets: <..> · Languages: <..> · Payment rails: <..>
Motivation: <..> · Hard no: <..> · Unfair advantage: <..>
Weights: <criterion weight, ...>

## Pains
<the pain map per demand.md, plus columns: user mark · verdict (passed | short: <condition> | refuted) · report file>
Not read: <closed sources, and whether the user supplied the text>

## Candidates
### Long-list
| # | Idea (plain words) | market / own | Pain # and verdict | Evidence | Size | Money model | User mark |
### Shortlist
<comparison table per scorecard.md, with report file names>
### Backlog
- <idea>: <score>, <why it stopped here>

## Brief
<the future sections of docs/idea.md (templates.md), filled as the session goes;
a section with nothing settled yet stays out>

## Open
- <question still to ask, with the phase it belongs to>

## Audit
### Raw input
<the user's original message verbatim; later raw thoughts, dated>
### Decision trail
- <topic>: asked | user's own | assumption | assumption [risk] | from research | from critic
### Critic review
<verbatim, when it arrives>
```

Tags on assumption lines: `[risk]` an unconfirmed value the verdict depends on; every `[risk]` line also appears under Risks in the Brief.
