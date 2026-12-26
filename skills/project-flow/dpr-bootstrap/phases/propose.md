# Phase 2: Propose the skeleton

Input: the branch `chore/bootstrap`, the plan file's path, the OpenSpec change `walking-skeleton`. Read `~/.claude/dpr/shared/flow/rules.md` first.

The walking skeleton is the project's first OpenSpec change. Besides the code it proves that the config rules, the task format, the scenario-to-test link and the archive work here, and it leaves the first main spec and an example for the first feature.

Follow `~/.claude/dpr/shared/flow/propose.md` with these differences:

- **Names.** The OpenSpec change is `walking-skeleton` (use it for `<name>` in paths and commands); the branch is `chore/bootstrap`.
- **The brief is the plan file.** Read it up to `## Audit`; it has no Context section: its pointers are the ADRs, the roadmap card and the paths it names, `## Built` first. It stays where it is: do not move it into the change, the finish phase copies it there.
- **Artifacts in proportion.** Tell `openspec-propose` that this is a project's walking skeleton:
  - `proposal.md`: half a page, one new capability, named in the plan;
  - delta spec: `## Purpose` (at least 50 characters, the archive copies it to the main spec) and the plan's 2–4 scenarios. Observable behaviour that later features keep, not tools, layout or CI;
  - no `design.md`: the ADRs and the plan hold the decisions. The CLI shows it as open; validation and the archive do not need it;
  - `tasks.md`: one to three groups; no tasks for docs or CI, they are groups F and G of the plan.
- **The config is on trial.** A rule in `openspec/config.yaml` that is missing, wrong or in the way here would be so in every feature: fix it, name it in the review, and commit it with the artifacts.
- The scenarios were approved with the plan. One that has to differ goes to the user as a card.

After the commit set the plan's status to `proposed` and tick its "artifacts" task.

**Hand off** by `~/.claude/dpr/shared/handoff.md` with `<skill>` = `dpr-bootstrap`, change name `bootstrap`. Next phase: `apply`. Prompt inputs: the plan file's absolute path, "OpenSpec change `walking-skeleton`".
