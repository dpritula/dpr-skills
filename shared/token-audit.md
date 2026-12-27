# Token audit and insights

Shared by `/dpr-feature`, `/dpr-fix`, `/dpr-chore` and `/dpr-bootstrap` (installed at `~/.claude/dpr/shared/token-audit.md`). The last step of a change, so it covers almost all of its cost, this session included. It runs whatever the user answered about the commit. The audit never blocks the finish: if the script finds no sessions or fails, say so in one line and end the flow.

## 1. Run the script

From the project root, with the arguments the skill's finish step gives:

```bash
bash ~/.claude/dpr/shared/scripts/py.sh ~/.claude/dpr/shared/scripts/token_audit.py <name> --flow <feature|fix|chore|bootstrap> --base develop --current --log --size <S|M|L> --out "<scratchpad>/audit.md"
```

- `--current` adds this session: its title may lack the change's name if it could not be renamed.
- `--log` records one line per change in `~/.claude/dpr/token-log.jsonl`: cost by model, part and subagent, writes, reads, output, rebuilds, changed lines, and the commit of the skills, so changes made before and after an edit of a skill can be compared. The file is local and never committed.
- `--out` writes the pull request section. No pull request: leave it out. No git: leave out `--base`.

## 2. Write the insights

At most two points per side, each with its number from the output; an empty side is fine. Skip what holds for every change (the conductor is cheap, grill is dear). Read the numbers this way:

- **Cache writes are the dear part**: a token written to the one-hour cache costs as much as about 40 reads of it. Judge a part by what entered its context, not by how long it ran.
- **Rebuilds** list the wait before them: a user's pause over an hour (over 5 minutes in a subagent) writes the whole context again.
- **`woken by notes`** is a finished session answering notes about the next phase: pure loss.
- **Start ctx** is what a context holds before any work: tools, skills, `CLAUDE.md`.

| Signal | Overhead worth naming |
|---|---|
| Model per part | Opus on mechanical work; a weaker model that failed repeatedly |
| Fixes against groups | fixes rivalling groups: the spec or the groups were weak |
| Subagents table | one agent far above its neighbours in calls or peak context: a group too large, or a task that sent it searching |
| `Foundation: main` of a bootstrap | its reads and rebuilds rival its subagents: the grilling's context is carried through the foundation, so handing over right after the plan's yes may be cheaper |
| Heaviest results | the same call in several parts, a big file read whole for a few lines |

For each overhead point name its cost and the fix with its place: a phase of the skill, the project's `CLAUDE.md` or docs, a subagent prompt. A cause the output does not show is written as a guess.

## 3. Show and record

Show the user, in the chat language, the table with its totals and the insights:

```markdown
### Token insights
**Effective**
- <what worked, with its number>
**Overhead**
- <what was wasted, its cost, the fix and where it goes>
```

If a pull request was opened, write the insights in English to `<scratchpad>/insights.md` and append both files as they are; do not retype or shorten the script's section, later analysis reads it:

```bash
cd "<scratchpad>" && gh pr view <url> --json body -q .body > body.md && { cat body.md; echo; cat audit.md; echo; cat insights.md; } > new.md && gh pr edit <url> --body-file new.md
```
