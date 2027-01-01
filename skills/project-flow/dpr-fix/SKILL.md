---
name: dpr-fix
description: Fix a bug from a raw report to a pull request - complete the report by grilling, settle the expected behaviour with the user, branch from a fresh develop (an urgent production fix: from main), reproduce, prove the root cause, size the fix, decide with the user on the fix variant and on OpenSpec, then fix with a regression test, review, update the affected artifacts, and commit, push and open a PR on command, with a token audit. A small fix stays in one session; a larger one goes to a new session on the model its difficulty needs. Works without git too. Invoke only on /dpr-fix.
disable-model-invocation: true
argument-hint: "[what goes wrong, steps to reproduce, screenshots or video, an issue link]"
---

# dpr-fix

The user's input (`$ARGUMENTS` and attachments) describes wrong behaviour. It may be a precise report or a few unordered words. The result is a fix at the root cause, a test that proves it, and project artifacts that are true again.

## The flow

| Phase | Session | Instructions | Runs |
|---|---|---|---|
| 1. Diagnose | this one | this file | always |
| 2. Propose | new, model inherited | `phases/propose.md` | only M with OpenSpec |
| 3. Apply | S: this one; M: new | `phases/apply.md` | always |
| 4. Finish | the apply session | `phases/finish.md` | always |

So: **S** is one session. **M without OpenSpec** is two: diagnose, then fix and finish. **M with OpenSpec** is three: diagnose, propose, then fix and finish. **L** is not fixed here: a stopgap at most, and the redesign goes to `/dpr-feature` (step 8).

`phases/` and `references/` are next to this file. Read a phase file only when its phase starts. Steps shared with the other flows live in `~/.claude/dpr/shared/flow/`, named below as `flow/<file>`; read each one when its step comes.

## Ground rules

Read `flow/rules.md` now; it applies to every phase. In addition:

- **Evidence before edits.** No fix until the cause is shown by evidence, not by plausibility. A symptom patched away from its cause is not a fix.
- **No fix without a settled expected behaviour.** The fix starts only when the correct behaviour is fully clear and comes from the user: stated in the report, or confirmed in step 3 or 8. A spec, a doc or common sense supports a proposal; it does not replace the confirmation.
- **No product edits in phase 1,** except temporary instrumentation, removed before the phase ends.
- **Never test against production** with anything that writes, and never use real users' credentials or data. Reading production logs or data needs the user's yes.

## 1. Load the conventions

`flow/rules.md` → Load the conventions. The work folder for the brief, evidence and reproduction scripts is in `flow/start.md` → Work folder. If one already exists for this bug, show its state in two lines and ask: continue or start over.

## 2. Read the report

Sort the input into this table; mark each row given, inferred or missing:

| Item | |
|---|---|
| Actual behaviour | what happens, exact messages |
| Expected behaviour | what the system must do in response to the steps, not only "X must not happen"; "given" only if the report states it |
| Steps | from a known start to the failure; the data used |
| Environment | local, test or production; version, browser, OS, role or account type |
| Frequency and start | always or sometimes; since when, after what change |
| Impact | who is affected, workaround, damaged data, urgency |

- **Images:** read them; put what they show (screen, message, values) into words, since a later session does not get the attachment.
- **Video:** you cannot watch it. With `ffmpeg` installed, extract frames to the work folder (about one per second, at most 20, scaled to ~1000 px wide) and read the ones that matter. Otherwise ask for the key screenshots or the steps in words.
- **An issue link or number:** `gh issue view <n> --comments`; the pull request will reference it.
- Look up in the code and the specs what they can answer cheaply (the screen, the message text, the rule that applies) before asking the user.

Then check what this is:

