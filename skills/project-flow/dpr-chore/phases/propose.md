# Phase 2: Propose (M with OpenSpec)

Input: the change name, the branch, and the brief at `.git/dpr-chore/<name>/brief.md`. Read `~/.claude/dpr/shared/flow/rules.md` first.

Follow `~/.claude/dpr/shared/flow/propose.md` with these differences. The research, the approach and the plan are settled: do not repeat or question them.

**Artifacts in proportion.** Tell `openspec-propose` that this is a chore:

- `proposal.md`: the reason, the approach and what stays the same, half a page;
- delta specs: only the statements the chore makes untrue and the new requirements it introduces, their scenarios from "Done when"; nothing about how the work is done;
- `design.md`: only when the brief records a choice between approaches, a data migration or a transition with two states; otherwise tell it to write none;
- `tasks.md`: the repository steps of the brief's plan in their order, each with its check and its way back; usually one to three groups. No separate group for shared contracts unless the chore changes them. **Live steps are not tasks:** they stay in the brief's plan (`grilling.md` after step 4), and `tasks.md` names them in one line at the end, so no subagent runs them and the archive does not wait for the rollout.

**Hand off** by `~/.claude/dpr/shared/handoff.md` with `<skill>` = `dpr-chore`. Next phase: `apply`. Model and effort: from the brief's header line, never above this session's; with more than two groups, Sonnet as a conductor. `permission_mode`: `"acceptEdits"`, or inherited if yours is lower. Prompt inputs: "with OpenSpec".
