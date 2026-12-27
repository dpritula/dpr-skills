# Proposals

Read at step 4. A proposal answers five questions; one you cannot answer is not ready, and its entries wait.

```markdown
**<n>. <the change in one line>**
- Fact: <what happened, with its number; how many cases, in how many projects; the keys of the entries>
- Place: <file → section>
- Change: <what is removed, simplified or added there>
- Risk: <what can get worse, and for whom>
- Measure: <what must be true after how many changes; the number before>
```

Check before you show it:

- The question has one owner, and the mechanism does not exist in `shared/` already.
- Could the rule be removed or shortened instead?
- It contradicts no principle. If it does, the principle is changed first, and the proposal says so.

**The card:** its question names the change and the measure. Options, your recommendation first: accept · accept with another measure · decline · put off. A change that removes a check, a review or a question is high stakes.

## Measure

Each change has its own, the simplest that would show a failure.

| The change is about | Measure |
|---|---|
| an error, a question, a workaround | `--metric repeat`: the finding does not come back |
| cost | `--metric usd`, or `part:<name>` for one part of a flow, with `--target` |
| quality of the result | `review_findings`, `review_serious`, `user_remarks`, `late_questions` or `later_fixes`, with `--target` |

- `retro.py numbers --metric <m> --flow <f> --size <s>` gives the number before. Set the target outside its usual scatter, or the verdict will be chance. Too few changes to say: take `repeat`.
- `--flow` and `--size` limit what is counted; without a flow, changes that never touch the place count too. `--after` is 5 unless there is a reason; the rarer the case, the more changes it needs.
- Only `/dpr-feature`, `/dpr-fix`, `/dpr-chore` and `/dpr-bootstrap` log their changes. For another skill no verdict comes by itself: say so in the card, and ask the user at the next reviews.

## The row in the backlog

`retro.py next-id A` for what is wrong now, `B` for a missing part. Numbers are never used twice: the script finds the finished change by the removal of its row.

- One row in the table of its section, in its columns: the finding as a fact with its number, the place, the fix and, at its end, `Expected: <the measure>`.
- Evidence without names: "3 of 9 changes in two projects", never which.
- Put it into "Order" only if it changes the order.

Then record it; the text is the change in one line:

```bash
bash ~/.claude/dpr/shared/scripts/py.sh ~/.claude/skills/dpr-retro/scripts/retro.py accept <keys> --id <id> --metric <m> --target <x> --after <n> --flow <f> --size <s> <<'EOF'
<the change in one line>
EOF
```

Leave out `--target` with `repeat`, and `--flow` or `--size` where they do not matter. A row that got new evidence instead: `decide <keys> --as repeat --of <id>` if the item came from a review, otherwise `accept` with the id of that row.
