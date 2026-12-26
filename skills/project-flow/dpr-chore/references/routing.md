# Size, OpenSpec, live order, commits

Read at step 6, when the current state is known.

## Size

| Size | When | Route |
|---|---|---|
| **S** | one obvious way, a few steps, each easy to undo; no data at risk; at most a couple of live steps without downtime | this session |
| **M** | any of: many files or modules; a major version of a runtime, a framework or a database; several environments; downtime; a data migration; an irreversible step; a choice with real consequences | new session |
| **L** | several results that could land one by one, or a transition longer than one pull request | split into S and M chores |

Between S and M, let the context decide: after a long research (context well over ~100K) a fresh session is cheaper and better even for a modest chore. A tiny chore never goes to a new session.

If an S chore grows on the way, stop, say so, write the brief and take the M route.

## OpenSpec

Without, by default: the product behaves as before, and Done when lives in the brief. No `openspec/` in the project: no question.

**With,** when the chore makes a statement of a main spec untrue, or introduces a requirement that later work must keep and a check can prove (a limit, retention, availability, an environment the product must support). Search `openspec/specs/` for the names and values the chore changes; recommend, and let the user confirm. A refactoring that needs a changed spec is not a refactoring.

## When the live steps run

By how a change reaches the live system:

| The live system gets the change | Live steps run | Why |
|---|---|---|
| from the repository (CI/CD, a pull on the server, an image built by the pipeline) | after the merge: phase 5 | before it, unmerged code would run there |
| by hand (ssh, a console, repository settings) and the repository only records it | before the commit: phase 3 | the pull request then holds a configuration that is proven |
| both | each step by its own row | |

- A local or a throwaway test environment is not bound by this: use it in phase 3 to prove the change first, whenever there is one.
- A system that is fed from `main` gets the change only after the user has synced `main`: say so in the plan.
- A step that must come before the merge or the deploy breaks (a new secret, a new service, a widened permission) runs in phase 3 even if the rest waits.

## Commits

One commit by default. A series when steps may have to be reverted one by one or a reviewer needs them apart: major upgrades, a move of files before edits in them, a mechanical rewrite beside manual changes. The checks pass after each commit of a series.

Type: `ci` for pipelines, `build` for dependencies and build tools, `refactor`, `docs`, `test`; otherwise `chore`. The project's own convention wins.
