# Flow: review and the user's check

Shared by `/dpr-feature`, `/dpr-fix`, `/dpr-chore` and `/dpr-bootstrap` (installed at `~/.claude/dpr/shared/flow/review.md`). Read when the work is done and its checks pass. The skill's phase gives the reviewer, the **subject**, the **check list** and the **limit** of findings.

## Review

One fresh subagent: `subagent_type` `dpr-worker`, `description` `Review: <name>`; started in the background, its report is awaited as in `implement.md`. It reviews alone, since a nested agent inherits its model and repeats the review at the same price. Its prompt, filled in:

> Review <subject> (branch `<branch>`, repository root `<path>`). You did not write it. Do it yourself: do not invoke skills, do not start subagents, do not edit files. See the diff with `git diff` and `git status --short` (new files are untracked) <without git: compare with the backup in `<path>`>. Read by `grep -n` and windows of at most ~150 lines. <over about 1500 changed lines: the reading order below> Check: <check list>; project rules in `CLAUDE.md` and the conventions it links.
>
> Report at most <limit> findings, most severe first, each: `file:line`, `serious` or `minor`, the problem, a concrete failure scenario, the proposed fix. Serious: a wrong result, a crash, lost or damaged data, a security hole, a scenario or acceptance criterion not met. No findings is a valid answer. Nothing else<, except the line the reading order asks for>.

**Reading order of a large diff.** Over about 1500 changed lines (`git diff --stat`, plus the untracked files), put this into the prompt:

> The diff is large: do not read it from top to bottom. 1. `git diff --stat` and `git status --short` for the map. 2. All changed product code, file by file, the riskiest first: money, security, concurrency, data integrity, migrations, contracts. 3. In full, the tests of those risky parts and of every place where the code left you in doubt. 4. Of the other tests, the titles and assertions by `grep -n`: does each prove what its title says? Open the ones that look weak. After the findings, name in one line the test files you did not read in full.

Tell the user which test files were not read in full, with the findings.

## The findings

Post them to the user, each with its severity and one-line fix, and under them the count: how many are real and how many of those serious. Finish logs both numbers.

- **This session does the work itself:** fix the real findings and re-run the checks they touch.
- **This session is a conductor:** ask with `AskUserQuestion` (`multiSelect`) which to fix; recommend all real bugs. Group the chosen fixes by area (package or feature folder) and give each area to one `dpr-worker` subagent in one prompt: the findings verbatim, the files, the check to run, and this reading rule: "Start from each finding's `file:line`: find the place with `grep -n` and read windows of at most ~150 lines around it, never a range you have already read, never a whole file." Model `sonnet`, effort `medium`; `opus` only for a fix that changes an algorithm, concurrency, money or data-integrity logic, not merely because it touches files an `opus` group wrote. `description`: `Fix: <area>`. Then re-run the checks of the areas touched and the project's full quiet checks.

A finding that changes the agreed behaviour or scope goes to the user as a card. Findings outside the scope are reported, not fixed.

## The user checks the result

Show what the phase file lists, always with: the files changed (grouped), the checks and their results, the review findings fixed and left, and how to see it working (the start command, the pages, endpoints or steps to try). Wait for the verdict.

What they report is fixed the same way as findings, and checked again. A report that shows a gap in the brief, the spec or the design also corrects that file, so the record stays true. Keep count of the corrections asked for, over all rounds: finish logs that number too.

The user's approval is the go-ahead for finish, in this session and without subagents. The commit still waits for its own yes.
