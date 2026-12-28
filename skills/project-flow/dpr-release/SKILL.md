---
name: dpr-release
description: Release a version of a project and bring back what the live product says - collect what changed since the last release, close the readiness gates, prepare the version and the notes in a release branch, and after the user's merge tag it, roll it out one step and one yes at a time, check the main scenario, watch it over an agreed window, roll back when a threshold is crossed, and record the outcome for the roadmap. Takes hotfix branches by a short path. The first run sets up docs/release.md. Never merges, never touches secrets. Invoke only on /dpr-release.
disable-model-invocation: true
argument-hint: "[nothing: the next step | setup | hotfix/<name> | rollback | check]"
---

# dpr-release

Is this version ready, how does it reach its users, and is it healthy there? The result is a version that runs in production, a way back that is known to work, and a record the next session and the roadmap can rely on.

A release waits twice, for the user's merge and for the end of the observation, so it usually takes several calls. Everything between them is on disk.

| Phase | Instructions | Runs |
|---|---|---|
| Setup | `phases/setup.md` | the first time, or when the way of delivery changes |
| 1. Release | this file | contents, gates, decision, pull request into `main` |
| 2. Rollout | `phases/rollout.md` | after the merge; holds the rollback too |
| 3. Close | `phases/close.md` | when the observation window is over; holds the check of the live product too |

`phases/` and `references/` are next to this file; read each file when its step comes. `flow/<file>` below means `~/.claude/dpr/shared/flow/<file>`.

## The files of a release

| File | Holds |
|---|---|
| `docs/release.md` | how this project is released: delivery, environments, gates, window, thresholds, way back |
| `docs/releases.md` | what was released: one entry per version, with its outcome and signals |
| `state.md` and `live-log.md` in the work folder | where the running release stands, and the live steps done |

The work folder is `.git/dpr/release-<version>/`. The forms are in `references/templates.md`. No hosts, addresses, account names, secrets or data of users in the files under `docs/`.

## Ground rules

Read `flow/rules.md` now. In addition:

- **Build once.** What goes to production is the artifact that was checked, known by its version and its digest or hash. Where the platform builds by itself, the commit takes the place of the digest, and `docs/release.md` says so.
- **No release with an open gate.** A gate is closed by evidence, or by a risk the user accepts in words that go into the record. Three gates cannot be accepted away (`references/gates.md`).
- **Every step has a check and a way back.** What cannot be undone is named before the decision, not at the step.
- **Live systems by `~/.claude/dpr/shared/live.md` only.** Read it before the first command that touches one, a reading command included.
- **The user merges, accepts the terms of stores, enters secrets and pays.** Secrets are checked by name, never by value.
- **This skill repairs nothing.** Missing infrastructure goes to `/dpr-chore`, a fault to `/dpr-fix`. Only the version, the notes and the files above are edited here.
- **"Rolled out" is not "works".** A release is closed after its window, not after its deploy.

## 1. Mode

`flow/rules.md` → Load the conventions. Then look at what is there: `docs/release.md`, the last entry of `docs/releases.md`, `.git/dpr/release-*/state.md`. The first row that fits:

| Found or given | Go to |
|---|---|
| `rollback`, or the user says that the released version is broken and people are affected | `phases/rollout.md` → Rollback |
| no `docs/release.md`; `setup` | `phases/setup.md` |
| `check` | `phases/close.md` → Reading the signals |
| `state.md` says `waits for the merge` | `phases/rollout.md` |
| `state.md` says `rolling out` | `phases/rollout.md`, at the first step that `live-log.md` does not hold |
| `state.md` says `observing` or `rolled back` | `phases/close.md` |
| `hotfix/<name>`, or the current branch is one | step 2, by the hotfix column of the gates |
| nothing of these | step 2 |

`docs/releases.md` has an entry without an outcome but there is no `state.md`, and the path is not light (another machine, a lost folder): find out from the tags and the live system where the release stands, write `state.md` anew and go on from there.

