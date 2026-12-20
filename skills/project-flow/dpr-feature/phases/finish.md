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

Then the judgement part: `docs/` reflect the change (model, reasons and links, no restated requirements); resolved items leave the open-questions doc; the rationale in `design.md` that later work needs is in an ADR or a doc; the roadmap row shows the change as done, with its final scope.

## 3. Token audit

Run the skill's audit script from the repository root, with quiet output:

```bash
python ~/.claude/skills/dpr-feature/scripts/token_audit.py <name> --base <base>
```

`<base>` is the branch the pull request goes into (for example `develop`). It prints a Markdown table of the change's cost by phase and model, the Opus share and the cost per 1K changed TypeScript lines. Show it to the user and keep it for the pull request body. If it finds no sessions, say so in one line and go on: the audit never blocks the finish.

## 4. Commit, push, pull request

Show in a few lines what goes into the commit (`git status --short`, grouped). Ask with `AskUserQuestion`: commit, push and open a pull request into the base branch (recommended); commit only; not yet.

- **Commit**: everything of this change, one Conventional Commit (`feat(<scope>): <summary>`), with the attribution lines the session gives. Never commit files that look like secrets.
- **Push**: `git push -u origin <branch>`.
- **Pull request**: `gh pr create --base <base>`, with a short body: what the change delivers, the link to the archived change, the checks that passed, and the token audit table under a `Token audit` heading. Then follow the app's rules for a new pull request.

Report in one line what was done, with the PR link. The flow is over.
