# Phase 4: Finish

Input: the change name and the branch. The ground rules of `SKILL.md` (next to this folder) apply.

The implementation is reviewed and the user is satisfied with it. This phase archives the change, then commits, pushes and opens the pull request on the user's command.

## 1. Check the start

The current branch must be the change's branch, and every task in `tasks.md` done. Otherwise stop and ask.

## 2. Archive

Follow the project's archive rules (`openspec/config.yaml`, `operations.archive`). Where it says nothing:

1. `openspec archive <name> --yes`. The CLI applies every kind of delta (ADDED, MODIFIED, REMOVED, RENAMED) mechanically and refuses a MODIFIED block that would drop a scenario the main spec still has.
2. Check the result with `git diff --stat openspec/specs`: only the capabilities the change touches.
3. Only if the CLI refuses: sync the specs with the `openspec-sync-specs` skill, then `openspec archive <name> --yes --skip-specs`.

Then the judgement part: `docs/` reflect the change (model, reasons and links, no restated requirements); resolved items leave the open-questions doc; the rationale in `design.md` that later work needs is in an ADR or a doc; the roadmap row shows the change as done, with its final scope (with a `/dpr-roadmap` roadmap: the status in the overview table, and the card's scope if it changed).

## 3. Commit, push, pull request

Show in a few lines what goes into the commit (`git status --short`, grouped). Ask with `AskUserQuestion`: commit, push and open a pull request into `develop` (recommended); commit only; not yet.

- **Commit**: everything of this change, one Conventional Commit (`feat(<scope>): <summary>`), with the attribution lines the session gives. Never commit files that look like secrets.
- **Push**: `git push -u origin <branch>`.
- **Pull request**: `gh pr create --base develop`, with a short body: what the change delivers, the link to the archived change, the checks that passed. Step 4 adds the token audit to it. Then follow the app's rules for a new pull request.

## 4. Token audit and insights

The last step, whatever the answer in step 3 was. Read `~/.claude/dpr/shared/token-audit.md` and follow it with `--flow feature` and the size from the brief (`openspec/changes/archive/*-<name>/grilling.md`, its second line; an S change has no brief: `S`). One more row for its insights table:

| Signal | Effective | Overhead |
|---|---|---|
| Cost split | review and fixes small next to groups | fixes rivalling groups (the review found much: the spec or the groups were weak); grill or propose heavy for the change's size |

Report in one line what was done, with the PR link. The flow is over.
