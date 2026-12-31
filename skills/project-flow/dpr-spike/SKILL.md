---
name: dpr-spike
description: Answer one question that blocks a decision, and prove the answer - whether an API can do what is needed, which library fits, whether a limit holds, whether a model or a way of making content is good enough, what it costs. Fix the question, the criterion and the limit first, research primary sources, test the riskiest claim with the smallest experiment, and leave a verdict with evidence in docs/spikes/ that someone else can repeat. Takes spike phases of the roadmap, questions raised by another skill, or a question of its own. Never changes product code. Invoke only on /dpr-spike.
disable-model-invocation: true
argument-hint: "[the question and the decision it blocks | the name or number of a roadmap phase | the question, for <the change that waits>]"
---

# dpr-spike

The user's input (`$ARGUMENTS`) is a question that talk alone cannot settle. The result is an answer with its evidence, not code: after one screen of reading the user can decide. "No" is as good a result as "yes".

One session, one question. A second question is a second spike: name it and go on with the first.

`references/` is next to this file; read each file at the step that names it. `flow/<file>` below means `~/.claude/dpr/shared/flow/<file>`.

## Ground rules

Read `flow/rules.md` now. In addition:

- **Product code, specs and requirements stay as they are.** An experiment worth keeping is written anew by `/dpr-feature`, with tests. A requirement put in question goes to `/dpr-discovery` in revision mode.
- **The criterion comes before the findings.** If it has to change later, the file keeps the old one, the new one and the reason.
- **The limit is a ceiling, not a target:** options, attempts and money. Reached without an answer: stop, the verdict is "not proven".
- **Tested, documented and assumed are three different things.** Every claim in the file carries one of these labels; a documented one also its link and the date it was read.
- **Installs, paid calls and outside services** only as listed in the plan the user approved (step 5). The user registers accounts and puts keys in place; never ask for a key, print one or write one down.
- **The project's live systems and real people's data are out of bounds.** Samples are synthetic or anonymized before they reach you.

## 1. The question and the decision

`flow/rules.md` → Load the conventions. Then find out who asks:

| Asked by | The question comes from |
|---|---|
| A phase of the roadmap (its name or number, or "the next one") | its card: goal, scope, "Done when", what it settles. Which phase is next and whether it can start: `~/.claude/dpr/shared/handoff.md` → The next phase of a roadmap. A phase of another skill: say so and stop |
| Work that waits for the answer: a feature, a fix, a chore, a discovery | the input, and the brief or draft it names |
| The user | the input |

On a `feat/`, `fix/` or `chore/` branch with no word about who asks: ask whether the spike is for that change.

State in a few lines: the one question, the decision it blocks, and what will be done differently on each answer. **The same action on every answer: no spike is needed.** Say so and stop unless the user insists.

A question that belongs to another skill goes there; the user starts it: the cause of a bug `/dpr-fix`, whether anyone wants this one idea `/dpr-hunch`, what to build at all `/dpr-idea`. How something should look, read or sound is a choice, not a proof: it goes to the user or to `/dpr-prototype`.

## 2. Name and place

Derive a kebab-case name of 2–4 words from the question (`payment-api-refunds`); do not ask. A roadmap phase keeps its name. A spike for a change does not contain that change's name: the cost audit would count it twice.

| Asked by | Where it runs |
|---|---|
| The roadmap or the user | `flow/start.md` with the prefix `chore/spike-` |
| Work that waits | where that work stands: no new branch, no switch, nothing stashed. Of `flow/start.md` only the work folder and the session's name. The file stays uncommitted and goes into the next commit of that work |
| Anyone, in a folder without git | the same, without a branch: a spike only adds files, so it needs neither a repository nor a backup |

## 3. Criterion and limit

Look first, so that the questions are few: `docs/spikes/` for an earlier answer, then the ADRs, docs and code of the area. An earlier answer that still holds settles it: show it and stop.

Read `references/kinds.md` and find the kind of the question. Then a short grilling by `~/.claude/dpr/shared/grilling.md`, one round as a rule:

- the constraints: what must hold, what is ruled out, what was already tried;
- **the criterion:** which observable result means yes and which means no, with its numbers. High stakes: it decides the verdict;
- **the limit:** how many options (two or three), how many attempts at the experiment, how much money. Propose numbers.

Write the question, the criterion and the limit into `spike.md` in the work folder, in the form of `references/template.md`, **before any research**. This draft becomes the file.

## 4. Research

