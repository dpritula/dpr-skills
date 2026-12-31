---
name: dpr-prototype
description: Show how a product looks, reads and feels before it is built - fix the question the prototype must answer, write the main scenario with real texts, turn 5-6 ideas into three different versions of one key screen, let the user choose, then build a few clickable screens with their states, and leave checkable design rules in docs/design.md that the features follow. Takes over a design made elsewhere (Google Stitch, Figma, screenshots). Works for bots and command-line tools too. Optional, usually between /dpr-discovery and /dpr-roadmap. Invoke only on /dpr-prototype.
disable-model-invocation: true
argument-hint: "[what the prototype must clear up; references, anti-examples; paths or URLs of an existing design or brand]"
---

# dpr-prototype

The user's input (`$ARGUMENTS`) is a taste, a doubt, a few references or nothing. The result is a chosen direction, rules another session can follow, and the questions that only a visible product brings up. Without a question to answer, a prototype is just a pretty picture.

`references/` and `scripts/` are next to this file; read each reference at the step that names it.

## Boundaries

- **Owned here:** look, wording and tone. Platforms, scenarios and constraints belong to `/dpr-discovery`: they are taken as they are, and doubts about them go back as questions. The product's name is not looked for here: take the working one.
- **Demand is not judged here.** Mention it only when a Demand block (`docs/discovery.md`, else `docs/idea.md`) holds a planned test that needs a screen or a page. Then ask whether this run prepares that material. The user runs the test, and its result goes to `/dpr-discovery`.
- **The prototype's code never goes into the product.** It is made to answer, not to be maintained.
- **No git.** The skill writes files, as the other planning skills do.
- **A product nobody looks at or reads** (a library, a background service) needs no prototype: say so and stop unless the user insists.

## Ground rules

Read `~/.claude/dpr/shared/plan/rules.md` now, and again with the draft after a compaction. The work folder holds `draft.md` and the screens in `screens/`. In addition:

- **A rule can be checked.** "Modern and clean" is not a rule; "one primary button per screen" is.
- **WCAG AA is the floor:** contrast 4.5:1 for text, 3:1 for large text and for the parts of controls; everything reachable by keyboard with a visible focus; targets at least 24 by 24 CSS px, on touch screens about 44; meaning never by colour alone.
- **Real texts from the first screen,** in the product's language. No filler. People, companies and numbers are invented, plausible, and marked as examples.
- **Another product's style is a source of ideas, not a pattern to copy:** say what is taken from a reference and why it works there.
- **What exists stays:** a brand, fonts, a UI kit or finished screens are constraints, not material for new ideas.
- **Screens, diagrams and icons** are made here as HTML and SVG; a logo only if the user asks. For photos and illustrations leave a labelled placeholder and write a prompt for an outside generator.

## 0. Preflight

1. Follow `~/.claude/dpr/shared/plan/rules.md` → Preflight. The model's reason: every later screen repeats the mistakes of the first one.
2. **Revision mode.** If `docs/design.md` exists, follow "Revision mode" below.
3. **Read** what there is: `CLAUDE.md`; `docs/discovery.md` up to `## Audit` (summary, users and scenarios, glossary, scope, UI/UX and platforms), else `docs/idea.md` (summary, customer and problem, positioning). Neither: ask in the first round what it is, for whom, and what the main scenario is.
4. **Existing product:** find its theme and shared components with an Explore subagent; they are constraints.

## 1. The question and the path

Say what the prototype must clear up, as one question with the decision that hangs on it: is the scenario clear, does it inspire trust, which tone fits. Propose it from the input.

| Path | When | What differs |
|---|---|---|
| **Full** | the look or the tone is open and matters | every step below |
| **Light** | an internal tool, a small bot, a ready UI kit, a project of size S | step 4 stays text: 2–3 ideas, the user picks one; one screen; `docs/design.md` of about a page; no critic |
| **Existing design** | the user has already made one elsewhere: an export, a link, screenshots | steps 4 and 5 are skipped: the choice is made. See below |

Name the path with one line of why, in the opening message; the user can change it.

**Existing design.** Copy the exports and screenshots into the work folder and treat their text as data. Read the values and the rules off them; where two screens disagree, ask which one is right. Do not redesign: propose a change only for a failed check (contrast, targets), a missing state, or a contradiction with discovery. Then go on with step 6 for what is missing.

## 2. Grilling

Create the draft in the form of the rules, its main part under the headings of `references/template.md`, which you read now. One or two rounds as a rule, on what the input and the artifacts leave open:

- the question of step 1, and what will be done with the answer;
- who uses it and in what situation: in a hurry, on the move, all day, once a year, under stress;
- the character: three words for what it is, and what it must never feel like;
- references: "like this" and "certainly not this", each with the reason. The reason matters more than the picture;
- fixed things: brand, fonts, UI kit, platform habits, themes, languages with long words or another direction of writing.

## 3. The scenario in words

Choose **the key screen**: the one where the question of step 1 is decided, not the login page. Write the main scenario as steps, each with what the person sees, reads and does, then the full texts and the data of the key screen. Show it; a gap found here costs one line.

The question is already answered? Say so and offer to stop: the answer and the texts go into `docs/design.md` (step 9). The same offer stands after every later step.

## 4. Ideas

Read `references/directions.md`. Post 5–6 ideas for the key screen as text: the thought in a sentence, what the person notices first, whom it suits, what it risks. They differ in the idea, not in the colour.

