# Phase 3: Apply, verify and the user's check

Input: the branch `chore/bootstrap`, the plan file's path, the OpenSpec change `walking-skeleton` (or none: then this runs in the first session). In a new session read `~/.claude/dpr/shared/flow/rules.md`, `~/.claude/dpr/shared/plan/rules.md` → Ground rules and The draft, and the ground rules of `SKILL.md` (next to this folder) first.

This session is the conductor: file work goes to fresh subagents. No commits in this phase.

## 1. Check the start

The current branch is `chore/bootstrap`. `git status --porcelain` may show only bootstrap work already in progress (a resumed apply, or the one-session route): name it in one line. Anything else: stop and ask. Read the plan up to `## Audit`; go on at its first unticked task.

## 2. Group E: the walking skeleton

**With the change:** follow `~/.claude/dpr/shared/flow/implement.md` → Task groups for `tasks.md` of `walking-skeleton`, with the additions to the prompt from `SKILL.md` step 6, point 3. Then every scenario must have a test that carries its name; this prints nothing:

```bash
bash ~/.claude/dpr/shared/scripts/check_scenarios.sh walking-skeleton tests
```

**Without it:** group E of the plan, by `SKILL.md` step 6, point 3: one subagent builds what the plan lists (possibly nothing) and the baseline spec from `references/templates.md` → `## Baseline spec`, unless main specs already exist.

## 3. Groups F, G and H

By `SKILL.md` step 6, point 3.

## 4. Verify

1. **Fresh-copy check**: `bash ~/.claude/dpr/shared/scripts/py.sh ~/.claude/skills/dpr-bootstrap/scripts/verify-copy.py --command "<the project's one check command>"` (with `--setup` for the restore step). It must be green. With the change, `openspec validate walking-skeleton --strict` too.
2. **The checks can fail**: break one thing on purpose in a throwaway way (a lint violation, a failing assertion), see the one command go red, restore it. Report what you broke and that it is restored.
3. **Skeleton path**: run the walking skeleton's path as the card or plan defines it (start, call, observe) and show the result.

## 5. Independent review

All modes except lite, where you do a self-review against the plan. Follow `~/.claude/dpr/shared/flow/review.md` with:

- reviewer: `opus`, `high`: a mistake left here is paid for in every later phase;
- subject: "the result of a project bootstrap: everything since `develop`, committed or not (`git diff develop`). The plan: `<plan path>` up to `## Audit`; the contract: card 0 of `<roadmap path>`, if any; the ADRs in `<adr folder>`";
- check list: `references/critic.md` → `## Result review`, verbatim;
- limit: 15.

After fixing the findings repeat step 4 for what they touch.

## 6. The user checks the result

The same file → The user checks the result. Show also the tree (depth 2) and the skeleton path. After changes repeat step 4.

On acceptance set the plan's status to `accepted`, then read `finish.md` next to this file and follow it in this session.
