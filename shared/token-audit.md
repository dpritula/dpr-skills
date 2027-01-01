# Audit, quality counters and journal

Shared by `/dpr-feature`, `/dpr-fix`, `/dpr-chore`, `/dpr-spike`, `/dpr-explain`, `/dpr-release` and `/dpr-bootstrap` (installed at `~/.claude/dpr/shared/token-audit.md`). The last step of a change, so it covers almost all of its cost, this session included. It runs whatever the user answered about the commit. The audit never blocks the finish: if the script finds no sessions or fails, say so in one line and go on with step 4.

## 1. Run the script

From the project root, with the arguments the skill's finish step gives:

```bash
bash ~/.claude/dpr/shared/scripts/py.sh ~/.claude/dpr/shared/scripts/token_audit.py <name> --flow <feature|fix|chore|spike|explain|release|bootstrap> --base develop --current --log --size <S|M|L> --out "<scratchpad>/audit.md" <the counters below>
```

- `--current` adds this session: its title may lack the change's name if it could not be renamed.
- `--log` records one line per change in `~/.claude/dpr/token-log.jsonl`: cost by model, part and subagent, writes, reads, output, rebuilds, changed lines, and the commit of the skills, so changes made before and after an edit of a skill can be compared. The file is local and never committed.
- `--out` writes the pull request section. No pull request: leave it out. No git: leave out `--base`.

**Quality counters.** Take them from this session and the files of the change. A number you do not know is left out, never given as 0: the log keeps "not known" apart from "none".

| Argument | What it counts |
|---|---|
| `--review-findings N --review-serious N` | the findings of the independent review, without those that proved false; the ones left unfixed count too. No independent review: leave both out |
| `--user-remarks N` | separate corrections the user asked for when checking the result; questions and approvals do not count |
| `--late-questions N` | questions about behaviour or scope put to the user after the grilling ended (for an S change: after the plan was approved): the `asked during propose` lines of the brief's Decision trail, plus those asked while the work was done. Not the routine ones: which findings to fix, commits, go-aheads |
| `--fix-of <name>` | only in a fix: the change that brought the bug in, a feature as a rule. Take it from the diagnosis, or from `git log` of the lines the fix changed (the merged branch, the archived change). Not clear: leave it out. The script then counts the fix in that change's line of the log |

## 2. Write the insights

At most two points per side, each with its number from the output; an empty side is fine. Skip what holds for every change (the conductor is cheap, grill is dear). Read the numbers this way:

- **Cache writes are the dear part**: a token written to the one-hour cache costs as much as about 40 reads of it. Judge a part by what entered its context, not by how long it ran.
- **Rebuilds** list the wait before them: a user's pause over an hour (over 5 minutes in a subagent) writes the whole context again.
- **`woken by notes`** is a finished session answering notes about the next phase: pure loss.
- **What filled the contexts** splits each session's tokens by source. `start` and `own output` do not shrink by reading less; the rest does.
- **Start ctx** is what a context holds before any work: tools, skills, `CLAUDE.md`.

| Signal | Overhead worth naming |
|---|---|
| Model per part | Opus on mechanical work; a weaker model that failed repeatedly |
| Fixes against groups | fixes rivalling groups: the spec or the groups were weak |
| Subagents table | one agent far above its neighbours in calls or peak context: a group too large, or a task that sent it searching |
| `Foundation: main` of a bootstrap | its reads and rebuilds rival its subagents: the grilling's context is carried through the foundation, so handing over right after the plan's yes may be cheaper |
| What filled the contexts | `code` or `specs` of a propose rival those of the grill: the same files read twice, or printed whole where a range would do |
| Heaviest results | the same call in several parts, a big file read whole for a few lines |

For each overhead point name its cost and the fix with its place: the project (its `CLAUDE.md`, docs, checks) or the skills (a phase, a shared rule, a subagent prompt). A cause the output does not show is written as a guess.

## 3. Show and record

Show the user, in the chat language, the table with its totals and the insights:

```markdown
### Token insights
**Effective**
- <what worked, with its number>
**Overhead**
- <what was wasted, its cost, the fix and where it goes>
```

If a pull request was opened, write the insights about the project in English to `<scratchpad>/insights.md` and append both files as they are; do not retype or shorten the script's section, later analysis reads it. Points about the skills go to the journal only (step 4):

```bash
cd "<scratchpad>" && gh pr view <url> --json body -q .body > body.md && { cat body.md; echo; cat audit.md; echo; cat insights.md; } > new.md && gh pr edit <url> --body-file new.md
```

## 4. Journal the findings about the skills

What this run showed about the skills themselves goes to `.dpr/journal.md` in the project's folder, whatever happened in steps 1–3. Look at the overhead and the good practice of step 2 whose place is the skills, and at the run as a whole, earlier phases by their files:

| `--kind` | When |
|---|---|
| `error` | a skill, a shared rule or a script was wrong, contradicted itself or failed |
| `extra-question` | a question the files already answered, or whose answer changed nothing |
| `missed-question` | a late question, or a remark of the user, that the grilling should have settled |
| `overhead` | cost without use, with its number |
| `manual-workaround` | a step done by hand because the skill had none, or its own did not work |
| `good-practice` | something that worked and that the skills do not say yet |

Remarks of the user are in the journal since they were made (`~/.claude/dpr/shared/flow/rules.md`): look at its last entries and do not write them again.

### The call

One call per finding, in English. "What" is a fact with a number (dollars, tokens, times, lines), "Fix" the change and its place in the skills; a guess is called one. `--by user` if the user pointed it out. Nothing learned: no entry. Leave out secrets and personal data.

```bash
bash ~/.claude/dpr/shared/scripts/py.sh ~/.claude/dpr/shared/scripts/journal.py --skill <dpr-feature|dpr-fix|dpr-chore|dpr-spike|dpr-explain|dpr-release|dpr-bootstrap> --phase <phase> --kind <kind> --by <user|agent> <<'EOF'
What: <the fact with its number>
Fix: <the proposed change and its place>
EOF
```

The script adds the number, the date and the version of the skills, and keeps the file out of git. Tell the user in one line per entry what was written, and pass on its line about `/dpr-retro` if it prints one.
