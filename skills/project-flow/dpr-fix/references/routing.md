# Size and OpenSpec

Read at step 7, when the cause is known. Judge the fix, not the area it is in or the drama of the symptom.

## Size

| Size | When | Route |
|---|---|---|
| **S**, the default | the cause is clear and nothing in the M row applies | this session, from the fix to the pull request; with OpenSpec by a mini-spec |
| **M** | any of: a public contract, a schema or an architectural rule changes, or a migration is needed; the fix itself changes concurrency, transaction or caching logic; a data repair; a choice between variants with consequences that are hard to undo; a test harness has to be built for it; a large fix, over about 500 changed lines with tests | new session |
| **L** | the cause is the design itself: boundaries, the data model, an accepted ADR has to change | stopgap here, redesign in `/dpr-feature` |

Not a reason for M on their own: several modules touched by the same small edit, a spec that needs a new or changed scenario, a sensitive area (it raises the review, `flow/models.md`), a choice the user settles with one card. Name the M condition that applies when you propose M.

The context alone moves a fix to M only when it is over ~200K and much work is still ahead: every M session loads its own context again, and that costs more than carrying this one through a small fix.

If an S fix grows on the way, stop, say so, write the brief and take the M route.

## OpenSpec

By the state of the spec, not by the size; and the answer does not change the size. No `openspec/` in the project: without, no question.

| The main spec | Route |
|---|---|
| states the right behaviour, the code breaks it | **without**: the spec is already true; a regression test named after the broken scenario |
| states the right behaviour, but no scenario covers this case | **with** if the case is a rule worth stating; **without** if it is a plain coding slip (a null, an off-by-one) |
| is silent, and the fix settles how the system must behave | **with**: an added requirement or scenario |
| states the wrong behaviour, or the fix changes a contract | **with**: a modified requirement |

Behaviour invisible to a spec (performance, a crash in tooling, layout) is usually **without**.

## Model and review

`~/.claude/dpr/shared/flow/models.md`: judged by the difficulty of the fix once the cause is known.