- **Several bugs.** One fix per branch: list them, propose an order, take one. Bugs that turn out to share a cause are one fix.
- **Not a bug.** The system does what its spec says and the user wants something else, or something new: say so with the spec's place, and offer `/dpr-feature`; a change of infrastructure, dependencies or tooling with no wrong behaviour to explain goes to `/dpr-chore`. Go on here only if the user insists.
- **A security hole or active data damage:** say so at once, with what to do right now to contain it.

## 3. Complete the report

Grill until the wrong behaviour is unambiguous: someone else could reproduce it and tell a fixed system from a broken one. Follow `flow/grill-session.md`; for a bug:

- Likely answers come from the code and the report ("happens on save", "happens on reload"). Ask only what changes where to look or what counts as fixed; the rest is an assumption.
- A complete report, expected behaviour included, gets no questions.
- "I don't know" about the failure: find out by reproducing. About the expected behaviour: propose variants (below).

### Settle the expected behaviour

The result is the **acceptance criteria**: one to five checkable statements "after <steps>, the system <observable result>", covering the reported case and the neighbouring cases the fix will decide. They are the base of the fix, the regression test and the final check.

- **Stated and clear:** it is the base. Turn it into criteria and show them in the restatement; no card. If it contradicts a spec or a doc, see step 2, "Not a bug".
- **Missing, vague, or open to more than one reading** (you cannot write the criteria without guessing): do not pick one silently.
  1. Analyse what "correct" could mean: the specs, docs and ADRs for the area, similar places in the product, the code's intent (names, tests, messages, history), what the user is trying to achieve.
  2. Offer the plausible variants as a card: for each, what the user would see after the same steps, what supports it, what it means for neighbouring cases and existing data. Recommended first.
  3. Only one plausible variant: show its criteria and ask to confirm them. Something as obvious as "it must not crash" still needs what happens instead.
  4. An answer that leaves a criterion open gets another, narrower round.

If the variants depend on the cause, go on with steps 4–7, which edit nothing, and settle it at step 8 at the latest. If the diagnosis shows a case the criteria do not cover, or that a criterion is wrong, return to the user with it.

## 4. Name and branch

Derive a kebab-case name of 2–4 words from the wrong behaviour (`duplicate-invoice-rows`, not `fix-bug`). Do not ask; the user can rename it. Then follow `flow/start.md` with the prefix `fix/`.

**The fault is in production:** ask whether it can wait for the next release, unless the report says so. It cannot: the prefix is `hotfix/` and the base `main`, by `~/.claude/dpr/shared/git-flow.md` → An urgent fix. It can: `fix/` from `develop`, as always.

## 5. Reproduce

On the fresh branch, by the cheapest means that shows the real failure:

1. an automated test at the lowest level that fails for the reported reason;
2. a script, a CLI or an API call;
3. the running app in the built-in browser: `find` and `read_page` first, a screenshot only for visual bugs; read the console and the failed requests;
4. the user, following your exact steps, when it needs their device, account or data.

Keep the failing test or the script in the work folder (the tree stays clean) with the observed output. Check the failure is the reported one, not a similar one.

- **Already fixed on `develop`:** find the commit that fixed it, tell the user, stop. Offer to add the missing regression test. On a `hotfix/` branch look there too (`git log main..develop -- <files>`): a fix found is the proposed fix of step 8, brought over with `git cherry-pick --no-commit`.
- **Not reproduced:** vary data, role, timing, version and environment, then go back to the user once with sharper questions. Still not: go on with step 6 from the code and logs, and at step 8 show the hypotheses with their evidence and ask: add diagnostics and wait for the next case; collect named data from the user; or fix a cause proven by the code alone. Recommend by the strength of the evidence. A fix made this way is marked "not reproduced" in the brief, the commit and the pull request.

## 6. Find the root cause

