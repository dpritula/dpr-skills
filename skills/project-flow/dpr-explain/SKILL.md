---
name: dpr-explain
description: Explain how a project is built and why it is built that way, as one HTML page that works without a network - for a developer who has never seen it. A program counts the code, readers go through the modules, the text is written in folded blocks, every file, name and command in it is checked by a program, and a fresh agent that sees only the page answers questions prepared beforehand. Covers the whole project at a chosen depth or one topic, and later updates only what went out of date. Works on any project, also one made without these skills. Changes nothing in the project. Invoke only on /dpr-explain.
disable-model-invocation: true
argument-hint: "[nothing for the whole project | a topic: an area or a scenario | update | plus the language or the reader's level]"
---

# dpr-explain

The user's input (`$ARGUMENTS`) names what to explain. The result is a page from which a developer who has never seen the project understands the system and finds the detail they need. It is also what a project is handed over with; accounts, keys and the change of owner are not part of it.

`references/` is next to this file; read each file at the step that names it. `explain <command>` below means `bash ~/.claude/dpr/shared/scripts/py.sh ~/.claude/skills/dpr-explain/scripts/explain.py <command>`, run in the project; the form of its files is in its header.

## Ground rules

Read `~/.claude/dpr/shared/flow/rules.md` now; there is no branch, no commit and no pull request here. In addition:

- **Nothing in the project changes.** Everything is written to `.dpr/explain/`, which the script keeps out of git. A copy in git only if the user asks.
- **The code is the source.** ADRs, specs, docs and history explain the reasons. Where a document and the code disagree, the page follows the code and the disagreement goes to `findings.md`.
- **No reason found: say so on the page.** Never guess why something was done.
- **Not a review.** A bug you come across goes to `findings.md`, never into the text and never into a fix.
- **No secrets, addresses of servers or personal data,** on the page or in the working files. Do not open `.env` files and key stores; the examples use invented data.
- **The page is derived.** It links facts to files, and nobody edits the HTML by hand: the text lives in the sections.

## 1. Mode

`rules.md` → Load the conventions. Then:

| Input | Mode | Page |
|---|---|---|
| nothing | the whole project | `project` |
| an area or a scenario | one topic; the `project` page stays as it is | a kebab-case name of 1–3 words |
| `update`, with the name of a topic if it is one | update: go to step 8 | the existing one |

Nothing given and the page exists: run `explain stale project`, show the result in two lines and ask: update it (recommended, unless over half of it is out of date), or make it anew.

The reader is a developer, `middle` unless the user names another level. The language is the one of the chat unless the user names another. Do not ask about either.

Name the session `explain-<page>-<full|update>-<date>: Explain` by `~/.claude/dpr/shared/session-names.md`; the part before the colon is the name for the audit.

## 2. Inventory and depth

`explain init <page>`, then `explain inventory`: modules, batches of one reader each, entry points, manifests, docs. For a topic find its files first (`grep -l`), then `inventory --only <paths>`.

Read the project's `README.md`, the manifests and the entry points: enough to name the main scenarios, three to six of them.

**The whole project: one card, high stakes, by `~/.claude/dpr/shared/grilling.md`.** Each option names its modules, lines and readers from the inventory; for the second run `inventory --only` on the modules of the scenarios you name in it.

| Depth | What is read |
|---|---|
| Every module (recommended) | each module in detail, a block for each |
| The main scenarios | the modules they pass through in detail; the others get one line each, marked as not analysed |
| Overview | entry points, manifests and docs; no module blocks, no readers |

A topic gets no card: its modules are read in detail.

**Light path:** one batch, or a topic. No readers: this session reads the code and writes three to five sections with one diagram. The control questions and the newcomer stay, with three questions.

Write `page.json`: `title`, `summary` (one sentence: what the system does and for whom), `language` (`en`, `ru`; for another give `labels` too, their keys are in `scripts/render.py`), `depth` and `reader` in the words of the page's language.

## 3. Reading

Read `references/sections.md` now: what the page holds and how it explains. Then one reader per batch, by `references/prompts.md` → Reader, up to four at a time. Each writes the blocks of its modules to `sections/` and its facts to `facts/<batch>.md`, and answers in a few lines. A failed batch is given out once more; after that name it to the user and mark its modules as not analysed.

Read the fact files, not the module blocks. Meanwhile find the reasons: ADRs, specs and `docs/`, by search; `git log` only for a surprising decision that no document explains, by its file.

Collect every disagreement and bug in `findings.md`: what the document says, what the code does, both places, and who settles it. The document is behind: `/dpr-chore`. The code is wrong: `/dpr-fix`. Not clear which: the user.

## 4. Control questions, before the text

Write `questions.md`: 8–10 questions a newcomer must be able to answer from the page, each with its answer **taken from the code** with the file, and the section that should hold it. Mix them: where a scenario starts, where a rule lives, what breaks if this changes, why it is so, how to run and check it. At least three are about details, not the overview.

They are fixed now. Later only a question whose answer proves wrong in the code may change.

## 5. The text

Write the other sections by `references/sections.md`. Check each surprising decision and each trap against the code yourself before it goes in: a reader's word is not enough for those.

## 6. Build

`explain build <page>`. It refuses until every file, name and command exists; correct the text, not the check. Settle its notes: a host, an address of a machine or an e-mail stays only if it is public and the page needs it. It proves that things exist, not that the text is true.

Open the page once in the browser: a diagram that cannot be read, a wide table, a block with nothing in it.

## 7. The newcomer

A fresh subagent by `references/prompts.md` → Newcomer gets the text of the page and the questions without answers. Compare its answers with `questions.md`:

- **wrong or not found:** correct the section it should have found it in. Never write the answer to the question as such into the page;
- **its answer is right and yours is wrong:** look into the code, correct the question and the text;
- **unclear places it names:** correct those that would stop a developer.

Build again. If any answer was wrong, one more fresh newcomer gets only the failed questions. What still fails is told to the user, not hidden. Then go to step 9.

## 8. Update

`explain stale <page>`. Nothing out of date and nothing uncovered: say so and stop. Over half of the sections: recommend a full run.

- For each section that is out of date look at what changed: `git diff <commit of the build> -- <files>`, or the files themselves without git. Rewrite what is no longer true. Text that still holds is confirmed with `build --confirm <id>`, only after it was read against the change.
- Code in no section, at the depth "every module": a new block, or an existing one whose sources should name it. At another depth: a line in the list of modules.
- Then the sections above them: the map, the scenarios, the traps. A changed module may have made them untrue though their own files did not change.
- Over one batch of changed code: readers, as in step 3.
- A new control question for new behaviour. The newcomer gets that and the questions of the rewritten sections, nothing else.

## 9. Finish

Show the user, in a few lines: the path of the page, the depth and what was not analysed, how many questions the newcomer answered at first and at the end, and `findings.md` as a short table with the skill for each. Open the page for them. Do not publish or send it; if they are going to, read it once more for what an outsider must not see and say what you found.

Their corrections go into the sections, then build again.

Last, `~/.claude/dpr/shared/token-audit.md` with `--flow explain`, without `--base`: `--size S` for the light path and an update, `M` for a full run with readers, `L` above eight readers. `--review-findings` is the number of questions the newcomer failed at first.
