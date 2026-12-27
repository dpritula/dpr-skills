# Phase 3: Apply, review and the user's check

Input: the change name and the branch. Read `~/.claude/dpr/shared/flow/rules.md` first.

This session runs on Sonnet and is the **conductor** (`~/.claude/dpr/shared/flow/implement.md`, read it now): every task group, and the review, goes to a fresh subagent on the model the work needs. No commits in this phase.

## 1. Check the start and load the plan

The current branch must be the change's branch. `git status --porcelain` may show only work of this change already in progress (a resumed apply): name it in one line. Anything else: stop and ask.

Run `openspec instructions apply --change <name> --json` for the progress. Read `tasks.md`: the group headings, their `> Model:` lines, their tasks and which are open; you paste each group's section into its subagent's prompt. Do not read the other artifacts or `grilling.md`: the subagents read what their tasks need.

Show the plan in the task list: one step per open group with its model, then review, the user's check and finish.

## 2. Run the groups

`implement.md` → Task groups.

## 3. Final checks

When all tasks are marked done, run the project's full checks (for example `pnpm verify:quiet` and the integration tests its conventions name), `openspec validate <name> --strict`, and the check that every scenario has a test:

```bash
bash ~/.claude/dpr/shared/scripts/check_scenarios.sh <name> tests
```

It prints nothing when every scenario's name stands in a test title. Then run the project's own coverage check, if it has one, by `~/.claude/dpr/shared/flow/finish.md` → The project's coverage check: a gap must show now, not after the archive.

A failure, a scenario without a test included, goes to the subagent of the group it belongs to, the same way as after a group.

## 4. Review

The artifacts were committed by the propose phase, so the uncommitted diff is the implementation. Follow `~/.claude/dpr/shared/flow/review.md` with:

- reviewer: `opus`, `high`;
- subject: "the uncommitted implementation of the OpenSpec change `<name>`";
- check list: "against the change's specs, design and tasks (`openspec/changes/<name>/`): correctness bugs; behaviour that departs from a spec scenario; edge cases the specs name but the code misses; tests that do not actually prove their scenario";
- limit: 15.

## 5. The user checks the result

The same file → The user checks the result; add the scenarios worth trying by hand.

## 6. Go on to finish

When the user is satisfied, post a short summary: the groups and their models (note any fallback), the checks and their results, the review findings fixed and left, deviations from the artifacts. Then read `finish.md` next to this file and follow it in this session.
