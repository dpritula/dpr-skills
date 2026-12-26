# Flow: the mini-spec of an S change

Shared by `/dpr-feature`, `/dpr-fix` and `/dpr-chore` (installed at `~/.claude/dpr/shared/flow/mini-spec.md`). For an S change with OpenSpec, once the user has approved the plan in chat.

1. Invoke `openspec-propose` with `args`: the change name; "an S change: write `proposal.md`, the delta specs and `tasks.md` only, no `design.md`; a flat task list without model headers, each task naming its scenarios as `<spec>: "<Scenario name>"`, tests first; do not ask questions, the plan is approved"; and the approved plan.
2. `openspec validate <name> --strict`. Fix what it reports.
3. Coverage; fix every line printed:

   ```bash
   bash ~/.claude/dpr/shared/scripts/check_scenarios.sh <name> tasks
   ```

No separate review and no commit of the artifacts: they go into the change's one commit.