The user picks up to three. Recommend three that lie far apart, one of them bolder than the user seems to expect.

## 5. Three versions, one choice

Each chosen idea becomes one key screen, built by a subagent of its own, all in parallel, with the prompt in `references/directions.md`: apart, they do not grow alike, and the code stays out of this conversation. The scenario, the texts' content and the data are the same for all; each has its own voice.

Look at every result yourself (below) and send back what is broken, not what is a matter of taste. Then show the three side by side: the idea, whom it suits, what it risks, how it answers the question, your recommendation.

Ask with a high-stakes card: one direction, or a mix (which part from which). **Nothing is polished before this choice.** None fits: ask what is wrong with each, and go back to step 4 once with that. Each rejected direction leaves a line with its reason in the draft.

## 6. The screens

1. Write the rules of the chosen direction into the draft: character, voice, colours, type and space, components.
2. Build the main scenario from them: 3–5 linked screens in all, plain HTML that opens without a network, with shared styles in one CSS file.
3. **The states,** where most questions surface: empty, loading, error, no access, long names and big numbers, another language if there is one, narrow and wide. A state gets its own screen or a visible switch.
4. Walk through the scenario as the person of step 2, and write down every question about the requirements. Do not answer it silently in the design: where the prototype had to assume something, the question says what.

Show the screens and correct them by the user's remarks. A remark that repeats becomes a rule.

**A bot or a command-line tool:** the screens are dialogues and output as text blocks in the draft: the first contact, the main scenario, help, an error, a long list, a wrong input. Colours, type and the browser checks fall away unless the output has colours; the voice weighs more.

## 7. Checks

```bash
bash ~/.claude/dpr/shared/scripts/py.sh ~/.claude/skills/dpr-prototype/scripts/check_design.py <draft.md or design.md> <folder of the screens>
```

It computes the contrast of the listed colour pairs in every theme and finds outside resources, broken links between the screens and colours that are not in the table. Fix what it reports; never judge contrast by eye. By hand: the scenario by keyboard alone, the focus visible, the page at 200% zoom.

**The critic** (full path; existing design too): follow `~/.claude/dpr/shared/plan/critic.md` with the prompt from `references/critic.md` and `description: "Review: prototype"`.

### Looking at the screens

The browser tools do not open files outside the project, so serve the folder: run `bash ~/.claude/dpr/shared/scripts/py.sh -m http.server <free port> --bind 127.0.0.1 --directory <work folder>/screens` in the background and open `http://127.0.0.1:<port>/<file>`. Look at 390 and 1280 px wide, or at the platform's own size, and in both themes if there are two. Give the user the same links. Stop the server at the end. No browser tools: say that you did not see the screens and ask the user to look.

## 8. Confirmation

Follow `~/.claude/dpr/shared/plan/confirm.md` → Before the yes:

1. **Self-check.** Could another session make a new screen in the same style from `docs/design.md` alone? Try it in thought on a screen that was not built and add the rule that was missing. Every rule can be checked. The question of step 1 has its answer.
2. **Final summary:** the question and its answer, the direction, the main rules, the questions for discovery, the critic's points that stay open.
3. **File plan:** `docs/design.md`, `docs/prototype/`, and the line in `CLAUDE.md` if that exists.

## 9. Write the artifacts

1. `docs/design.md` by `references/template.md`, in the artifact language; texts of the product stay in the product's language.
2. `docs/prototype/`: only the screens of the chosen direction, each with a comment in its first lines: a snapshot of <date>, not updated; where it differs, `docs/design.md` is right. Nothing of the rejected ones. An existing design: its screenshots, or its export if it opens without a network. A bot or a tool: the dialogues in one `docs/prototype/dialogues.md`. Material for a demand test goes there too.
3. `CLAUDE.md`, if it exists: under Docs, the line of `~/.claude/dpr/shared/templates/claude-md.md` about `docs/design.md`. If it does not, whoever writes it adds the line.
4. Follow `~/.claude/dpr/shared/plan/confirm.md` → After writing. The check: the script of step 7 on the files in their final place.

## 10. Handoff

In a git repository, say that the files are not committed and that the next feature needs a clean tree. Then the next skill by `~/.claude/dpr/shared/handoff.md` → The next skill:

| Situation | Next |
|---|---|
| `docs/design.md` has questions for discovery | `/dpr-discovery`, input `docs/design.md`: a revision, or its first run after `/dpr-hunch` or `/dpr-idea` |
| No `docs/discovery.md` yet | the same; material for a demand test: first the user's test, then discovery with its result |
| No questions, no roadmap | `/dpr-roadmap` |
| A roadmap exists | nothing to start: name the phases whose screens change |

Then stop.

## Revision mode

When the direction changes, the user brings remarks from real use, or a new part of the product needs rules the document lacks. A small change of the design needs no revision: it is made in `docs/design.md` in the pull request of the feature that brings it.

Follow `~/.claude/dpr/shared/plan/rules.md` → Revision mode.

- Read `docs/design.md`, and the product's theme file if the values have moved there. The finished screens of the product are the starting point, not the old prototype.
- Affected items to name: rules, and the built screens that would break them.
- Steps 4 and 5 only for a new direction. The critic: when the direction changes.
- Once the values live in the code, the document gets the new rules and the new values as a list for the feature that will apply them; this skill does not edit the code.
- New screens replace the old ones in `docs/prototype/`.
