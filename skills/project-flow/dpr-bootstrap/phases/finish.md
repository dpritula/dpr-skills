# Phase 4: Finish

Runs in the session that did the work, after the user accepted the result. File names below are relative to the skill's folder.

## 1. Archive the skeleton change

Only if there is one.

1. Copy the plan file to `openspec/changes/walking-skeleton/grilling.md`: it keeps the decision trail and the review once the plan's folder is deleted. In the copy, replace absolute paths of this machine with relative ones and leave out anything personal or confidential.
2. `openspec archive walking-skeleton --yes`
3. `openspec validate --specs --strict` passes, and `openspec/specs/<capability>/spec.md` has its purpose and all scenarios.

## 2. Update the artifacts

Read `references/templates.md` for the exact edits.

- `CLAUDE.md`: Commands (filled), Stack with versions and ADR links, the spec-driven line, the "next step" line: "Bootstrap done <date>; next step: `/dpr-feature`, <first change>"; with a roadmap, the next phase and its skill as in step 4 of `## 4. Wrap up`. In standalone mode with no `CLAUDE.md`: create it from the shared template.
- ADRs: write the planned new ones (status Accepted), mark superseded ones, never reword an old decision.
- Roadmap (roadmap mode): phase 0 → Done with the date in the overview; one line in `## Revisions` for deviations from the card. A deviation that touches later phases is named, and `/dpr-roadmap` in revision mode is suggested; you do not edit those phases.
- `README.md`: what it is, quick start (the commands), where the docs are.
- Discovery is not edited. `docs/idea.md` and other upstream artifacts neither.
- Check: every link in the changed files resolves; every command named in `CLAUDE.md` was actually run; `grep -nF "~/.claude" CLAUDE.md` finds nothing.

## 3. Commits and remote

1. **Commits.** Ask with `AskUserQuestion` for the go-ahead to commit the rest of the plan's series (Conventional Commits, one logical concern each, e.g. `feat: walking skeleton` (with its archived change and main spec), `ci: checks workflow`, `docs: adr, claude.md, readme`; in the one-session route also the foundation's commits, first). Hooks run on commit; a hook failure is a finding to fix, never bypassed.
2. **Remote.** Ask whether a remote repository already exists and its URL. Exists: add it as `origin`. Not: ask whether to create it with `gh` (owner, name, visibility, private recommended; check `gh auth status` first; if not signed in, give the user the commands and do not sign in for them). Push `main`, `develop` and `chore/bootstrap` only on a separate yes; offer a pull request into `develop` (title `chore: bootstrap`). The user merges it. Do not watch CI yourself; the app's PR tools do.
3. No remote wanted: the CI workflow is written but unverified; say so in the report.

## 4. Wrap up

1. Report in one short list: what was created, the one-command checks and their result, the archived skeleton change as the example for the first feature, ADRs, anything manual left (declined installs, unverified CI), and the deviations from the roadmap.
2. Once the commits are made and step 3 is done, delete `~/.claude/dpr-bootstrap/<key>/` (and temp copies of the verification).
3. **Audit, quality and journal.** Read `~/.claude/dpr/shared/token-audit.md` and follow it, whatever was answered about commits and the remote: name `bootstrap` (or this run's name), `--flow bootstrap`, `--size` `S` for lite, else `M`; the review counters are those of the result review (`blocking` is serious), none for lite. The audit goes into the pull request if step 3 opened one.
4. **Next.** Follow `~/.claude/dpr/shared/handoff.md` → The next skill. With a roadmap: the skill of its next phase, inputs the phase's name and `docs/roadmap.md`. No roadmap: `/dpr-feature`, input `CLAUDE.md` (its `## Scope` after a lite discovery) and the first change if the user named one; a project of size M or more without a plan: suggest `/dpr-roadmap` first.
