# Git flow: branches and pull requests

Shared by every dpr skill that touches git (installed at `~/.claude/dpr/shared/git-flow.md`). The rules are fixed for every dpr project; a project does not override them. Only an explicit decision of the user in chat departs from them, once.

## Branches

| Branch | Purpose | Cut from | Merged into |
|---|---|---|---|
| `main` | Released state | - | - |
| `develop` | Integration branch; may feed a test environment (a project decision, no effect on the rules) | `main` | - |
| `feat/<name>` | A feature, or the bootstrap (`feat/bootstrap`) | `develop` | `develop`, by pull request |
| `fix/<name>` | A fix | `develop` | `develop`, by pull request |
| `chore/<name>` | Work that is neither a feature nor a fix: CI, docs, refactoring, dependencies | `develop` | `develop`, by pull request |
| `release/<name>` | Release preparation; reserved, no dpr skill creates it yet | `develop` | by the user |

- `<name>` is kebab-case; for a roadmap change it is the change name.
- All work happens in its own branch. Nothing is committed to `main` or `develop` directly.
- Every pull request targets `develop`. Never open one into `main`.
- The user merges pull requests. A skill never merges, never force-pushes, never deletes a branch of the user's.
- Syncing `main` and `develop` (release merges, back-merges) is the user's manual job: no skill does it.

## Starting work

1. `git status --porcelain` must be clean, else stop and ask (never stash, reset or discard on your own).
2. `git fetch origin --prune`, `git switch develop`, `git pull --ff-only` (a failed fast-forward: stop and ask).
3. `git switch -c <prefix><name>`. Do not push.

No `develop` in an existing repository: stop and offer `git branch develop <default branch>`, pushed only on a separate yes. Without a yes, do not continue. A new repository gets both branches from the start (`git init -b main`, root commit, `git branch develop`).

## Finishing

Commit and push only on the user's command. `gh pr create --base develop`. Commit messages: Conventional Commits.
