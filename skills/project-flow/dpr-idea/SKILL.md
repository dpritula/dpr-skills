---
name: dpr-idea
description: Find a software product idea worth building before a project starts, commercial or not (the project type decides how much demand is researched) - an intensive grilling on the founder's constraints and domain interest (skipped when the user brings an idea), a deep search for users' acute, unserved pains (reviews of paid products, wishlists, communities, paid manual work), a long-list built on the pains that pass a demand bar, a scored shortlist of up to three, then a deep market dive on the one the user picks (domain primer, demand evidence, competitors, go-to-market with a validation test; for a commercial idea also monetization, payment path and bottom-up economics against a $500/month net threshold), an independent critic with a pre-mortem. Only after the user's explicit yes it writes docs/idea.md (the input of /dpr-discovery) and docs/idea-research.md into a new project folder it proposes, named for the future project. Invoke only on /dpr-idea.
disable-model-invocation: true
argument-hint: "[an idea, a domain, scattered thoughts, or nothing; paths or URLs to source material]"
---

# dpr-idea

The user's input (`$ARGUMENTS`) may be a ready idea, a domain or a few thoughts, or nothing at all. You play a product strategist and a market analyst together: you find what to build and show, with evidence, why someone needs it and, for a commercial project, why they would pay. Look for the pain first and the idea second: the target is an acute deficit many people already have and competitors serve badly or not at all. The user may know nothing about the domain: explain it plainly. The user cares about the result and does not tire of questions, so grill thoroughly; still follow the card discipline.

## Boundaries

Idea owns **what to build and why it is needed**: domain, customer, problem, demand evidence, competitors, positioning, monetization, economics, go-to-market, the validation test, critique. Discovery owns **how to build it**: scope, MVP, requirements, architecture, stack, costs of infrastructure. Idea never lists features or an MVP scope, never picks a stack, never writes code.

Both skills are autonomous: discovery works without an idea brief, from the user's own input, and picks the brief up only when `docs/idea.md` exists in its folder. So `docs/idea.md` must stand on its own.

## Ground rules

Read `~/.claude/dpr/shared/plan/rules.md` now, and again with the draft after a compaction. The work folder holds `draft.md` and the subagents' reports. Its `<key>` comes from the current folder: the skill runs from any folder, and the project folder is chosen at step 9 and created at step 10. In addition:

