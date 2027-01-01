# Flow: write the OpenSpec artifacts

Shared by `/dpr-feature`, `/dpr-fix` and `/dpr-chore` (installed at `~/.claude/dpr/shared/flow/propose.md`); `/dpr-bootstrap` uses it for its walking skeleton. The propose phase of each skill names the brief, its differences and the handoff, and wins over this file.

The brief is the result of work the user already went through: do not ask again about anything it settles, and do not repeat its research or diagnosis.

## 1. Check the start

`git branch --show-current` must be the change's branch, and `git status --porcelain` clean, except for the roadmap with this change's row set to `In progress` (`start.md`) and a spike made for this change (`docs/spikes/`). Otherwise stop and ask. Without git there is no branch to check and no commit in step 6: approval alone starts the next phase.

## 2. Read the brief

Read the brief up to the `## Audit` line; the audit is not for this phase. Then run `bash ~/.claude/dpr/shared/scripts/check_context.sh <brief path>`: a line it prints no longer matches the code, so read that source and correct the brief. Take each Context line by what it asks for:

- **The line states the fact** (`as is`): use it as it stands, quotes verbatim. An artifact needs more than the line says: open the source, never fill the gap by a guess.
- **The change edits this code, or the line only points:** find the anchor with `grep -n` and read that section or symbol with offset and limit.

No file is printed whole, with `cat` or a Read without a range, unless it is short and the change rewrites most of it. The session that wrote the brief has read this code already.

Search beyond the pointers only for what the brief does not cover. Add each source you had to find this way to the Context as a new pointer, in the same form, so the gap is visible and the record complete.

## 3. Write the artifacts

Invoke the `openspec-propose` skill with `args` containing: the change name; a statement that scope, behaviour and edge cases are already settled with the user, so it does not ask again about anything the brief decides; the brief's path (read it from disk, do not paste it); the skill's differences, if it has any; and the length rules and the task format below, always. The project's `openspec/config.yaml` adds its specifics (which areas need Opus, check commands, project rules) and wins where it says more.

**Questions come in one round, before writing.** The user has to switch to this session to answer, so do not ask one at a time while writing. After step 2, list everything the brief and its pointers leave open; decide the minor points yourself as assumptions; ask the rest in a single `AskUserQuestion` round (up to 4 questions, recommended option first; anything beyond 4 as text with a proposed value). Put the answers in the brief before invoking `openspec-propose`: the decision in its section, its source "asked during propose" under **Decision trail**. Ask again during writing only if something blocks the artifacts and could not be seen in advance.

**Length.** The artifacts are read by the user once and by every subagent in parts, so each fact stands in one of them, where it is needed first:

| Artifact | Holds | Leaves out |
|---|---|---|
| `proposal.md` | why, what changes, the capabilities touched; half a page | behaviour (specs), reasons of the solution (design) |
| delta specs | the requirements and scenarios this change adds or alters; every edge case the brief settles | how it is built |
| `design.md` | the decisions with their reasons, one line per rejected alternative, contracts and data shapes several groups share | the brief's discussion, a description of existing code, code the tasks will write |
| `tasks.md` | the format below, each task in a few lines | scenario texts and design reasons: name them, do not repeat them |

Shorter never means vaguer. The subagents do not read the brief: whatever they need from it (a decision, a limit, a fact from an outside page) must stand in a spec, the design or a task.

**Task format** (the project's own task rules win where they say more):

- Groups follow packages or layers, in dependency order. Under each group heading, one line: `> Model: <opus|sonnet|haiku> · Effort: <low|medium|high> · Check: <quiet command that proves the group>`, chosen by `~/.claude/dpr/shared/flow/models.md` → Writing.
- The first group writes only the shared contracts and types. Every group then starts with a task that writes the tests for the scenarios its own tasks cover, sees them fail, and makes them pass in the tasks that follow. No group writes the tests of another layer: one agent writing every test reads the whole change and its context grows past what a group needs. A test that proves a scenario carries the scenario's name in its title.
- The wiring (composition root, routes, registration, navigation) and the end-to-end tests are never one group. The wiring group proves itself by its own tests at the lowest level that shows the parts connected. The end-to-end tests come after it in a group of their own, split by user flow when there are more than about five scenarios. Such a test may pass at once, since the code is there: its task then says to break what the test proves, see it fail, and restore it.
- One task is one behaviour, endpoint, component or module. Each task names: the scenarios it covers, as `<spec>: "<Scenario name>"`; where the code goes and the existing code to follow; the project rules that apply to it (audit, progress feedback, confirmations, shared UI components, settings hints, whatever the project's conventions list); and its check.
- Every new or changed scenario of the delta specs is named by at least one task; one that a MODIFIED block only repeats is not.
- The last tasks update the affected docs and run the project's full checks.

## 4. Check the artifacts

1. Move the brief into the change: `openspec/changes/<name>/grilling.md`. Other files of the work folder stay where they are.
2. `openspec validate <name> --strict`. Fix what it reports.
3. Coverage and model lines; fix every line printed:

   ```bash
   bash ~/.claude/dpr/shared/scripts/check_scenarios.sh <name> tasks
   ```

4. **Nothing lost or changed on the way.** Go through the brief from the top to `## Context`, statement by statement: each decision, edge case, non-goal and assumption, and each `as is` fact a task relies on, stands in a spec, the design or a task with the same meaning, numbers and names. Add what is missing; correct what was softened, widened or reworded into something else. A departure you made on purpose goes to step 5.

## 5. Present for review

This is the single review point of the artifacts. Post, on one screen:

- the artifacts (proposal, specs, design if there is one, tasks, `grilling.md`) as links, one line each;
- where they depart from the brief or add to it, and why;
- the risks and the places that deserve the user's closest look;
- the task groups: name, task count, model and effort.

Stop and wait for the user. Make the changes they ask for, here, and re-run step 4 after each round.

## 6. Commit the artifacts

When the user approves, ask with `AskUserQuestion`: commit the artifacts and start the next phase in a new session (recommended); commit only; not yet. On a commit answer, commit only `openspec/changes/<name>/`, the roadmap if its row was set to `In progress`, and a spike made for this change, with a Conventional Commit such as `docs(openspec): propose <name>`. Do not push.

Then hand off as the skill's propose phase says.
