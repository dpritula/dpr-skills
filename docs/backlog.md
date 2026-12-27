# Backlog of the factory

Departures of the skills from [principles.md](principles.md) and planned improvements. P1–P12 are its principles. Delete an item when it is done; git keeps the history. A number is never used twice: `/dpr-retro` finds a finished change by the removal of its row.

First audit: 2026-12-27, all skills, shared rules and scripts read; numbers from 14 logged changes of one real project and the insights in its pull requests. No path named by a skill is broken.

## A. Wrong or contradictory now

| # | Finding | Where | Fix | P |
|---|---|---|---|---|
| A11 | A skill renamed or removed in the repository leaves its dead link in `~/.claude/skills` | `install.py` | remove links that point into the copy or this folder and lead nowhere | 12 |
| A12 | A session started with `/dpr-fix ...` as its prompt refused to run it: the skills have `disable-model-invocation`, so only the user can call them. Starting the next skill of the chain works the same way and probably fails too | `shared/handoff.md` → The next skill | give the user the line to type instead of starting a session, or drop the setting; try it first | 4 |
| A13 | A chore's leftover check by `grep -r` also searched `.git/dpr/` and found the work files of another change | `dpr-chore` step 6 | search checks use `git grep` | 5 |

## B. Missing parts of the factory

| # | Finding | Fix | P |
|---|---|---|---|
| B4 | The line stops at the merge into `develop` | a release station: readiness check, release notes, rollout by chore's `live.md`, then live signals (success criterion, errors, costs) into roadmap's revision mode. Decide whether the change of owner (accounts, keys to replace, access to withdraw, payments) is part of it; the knowledge is covered by `/dpr-explain` | 3 |
| B5 | No creative station | `/dpr-prototype` by the contract in `principles.md`; then `/dpr-feature` reads its design rules | 6 |
| B7 | `/dpr-idea`, `/dpr-discovery` and `/dpr-roadmap` write nothing to the journal: the user's remarks about them are lost | keep the remarks in the draft and write them to the journal after the final yes, when the project may be touched (`shared/plan/confirm.md`) | 11 |
| B8 | Nothing says that a page of `/dpr-explain` is out of date until the skill is started | after the first real updates: one line in `shared/flow/finish.md` when a milestone closes and a page exists, if pages prove to be used | 11 |

## Order

1. **A11–A13** in small changes, grouped by file.
2. **B5**, then **B4**.
