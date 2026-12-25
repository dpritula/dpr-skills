# Phase 2: Propose (M with OpenSpec)

Input: the change name, the branch, and the brief at `.git/dpr-fix/<name>/brief.md`. The ground rules of `SKILL.md` (next to this folder) apply.

Follow `~/.claude/skills/dpr-feature/phases/propose.md`, steps 1–6, with these differences. Where it says "`SKILL.md`", the brief or the next phase, this file wins.

- **The brief** is the path above. It holds a finished diagnosis: do not repeat the diagnosis or question its decisions. When moving it into the change as `grilling.md` (step 4), leave the other files of the work folder where they are.
- **Artifacts in proportion.** Tell `openspec-propose` that this is a bug fix:
  - `proposal.md`: the problem, the root cause and the fix, half a page;
  - delta specs: only the behaviour that was wrong or missing, with the brief's acceptance criteria as scenarios, the reported case first;
  - `design.md`: only when the brief records a choice between variants or a change of a contract, schema or concurrency; otherwise tell it to write none;
  - `tasks.md`: usually one to three groups. The first task writes the regression test for the reported case and sees it fail for the right reason (start from the reproduction in the work folder). No separate group for shared contracts unless the fix changes them.
- **The commit** of the artifacts: `docs(openspec): propose <name>`, only on the user's command.

**Hand off** by `~/.claude/dpr/shared/handoff.md` with `<skill>` = `dpr-fix`. Next phase: `fix`. Model and effort: from the brief's header line, never above this session's; with more than two groups, Sonnet as a conductor. `permission_mode`: `"acceptEdits"`, or inherited if yours is lower. Prompt inputs: "with OpenSpec".
