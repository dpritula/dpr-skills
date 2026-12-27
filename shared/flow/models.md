# Flow: model and effort

Shared by `/dpr-feature`, `/dpr-fix`, `/dpr-chore` and `/dpr-bootstrap` (installed at `~/.claude/dpr/shared/flow/models.md`). Read when you choose who writes or reviews the work. Model ids are in `~/.claude/dpr/shared/handoff.md`.

## Writing

The least model that gets it right, judged by the difficulty of this piece of work once the plan is known, not by the area. A sensitive area raises the bar for the review, not automatically the model: a one-line permission check with a clear cause is Sonnet work.

| Model | Effort | When |
|---|---|---|
| Haiku | `low` | purely mechanical: a text, a constant, a rename, the same edit in many places |
| Sonnet | `medium`; `low` for docs and mechanical edits | the default: work that follows existing patterns or a known way (contracts, CRUD, migrations, configuration, texts, UI from shared components), with its tests |
| Opus | `medium`; `high` only where the brief marks the work as subtle | the work itself needs hard reasoning: new algorithms, concurrency and ordering, money and data-integrity logic, auth and security logic with more than one path, migrations of live data, an architectural seam; tests of that logic included |

An Opus group costs about twice a Sonnet one, and high effort adds thinking on every call: pick them where the work needs them, not by habit.

## How the work gets its model

- **S:** this session does it. If its model is below the one needed, an implementation subagent on that model does (`implement.md`).
- **M:** the new session runs on that model. Haiku-level work: a Sonnet session. If the model needed is above this session's, the new session runs on this session's model and starts an implementation subagent on the stronger one.
- **M with OpenSpec:** chosen the same way after propose; groups in `tasks.md` carry their own `> Model:` lines.

## Review

| Change | Reviewer |
|---|---|
| a few lines without logic (a text, a style, a constant) | self-review of the diff, no subagent |
| Sonnet or Haiku work, ordinary area | fresh subagent, `sonnet`, `medium` |
| Opus work, or any change to money, security, concurrency, migrations, data integrity or a live environment | fresh subagent, `opus`, `high` |

`/dpr-feature` and `/dpr-bootstrap` set their reviewer themselves.
