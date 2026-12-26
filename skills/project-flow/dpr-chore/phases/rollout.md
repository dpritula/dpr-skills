# Phase 5: Rollout

Starts when the user calls `/dpr-chore <name>` after the merge, or says in the finish session that it is merged. Input: `rollout.md` in the work folder. In a new session read the ground rules of `SKILL.md` (next to this folder), and name the session `<name>: Rollout` by `~/.claude/dpr/shared/session-names.md`.

1. **Check the start.** The pull request is merged (`gh pr view <url> --json state,mergedAt,baseRefName`), and what `rollout.md` lists as preconditions holds: the branch that feeds the system has the change, its deploy has finished, and it is this version that runs. Not yet: say what is missing and stop. Syncing `main` is the user's job.
2. **Read** `rollout.md` and `live-log.md`: a logged step never runs twice.
3. **Run the live steps** by `references/live.md` (next to `SKILL.md`): one step, one yes. No live step at all, only a deploy to watch: go to the next point.
4. **Verify** the open statements of "Done when" and "Must stay the same" on the live system, against `baseline.md`.
5. **Something is wrong.** Roll back by the plan on the user's yes. A change needed in the repository, a correction of the runbook included, is a new change from a fresh `develop`: `/dpr-fix` when the cause is unknown, otherwise a small `/dpr-chore`. Never commit to `develop`.
6. **Record.** Ask to update the `## Live changes` section of the pull request (`gh pr edit --body-file`): done, checks, way back. Then rename `rollout.md` to `rollout-done.md`.
7. **Close** in a few lines: what runs now, how it was checked, until when the way back stays open, and what is left to remove later (the old service, the backup). The flow is over. No token audit here: the one of finish covers the work.
