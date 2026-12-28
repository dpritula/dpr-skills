# Phase 3: Close

Input: `state.md`, `docs/release.md`. In a new session read the ground rules of `../SKILL.md`, and name the session `release-<version>: Close` by `~/.claude/dpr/shared/session-names.md`.

## 1. The end of the window

`state.md` says `rolled back`: go to step 3.

The window is not over: take a reading, show it against the thresholds, say when it ends, and stop. The user may end it early; the entry says so.

It is over: read every signal of `docs/release.md` over the whole window, against the first reading and the time before the release.

- **A threshold is crossed:** `rollout.md` → Rollback.
- **A signal cannot be read:** the release is not proven healthy. Say so; the entry names the signal, and the missing part goes to `/dpr-chore`.
- **All within the thresholds:** the release is closed.

## 2. Reading the signals

Also the whole of `/dpr-release check`, at any time and without a release.

By `~/.claude/dpr/shared/live.md` → Reading: counts and sums, never single users or their data. Logs that may hold it need a yes first.

| Signal | Against |
|---|---|
| The project's success criterion | the Threshold in the Demand block of `docs/discovery.md` (or `docs/idea.md`), or what `CLAUDE.md` → Scope says |
| Errors, outages, speed | the thresholds, and the targets of discovery |
| Costs of infrastructure and services | the estimate of discovery |
| What users say (reviews, support) | the user's words, or a public page |

For each: the number, its period, where it comes from, and what it means. Too few data to say anything is an answer; write that instead of a trend.

Then who takes it: a fault to `/dpr-fix`; operation to `/dpr-chore`; a changed priority, a refuted assumption, a success criterion met or missed to `/dpr-roadmap` in revision mode. Nothing of these: **"everything as planned"**, in these words. Never edit the plan here.

A check without a release: show the result and ask whether to record it, as an entry `Check <date>`.

## 3. The record

Complete the entry in `docs/releases.md` by `../references/templates.md`: the outcome, what went wrong, the signals and who takes them. The accepted risks: came true or not. What `docs/release.md` got wrong is corrected there in the same change: the next release must not stumble over it again.

The branch `chore/release-<version>-record` from a fresh `develop`. If the entry is not there, the back-merge is still missing: the user does it first, then this step.

**Light path,** and nothing went wrong and no signal needs anyone: no branch and no pull request. An entry of a light release without an outcome means exactly that.

## 4. Finish

`flow/finish.md` without its steps 2 and 3, with:

- **Commit:** `docs(release): record <version>`.
- **Pull request** into `develop`: the outcome in a few lines, the signals.
- **Audit:** name `release-<version>`, `--flow release --size S` for a light release or a hotfix, otherwise `M`. Without the review counters. More to look for: a gate that found something real, a gate that never does; a step whose yes was a formality; what surfaced after the release and which gate should have caught it.
- **Work folder:** delete `.git/dpr/release-<version>/` only when the outcome is recorded, or on the light path when the window is over.
- **Next:** the back-merge if it is still missing, then what the signals ask for, then the next phase of the roadmap.
