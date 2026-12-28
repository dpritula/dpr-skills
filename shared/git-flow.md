# Git flow: branches and pull requests

Shared by every dpr skill that touches git (installed at `~/.claude/dpr/shared/git-flow.md`). The rules are fixed for every dpr project; a project does not override them. Only an explicit decision of the user in chat departs from them, once.

## Branches

| Branch | Purpose | Cut from | Merged into |
|---|---|---|---|
| `main` | Released state | - | - |
| `develop` | Integration branch; may feed a test environment (a project decision, no effect on the rules) | `main` | - |
| `feat/<name>` | A feature | `develop` | `develop`, by pull request |
| `fix/<name>` | A fix | `develop` | `develop`, by pull request |
| `chore/<name>` | Work that is neither a feature nor a fix: CI, docs, refactoring, dependencies; the project's bootstrap (`chore/bootstrap`); a spike (`chore/spike-<name>`) | `develop` | `develop`, by pull request |
| `release/<version>` | Preparation of a release by `/dpr-release`: the version, the notes, the record; no other change | `develop`, its tip or an earlier commit | `main`, by pull request |
| `hotfix/<name>` | An urgent fix of what runs in production (below) | `main` | `main`, by pull request |

- `<name>` is kebab-case; for a roadmap change it is the change name.
- All work happens in its own branch. Nothing is committed to `main` or `develop` directly.
- Every pull request targets `develop`, except those of `release/` and `hotfix/`, which target `main`. No other branch gets a pull request into `main`.
- The user merges pull requests. A skill never merges, never force-pushes, never deletes a branch of the user's.
- **The back-merge** of `main` into `develop` is the user's manual job after every merge into `main`: no skill does it. A forgotten one brings a fixed bug back with the next release, so the skill whose branch went into `main` reminds of it, and `/dpr-release` prepares no release from `develop` while `git merge-base --is-ancestor origin/main origin/develop` fails.

## Starting work

1. `git status --porcelain` must be clean.
2. `git fetch origin --prune`, `git switch develop`, `git pull --ff-only origin develop` (named explicitly: a local `develop` may have no upstream; no remote: skip the fetch and the pull). For a `hotfix/` branch the base is `main` in place of `develop`, here and in the next section. Check each command's exit code, do not pipe it away.
3. `git switch -c <prefix><name>`. Do not push.

A new repository gets both branches from the start (`git init -b main`, root commit, `git branch develop`).

Any step that fails: go to the next section.

## An urgent fix

Its branch is `hotfix/<name>`. A fix from `develop` can only be released with everything else that is there, an unfinished feature included. So a fix that cannot wait for the next release starts from `main`.

- **When:** the fault is in production now, and the user says it cannot wait. A fault that can wait is a `fix/`, whatever its severity.
- **`main` must be what runs.** Compare its tip with the version in production (the last entry of `docs/releases.md`, the last tag, or the user's word). They differ after a rollback, or when something was merged and not released: show `git log --oneline <running version>..main` and ask: start from `main` and release those commits too (recommended when they are what the fix repairs); or stop until the user has brought `main` back to what runs.
- **Only the fix.** No refactoring, no upgrade, nothing else from `develop`. Already fixed there: bring over that one fix, not the branch.
- **Afterwards:** `/dpr-release` releases it, and the user merges `main` back into `develop`.

## When the branch cannot be created

Stop before any edit, tell the user what is in the way in one line, and ask with `AskUserQuestion`. Never stash, reset, discard or work around it on your own.

| Obstacle | Options, recommended first |
|---|---|
| Uncommitted changes | the user commits or stashes them, then you retry · stop |
| `develop` cannot fast-forward, or the fetch fails | the user syncs it, then you retry · branch from the local `develop` as it is · stop |
| No `develop` | `git branch develop <default branch>` (pushed only on a separate yes) · stop |
| No git, work on an existing project | work in place with a backup (below) · `git init` with a root commit of the current state, then the normal flow · stop |

**Work in place, no git.** Only for `/dpr-fix` and `/dpr-chore` on an existing project; a feature or a bootstrap needs a repository, and a spike only adds files, so it runs without one. Before the first edit of a file, copy it to the skill's work folder outside the project, under `backup/` with its relative path; list the files you create in `backup/CREATED.txt`. There is no branch, commit or pull request: the result is the changed files, a diff against the backup (`git diff --no-index` or `diff -u`, file by file) and the backup's path, all named in the final report. To undo: copy the backup over, delete what `CREATED.txt` lists. Delete the backup only when the user says so.

## Finishing

Commit and push only on the user's command. `gh pr create --base develop`, for `release/` and `hotfix/` `--base main`. Commit messages: Conventional Commits.
