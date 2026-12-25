# Phase 3: Fix

Input: the name, the branch (or "no git" and the work folder), and one of: this conversation (S), the brief's path (M), an OpenSpec change (M with OpenSpec). The ground rules of `SKILL.md` (next to this folder) apply.

No commits in this phase.

## 1. Check the start

The current branch must be `fix/<name>`. `git status --porcelain` may show only this fix already in progress (a resumed session): name it in one line. Anything else: stop and ask. Without git: the work folder exists, and every file is backed up there before its first edit (`~/.claude/dpr/shared/git-flow.md` → "Work in place, no git").

## 2. Load the plan

- **S:** you have it. **S with OpenSpec:** first write the mini-spec by `~/.claude/skills/dpr-feature/SKILL.md` → "S path", item 4 (read only that section), with the approved plan of step 8.
- **M:** the brief up to `## Audit`, then its Context pointers by `grep -n` and range. Do not repeat the diagnosis; if the code contradicts the brief, stop and ask.
- **M with OpenSpec:** `tasks.md` and the progress (`openspec instructions apply --change <name> --json`). The specs and `grilling.md` only where a task points to them.

**Gate:** the acceptance criteria are written down and come from the user (S: step 3 or 8 of the diagnosis; M: `## Expected behaviour` in the brief; with OpenSpec: the scenarios of the delta or main spec). Missing, or readable in two ways: no edits; settle them by `SKILL.md` → "Settle the expected behaviour" first, and correct the brief or the spec.

## 3. Test, then fix

Who writes the code:

- **This session**, by default.
- **An implementation subagent**, when `Code:` in the brief (or the decision of step 7) names a stronger model than this session's: `Agent`, `subagent_type: "general-purpose"`, that model and effort, description `Implement <name>`. Its prompt: the brief's path (for S: the acceptance criteria, the cause, the fix, the tests and the files, in a few lines), the rules below verbatim, the check command, "do not commit; report in at most 10 lines".
- **One subagent per group**, when `tasks.md` has more than two groups: run them by `~/.claude/skills/dpr-feature/phases/apply.md` step 3.

Rules for whoever writes it:

1. **The regression test first.** Turn the reproduction into a test at the lowest level that shows the bug; its title names the behaviour, or the spec scenario it covers. It asserts the agreed expected behaviour, not merely that the symptom is gone. See it fail for the reported reason before touching the code.
2. **Fix the cause,** in the place where the state first goes wrong, and everywhere the brief lists the same cause. The smallest change that is right: no refactoring, renaming or clean-up on the way.
3. Follow the patterns of the surrounding code and the project's `CLAUDE.md`.
4. Never weaken, skip or delete a test to get green. A test that asserts the wrong behaviour is changed only if the plan says so; otherwise stop and report it.
5. No swallowed errors, retries, sleeps or special cases that hide the symptom, unless the plan is a stopgap; a stopgap says so in a comment.

**No test infrastructure in the project:** do not add one unasked. Keep a reproduction script or exact steps with the output before and after the fix, and mention the gap in the final report.
**Not reproduced:** a test for the cause proven in the code, plus the diagnostics that would confirm it on the next occurrence.

The fix does not work, or the test passes before the fix: the diagnosis is wrong or incomplete. Undo your edits of this attempt and return to the cause; do not pile a second change on top of the first. After two failed attempts, stop and ask the user with what you learned.

## 4. Check

1. The touched module's tests, then the project's full quiet checks (with OpenSpec: `openspec validate <name> --strict` too). A failure that existed before the fix is named, not fixed.
2. The original reproduction, the way the user described it, and every acceptance criterion. A bug seen in the UI is checked in the running app through the built-in browser, not by tests alone.
3. No leftovers: debug output, instrumentation, temporary files.

## 5. Review

The reviewer by `references/routing.md` → Review. A subagent works in the foreground, with this prompt filled in:

> Review the uncommitted fix of a bug (branch `<branch>`, repository root `<path>`; see it with `git diff` and `git status --short`, new files are untracked <without git: compare with the backup in `<path>`>). You did not write it. Do it yourself: no skills, no subagents, no edits. The bug: <problem in two lines>. The expected behaviour: <the acceptance criteria>. The cause: <one line>. The plan: <brief path, change folder, or three lines>. Check: does the change remove the cause or only the symptom; is every acceptance criterion met; is the same mistake left elsewhere; what else depends on the changed behaviour and may break; edge cases next to the reported one; does the regression test fail without the fix (reason from the code); project rules in `CLAUDE.md`; anything beyond the fix's scope. Read by `grep -n` and windows of at most ~150 lines. Report at most 10 findings, most severe first, each: `file:line`, the problem, a concrete failure scenario, the proposed fix. No findings is a valid answer.

Fix the real findings and repeat step 4 for what they touch. A finding that changes the agreed behaviour or scope goes to the user as a card. Findings outside the scope go to the report.

## 6. The user checks the result

Show: the cause in one line, the files changed, the regression test, each acceptance criterion with how it was checked, the checks and their results, the review findings fixed and left, and how to see it fixed (the start command, the page, the original steps). Wait for the verdict. What they report is fixed here the same way, test first; a report that contradicts the plan also corrects the brief or the spec.

## 7. Go on

- **M with OpenSpec:** hand off by `~/.claude/dpr/shared/handoff.md` with `<skill>` = `dpr-fix`. Next phase: `finish`. Model: Sonnet, or inherited if yours is lower; effort and permission mode: inherited. Prompt inputs: "with OpenSpec".
- **Everything else:** continue with `phases/finish.md` in this session.
