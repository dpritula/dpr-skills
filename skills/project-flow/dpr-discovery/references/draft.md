# Draft and client questionnaire formats

## Draft

`draft.md` in the work folder; until the first rounds settle the artifact language, in English. The rules and the Audit's form: `~/.claude/dpr/shared/plan/rules.md` → The draft.

```markdown
# Discovery draft: <project>

## Session state
Folder: <absolute path> · Type: <per shared/demand.md> · Mode: own | client (<client>) · Size: <S|M|L|XL> (lite | full | revision)
Team: <who, capacity> · Horizon: <...> · Languages: chat <..>, artifacts <..>
Agenda: [x] Problem and goals · [>] Users, scenarios and domain · [ ] ... · N/A: <block> (<reason>)
Round: <n> · Search for evidence offered: no | yes, <answer> · Questionnaires: client-questions-1.md (sent | answered)

## Brief
<the future sections of docs/discovery.md, under these headings (## level), filled as
the session goes; a section with nothing settled yet stays out>
Summary · Problem and goals · Demand · Users and scenarios · Domain · Scope · UI/UX and platforms ·
Data · Architecture · Integrations · Non-functional requirements · Security and privacy ·
Reliability and operations · AI-assisted development and token economy · LLM in the product ·
Costs · Realism · Pros · Contras · Risks · Assumptions · Deferred

## Open
- <question still to ask, with the block it belongs to>

## Audit
<the common form; more sources in the trail: assumption [risk] [client], from client, from idea>
### Client answers
<verbatim, per questionnaire>
```

## Client questionnaire

`client-questions-<N>.md` in the work folder. For the client, so: the client's language (ask the user if unsure), no technical jargon, no internal tags. Only questions the client can answer; technical ones stay with the user. Numbers are stable: the import matches answers by number.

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
