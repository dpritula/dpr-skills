# Phase 3: Apply, review and the user's check

Input: the change name and the branch. The ground rules of `SKILL.md` (next to this folder) apply.

This session runs on Sonnet and is the **conductor**. It writes no product code itself: every task group, and the review, goes to a fresh subagent on the model the work needs. The conductor holds only the plan, the subagents' short reports and the check results, so its context stays small however many groups there are.

The skill asks for these subagent models and efforts, including models above the conductor's own: set them as written.

No commits in this phase.

## 1. Check the start

The current branch must be the change's branch. `git status --porcelain` may show only work of this change already in progress (a resumed apply): name it in one line. Anything else: stop and ask.

## 2. Load the plan

Run `openspec instructions apply --change <name> --json` for the progress. Read `tasks.md`: the group headings, their `> Model:` lines, their tasks and which are open; you paste each group's section into its subagent's prompt. Do not read the other artifacts or `grilling.md`: the subagents read what their tasks need.

Show the plan in the task list: one step per open group with its model, then review, the user's check and finish.

## 3. Run the groups in order

For each group that has open tasks, start a subagent with the `Agent` tool: `subagent_type` `dpr-worker`, `model` and `effort` from the group header, `description` `Group <N>: <group name>` (the token audit sorts subagents by it), in the foreground. Its prompt, filled in and nothing more:

> Implement task group <N> of the OpenSpec change `<name>` (branch `<branch>`, repository root `<path>`, artifacts in `openspec/changes/<name>/`). Your tasks, copied from `tasks.md`:
>
> <the group's section of `tasks.md`, verbatim: heading, `> Model:` line and its tasks>
>
> Read only what these tasks need: the spec scenarios and design sections they name (find them with `grep -n`, read with offset and limit), and the code they point to, the same way. Read in windows of at most ~150 lines around the `grep -n` hit, never a range you have already read; read a test file's shared helpers once. Do not run `openspec instructions` and do not read the proposal, `grilling.md` or other groups' tasks. Do the tasks in order. Each task names its scenarios, where the code goes, the existing code to follow, the project rules that apply and its check. Write the tests for your scenarios first, one per scenario with the scenario's name in the test title, and see them fail before you make them pass; tests that earlier groups wrote for these scenarios already exist: make them pass. Never weaken, skip or delete a test; if a test looks wrong, stop and report it. Follow the project's `CLAUDE.md`. Run checks with quiet output and read only the failures. Mark each task `- [x]` in `tasks.md` when its check passes. Do not commit. Report in at most 10 lines: tasks done, checks run and their results, deviations from the tasks, open problems.

`dpr-worker` has only file, search and shell tools, so its context starts small. A group whose tasks need more (the web, a browser, a connector), or a missing `dpr-worker` type (for reviews and fixes too): use `general-purpose` and record it for the final summary.

If the subagent cannot start on the header's model, start it on the conductor's model instead and record that for the final summary.

After each group:

1. Run the group's `Check:` command yourself, with quiet output. A subagent's report is not proof.
2. On failure, send the failing output's essence to the same subagent (`SendMessage`), at most twice. If it still fails, or the failure shows a gap in the artifacts, ask the user with `AskUserQuestion` (recommended option first).
3. A question about behaviour that the artifacts do not answer, from a subagent or a check, goes to the user the same way. The answer goes into the spec, design or task where it belongs, then back to the subagent.
4. Advance the task list.

A group's check runs only that group's tests: the type check and the full suite may fail until the last group is done.

## 4. Final checks

When all tasks are marked done, run the project's full checks (for example `pnpm verify:quiet` and the integration tests its conventions name) and `openspec validate <name> --strict`. A failure goes to the subagent of the group it belongs to, the same way as in step 3.

## 5. Review

The artifacts were committed by the propose phase, so the uncommitted diff is the implementation. Start one fresh subagent: `subagent_type` `dpr-worker`, `model` `opus`, `effort` `high`, `description` `Review: <name>`, in the foreground. It reviews alone: no `code-review` skill and no subagents of its own, since a nested agent inherits Opus and repeats the review at the same price. Its prompt, filled in:

> Review the uncommitted implementation of the OpenSpec change `<name>` (branch `<branch>`, repository root `<path>`). You did not write it. Do it yourself: do not invoke skills and do not start subagents. Check, against the change's specs, design and tasks (`openspec/changes/<name>/`) and the project's `CLAUDE.md` and the conventions it links: correctness bugs; behaviour that departs from a spec scenario; edge cases the specs name but the code misses; project rules broken; tests that do not actually prove their scenario. See the diff with `git diff` and `git status --short` (new files are untracked). Do not edit files. Run this and include its output:
>
> ```bash
> grep -h '^#### Scenario:' openspec/changes/<name>/specs/*/spec.md | sed 's/^#### Scenario: *//' \
>   | while IFS= read -r s; do git grep --untracked -qF "$s" -- '*test*' || echo "no test: $s"; done
> ```
>
> Report at most 15 findings, most severe first, each: `file:line`, the problem, a concrete failure scenario, the proposed fix. Then the script's output. Nothing else.

Post the findings to the user, each with its one-line fix. Ask with `AskUserQuestion` (`multiSelect`) which to fix; recommend fixing all real bugs. Group the chosen fixes by area (package or feature folder) and give each area's fixes to one `dpr-worker` subagent in one prompt: the findings verbatim, the files, the check to run, and this reading rule: "Start from each finding's `file:line`: find the place with `grep -n` and read windows of at most ~150 lines around it, never a range you have already read, never a whole file." Model: `sonnet`, effort `medium`; `opus` only for a fix that changes an algorithm, concurrency, money or data-integrity logic, not merely because it touches files an `opus` group wrote. `description`: `Fix: <area>`. Then re-run the checks of the areas touched and the project's full quiet checks.

## 6. The user checks the result

Tell the user how to see the change working (the project's start command, the pages or endpoints to try, the scenarios worth trying by hand) and wait for their verdict. Each problem they report goes to a subagent the same way (grouped by area, Sonnet unless the fix needs Opus by the rule above); a report that shows a gap in the specs also updates the spec or design, so the archive stays true. Check again after each fix.

## 7. Go on to finish

When the user is satisfied, post a short summary: the groups and their models (note any fallback), the checks and their results, the review findings fixed and left, deviations from the artifacts.

Then read `phases/finish.md` and follow it in this session: the user's approval of the result is the go-ahead, and the commit still waits for its own yes. Finish is yours to do, without subagents.
