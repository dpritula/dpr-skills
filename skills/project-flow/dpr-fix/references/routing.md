# Size and OpenSpec

Read at step 7, when the cause is known. Judge the fix, not the area it is in or the drama of the symptom.

## Size

| Size | When | Route |
|---|---|---|
| **S** | the cause is clear, the change is local (about one module, a few files), no public contract, schema or architectural rule changes, one obvious way to fix | this session |
| **M** | any of: several modules; a contract, schema or migration changes; concurrency, transactions or caching logic; a data repair; a choice between variants with real consequences; a test harness has to be built for it | new session |
| **L** | the cause is the design itself: boundaries, the data model, an accepted ADR has to change | stopgap here, redesign in `/dpr-feature` |

Between S and M, let the context decide: a long diagnosis (many files and logs read, context well over ~100K) makes a fresh session cheaper and better even for a modest fix. A tiny fix never goes to a new session.

If an S fix grows on the way, stop, say so, write the brief and take the M route.

## OpenSpec

By the state of the spec, not by the size. No `openspec/` in the project: without, no question.

| The main spec | Route |
|---|---|
| states the right behaviour, the code breaks it | **without**: the spec is already true; a regression test named after the broken scenario |
| states the right behaviour, but no scenario covers this case | **with** if the case is a rule worth stating; **without** if it is a plain coding slip (a null, an off-by-one) |
| is silent, and the fix settles how the system must behave | **with**: an added requirement or scenario |
| states the wrong behaviour, or the fix changes a contract | **with**: a modified requirement |

Behaviour invisible to a spec (performance, a crash in tooling, layout) is usually **without**.

## Model and review

`~/.claude/dpr/shared/flow/models.md`: judged by the difficulty of the fix once the cause is known.
