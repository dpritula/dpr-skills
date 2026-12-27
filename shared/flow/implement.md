# Flow: who does the work

Shared by `/dpr-feature`, `/dpr-fix`, `/dpr-chore` and `/dpr-bootstrap` (installed at `~/.claude/dpr/shared/flow/implement.md`). Read when the work starts.

- **This session,** by default.
- **One implementation subagent,** when the plan names a stronger model than this session's.
- **One subagent per group,** when `tasks.md` has more than two groups, and always in `/dpr-feature` M and `/dpr-bootstrap`: this session is then the **conductor**. It writes no product code itself and holds only the plan, the subagents' short reports and the check results, so its context stays small however many groups there are.

The skills ask for these subagent models and efforts, including models above the session's own: set them as written. Subagents run in the foreground.

`dpr-worker` has only file, search and shell tools, so its context starts small. Work that needs more (the web, a browser, a connector), or a missing `dpr-worker` type (for reviews and fixes too): use `general-purpose` and record it for the final summary. If a subagent cannot start on its model, start it on this session's model instead and record that too.

## An implementation subagent

`Agent` with `subagent_type` `dpr-worker`, the model and effort from the plan, `description` `Implement <name>`. Its prompt: the brief's path (for an S change: the plan and the acceptance criteria in a few lines, with the files), the skill's rules for whoever does the work, verbatim, the check command, and "Do not commit. Report in at most 10 lines."

## Task groups

For each group of `tasks.md` that has open tasks, in order: `Agent` with `subagent_type` `dpr-worker`, `model` and `effort` from the group header, `description` `Group <N>: <group name>` (the token audit sorts subagents by it). Its prompt, filled in, plus the skill's rules for whoever does the work if it has any, and nothing more:

> Implement task group <N> of the OpenSpec change `<name>` (branch `<branch>`, repository root `<path>`, artifacts in `openspec/changes/<name>/`). Your tasks, copied from `tasks.md`:
>
> <the group's section of `tasks.md`, verbatim: heading, `> Model:` line and its tasks>
>
> Read only what these tasks need: the spec scenarios and design sections they name (find them with `grep -n`, read with offset and limit), and the code they point to, the same way. Read in windows of at most ~150 lines around the `grep -n` hit, never a range you have already read; read a test file's shared helpers once. Do not run `openspec instructions` and do not read the proposal, `grilling.md` or other groups' tasks. Do the tasks in order. Each task names its scenarios, where the code goes, the existing code to follow, the project rules that apply and its check. Write the tests for your scenarios first, one per scenario with the scenario's name in the test title, and see them fail before you make them pass; tests that earlier groups wrote for these scenarios already exist: make them pass. Never weaken, skip or delete a test; if a test looks wrong, stop and report it. Follow the project's `CLAUDE.md`. Run checks with quiet output and read only the failures. Mark each task `- [x]` in `tasks.md` when its check passes. Do not commit. Report in at most 10 lines: tasks done, checks run and their results, deviations from the tasks, open problems.

**Groups of a plan file** (`/dpr-bootstrap`) go the same way, with the plan in place of `tasks.md`. Their prompt opens with "Implement task group <letter> of the plan `<plan path>` (branch `<branch>`, repository root `<path>`)", leaves out what it says about scenarios and their tests if the group has none, and does not ask to mark tasks: the plan lies outside the repository, so you tick them yourself after the group's check.

After each group:

1. Run the group's `Check:` command yourself, with quiet output. A subagent's report is not proof.
2. On failure, send the failing output's essence to the same subagent (`SendMessage`), at most twice. If it still fails, or the failure shows a gap in the artifacts, ask the user with `AskUserQuestion` (recommended option first).
3. A question about behaviour that the artifacts do not answer, from a subagent or a check, goes to the user the same way. The answer goes into the spec, design, plan or task where it belongs, then back to the subagent.
4. Advance the task list.

A group's check runs only that group's tests: the type check and the full suite may fail until the last group is done.
