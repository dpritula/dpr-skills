# Phase 3: Apply

Input: the name, the branch (or "no git" and the work folder), and one of: this conversation (S), the brief's path (M), an OpenSpec change (M with OpenSpec). In a new session read `~/.claude/dpr/shared/flow/rules.md` and the ground rules of `SKILL.md` (next to this folder) first.

No commits in this phase.

## 1. Check the start

The current branch must be `fix/<name>`, or `hotfix/<name>` for an urgent fix. `git status --porcelain` may show only this fix already in progress (a resumed session): name it in one line. Anything else: stop and ask. Without git: the work folder exists, and every file is backed up there before its first edit (`~/.claude/dpr/shared/git-flow.md` → "Work in place, no git").

## 2. Load the plan

- **S:** you have it. **S with OpenSpec:** first write the mini-spec by `~/.claude/dpr/shared/flow/mini-spec.md`, with the approved plan of step 8.
- **M:** the brief up to `## Audit`, then its Context pointers by `grep -n` and range. Do not repeat the diagnosis; if the code contradicts the brief, stop and ask.
- **M with OpenSpec:** `tasks.md` and the progress (`openspec instructions apply --change <name> --json`). Of `grilling.md` (the brief) the header line, `## Problem`, `## Expected behaviour`, `## Reproduction`, `## Root cause` and `## Fix`: the checks, the review and the pull request need them. The specs only where a task points to them.

**Gate:** the acceptance criteria are written down and come from the user (S: step 3 or 8 of the diagnosis; M: `## Expected behaviour` in the brief; with OpenSpec: the scenarios of the delta or main spec). Missing, or readable in two ways: no edits; settle them by `SKILL.md` → "Settle the expected behaviour" first, and correct the brief or the spec.

## 3. Test, then fix

Who writes the code: `~/.claude/dpr/shared/flow/implement.md`; the stronger model, if any, is `Code:` in the brief or the decision of step 7. For an S fix the subagent's prompt gives the acceptance criteria, the cause, the fix, the tests and the files.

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
   With OpenSpec also `~/.claude/dpr/shared/flow/implement.md` → Every scenario has a test. A project without test infrastructure: name the uncovered scenarios in the final report instead.
2. The original reproduction, the way the user described it, and every acceptance criterion. A bug seen in the UI is checked in the running app through the built-in browser, not by tests alone.
3. No leftovers: debug output, instrumentation, temporary files.

## 5. Review

Follow `~/.claude/dpr/shared/flow/review.md` with:

- reviewer: `~/.claude/dpr/shared/flow/models.md` → Review;
- subject: "the uncommitted fix of a bug: <problem in two lines>. The expected behaviour: <the acceptance criteria>. The cause: <one line>. The plan: <brief path, change folder, or three lines>";
- check list: "does the change remove the cause or only the symptom; is every acceptance criterion met; is the same mistake left elsewhere; what else depends on the changed behaviour and may break; edge cases next to the reported one; does the regression test fail without the fix (reason from the code); anything beyond the fix's scope";
- limit: 10.

After fixing the findings repeat step 4 for what they touch.

## 6. The user checks the result

The same file → The user checks the result. Show also the cause in one line, the regression test, and each acceptance criterion with how it was checked; "how to see it" starts from the original steps. What the user reports is fixed test first.

## 7. Go on

Continue with `phases/finish.md` in this session.
