# Phase 2: Rollout

Input: `state.md` in the work folder, `docs/release.md`. In a new session read the ground rules of `../SKILL.md`, and name the session `release-<version>: Rollout` by `~/.claude/dpr/shared/session-names.md`. Read `~/.claude/dpr/shared/live.md` now, and the adapter `docs/release.md` names, if it names one.

## 1. Check the start

- The pull request is merged (`gh pr view <url> --json state,mergeCommit,baseRefName`; no `gh`: `git fetch`, and the branch is contained in `origin/main`).
- `main` holds what was decided and no more: `git diff --stat <tip of the release branch> origin/main` is empty. It is not: show what came along and ask before going on.
- The checks on `main` are green.
- The gates that age are looked at again: the backup, free disk space, the settings by name, the outside health check.
- Steps of chores that must run before the deploy are done: `/dpr-chore <name>` by the user, then back here.

Set `state.md` to `rolling out`.

## 2. The tag and the artifact

1. Show the commit, the tag and what it starts, and ask. On the yes: `git tag -a v<version> <merge commit> -m "<version>"`, `git push origin v<version>`. A project that deploys on the merge: the tag only marks the version.
2. Wait for the build. It fails for an outside reason: run the same build again. It fails for a reason in the repository: `/dpr-fix`, and the next version. **A tag that was pushed is never moved or used again.**
3. Write the digest, the hash or the build number into `state.md`. From here on every step names it.
4. **Check that artifact, not another build,** in the checking environment: it starts, shows its version, migrates data that the running version made, passes the main scenario. The light path: that it starts.

It fails: nothing has reached production. Stop, `/dpr-fix`, a new version.

## 3. The live steps

The steps of `docs/release.md` in their order, each by `~/.claude/dpr/shared/live.md` → Changing: one step, one yes. Skip none silently. A command that does several things in one go is one step, and its text names them all.

Where the platform allows it, a small share of the users first, then a look at the signals, then the rest: two steps.

A store's review: submitted is a step; the wait goes into `state.md` with the date to look again; approved and visible to users is the next step.

## 4. The main scenario

On the live system, as a user goes through it, with the project's own test account; a payment only in the way `docs/release.md` allows. Never with data of other people, and nothing left behind that they could see. Then the version that runs, and the dependent services. Steps of chores that run after the deploy: name them to the user now.

## 5. Start the observation

Take the first reading of every signal in `docs/release.md` and write it into `state.md` with the start and the end of the window; set it to `observing`. The next readings are compared with it and with the values from before the release.

Tell the user: what runs, what was checked, the thresholds, which signal will reach them by itself, when the window ends, and what to type then: `/dpr-release`, or `/dpr-release rollback` before that. Remind them now of the back-merge of `main` into `develop`.

A window of an hour or less: wait for it here if the user wants, then go on with `close.md`.

## Rollback

Runs when a threshold is crossed, when a check above fails, or when the user says so. **The way back first, the cause afterwards:** no search for the cause while people are affected, beyond what the next point needs.

1. In a few lines: which threshold, since when, who is affected, and whether going back is safe: did a migration or new data make the old version unable to run, is the old artifact still there? In a new session take this from `state.md`, `live-log.md` and `docs/release.md`.
2. One card, high stakes: roll back (recommended when it is safe); switch off the part that fails, if it can be; stay and fix forward. If going back is not safe, say what would be lost and recommend what `docs/release.md` names in its place.
3. The steps of the way back by `~/.claude/dpr/shared/live.md`, then the main scenario and the signals.
4. Save what the cause will be found from, before it rotates away: the time, the version, the messages, without data of users.
5. Set `state.md` to `rolled back` and close by `close.md`. `main` still holds the withdrawn version: tell the user that the repair is `/dpr-fix <symptom>`, urgent or not, and that the next release is a new version.
