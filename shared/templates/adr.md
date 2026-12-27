# Template: an ADR

Shared by `/dpr-discovery`, `/dpr-bootstrap` and `/dpr-spike` (installed at `~/.claude/dpr/shared/templates/adr.md`). Read when an ADR is written.

`docs/adr/NNNN-<slug>.md`, next free number, in the artifact language, half a page. Only for decisions that are hard to reverse: architecture shape, language and framework, database, hosting, authentication, repository layout, and a few more at most.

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

A superseded ADR keeps its text; only its status line becomes `Superseded by NNNN`.
