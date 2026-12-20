# Phase 2: Propose

Input: the change name, the branch, and the brief at `.git/dpr-feature/<name>.md`. The ground rules of `SKILL.md` (next to this folder) apply; read its "Handoff to the next phase" section only when you reach step 7.

The brief is the result of a grilling session the user already went through: do not ask again about anything it settles.

## 1. Check the start

`git branch --show-current` must be the change's branch, and `git status --porcelain` clean. Otherwise stop and ask.

## 2. Read the brief

Read the brief up to the `## Audit` line; the audit is not for this phase. Then read what its Context points to, and only that: find each anchor with `grep -n` and read that section or symbol with offset and limit, not the whole file.

Search beyond the pointers only for what the brief does not cover. Add each source you had to find this way to the Context as a new pointer, in the same form, so the gap is visible and the record complete.

## 3. Write the artifacts

Invoke the `openspec-propose` skill with `args` containing: the change name; a statement that a grilling session already settled scope, behaviour and edge cases with the user, so it does not ask again about anything the brief decides; the brief's path (read it from disk, do not paste it); and the task format below, always. The project's `openspec/config.yaml` adds its specifics (which areas need Opus, check commands, project rules) and wins where it says more.

**Questions come in one round, before writing.** The user has to switch to this session to answer, so do not ask one at a time while writing. After step 2, list everything the brief and its pointers leave open; decide the minor points yourself as assumptions; ask the rest in a single `AskUserQuestion` round (up to 4 questions, recommended option first; anything beyond 4 as text with a proposed value). Put the answers in the brief before invoking `openspec-propose`: the decision under **Decisions**, its source "asked during propose" under **Decision trail**. Ask again during writing only if something blocks the artifacts and could not be seen in advance.

**Task format** (the project's own task rules win where they say more):

- Groups follow packages or layers, in dependency order. Under each group heading, one line: `> Model: <opus|sonnet|haiku> · Effort: <low|medium|high> · Check: <quiet command that proves the group>`. `sonnet` is the default: work that follows existing patterns (contracts, CRUD, migrations, texts, UI from shared components) and the tests for it. `opus` only for new algorithms, concurrency, money and data-integrity logic, and anything the brief marks as subtle, tests of that logic included. `haiku` only for purely mechanical edits. Effort: `medium` by default, `high` only for a group the brief marks as subtle, `low` for docs and mechanical edits. An Opus group costs about twice a Sonnet one, and high effort adds thinking on every call: pick them where the work needs them, not by habit.
- The first group writes only the shared contracts and types. Every group then starts with a task that writes the tests for the scenarios its own tasks cover, sees them fail, and makes them pass in the tasks that follow. No group writes the tests of another layer: one agent writing every test reads the whole change and its context grows past what a group needs. A test that proves a scenario carries the scenario's name in its title.
- One task is one behaviour, endpoint, component or module. Each task names: the scenarios it covers, as `<spec>: "<Scenario name>"`; where the code goes and the existing code to follow; the project rules that apply to it (audit, progress feedback, confirmations, shared UI components, settings hints, whatever the project's conventions list); and its check.
- Every scenario of the delta specs is named by at least one task.
- The last tasks update the affected docs and run the project's full checks.

## 4. Check the artifacts

1. Move the brief into the change: `openspec/changes/<name>/grilling.md`.
2. `openspec validate <name> --strict`. Fix what it reports.
3. Coverage: every scenario named by a task.

   ```bash
   grep -h '^#### Scenario:' openspec/changes/<name>/specs/*/spec.md | sed 's/^#### Scenario: *//' \
     | while IFS= read -r s; do grep -qF "\"$s\"" openspec/changes/<name>/tasks.md || echo "uncovered: $s"; done
   ```

   Every group heading in `tasks.md` has its `> Model:` line. Fix the gaps.

## 5. Present for review

This is the single review point of the change. Post, on one screen:

- the artifacts (proposal, specs, design, tasks, `grilling.md`) as links, one line each;
- where the artifacts depart from the brief or add to it, and why;
- the risks and the places that deserve the user's closest look;
- the task groups: name, task count, model and effort.

Stop and wait for the user. Make the changes they ask for, here, and re-run step 4 after each round.

## 6. Commit the artifacts

When the user approves, ask with `AskUserQuestion`: commit the artifacts and start apply in a new session (recommended); commit only; not yet. On a commit answer, commit only `openspec/changes/<name>/` with a Conventional Commit such as `docs(openspec): propose <name>`. Do not push.

## 7. Hand off to apply

Follow "Handoff to the next phase" in `SKILL.md`. Next phase: `apply`. `model`: the current Sonnet id (`claude-sonnet-5-5`; if the app refuses it, the Sonnet id from its model list). `effort`: `"high"`, or inherited if yours is lower. `permission_mode`: `"acceptEdits"`. Prompt inputs: none beyond the name and branch.