A mandatory answer in `docs/release.md` is still `open`: name it and the command that closes it, and stop.

## 2. Contents

1. `git fetch origin --prune --tags`. What runs in production: the last entry of `docs/releases.md`, confirmed by the live version as `docs/release.md` says how to read it. They disagree: stop and find out why. The first release: nothing runs yet, so the contents are what the product does now, in a few lines, and the rehearsal of the setup stands for the way back.
2. For a release from `develop`: `main` is contained in it (`~/.claude/dpr/shared/git-flow.md` → The back-merge). If not, show `git log --oneline origin/develop..origin/main` and stop: the user merges `main` back first.
3. The changes: `git log --first-parent --oneline <running version>..origin/develop` (a hotfix: `..HEAD`), the pull requests behind them, their `## Live changes`.
4. Sort them: what users will notice; what is risky (migrations, contracts, permissions, payments, new settings, big upgrades); what cannot be undone.
5. **Unfinished work.** Read the roadmap's phases `In progress` and ask about anything that looks half done. It must be invisible to users and harmless, or the release starts from an earlier commit of `develop` without it, or it waits. Never cherry-pick around it.
6. **Live steps of chores that wait for this merge:** `.git/dpr/*/rollout.md`. Note for each whether it runs before or after the deploy. They stay the chore's own: the user runs `/dpr-chore <name>` at that moment.

Nothing users or operation would notice: say so and ask whether a release is worth it.

## 3. Readiness

Read `references/gates.md` and go through the column of this release: light, full or hotfix. For each gate the evidence, taken now: a command and its result, a link, a date. "It was fine last time" is not evidence.

Do what is cheap and safe at once; for the rest say what is missing and who closes it:

- a fault: `/dpr-fix`, then this step again from a fresh `develop`;
- something to build: `/dpr-chore`;
- something only the user can do (a store form, a secret, a payment): the exact action.

Release of less, or later, is always an option; say so when most open gates come from one change.

## 4. The decision

The version first: by the scheme in `docs/release.md`. Then post, on one screen: the version; what changes for users; the risky and irreversible parts; the gates, open ones first; accepted risks; the live steps with their downtime; the way back and until when it works; the window and the thresholds; the "decided without asking" list.

One card by `~/.claude/dpr/shared/grilling.md`, high stakes: release (recommended only when no gate is open), release less, not now. Each open gate that may be accepted is an option or a question of its own, with what happens if the risk comes true. This yes covers the preparation. The tag and every live step get their own.

## 5. Prepare

1. **The branch.** `release/<version>` by `~/.claude/dpr/shared/git-flow.md` → Starting work, from the commit settled in step 2. A hotfix stays in its branch. A hotfix that was merged without its version: `release/<version>` from `main`. Name the session `release-<version>: Release` by `~/.claude/dpr/shared/session-names.md`.
2. **The version** where the project keeps it (a manifest, an app config, a build number), and nowhere if the tag alone holds it.
3. **The notes for users,** in the project's changelog and in the languages of the product: what they can do now, what works again, what they have to do. No commit list, no internal names. With `docs/design.md`, in its tone. A store's "what's new" goes along, within its limit.
4. **The entry** in `docs/releases.md` by `references/templates.md`, without an outcome.
5. The project's checks once more, then show the diff and ask: commit, push and open the pull request into `main` (recommended); commit only; not yet. `chore(release): <version>`; a hotfix's pull request exists already: push into it. The pull request holds the notes, the gates with their evidence, the accepted risks and the way back.
6. **Write `state.md`** by `references/templates.md`: `waits for the merge`.

## 6. Hand over

Tell the user in a few lines what to do next: merge the pull request with a merge commit, then `/dpr-release`. If the project deploys on the merge itself (`docs/release.md` says so), say it plainly: **merging is the release**. Then everything `phases/rollout.md` does before its live steps is done now, before the user merges.

The user says here that it is merged: go on with `phases/rollout.md` in this session.
