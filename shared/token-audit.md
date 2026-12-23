# Token audit and insights

Shared by `/dpr-feature` and `/dpr-fix` (installed at `~/.claude/dpr/shared/token-audit.md`). The last step of a change, so it covers almost all of its cost, this session included. It runs whatever the user answered about the commit. The audit never blocks the finish: if the script finds no sessions or fails, say so in one line and end the flow.

## 1. Run the script

From the project root, with the arguments the skill's finish step gives:

```bash
python ~/.claude/dpr/shared/scripts/token_audit.py <name> --flow <feature|fix> --base develop --current --log --size <S|M|L>
```

- `--current` adds this session: a change done in one session has no `<Phase>: <name>` title to find it by.
- `--log` records one line per change in `~/.claude/dpr/token-log.jsonl` (date, project, flow, size, cost by model and part, context sizes, changed lines). The file is local, never committed, and serves comparisons across changes and projects.
- No git: leave out `--base`.

It prints the cost table by phase part and model, the changed code lines, and the **signals**: context size, cache-write share and cache rebuilds per part, the heaviest tool results (same call summed over the change) and repeated reads.

## 2. Write the insights

From the signals and the table only; every point cites its number. No generic advice, nothing the numbers do not show. What to look for, together with the rows the skill's finish step adds:

| Signal | Effective | Overhead |
|---|---|---|
| Model per part | Sonnet on groups, fixes, finish; Opus only for grill, diagnosis, review, hard code | Opus on mechanical work (a group of moves and renames, fixes of typos) |
| Avg / peak context | subagents well under the conductor's context | a part averaging over ~100K: whole files or docs loaded, a session that ran too long |
| Cache writes, rebuilds | writes a small share of a part's cost | writes over ~40% of a part: many short subagents each paying a fresh cache; rebuilds > 0: the cache expired (long waits) or the context was rebuilt |
| Heaviest results | big files read once, by range | the same call in several parts (each subagent re-reads a design or runs the same CLI: put it in the brief or the prompt); a file read whole many times (read by range, split the file) |
| Repeated reads | none | the same file and offset read again in one context |

For each overhead point name its cost (USD or tokens from the output) and the fix with its place: a phase of the skill, the project's `CLAUDE.md` or docs, the subagent prompts. Two to four points per side; fewer when the numbers show fewer.

## 3. Show and record

Show the user, in the chat language:

```markdown
### Token audit: <name>
<the table, the By model and the changed lines lines from the script>

### Token insights
**Effective**
- <what worked, with its number>
**Overhead**
- <what was wasted, its cost, the fix and where it goes>
```

If a pull request was opened, add the same block to its body under a `Token audit` heading, with the script's Signals section inside a collapsed `<details>` element for later analysis: write the new body to a file in the scratchpad and run `gh pr edit <number> --body-file <file>`.
