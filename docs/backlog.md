# Backlog of the factory

Departures of the skills from [principles.md](principles.md) and planned improvements. P1–P12 are its principles. Delete an item when it is done; git keeps the history.

First audit: 2026-12-27, all skills, shared rules and scripts read; numbers from 14 logged changes of one real project and the insights in its pull requests. No path named by a skill is broken.

## A. Wrong or contradictory now

| # | Finding | Where | Fix | P |
|---|---|---|---|---|
| A8 | `check_scenarios.sh … tests` finds a scenario's name anywhere in a test file; a project that requires exact titles failed only after the archive, at the cost of an extra fix and two full runs | `shared/scripts/check_scenarios.sh` | match test titles; run the project's own coverage check before the archive | 5 |
| A11 | A skill renamed or removed in the repository leaves its dead link in `~/.claude/skills` | `install.py` | remove links that point into the copy or this folder and lead nowhere | 12 |
| A12 | A session started with `/dpr-fix ...` as its prompt refused to run it: the skills have `disable-model-invocation`, so only the user can call them. Starting the next skill of the chain works the same way and probably fails too | `shared/handoff.md` → The next skill | give the user the line to type instead of starting a session, or drop the setting; try it first | 4 |
| A13 | A chore's leftover check by `grep -r` also searched `.git/dpr/` and found the work files of another change | `dpr-chore` step 6 | search checks use `git grep` | 5 |
| A10 | The repository is public and has no licence, so nobody may legally reuse it | `README.md`, no `LICENSE` | the user picks a licence | 12 |

## B. Missing parts of the factory

| # | Finding | Fix | P |
|---|---|---|---|
| B1 | Nobody reads the journal: the flows write `.dpr/journal.md`, no skill takes the entries from it | the skill review by the contract in `principles.md`: marks what it has taken, looks for repeats, compares cost and quality counters by skill version | 11 |
| B4 | The line stops at the merge into `develop` | a release station: readiness check, release notes, rollout by chore's `live.md`, then live signals (success criterion, errors, costs) into roadmap's revision mode. Decide whether handover is part of it | 3 |
| B5 | No creative station | `/dpr-prototype` by the contract in `principles.md`; then `/dpr-feature` reads its design rules | 6 |

## D. Cost, with evidence

| # | Finding | Fix | P |
|---|---|---|---|
| D1 | Before any code, M features spent 25–53% of their cost and M fixes 39–70%. The share fell in later versions of the skills, but the changes differ, so this is no proof | in fix, weigh "without OpenSpec" harder when the code is Sonnet work; shorter artifacts in propose; follow the share by version | 7, 8 |
| D2 | A small M fix cost $4.52 for 34 changed lines, 65% of it before the fix | size a fix by its change and risk, not by the need of a spec: allow S with a mini-spec as the default | 8 |
| D3 | Subagents fetched a vendor's whole API page again and again; three pull requests report it, up to 7 fetches in one change | in `grill-session.md` and `implement.md`: fetch once, save to the work folder, search it, pass on the facts found | 7 |
| D4 | Finished subagents resumed after a long wait wrote their context again ($0.32 and $0.40) | in `implement.md`: a late fix goes to a fresh subagent | 7 |
| D5 | A group with the wiring and all end-to-end tests peaked at 151K tokens and cost $1.74, against $0.15–0.82 for most others | in `flow/propose.md`: split wiring from end-to-end tests | 7 |
| D6 | One Opus reviewer read a diff of about 4,000 lines and peaked at 199K | in `review.md`: for a large diff start with the code, then the tests of risky parts | 7 |

## Order

1. **B1**, the skill review, when a journal has entries. The counters in the log already let the later changes be judged.
2. **A8, A11–A13, D1–D6** in small changes, grouped by file.
3. **B5**, then **B4**.

A10 is a decision, not work, and can be taken at any time.