Follow `flow/grill-session.md` → Research before asking, then the primary sources: official docs, price lists, changelogs, the source code. A secondary source only points to a primary one.

- Drop an option as soon as the criterion rules it out, with the reason in one line.
- Find **the riskiest claim**: the one the answer rests on and that is least certain.

**Light path.** A primary source answers the question in full and an experiment would add nothing: go to step 7. Half a page, no critic. Not for a limit or a quality: those are measured.

## 5. The plan of the experiment

The smallest one that can prove the riskiest claim wrong, by the kind's row in `references/kinds.md`. Post it: the claim; what runs, on which input, how often; what result means what; and everything that needs a yes, item by item:

- what is installed, and where;
- which outside service is called, on whose account, and the most it can cost;
- which data goes in, and where it goes.

Then one card: run it (recommended), change it, or stop with what is known. The yes covers what the list names, within the limit; anything new is a new question. Nothing on the list and nothing at risk: no card, say what you run.

**A service without a test mode** gets a card of its own, high stakes: what the call really does, what it costs, what stays behind. Only on the user's own account, and never where it reaches other people (a message, a payment, a public post).

## 6. The experiment

It lives in the work folder with dependencies of its own; the project's manifests and lock files do not change. A tool that will not run under `.git`: use the scratchpad. The product's code is imported or copied, never edited; a database is a throwaway local one.

- Record each attempt as it happens: the command, the input, the output that matters, versions, the cost.
- A surprising result is checked once more before it is believed.
- An attempt that failed for a reason of its own (a typo, a missing key) is not evidence; say so. It still counts towards the money.
- The limit is reached: stop, and say what is known and what going on would cost.

## 7. The verdict

By the criterion, in the form the kind gives: **yes**, **no** or **not proven**, with the confidence (high, medium, low) and its reason. What was tested under conditions unlike the real ones lowers it; name the difference.

Write the file from `references/template.md`: `docs/spikes/<date>-<name>.md`, in the artifact language. **It must be repeatable from the repository alone:** a script of up to about 60 lines stands in it whole; a longer one, or its small input, goes into a folder of the same name beside it. No keys, no personal data, nothing else from the work folder. Run the script once more from its final place, if a run costs nothing.

An older spike on the same question gets one line at its top: `Superseded by [<file>](<file>)`.

**The critic,** when the decision is hard to reverse, so that it deserves an ADR: follow `~/.claude/dpr/shared/plan/critic.md` with the prompt from `references/critic.md`. A disagreement you keep goes under "Not verified".

## 8. What follows

Show the first screen of the file and what it changes. Propose; edit only on a yes. If nothing changes, say exactly that.

| What | How |
|---|---|
| A decision that deserves an ADR | asked by the roadmap or the user: write it on a yes by `~/.claude/dpr/shared/templates/adr.md`, with a link to the spike. Work that waits: only the text in the file, that work decides and writes it |
| An accepted ADR or a requirement no longer holds | name it; a requirement goes to `/dpr-discovery` in revision mode |
| New work | name the skill and the input for it |

**The roadmap,** when the spike is one of its phases. It touches statuses only; the plan belongs to `/dpr-roadmap`:

- **Yes:** its row is `Done (<date>)`.
- **No:** its row is `Done (<date>)` too: the question is answered. List the open phases that depend on it, directly or through another, and say of each whether it still stands. On a yes, those that lost their base become `Postponed: see docs/spikes/<file>`, so that no session starts them. Next comes `/dpr-roadmap` in revision mode.
- **Not proven:** its row is `Postponed: not proven, see docs/spikes/<file>`; the phases that depend on it wait by themselves. The user decides: a higher limit, another way, or a revision of the plan with the risk accepted.

## 9. Finish

**Asked by the roadmap or the user:** `flow/finish.md` without its steps 2 and 3, with:

- **Commit:** `docs(spike): <the answer in a few words>`: the file and its folder, an ADR, the roadmap.
- **Pull request:** the question, the answer, the confidence, what it changes.
- **Audit:** `--flow spike --size S`. The review counters only if the critic ran: its points that proved right, and those of them that changed the verdict. One more thing to look for: research that went on after the answer was known.
- **Next:** after a "no" or "not proven" that touches the plan, the line names `/dpr-roadmap`, not the next phase.

**For work that waits:** no commit and no pull request. Run `flow/finish.md` step 5 (the audit, without a pull request section), delete the spike's work folder, and tell the user in one line to go back to that session and give it the path of the file. Discovery takes the answer as a settled fact or a `[risk]`; a change puts the file into its brief's Context.
