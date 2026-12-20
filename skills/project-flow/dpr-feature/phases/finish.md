# Phase 4: Finish

Input: the change name and the branch. The ground rules of `SKILL.md` (next to this folder) apply.

The implementation is reviewed and the user is satisfied with it. This phase archives the change, then commits, pushes and opens the pull request on the user's command.

## 1. Check the start

The current branch must be the change's branch, and every task in `tasks.md` done. Otherwise stop and ask.

## 2. Archive

Follow the project's archive rules (`openspec/config.yaml`, `operations.archive`). Where it says nothing:

1. `openspec archive <name> --yes`. The CLI applies every kind of delta (ADDED, MODIFIED, REMOVED, RENAMED) mechanically and refuses a MODIFIED block that would drop a scenario the main spec still has.
2. Check the result with `git diff --stat openspec/specs`: only the capabilities the change touches.
3. Only if the CLI refuses: sync the specs with the `openspec-sync-specs` skill, then `openspec archive <name> --yes --skip-specs`.

Then the judgement part: `docs/` reflect the change (model, reasons and links, no restated requirements); resolved items leave the open-questions doc; the rationale in `design.md` that later work needs is in an ADR or a doc; the roadmap row shows the change as done, with its final scope (with a `/dpr-roadmap` roadmap: the status in the overview table, and the card's scope if it changed).

## 3. Commit, push, pull request

Show in a few lines what goes into the commit (`git status --short`, grouped). Ask with `AskUserQuestion`: commit, push and open a pull request into the base branch (recommended); commit only; not yet.

- **Commit**: everything of this change, one Conventional Commit (`feat(<scope>): <summary>`), with the attribution lines the session gives. Never commit files that look like secrets.
- **Push**: `git push -u origin <branch>`.
- **Pull request**: `gh pr create --base <base>`, with a short body: what the change delivers, the link to the archived change, the checks that passed. Step 4 adds the token audit to it. Then follow the app's rules for a new pull request.

## 4. Token audit and insights

The last step, so the audit covers almost the whole feature, this session included. It runs whatever the answer in step 3 was. Run the skill's audit script from the repository root:

```bash
python ~/.claude/skills/dpr-feature/scripts/token_audit.py <name> --base <base>
```

`<base>` is the branch the pull request goes into (for example `develop`). It prints the cost table by phase part and model, the Opus share, the cost per 1K changed TypeScript lines, and the **signals**: context size, cache-write share and cache rebuilds per part, the heaviest tool results (same call summed over the feature) and repeated reads. If it finds no sessions, say so in one line and end the flow: the audit never blocks the finish.

Write the **insights** from the signals and the table only; every point cites its number. No generic advice, nothing the numbers do not show. What to look for:

| Signal | Effective | Overhead |
|---|---|---|
| Model per part | Sonnet on groups, fixes, finish; Opus only for grill, review, hard groups | Opus on mechanical work (a group of moves and renames, fixes of typos) |
| Avg / peak context | subagents well under the conductor's context | a part averaging over ~100K: whole files or docs loaded, a session that ran too long |
| Cache writes, rebuilds | writes a small share of a part's cost | writes over ~40% of a part: many short subagents each paying a fresh cache; rebuilds > 0: the cache expired (long waits) or the context was rebuilt |
| Heaviest results | big files read once, by range | the same call in several parts (each subagent re-reads a design or runs the same CLI: put it in the brief or the prompt); a file read whole many times (read by range, split the file) |
| Repeated reads | none | the same file and offset read again in one context |
| Cost split | review and fixes small next to groups | fixes rivalling groups (the review found much: the spec or the groups were weak); grill or propose heavy for the change's size |

For each overhead point name its cost (USD or tokens from the output) and the fix with its place: a phase of this skill, the project's `CLAUDE.md` or docs, the subagent prompts. Two to four points per side; fewer when the numbers show fewer.

Show the user, in the chat language:

```markdown
### Token audit: <name>
<the table, the By model and the cost per 1K lines lines from the script>

### Token insights
**Effective**
- <what worked, with its number>
**Overhead**
- <what was wasted, its cost, the fix and where it goes>
```

If a pull request was opened in step 3, add the same block to its body under a `Token audit` heading, with the script's Signals section inside a collapsed `<details>` element for later analysis: write the new body to a file in the scratchpad and run `gh pr edit <number> --body-file <file>`.

Report in one line what was done, with the PR link. The flow is over.
