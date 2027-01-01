# Flow: the mini-spec of an S change

Shared by `/dpr-feature`, `/dpr-fix` and `/dpr-chore` (installed at `~/.claude/dpr/shared/flow/mini-spec.md`). For an S change with OpenSpec, once the user has approved the plan in chat.

1. Invoke `openspec-propose` with `args`: the change name; "an S change: write `proposal.md`, the delta specs and `tasks.md` only, no `design.md`; a flat task list without model headers, each task naming its scenarios as `<spec>: "<Scenario name>"`, tests first; do not ask questions, the plan is approved"; and the path of `plan.md` (`brief.md` → The plan of an S change), to be read from disk.
2. Check the artifacts by points 2–4 of `propose.md` → 4. Check the artifacts (read only that section), with `plan.md` in place of the brief. Model lines do not apply.
3. **Stop: the user reads the artifacts.** Post them as links, with the scenarios added or changed and every place where they depart from the approved plan. Then end the turn. Corrections go into the artifacts, and into `plan.md` where they change it: run step 2 again, show what changed and stop again. Only the user's go-ahead given here starts the implementation; the approval of the plan does not cover it, and no product code is edited before.

No review by a subagent and no commit of the artifacts: they go into the change's one commit.