1. Trace from the symptom to the first place where the state goes wrong. Use history when it narrows the search: `git log -S`, `git log -L`, `git blame` on the suspect lines, a scripted `git bisect run` when a good commit is known.
2. State the cause as a falsifiable sentence: "X happens because Y; so if Z, then W". Check the prediction by a run, a test or a value. An explanation that does not account for every reported symptom is incomplete.
3. Three refuted hypotheses in a row: stop and post what is known. Hand the search to a fresh Opus subagent (`effort: "high"`) with the report, the evidence and the refuted hypotheses, or ask the user when a fact is missing.
4. **Same mistake elsewhere:** search for the pattern. Places with the same cause belong to this fix; other findings are reported, not fixed.
5. **Why it got through:** the missing test, spec or check, in one line.
6. **Damage:** whether the bug left wrong data behind. Repairing it is a separate question for the user, never a silent part of the fix.
7. **Specs, docs and ADRs:** what they say about this behaviour. Search `openspec/specs/` for the area; do not read archived changes.

Remove the instrumentation.

## 7. Size and route

Read `references/routing.md` and `flow/models.md`, and settle: the size, OpenSpec or not, the model and effort of the code, and whether there are several good fixes.

## 8. Decide with the user

Post, on one screen: the expected behaviour (the acceptance criteria); the cause with its evidence; the proposed fix and the places it touches; the regression test; the artifacts to update; what stays out; the size, the route and the model with one-line reasons; the "decided without asking" list.

Then one round of cards (`grilling.md`), only those that apply:

- **Expected behaviour**, when step 3 left it open or the diagnosis changed it: first, in a round of its own, since the fix variants depend on it. No go-ahead card until it is settled.
- **Fix variant**, when two or more are genuinely good: each with what it changes, risk, cost and what it leaves behind. One clearly best way: no card, name it and why.
- **OpenSpec**: with or without, your recommendation with its reason first. Always asked when the project uses OpenSpec; for an S fix merge it with the go-ahead.
- **Damaged data**, if any: a repair as part of this fix, separately, or none.
- **Go-ahead**: start the fix (recommended), adjust, or stop with the diagnosis only.

**Size L.** Explain why the cause needs a redesign and ask: a stopgap in `fix/<name>` plus the redesign as a feature (recommended when a safe stopgap exists), the redesign only, or the stopgap only. The stopgap continues here as S or M, with its own acceptance criteria confirmed by the user; it names in the code and the pull request what it does not solve. For the redesign write the brief (below) as `<work folder>/redesign.md` and give the user the line to start it: `/dpr-feature <name for the redesign>: diagnosis in <absolute path>`.

## 9. Hand over

- **S:** no brief: write `plan.md` by `flow/brief.md` → The plan of an S change. Go on with `phases/apply.md` here.
- **M:** write the brief, check it, then hand off by `~/.claude/dpr/shared/handoff.md` with `<skill>` = `dpr-fix`; the go-ahead of step 8 is the yes.
  - With OpenSpec: next phase `propose`.
  - Without: next phase `apply`.
  - Prompt inputs: the brief's absolute path.

### The brief

`flow/brief.md` gives its form, the common sections and the self-check: could someone who reads only the brief and its Context make the fix without repeating the diagnosis? The refuted hypotheses go to the Decision trail, one line each. Header line and own sections:

```markdown
Branch: <fix/name (from develop @ hash) | hotfix/name (from main @ hash) | in place, backup at path> · Size: <S|M|L> · OpenSpec: <yes|no: reason> · Code: <model>, <effort> · Issue: <#n | none>

## Problem
<actual behaviour, who is affected: 2–4 sentences; what the attachments show>

## Expected behaviour
Source: <stated in the report | confirmed by the user>
- <acceptance criterion: after <steps>, the system <observable result>>

## Reproduction
- <steps, or the test or script in the work folder and its command; the observed output> <or: not reproduced, evidence: ...>

## Root cause
<the cause as one falsifiable statement> Evidence: <...>. Got through because: <...>.

## Fix
- <what changes and where; the chosen variant and why; variants rejected, one line each>
- Same cause also in: <places>

## Regression tests
- <level, place, which acceptance criterion it proves>
```