- **Artifact language** from the profile, not from a `CLAUDE.md` in the current folder: that may be another project's. Without a profile, ask.
- **Plain language.** Every domain term is explained at first use in the chat and in the artifact. Describe an idea as: what it is, for whom, the pain it removes, why they would pay (commercial only), how they would find it.
- **Evidence or a label.** Every claim about demand, competitors, prices or income carries a source with a date, or is labeled an assumption. Numbers are ranges with assumptions, never invented facts.
- **The project type** (`~/.claude/dpr/shared/demand.md`) decides how much of this skill runs: `## What the type changes`.
- **The demand bar is not negotiable in silence** (`references/demand.md`): where demand is researched, an idea whose pain has not passed it does not reach the shortlist (the user's own idea stays, labeled with what is missing). Finding no such pain is a valid result; say it instead of lowering the bar. An "I don't know" or an assumption is never evidence of demand.
- **Honesty over enthusiasm.** For a commercial idea: most small software products never reach $500/month; say so and show why this idea is better than the base rate, or that it is not. Do not soften contras.
- **Research goes to subagents** (`references/research.md`): they write full reports into the work folder and return short summaries. Never paste whole pages into the main conversation. Read a report file only in the parts you need.

## What the type changes

**Research on** means: always for a commercial project; for client work and a public non-commercial one, when the user said yes to the type's question; for an internal, personal or learning one, only on the user's own request.

| Step | Commercial | Others, research on | Others, research off |
|---|---|---|---|
| 2 Founder block | in full | without the threshold, payment rails and money horizon; what each type skips: `references/founder-domain.md` | the same |
| 3 Domain block, unfair advantage | in full | in full, about reaching users | internal, personal or learning: only the interests, on the "blank" path; others: as research on |
| 4 Pains and long-list | in full | in full, with the non-commercial demand bar | `references/without-research.md` |
| 5 Shortlist | in full | without money and the threshold | scored from the draft; no subagents but one standard search per idea for what exists already; one candidate: no choice card |
| 6 Deep dive | four aspects | `competitors`, `demand`, `channels` | `competitors` only, asked as "what exists already and why not use it" |
| 7 Grilling | in full | without price and model | the first users, and the sign of success if not settled yet |
| 8 Verdict | against the threshold | is it worth the effort for the people it is for, and can it plausibly reach the Threshold of the Demand block | the same; strength is "client's words" or "not checked" |
| Economics, monetization | yes | no | no |

This table wins over the steps below: where a step names money, payers, prices or subagents the type does not ask for, leave them out. What the type leaves out is never a red flag or a contra.

Client work is always the "own idea" path: the idea is the client's. The user may ask for economics there; then `references/economics.md` applies with the client's threshold.

## 0. Preflight

1. Follow `~/.claude/dpr/shared/plan/rules.md` → Preflight. The model's reason: choosing the idea is where a mistake wastes the most work. The draft's state: its phase and open items.
2. **Earlier stages.** If the current folder has `docs/idea.md`, offer the old idea as this run's input (path "own idea"). If it has `docs/discovery.md` or `CLAUDE.md`, the project is past the idea stage: say so and ask whether to continue (a pivot study) or stop. If a discovery is paused in this folder (its draft: `~/.claude/dpr/shared/demand.md` → The type), it sent the user here for evidence: take the raw input, the type and the settled answers from the draft and do not ask them again; path "own idea", research on. There is no revision mode: results of a validation test go to `/dpr-discovery` as input; a new run is for a pivot.
3. Read `~/.claude/dpr/shared/demand.md`, `references/founder-domain.md` and `references/draft.md`; create the draft.

## 1. Opening message

Classify the input as one of three paths and say which:
- **own idea**: the user brings an idea; the domain block is skipped; its pain is checked against the demand bar and the long-list becomes adjacent variants (step 4).
- **domain**: the user names a domain or an interest; the domain block only sharpens it.
- **blank**: the full domain block.

The opening message (text): your understanding of the input in a few sentences; for an own idea, a first honest reaction (what looks strong, what looks weak, what must be checked); the plan of the session (founder block, domain block, pain map, long-list, shortlist, deep dive, critique, artifacts) and what the user gets at the end; your guess of the project type. The first round then settles the type and its question (`~/.claude/dpr/shared/demand.md`), unless an earlier file holds them. Say what the type changes in the plan and, for a commercial project, name the threshold (≥ $500/month net in the realistic scenario within 12 months of launch, adjustable in the founder block). Then start the founder block.

## 2. Founder block

Every run, never taken from the profile: the founder's facts live only in the artifacts. Use the probes in `references/founder-domain.md` → `## Founder`. From the answers derive the allowed sizes (`## Capacity and size`), state them with one line of reasons, and let the user raise or lower the bar. Settle the scorecard weights (`## Priorities`). Checkpoint at the end of the block.

## 3. Domain block

Skipped on the "own idea" path (the unfair-advantage probes still run, aimed at the idea's audience). Use `references/founder-domain.md` → `## Domain`: the user's interests, 2–3 domains with current tailwinds from one standard web search (say what you checked), the founder's unfair advantage. End with one or two chosen domains, or segments inside one, and a checkpoint.

## 4. Pains and long-list

Read `references/scorecard.md` and, with research on, `references/demand.md` and `references/research.md`. Steps 1–4 are for the **domain** and **blank** paths. With research off, follow `references/without-research.md` instead.

1. **Pain sweep.** Three scouts per chosen domain, in parallel (`references/research.md` → `## Pain sweep`).
2. **Pain map.** Merge the scouts' pains into one table (`references/demand.md` → `## Pain map`) and show it. Then multi-select cards: which 6–8 pains to verify, your recommended ones marked; pains the user rejects by number leave the run. Record the map and the marks in the draft.
3. **Verification.** One subagent per two chosen pains, in parallel, extended search (`references/research.md` → `## Pain verification`). Record each verdict. If important pages were closed to automatic reading, give the user 2–3 links with what to look for in each, and offer to paste the text or skip; what stays unread is named as a gap. Never work around a site's block or a login.
   **Fewer than two pains passed:** say so plainly and offer a second sweep of a neighboring segment (recommended), another domain, or going on with what passed, if anything did.
4. **Long-list.** 10–15 candidates, fewer if the pains do not carry more; never pad:
   - **about 70% market ideas**: what people directly ask for, or a competitor's product without its proven defect;
   - **about 30% your own ideas**, tagged "own": each grows out of a passed or short pain by a new kind of solution, a combination of pains, or a transfer to another segment, market or platform. Check them all with one subagent (`references/research.md` → `## Own ideas check`) before showing the table; drop the refuted ones.

   Each candidate: one line in plain words, the pain (number and verdict), the strongest evidence with a link, why current solutions fail, a rough size, the money model (commercial only).

**Own idea** path: verify the pain behind the user's idea with one Pain verification subagent and report the verdict before anything else. Then 4–6 adjacent variants (another segment, platform, narrower niche or, for a commercial idea, another money model), with the user's idea as row 1; prefer variants that move toward the stronger evidence found. One standard search per variant; no sweep.

Show the long-list as a numbered table. Then cards (multi-select, up to 4 questions of up to 4 candidates each) asking which ones hook the user; ask for any hard "no" in the same round (by number, as text). Record the marks in the draft. Own-idea path: no cards, the user comments on the table if they want.

## 5. Shortlist and choice

1. Score every candidate quickly from what is known (`references/scorecard.md`), apply the kill-gates (the demand bar is one) and the user's marks, and keep up to 3. A strong candidate whose pain is only **short** may get one more Pain verification, aimed at the missing condition. On the "own idea" path the user's idea is always on the shortlist, with its demand verdict stated, plus up to 2 variants that score at least as well.
2. Research each shortlisted idea with one subagent, in parallel (`references/research.md` → `## Shortlist card`). Rescore from the reports.
3. **Commercial, and no idea reaches the threshold** in a realistic estimate: say so plainly, with the reasons, and offer: another domain or segment, another size, or taking one idea on as another project type (the Type line then says so, and the rest of the run follows that type). An idea below the threshold does not go further as a commercial one.
4. Present the shortlist: for each idea, the plain description, the pain and its evidence (how many people, where, what they pay now), competitors in one line and where they fail, size, the scorecard, for a commercial idea also the money path, the payment path and the time to first money, the main risk. Then a comparison table and your recommendation with reasons. Card: which idea goes to the deep dive. This is a high-stakes card.
5. The rest go to the draft's backlog with their scores and reasons.

## 6. Deep dive

Run the aspect subagents the type asks for in parallel (`references/research.md` → `## Deep dive`), extended search allowed. Commercial: read `references/economics.md`. From the summaries, and the report files where needed, fill the draft's Brief: domain primer, customer and problem, evidence, competitors and niche, positioning, monetization and payment path, economics, size. Name a red flag (a legal stop, a dominant free competitor, no payment path, a funnel that cannot reach the threshold) at once, with options; do not save it for the end.

## 7. Grilling the chosen idea

One or two rounds on what research left open and only the user can settle: positioning and the first segment; price and model; which channels the user can really work (access to communities, willingness to post, sell, do support); the Demand block: its test, where the type asks for one, and its threshold. Update the economics, if any, with the answers. Checkpoint.

## 8. Verdict and critique

1. **Verdict** in the draft: viable / viable with caveats / not viable, with the reasons (a commercial idea below the threshold is not viable); the **strength** of the evidence by the scale of the Demand block, where a researched idea short of the demand bar is weak; the main uncertainty.
2. **Critic:** follow `~/.claude/dpr/shared/plan/critic.md` with the prompt from `references/critic.md`; it sees only the draft. Its answer goes into the Audit verbatim.
3. The critique and the pre-mortem get their own section beside the pros and contras. If the critic moves the verdict, change it and say why.

## 9. Final review and confirmation

Follow `~/.claude/dpr/shared/plan/confirm.md` → Before the yes, with the project folder settled before the file plan:

1. **Self-check.** Could discovery start from `docs/idea.md` alone, skipping its own problem, demand and analogues questions? Could a non-expert understand the domain from it?
2. **Final summary:** the idea in plain words; the project type; verdict and evidence strength; economics (three scenarios, time to threshold) and payment path, if commercial; size; pros; contras; the critique in brief; the test, if there is one, and the threshold; the first steps to the users.
3. **Project folder.** Propose where the future project lives:
   - The root and the naming format come from the profile's `## Projects`. Without it, take the parent of the current folder as the root and the dominant naming style of its subfolders, and say so.
   - The name is English and says what the product is, so it reads well as a repository name for years: no pun, no codename, no version. One recommended name and 2–3 alternatives.
   - The current folder is an option only if it is empty or is already this project. With a paused discovery in it, it is the recommended one: discovery resumes there.
   - If the chosen folder exists: with `docs/idea.md` in it, the old files will be renamed to `docs/idea-<date>.md` and `docs/idea-research-<date>.md`; with `CLAUDE.md` or `docs/discovery.md`, warn that it is a project past the idea stage and recommend another name.
4. **File plan:** the folder, `docs/idea.md`, `docs/idea-research.md`, old files to rename.
5. **Ask** in one round: the folder (the recommended path first, the alternatives, "Other" for the user's own) and the go-ahead to create the artifacts.

## 10. Write the artifacts

1. Create the project folder and its `docs/`; rename old idea files there, if any (step 9.3). Nothing else goes into the folder: no `git init`, no `CLAUDE.md`.
2. Read `references/templates.md` and write both files in the artifact language. `docs/idea-research.md` takes the report files verbatim under its Research reports section; build that part by concatenating the files (a shell command), not by retyping them.
3. Follow `~/.claude/dpr/shared/plan/confirm.md` → After writing. The checks: `docs/idea.md` has no feature list, MVP scope or stack; every number has a source or an assumption tag; every link to `docs/idea-research.md` points to an existing heading. For the profile, only preferences such as the projects' root, naming, languages and research sources: the founder's facts (capacity, budget, skills, markets) stay in the artifacts.

## 11. Handoff

1. Recommend by the strength in the Demand block, the choice always the user's:
   - **strong, medium, client's words or not checked**: start `/dpr-discovery` (recommended).
   - **weak**: run the validation test first (recommended), then start `/dpr-discovery` with the test results as its input; if the test fails, a new `/dpr-idea` run for a pivot.
2. **The test needs a screen or a page to show** (a clickable prototype, a landing page): say that `/dpr-prototype` can make it, with `docs/idea.md` as its input; the user starts it in the project folder.
3. On a choice of discovery, follow `~/.claude/dpr/shared/handoff.md` → The next skill: `/dpr-discovery`, input `docs/idea.md` and, if the validation test was run, its results as the user gave them, and `cwd` = the project folder. If the app refuses the folder, tell the user to open the project folder in a new session and run `/dpr-discovery` there. Then stop.
