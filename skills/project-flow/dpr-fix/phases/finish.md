# Phase 4: Finish

Input: the name and the branch (or "no git" and the work folder); the user has accepted the fix. Follow `~/.claude/dpr/shared/flow/finish.md` with:

- **Roadmap:** only if the fix changes the scope or the assumptions of a planned phase: propose the edit, make it only on a yes. Fixes themselves are not added to it.
- **Commit:** `fix(<scope>): <the behaviour that is now right>`; the body says the cause and the fix in two or three lines. The cause and the reasoning live in the commit and the pull request, not in a separate bug log.
- **Pull request:** the symptom, the root cause, the fix, the regression test, what is left out. A stopgap or a fix that was not reproduced says so in the first line.
- **A `hotfix/` branch:** the pull request goes into `main`; `--base main` in the audit too.
- **Audit:** `--flow fix`. More to look for:

| Signal | Effective | Overhead |
|---|---|---|
| Diagnosis against fix | diagnosis is the larger part of a hard bug, and it ended in one proven cause | a costly diagnosis of a simple cause: a vague report not grilled, code read broadly, hypotheses tried without evidence |
| Route | one session for a small fix; a new session after a long diagnosis | a session or OpenSpec phases costing more than the fix itself; a long diagnosis context carried through the fix |
| Model of the code | the least model that got it right at the first attempt | Opus on a mechanical edit; a weaker model with repeated failed attempts |

- **Close:** the cause, the fix, related findings left unfixed, and what still needs the user (damaged data, the redesign after a stopgap). A `hotfix/`: do not merge yet, first `/dpr-release hotfix/<name>`, which adds the version and the notes to this pull request; without `docs/release.md` the user merges and releases by hand. Either way `main` goes back into `develop` afterwards.
