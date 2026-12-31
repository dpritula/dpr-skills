# Project type and demand

Shared by `/dpr-hunch`, `/dpr-idea`, `/dpr-discovery` and `/dpr-roadmap` (installed at `~/.claude/dpr/shared/demand.md`). Read at the preflight. It settles how much a project has to prove about demand, and the one form in which the skills hand that over.

## The type

**Look for it first**, in this order: the `## Demand` block of `docs/discovery.md`, then of `docs/idea.md`, then the Demand lines of `CLAUDE.md` → Scope (a lite discovery), then the block of `docs/roadmap.md` (a roadmap made without discovery), then the draft of a discovery paused in this folder (`~/.claude/dpr/work/<key>/dpr-discovery/draft.md`). Found: state it as understood and do not ask again.

**Not found: ask**, always, even when the input makes it obvious: one card in the first round, your guess first with one line of why. The answer goes into the draft at once and into the skill's own artifact at the end. In `/dpr-hunch` the guess stands in the opening message and the card comes after the research, which may change it.

| Type | What it is |
|---|---|
| **commercial** | Built to earn: strangers pay for it |
| **client work** | A client orders and pays for the work, whatever they do with the result |
| **public non-commercial** | For strangers, free: open source, a community or social project |
| **internal, personal or learning** | For the user, their team or company, or for the learning itself |

A mixed case takes the type that decides whether the project lives; name the other one in the block's Type line.

## What the type sets

| Type | Ask the user | Evidence | Test | Economics |
|---|---|---|---|---|
| **commercial** | nothing: this is always done | a verdict on demand, always | always | yes |
| **client work** | is a check of demand wanted? | the client's words, labelled so; more only after a yes | only after a yes | no |
| **public non-commercial** | shall we look for the audience? | only after a yes | only after a yes | never |
| **internal, personal or learning** | only "How will we know it worked?" | on the user's own request | on the user's own request | no |

- These are defaults. The user may change any of them, also later; record the change in the Type line and follow it.
- Ask the type's question right after the type is known, once. An answer already in the block is not asked again.
- **Starting `/dpr-hunch` is the yes** to the check of demand: it does not ask the type's question, looks for the evidence and names a test for every type. It never does economics, not even for a commercial project.
- **What the type does not ask for is not a gap**: no red flag, no contra, no `[risk]`, no lower verdict because of it. The last type gets no question about demand and no offer to check it.

## The Demand block

The same form in every draft and artifact, under the heading `## Demand`. All six lines always stand.

```markdown
## Demand
- Type: <commercial | client work | public non-commercial | internal, personal or learning> <; a changed default>
- For whom: <the first users, precisely>
- Assumption: <the one belief about demand the project stands on>
- Evidence: <facts, each with its source> · Strength: <strong | medium | weak | client's words | not checked>
- Test: <the cheapest test before the main build: what, with whom, cost, duration> · Status: <planned | passed <date> | failed <date> | declined>
- Threshold: <the result that counts as success> · Below it: <stop | pivot | ...>
```

| Line | With a check | Without one |
|---|---|---|
| Assumption | filled | client work and public: filled; the last type: `not needed` |
| Evidence | facts and strength | what the user or the client said, or `none`; strength `client's words` for client work, else `not checked` |
| Test | the test and its status | `not needed`, nothing else. `declined` is only for a proposed test the user turned down |
| Threshold | the result of the test, and Below it | how we will know, after the release, that it worked; no Below it |

A commercial project's income target (for `/dpr-idea`, $500/month by default) is a separate number: the Threshold is what the test must show.

For **internal, personal or learning** the Threshold is the answer to "How will we know it worked?". For the others without a check it is the main success metric the skill settles anyway: no extra question.

**Strength** is the verdict on demand. It grades the evidence there is now; a test still planned neither raises nor lowers it:

| Strength | When |
|---|---|
| strong | People pay now for a poor product or for manual work (non-commercial: they already use or maintain a poor substitute), and the user can reach them. An idea that stands on interest: people regularly use similar products, and the user can reach them |
| medium | Independent sources confirm the need, but the money (non-commercial: the use) is only promised or the reach is unproven. An idea that stands on interest: it passed the bar of `/dpr-hunch`, but regular use or the reach is unproven. A commercial idea with a proven need or interest and no proof of paying is medium at most: its Assumption is that these people will pay, its Test measures a step towards paying |
| weak | An opinion, a hope or a few signals; so is a commercial idea with nothing but the user's word, a wanted check with no evidence gathered yet, and a thought `/dpr-hunch` found not proven |
| client's words | Client work without a check |
| not checked | Any other type without a check |

**A cheap test**, cheapest first: 5–10 interviews; a post or a question where the audience gathers; a landing page with a waitlist; a clickable prototype; a manual version of the service; pre-sales. A commercial test measures a step towards paying, not an opinion: interviews there end with an offer (a paid pilot, a pre-order). Propose the threshold as a number.

## Who does what

| Skill | Its part |
|---|---|
| `/dpr-hunch` | Looks for evidence behind one thought (money, need or interest) and fills the block from it |
| `/dpr-idea` | Looks for the evidence in outside sources and fills the block from it. A block left by `/dpr-hunch` is its starting point and is checked against its own bar |
| `/dpr-discovery` | Takes the block from `docs/idea.md`, whoever wrote it, or fills it from the user's words: the assumption, its cheapest test, the threshold. No market research; a fact met while looking at analogues may be noted as evidence with its source |
| `/dpr-roadmap` | Puts a planned test into the plan. Does not judge demand |

An older project may have a Validation section instead of the block: read it as the evidence, test and threshold, and ask only for the type.
