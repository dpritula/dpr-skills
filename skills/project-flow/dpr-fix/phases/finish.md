# Phase 4: Finish

Input: the name and the branch (or "no git" and the work folder); the user has accepted the fix. The ground rules of `SKILL.md` (next to this folder) apply.

## 1. Check the start

The branch is `fix/<name>`; with OpenSpec, every task in `tasks.md` is done. Otherwise stop and ask.

## 2. Bring the artifacts up to date

Only what the fix made untrue or incomplete; most fixes touch few of these. Search for the changed behaviour (`grep -rn` in `docs/`, `README.md`, `CLAUDE.md`) instead of reading the docs.

| Artifact | When |
|---|---|
| OpenSpec change | archive it by `~/.claude/skills/dpr-feature/phases/finish.md` step 2 |
| `docs/`, `README.md` | they describe the old behaviour, a changed setting, command or contract |
| ADR | only a decision that is hard to reverse or that later work must respect; a superseded ADR keeps its text, its status line points to the new one |
| Open questions, known issues | the fix settles one |
| Roadmap | the fix changes the scope or the assumptions of a planned phase: propose the edit, make it only on a yes. Fixes themselves are not added to the roadmap |
| Changelog | the project keeps one |
| `CLAUDE.md` | the mistake is likely to be repeated and one line would prevent it: propose the line, add it only on a yes |

The cause and the reasoning of the fix live in the commit and the pull request, not in a separate bug log. Run the project's quiet checks again if anything they cover changed.

List what was updated and what was checked and left, in a few lines.

## 3. Commit, push, pull request

**With git.** Show what goes into the commit (`git status --short`, grouped). Ask with `AskUserQuestion`: commit, push and open a pull request into `develop` (recommended); commit only; not yet.

- **Commit:** everything of this fix, one Conventional Commit: `fix(<scope>): <the behaviour that is now right>`; the body says the cause and the fix in two or three lines, with the attribution lines the session gives. Never commit files that look like secrets.
- **Push:** `git push -u origin fix/<name>`.
- **Pull request:** `gh pr create --base develop`, short: the symptom, the root cause, the fix, the regression test, the checks that passed, what is left out. `Refs #<n>` for an issue (it is not closed by a merge into `develop`; closing it is the user's call). A stopgap or a fix that was not reproduced says so in the first line. No remote or no `gh`: commit only, and say so. Then follow the app's rules for a new pull request.

**Without git.** No commit: report the changed and created files, the diff against the backup and the backup's path, and how to undo.

## 4. Token audit and insights

The last step, whatever the answer in step 3 was. Read `~/.claude/dpr/shared/token-audit.md` and follow it with `--flow fix` and the size of the fix. More rows for its insights table:

| Signal | Effective | Overhead |
|---|---|---|
| Diagnosis against fix | diagnosis is the larger part of a hard bug, and it ended in one proven cause | a costly diagnosis of a simple cause: a vague report not grilled, code read broadly, hypotheses tried without evidence |
| Route | one session for a small fix; a new session after a long diagnosis | a session or OpenSpec phases costing more than the fix itself; a long diagnosis context carried through the fix |
| Model of the code | the least model that got it right at the first attempt | Opus on a mechanical edit; a weaker model with repeated failed attempts |

## 5. Close

Report in a few lines: the cause, the fix, the artifacts updated, the pull request link, related findings left unfixed, and what still needs the user (releasing to `main`, damaged data, the redesign after a stopgap). The work folder may stay; it is never committed. The flow is over.
