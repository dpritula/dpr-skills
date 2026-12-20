# Draft format

`~/.claude/dpr-roadmap/<key>/draft.md`. The working memory of the session: it survives compaction and lets `/dpr-roadmap` resume. Written in the artifact language. The Plan part grows into `docs/roadmap.md` (`references/templates.md`); the discussion lives in the Audit.

```markdown
# Roadmap draft: <project>

## Session state
Folder: <absolute path> · Mode: new | revision | without discovery · Step: <grilling | draft | review | final>
Agenda: [x] Deadlines and release points · [>] MVP priority and cut line · [ ] ... 
Round: <n>

## Planning inputs
- Deadlines and releases: ...
- Core scenario and ranking: ... · Cut line: ...
- Spikes: ...
- Acceptance: ...
- Assumptions: <statement> [risk]

## Plan
<the future docs/roadmap.md, filled from step 3 on>

## Open
- <question still to ask, with its block or milestone>

## Audit
### Raw input
<the user's input verbatim; later raw thoughts, dated>
### Decision trail
- <topic>: asked | user's own | assumption | assumption [risk] | from discovery | from critic
### Critic review
- <points where the session disagreed with the critic, and why>
```
