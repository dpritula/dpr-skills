# Flow: finish

Shared by `/dpr-feature`, `/dpr-fix`, `/dpr-chore` and, in part, `/dpr-spike` and `/dpr-release` (installed at `~/.claude/dpr/shared/flow/finish.md`). Runs in the session that did the work, after the user accepted the result. The skill's finish phase gives the commit type, the body of the pull request, what to do with the roadmap and the audit's flow and size, and wins over this file.

## 1. Check the start

The current branch is the change's branch; with OpenSpec, every task in `tasks.md` is done. Otherwise stop and ask.

## 2. Archive the OpenSpec change

Only if there is one.

### The project's coverage check

A project may have its own check that every scenario has a test (look in `CLAUDE.md`, `openspec/config.yaml` and the project's scripts). It must pass **before the archive**, on the final code: run it now, unless it passed in this session and nothing changed since. Red: do not archive, fix the tests first.

See which specs it reads. If only `openspec/specs/`, it cannot see the scenarios of an open change and its green proves nothing about them: say so, and run this one check again right after the archive, before the commit.

### The archive

Follow the project's archive rules (`openspec/config.yaml`, `operations.archive`). Where it says nothing:

1. `openspec archive <name> --yes`. The CLI applies every kind of delta (ADDED, MODIFIED, REMOVED, RENAMED) mechanically and refuses a MODIFIED block that would drop a scenario the main spec still has.
2. Check the result with `git diff --stat openspec/specs`: only the capabilities the change touches.
3. Only if the CLI refuses: sync the specs with the `openspec-sync-specs` skill, then `openspec archive <name> --yes --skip-specs`.

## 3. Bring the artifacts up to date

Only what the change made untrue or incomplete. Start from the brief's "Docs and ADRs affected" (with OpenSpec the brief is `grilling.md` in the archived change: read its header line and that section now if this session has not), then search for the changed behaviour, names and commands (`grep -rn` in `docs/`, `README.md`, `CLAUDE.md`) instead of reading the docs.

| Artifact | When |
|---|---|
| `docs/`, `README.md` | they describe the old state, or the change adds something they should explain: the model, reasons and links, no restated requirements |
| ADR | a decision that is hard to reverse or that later work must respect, the rationale in `design.md` included; a superseded ADR keeps its text, its status line points to the new one |
| Open questions, known issues | the change settles one |
| Roadmap | as the skill says |
| Changelog | the project keeps one |
| `CLAUDE.md` | a command or a convention it states changed: update it. One new line that would prevent a likely mistake: propose it, add it only on a yes |

Run the project's quiet checks again if anything they cover changed. List in a few lines what was updated and what was checked and left.

## 4. Commit, push, pull request

**With git.** Show in a few lines what goes into the commit (`git status --short`, grouped). Ask with `AskUserQuestion`: commit, push and open a pull request into `develop`, for a `hotfix/` into `main` (recommended); commit only; not yet.

- **Commit:** everything of this change, one Conventional Commit (`<type>(<scope>): <summary>`), with the attribution lines the session gives. Never commit files that look like secrets.
- **Push:** `git push -u origin <branch>`.
- **Pull request:** `gh pr create --base develop` (a `hotfix/`: `--base main`), short: what the skill lists, and the checks that passed. `Refs #<n>` for an issue (a merge into `develop` does not close it; closing it is the user's call). Step 5 adds the token audit to it. Then follow the app's rules for a new pull request. No remote or no `gh`: commit only, and say so.

**Without git.** No commit: report the changed and created files, the diff against the backup, the backup's path and how to undo.

## 5. Audit, quality and journal

The last step of the work, whatever the answer in step 4 was. Read `~/.claude/dpr/shared/token-audit.md` and follow it with the skill's `--flow`, the size of the change and the quality counters: the review's findings and the user's remarks from this session, the late questions from the brief and this session.

## 6. Close

Report in a few lines: what was done, the artifacts updated, the pull request link, the journal entries, what is left and what still needs the user. The flow is over, unless the skill says what follows.

**The work folder** (`start.md`) goes last: once the change is committed and pushed (no remote: committed), delete the folder of this change and no other. The commit, the pull request and the archived change hold what matters. Keep it, and say why in the report, if the commit or the push still waits, if there is no git (the backup is in it), or if it holds what is still to be read: `rollout.md`, `live-log.md` or `redesign.md`.

**Next,** the last line, only if the project has a roadmap with statuses: the next phase and the command that starts it, by `~/.claude/dpr/shared/handoff.md` → The next phase of a roadmap, counting this change as it now stands in the table. For example: "Next: #7 `db-backups`, after the merge: `/dpr-chore db-backups`". Live steps of this change still wait for the merge: they come first in the line. This change completes a milestone whose exit is a release: name `/dpr-release` before the next phase. Only the line: do not start the phase.
