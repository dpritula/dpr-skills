# Phase 3: Apply

Input: the name, the branch (or "no git" and the work folder, or "live only"), and one of: this conversation (S), the brief's path (M), an OpenSpec change (M with OpenSpec). In a new session read `~/.claude/dpr/shared/flow/rules.md` and the ground rules of `SKILL.md` (next to this folder) first.

No commits in this phase, except a series the plan names: each commit of it on the user's yes, which may cover the whole series at once.

## 1. Check the start

The current branch must be `chore/<name>`. `git status --porcelain` may show only this chore already in progress (a resumed session): name it in one line. Anything else: stop and ask. Without git: the work folder exists, and every file is backed up there before its first edit (`~/.claude/dpr/shared/git-flow.md` → "Work in place, no git"). A resumed chore with live steps: read `live-log.md` first; a logged step never runs twice.

## 2. Load the plan

- **S:** you have it. **S with OpenSpec:** first write the mini-spec by `~/.claude/dpr/shared/flow/mini-spec.md`, with the approved plan.
- **M:** the brief up to `## Audit`, then its Context pointers by `grep -n` and range. Do not repeat the research; if what you find contradicts the brief, stop and ask.
- **M,** both kinds: the values to compare with are in `baseline.md` of the work folder.
- **M with OpenSpec:** `tasks.md` and the progress (`openspec instructions apply --change <name> --json`); of `grilling.md` (the brief) only the header line, `## Goal`, `## Done when`, `## Must stay the same` and the live steps of `## Plan`.

**Gate:** "Done when" and "Must stay the same" are written down and confirmed by the user, and every step has its check and its way back. Missing: no edits; settle them first by `SKILL.md` → "Settle what counts as done".

Show the steps in the task list.

## 3. The repository steps

Who does them: `~/.claude/dpr/shared/flow/implement.md`; the stronger model, if any, is `Work:` in the brief or the decision of step 6. For an S chore the subagent's prompt gives the steps, Done when, Must stay the same and the files.

Rules for whoever does the work:

1. Steps in the plan's order. Run each step's check before the next one starts; everything works after every step.
2. Do what the step says and nothing beside it: no upgrades, clean-up or renaming on the way. What you notice is reported.
3. Behaviour of the product does not change. A test is edited only where the plan says so (imports, names, a deliberately changed tool); a test that fails for another reason has found a problem: stop and report it. Never weaken, skip or delete one, and never switch off a rule or a check to get green.
4. Where the plan starts with tests that record the current behaviour, they pass on the old code before anything else is touched.
5. Pin versions; let the package manager write the lock file, never edit it by hand. No secrets in files, output or logs.
6. Follow the patterns of the surrounding files and the project's `CLAUDE.md`. Comments in configuration say why, not what.
7. Never touch a live system.

A step's check fails twice: undo that step by its way back, stop and ask the user with what you learned. A step that turns out to be wrong or missing changes the plan: small, tell the user in one line and correct the brief; a new risk, a live effect or a changed scope goes to the user as a card.

## 4. Check

1. The project's full quiet checks (with OpenSpec: `openspec validate <name> --strict` too), compared with the baseline: a failure that was there before is named, not fixed.
2. "Done when" and "Must stay the same", statement by statement, by their checks, as far as they can be seen without the live steps. Try the change in a local or throwaway environment where there is one: build the image, start the stack, run the script. On a copy of real data, first clear in the copy, and only there, the caches that would satisfy the check and the queued outbound messages. What only a push or a live step can show is listed as open.
3. No leftovers: old configuration, unused dependencies, temporary files, names of what was removed (`git grep`).

## 5. Review

Before any live step, so that nothing unreviewed reaches a live system. Follow `~/.claude/dpr/shared/flow/review.md` with:

- reviewer: `~/.claude/dpr/shared/flow/models.md` → Review; live steps in the plan count as a live environment;
- subject: "the uncommitted changes of a chore <for a series: since `develop`>: <goal in two lines>. Done when: <list>. Must stay the same: <list>. The plan: <brief path, change folder, or a few lines>";
- check list: "does it reach every Done-when statement; does anything change the behaviour of the product; who else uses what was changed and may break (code, CI, scripts, containers, docs, other operating systems); is each way back real; exposure, permissions and secrets; unpinned versions; checks or tests weakened to get green; leftovers of the old state; for the live steps in the plan: wrong order, a missing backup, a check that would pass although the step failed; anything beyond the scope";
- limit: 10.

After fixing the findings repeat step 4 for what they touch.

**Live only:** nothing in the repository to review: the reviewer gets the live steps of the plan and the current state instead of a diff.

## 6. The live steps that run before the pull request

Only those the plan marks so. By `~/.claude/dpr/shared/live.md`, read again in a new session: one step, one yes. The files in the branch must end up equal to what runs: a value corrected on the live system goes back into the file, and the diff of it to the user.

## 7. The user checks the result

`review.md` → The user checks the result. Show also: each statement of "Done when" and "Must stay the same" with how it was checked, before and after against the baseline; the live steps done, with their ways back; what stays open until the push or the merge.

## 8. Go on

Continue with `phases/finish.md` in this session.
