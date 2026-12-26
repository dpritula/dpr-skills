# Bootstrap grilling agenda

Technical blocks only. For each block: skip what the artifacts settle (state it as understood), ask the rest, sort by stakes (`~/.claude/dpr/shared/grilling.md`). Probes are prompts for your judgment, not a script: use the stack's real choices. Lite mode: blocks 1, 2, 4, 7, 9 and 11, one or two rounds.

## 1. Sources and state
- What the roadmap's card 0, `CLAUDE.md`, ADRs and discovery already decide: list as understood.
- Existing repository: per inventory item present / add / conflict; for a conflict, keep / merge / replace.
- Project size (S/M/L/XL) and mode; team (solo / small / client) and OS of the people who run it (Windows, macOS, Linux).
- Contradictions between sources.

## 2. Stack, versions, prerequisites
- Each layer's technology from the ADRs; gaps (language version policy, framework, DB, queue, UI toolkit). Recommend from the profile; say where you deviate and why.
- Current stable / LTS of every runtime and framework, checked now, with the date; exact pins and the runtime version file (`.nvmrc`, `global.json`, `.python-version`, `.tool-versions`).
- Missing tools on this machine and how each would be installed (per-tool card at execution; here only decide the set and the version).
- Package manager and workspace form (single package, workspaces, solution with projects).

## 3. Architecture and repository layout
- Shape from the ADRs (default: modular monolith, modules by domain area, layers domain / application / infrastructure, ports and adapters at the external boundaries, DI).
- The folder layout: top-level folders, where modules live, where tests live (beside the code or in a mirror tree), where docs, scripts and infra live.
- One empty example module showing the layers and the dependency direction; how dependency direction is enforced (architecture test, linter rule, project references) and whether the skeleton includes that check.
- Single repo vs several; one deployable vs several.

## 4. Tooling and the one command
- Formatter, linter, type checker (or strict compiler settings), static analysis; strictness level from day one (recommend strict: loosening later is cheap, tightening is not).
- Test runner and the kinds declared in `CLAUDE.md` → Testing; quiet reporters; per-module run for iterating.
- **The one command** that runs every check (format check, lint, types, tests) locally and in CI, and works where the people work (Windows included): a task runner (`make`, `just`, `npm run`, a script) and why. A fast variant for iteration if the full one is slow.
- Pre-commit hooks (standard set): which checks run (fast ones only), the hook manager, how an agent sees a hook failure.
- Coverage: collected or not, thresholds (recommend: collect, no threshold yet).

## 5. Testing setup
- Which kinds get wiring now with one example each: unit, integration against real services in containers, golden or conformance, end-to-end or UI; the rest are added by features.
- Test data and fixtures layout; test naming that ties tests to spec scenarios (e.g. the scenario name in the test name).
- Containers for tests: tool, how the suite starts them, behaviour when Docker is absent (skip with a clear message vs fail).

## 6. Local environment, configuration, secrets
- Local run: Docker Compose services, ports, volumes, seed data; or none if the stack needs none.
- Configuration: layers (defaults, env, files), where each setting is read (one place), validation at start, `.env.example` with placeholders, `.env` ignored.
- Secrets: never in the repo; how developers get them; a secret scanner in hooks or CI (recommend yes, cheap).
- Dev container: only if asked.

## 7. Walking skeleton
- The thin path through every layer, as the card or the architecture implies (e.g. health endpoint → database → UI page; CLI command → core → storage). The smallest path that proves the wiring; no domain features.
- Its test, run by the one command and in CI, and what it proves.
- Its spec: the capability's name and 2–4 scenarios of observable behaviour that later features keep (e.g. `system-health`: "Database reachable", "Database down"). They become the project's first OpenSpec change; lite mode or an existing path: a baseline spec instead.
- How it is run by hand for the user's check (command, URL, expected output).

## 8. CI and deploy
- Provider (recommend the host of the remote; GitHub Actions by default), triggers, jobs (checks and tests; matrix only if the support promise needs it), caches, required status checks (a recommendation for the user to set; never set branch protection yourself).
- Same command as local; service containers for integration tests; time budget.
- Dependency update bot (only if asked, only after a remote exists).
- Deploy to a first environment: only if the roadmap card asks for it; then its own sub-grilling (target, secrets handling, rollback), as high stakes.

## 9. Spec-driven setup
- OpenSpec CLI: installed or to install; version.
- `openspec init` with the Claude tool; where the generated agent files go; they are tracked, vendor skills are never edited (project rules go into `openspec/config.yaml`).
- `openspec/config.yaml`: context (stack, conventions, links to docs, not retold) and per-artifact rules. Defaults: every scenario has a test; tasks list the scenarios they cover and put tests first; changes stay small, one capability each; names in the project's style. Ask for project-specific rules (e.g. bilingual specs, ID formats).
- Where specs and ADRs split (specs: requirements; ADRs: decisions); archive handling (`.ignore`).

## 10. Git and GitHub
- Branches: fixed by `~/.claude/dpr/shared/git-flow.md` (`main`, `develop`, `feat/`, `fix/`, `chore/`, `release/`; the bootstrap branch is `chore/bootstrap`), not discussed; Conventional Commits, commit and push rule (default: only on the user's command).
- `.gitattributes` and line endings (LF in the repository, and how Windows checkouts behave), `.gitignore` for the stack.
- LICENSE: the choice is asked (client or commercial work often means none or proprietary); copyright holder.
- PR template: the checklist (spec, tests, ADR if a decision changed, docs).
- Remote: exists? URL? create? visibility? (Asked in the finish phase; here only learn whether it is wanted, so CI can be planned.)

## 11. Docs and agent files
- `CLAUDE.md`: the sections to fill (Commands, Stack, Architecture rules, Testing, Working with AI agents); what is already there is kept.
- ADRs to write: only hard-to-reverse choices made here (layout, task runner, test strategy, CI or deploy); titles proposed. A decision already in an ADR is not rewritten.
- `README.md`: what it is, quick start, links.
- `.claude/settings.json`: allow only the project's check commands and read-only git; list shown in the plan; no deny rules, no mode overrides. `.ignore` (and `.rgignore`) excluding `openspec/changes/archive/`.

## 12. Edge sweep
- Windows and Linux parity (paths, shells, line endings, case sensitivity, long paths); Docker absent; offline restore; first clone on a clean machine; a corporate proxy.
- What the fresh-copy check cannot see (secrets, services, OS-specific behaviour) and how it is covered.
- Anything the user knows will go wrong in this stack.
