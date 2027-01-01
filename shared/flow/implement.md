# Flow: who does the work

Shared by `/dpr-feature`, `/dpr-fix`, `/dpr-chore` and `/dpr-bootstrap` (installed at `~/.claude/dpr/shared/flow/implement.md`). Read when the work starts.

- **This session,** by default.
- **One implementation subagent,** when the plan names a stronger model than this session's.
- **One subagent per group,** when `tasks.md` has more than two groups, and always in `/dpr-feature` M and `/dpr-bootstrap`: this session is then the **conductor**. It writes no product code itself and holds only the plan, the subagents' short reports and the check results, so its context stays small however many groups there are.

The skills ask for these subagent models and efforts, including models above the session's own: set them as written. A subagent may start in the background whatever the call asks for: start nothing that depends on it, end the turn, and go on when its report arrives.

`dpr-worker` has only file, search and shell tools, so its context starts small. Work that needs more (the web, a browser, a connector), or a missing `dpr-worker` type (for reviews and fixes too): use `general-purpose` and record it for the final summary. If a subagent cannot start on its model, start it on this session's model instead and record that too.

**Outside facts go in the prompt.** A subagent never fetches a page this change has already read. When its work relies on one, add to its prompt the facts it needs, from the task, the design or the brief, and the path of the saved page in `pages/` of the work folder, or beside the plan file (`grill-session.md` → Research before asking) with "search it with `grep -n`, do not fetch it". A page nobody has saved yet: save it there yourself first.

## An implementation subagent

`Agent` with `subagent_type` `dpr-worker`, the model and effort from the plan, `description` `Implement <name>`. Its prompt: the brief's path (for an S change: the path of `plan.md`, and with OpenSpec the change folder), the skill's rules for whoever does the work, verbatim, the check command, and "Do not commit. Report in at most 10 lines."

## Task groups

For each group of `tasks.md` that has open tasks, in order: `Agent` with `subagent_type` `dpr-worker`, `model` and `effort` from the group header, `description` `Group <N>: <group name>` (the token audit sorts subagents by it). Its prompt, filled in, plus the skill's rules for whoever does the work and the outside facts, if there are any, and nothing more:

> Implement task group <N> of the OpenSpec change `<name>` (branch `<branch>`, repository root `<path>`, artifacts in `openspec/changes/<name>/`). Your tasks, copied from `tasks.md`:
>
> <the group's section of `tasks.md`, verbatim: heading, `> Model:` line and its tasks>
>
> Read only what these tasks need: the spec scenarios and design sections they name (find them with `grep -n`, read with offset and limit), and the code they point to, the same way. Read in windows of at most ~150 lines around the `grep -n` hit, never a range you have already read; read a test file's shared helpers once. Do not run `openspec instructions` and do not read the proposal, `grilling.md` or other groups' tasks. Do the tasks in order. Each task names its scenarios, where the code goes, the existing code to follow, the project rules that apply and its check. Write the tests for your scenarios first, one per scenario with the scenario's name in the test title, and see them fail before you make them pass (a test of code that already exists: as its task says); tests that earlier groups wrote for these scenarios already exist: make them pass. Never weaken, skip or delete a test; if a test looks wrong, stop and report it. Follow the project's `CLAUDE.md`. Run checks with quiet output and read only the failures. Mark each task `- [x]` in `tasks.md` when its check passes. Do not commit. Report in at most 10 lines: tasks done, checks run and their results, deviations from the tasks, open problems.

**Groups of a plan file** (`/dpr-bootstrap`) go the same way, with the plan in place of `tasks.md`. Their prompt opens with "Implement task group <letter> of the plan `<plan path>` (branch `<branch>`, repository root `<path>`)", leaves out what it says about scenarios and their tests if the group has none, and does not ask to mark tasks: the plan lies outside the repository, so you tick them yourself after the group's check.

After each group:

1. Run the group's `Check:` command yourself, with quiet output. A subagent's report is not proof.
2. On failure, send the failing output's essence to the same subagent (`SendMessage`), at most twice, and only right after its report, before the next group starts; anything later is a late fix (below). If it still fails, or the failure shows a gap in the artifacts, ask the user with `AskUserQuestion` (recommended option first).
3. A question about behaviour that the artifacts do not answer, from a subagent or a check, goes to the user the same way. The answer goes into the spec, design, plan or task where it belongs, then back to the subagent. A statement about existing code that proves wrong: look at the code yourself and correct every artifact that repeats it, since later groups read them; ask the user only if behaviour or scope changes.
4. Advance the task list.

**A late fix** (a failure in the final checks, a scenario without a test, anything found after the next group has started) goes to a fresh `dpr-worker`, never to a finished one: waking it after more than 5 minutes writes its whole context again. `description`: `Fix: <area>`; the model by `models.md`. The prompt holds the failure, the scenarios concerned by name, the files, the check to run, the reading rule of `review.md` → The findings, "Never weaken, skip or delete a test", and "Do not commit. Report in at most 10 lines." Then run the check yourself. Two failed attempts: ask the user, as in point 2. Review findings and the user's remarks go by `review.md`, to fresh subagents too.

A group's check runs only that group's tests: the type check and the full suite may fail until the last group is done.

## Every scenario has a test

With OpenSpec, once the work is done:

```bash
bash ~/.claude/dpr/shared/scripts/check_scenarios.sh <name> tests
```

It prints nothing when every scenario's name stands in a test title. A scenario it prints needs its test before the review.
