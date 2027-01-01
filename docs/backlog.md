# Backlog of the factory

Departures of the skills from [principles.md](principles.md) and planned improvements. P1–P12 are its principles. Delete an item when it is done; git keeps the history. A number is never used twice: `/dpr-retro` finds a finished change by the removal of its row.

First audit: 2026-12-27, all skills, shared rules and scripts read; numbers from 14 logged changes of one real project and the insights in its pull requests. No path named by a skill is broken.

## A. Wrong or contradictory now

| # | Finding | Where | Fix | P |
|---|---|---|---|---|
| A11 | A skill renamed or removed in the repository leaves its dead link in `~/.claude/skills` | `install.py` | remove links that point into the copy or this folder and lead nowhere | 12 |
| A12 | A session started with `/dpr-fix ...` as its prompt refused to run it: the skills have `disable-model-invocation`, so only the user can call them. Starting the next skill of the chain works the same way and probably fails too | `shared/handoff.md` → The next skill | give the user the line to type instead of starting a session, or drop the setting; try it first | 4 |
| A13 | A chore's leftover check by `grep -r` also searched `.git/dpr/` and found the work files of another change | `dpr-chore` step 6 | search checks use `git grep` | 5 |
| A15 | The coverage check of the tasks asks for every scenario of the delta, also for those a MODIFIED block repeats unchanged from the main spec: 419 of 601 such scenarios, in 21 of 25 changes of one project | `shared/scripts/check_scenarios.sh` (`tasks`), `shared/flow/propose.md` → Task format | `tasks` skips a scenario whose block equals the main spec; the rule says "every new or changed scenario"; `tests` stays as it is. Expected: the finding does not come back in 5 features | 7 |
| A16 | The rules say that subagents run in the foreground, but the desktop app starts them in the background: at least 316 starts in one project, 22 of them with `run_in_background: false` | `shared/flow/implement.md` (the opening), `shared/flow/review.md` → Review | drop the foreground; one line instead: a subagent that started in the background, start nothing that depends on it, end the turn and go on at its notification. Expected: the finding does not come back in 5 features | 6 |
| A17 | An S change goes from the mini-spec straight to the code, although `openspec-propose` says to stop and wait for the user: none of 3 S features stopped by itself, so the user had no point at which to read and correct the artifacts before the code | `shared/flow/mini-spec.md`, `dpr-feature/SKILL.md` → S path | a stop after the mini-spec: the user corrects the artifacts or gives the go-ahead. Expected: the finding does not come back in 5 features | 4 |
| A18 | The propose phase reads again what the grill has read. In 6 M features of one project its context grew to 194–303K: 70K before any work, 48–86K of code, 34–66K its own output, 8–47K of specs. About 70% of the code files it printed whole (138 of 198) had been opened in the grill. The dear runs had other causes: a pause of 85 and 447 minutes wrote the context again ($1.25 and $1.51 in two runs), and one had the largest output | `shared/flow/propose.md` → 2. Read the brief, `shared/flow/brief.md` | A code line of the brief's Context says `edit` (propose reads that place) or `as is` (the line quotes the fact the grill took, `check_context.sh` looks for the quote in the file, and the file stays closed); no file is printed whole. An S change hands its approved plan on the same way, by `plan.md`. Expected: does not come back in 5 M features: `code` of Propose in "What filled the contexts" of the token audit stays under 48K | 7 |

## B. Missing parts of the factory

| # | Finding | Fix | P |
|---|---|---|---|
| B7 | `/dpr-hunch`, `/dpr-idea`, `/dpr-discovery`, `/dpr-prototype` and `/dpr-roadmap` write nothing to the journal: the user's remarks about them are lost | keep the remarks in the draft and write them to the journal after the final yes, when the project may be touched (`shared/plan/confirm.md`) | 11 |
| B8 | Nothing says that a page of `/dpr-explain` is out of date until the skill is started | after the first real updates: one line in `shared/flow/finish.md` when a milestone closes and a page exists, if pages prove to be used | 11 |
| B9 | Nothing says how to check a change on a copy of real data. In one chore the copy held 4 cached results that would have let the check pass without the work, and 1 queued message that would have gone out to a user (one case, cleared in time) | `dpr-chore/phases/apply.md` → 4. Check: before a run on a copy of real data, clear in the copy, and only there, the caches that would satisfy the check and the queued outbound messages. Expected: the finding does not come back in 5 chores | 4, 5 |

## Order

1. **A11–A13** in small changes, grouped by file.
