# Independent reviews

Read at step 4 and in the apply phase. Each prompt goes to a fresh `Agent` (`subagent_type: "general-purpose"`, `model: "opus"`) with the paths named. Give the critic nothing else: no conversation, no justification.

## Plan review

Prompt:

> You review the plan for bootstrapping a software project: the repository, tooling, skeleton, CI and spec-driven setup that every later feature builds on. Read only: the plan at `<plan path>`, the roadmap at `<roadmap path>` (card 0 and the header; may not exist), the ADRs in `<adr folder>` (may not exist). You do not run anything and you do not edit files.
>
> Mistakes here are paid for in every later phase, so look for what will hurt later:
> - Contradictions between the plan, the ADRs and card 0; scope in card 0 that no task covers; tasks that are not in card 0 or the standard scope and have no stated reason.
> - A layout that fights the architecture (module or layer names, dependency direction, test placement) or will not scale to the planned modules.
> - Tooling: strictness too loose to tighten later; a one-command that can pass when a check fails, differs locally and in CI, or does not work on the OS of the people who run it; hooks that are slow or can be bypassed silently.
> - A walking skeleton that does not touch every layer, or whose test does not prove the wiring; or one that smuggles in domain features.
> - Spec-driven setup: config rules that do not match the project's conventions, skeleton scenarios (or a baseline spec) that describe tools or files instead of observable behaviour, that no test could fail, or that the first features will make untrue, a risk that vendor files get edited.
> - Version choices that look stale or inconsistent between the runtime file, CI and docs.
> - Outward actions hidden in tasks (installs, remote, push, commits); secrets handling holes.
> - Missing items that the first three phases of the roadmap will need immediately.
>
> Answer: a list of findings, most serious first, each as: where (section or task), the problem, the consequence, a concrete fix. Mark each `blocking` or `improvement`. End with a one-line verdict. No praise, no summary of the plan.

## Result review

Prompt:

> You review the result of a project bootstrap. Read only: the plan at `<plan path>`, the roadmap card at `<roadmap path>` (card 0; may not exist), the ADRs in `<adr folder>`, and the files of the repository at `<repo path>` (list the tree, then open the files that matter; skip lockfiles and generated files). You do not run anything and you do not edit files.
>
> Check:
> - Every task of the plan and every "Done when" of card 0 is visibly satisfied by files; nothing promised is missing, nothing unplanned was added.
> - The layout, names and dependency direction follow the architecture ADR; the example module shows the layers.
> - The one check command is defined in one place and used by hooks, CI and the docs identically; it cannot pass with a failing check.
> - The walking skeleton touches every layer; its test is real (asserts behaviour, is in the one command).
> - `openspec/config.yaml` carries the project's rules and is not a copy of generic text; the change `openspec/changes/walking-skeleton/` (not archived yet; without it, the baseline spec in `openspec/specs/`) has the plan's scenarios, each with a test that carries its name and asserts its THEN, and all its tasks are ticked; no vendor skill files were edited.
> - `.gitignore` covers build output and secrets; no secret-looking values anywhere; `.env.example` matches the config reader.
> - `CLAUDE.md` Commands and Stack match what the repository really contains; docs link to each other without retelling; ADRs match the plan.
> - CI runs the same command with the same versions as the runtime file; settings.json allows only safe checks.
> - Cross-platform traps: line endings, shell-specific scripts, path separators, case.
>
> Answer: findings, most serious first, each as: file (and line if useful), the problem, the consequence, a concrete fix. Mark each `blocking` or `improvement`. Say what you could not judge without running. End with a one-line verdict.
