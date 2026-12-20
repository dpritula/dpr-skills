# Draft and client questionnaire formats

## Draft

`~/.claude/dpr-discovery/<key>/draft.md`. The working memory of the session: it survives compaction and lets `/dpr-discovery` resume in a new session. Write it in the artifact language (the first rounds settle it; until then, English). Every statement in the brief part is settled or tagged; the discussion lives in the Audit.

```markdown
# Discovery draft: <project>

## Session state
Folder: <absolute path> · Mode: own | client (<client>) · Size: <S|M|L|XL> (lite | full | revision)
Team: <who, capacity> · Horizon: <...> · Languages: chat <..>, artifacts <..>
Agenda: [x] Problem and goals · [>] Users, scenarios and domain · [ ] ... · N/A: <block> (<reason>)
Round: <n> · Questionnaires: client-questions-1.md (sent | answered)

## Brief
<the future sections of docs/discovery.md, under these headings (## level), filled as
the session goes; a section with nothing settled yet stays out>
Summary · Problem and goals · Validation · Users and scenarios · Domain · Scope · UI/UX and platforms ·
Data · Architecture · Integrations · Non-functional requirements · Security and privacy ·
Reliability and operations · AI-assisted development and token economy · LLM in the product ·
Costs · Realism · Pros · Contras · Risks · Assumptions · Deferred

## Open
- <question still to ask, with the block it belongs to>

## Audit
### Raw input
<the user's original message verbatim; later raw thoughts, dated>
### Client answers
<verbatim, per questionnaire>
### Decision trail
- <topic>: asked | user's own | assumption | assumption [risk] | assumption [risk] [client] | from client | from idea | from critic
```

Tags on assumption lines: `[risk]` an unconfirmed value the plan depends on; `[client]` only the client can settle it. Every `[risk]` line also appears under Risks.

## Client questionnaire

`~/.claude/dpr-discovery/<key>/client-questions-<N>.md`. For the client, so: the client's language (ask the user if unsure), no technical jargon, no internal tags. Only questions the client can answer; technical ones stay with the user. Numbers are stable: the import matches answers by number.

```markdown
# <Project>: questions for <client> (<date>)

Thank you for your time. Each question has our recommendation; mark an option or write your own answer.
If a question is not relevant or you do not know yet, say so: we will proceed with the recommendation.

## <Block, in client terms, e.g. "Users and their tasks">

### Q1. <question>
Why we ask: <one line: what it changes in the product, cost or timeline>
- [ ] A. <option> (our recommendation)
- [ ] B. <option>
- [ ] C. <option>
- Your answer: ...

### Q2. <open question>
Why we ask: <...>
Our suggestion: <value>
- Your answer: ...
```
