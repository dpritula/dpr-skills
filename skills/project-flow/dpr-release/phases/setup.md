# Setup

The result is `docs/release.md`, from which a session that knows nothing else can release a version, and a list of what is missing. Setup changes no live system and builds nothing.

## 1. Collect, then ask

Read what is already decided: the ADRs on hosting and delivery, the reliability, security and cost parts of `docs/discovery.md` (by heading), the pipeline files, the compose or platform files, `docs/runbooks/`, the project type. These decisions are not opened again; one that cannot work is named, and goes to `/dpr-discovery` in revision mode.

**No way of delivery decided at all:** that is a question for `/dpr-discovery`, or `/dpr-spike` if it needs proof. Say so and stop.

Then the eight questions. They are the same for every way of delivery; the answers are the adapter:

1. What is the artifact, and where is it kept?
2. How is it delivered, what starts that, and how long does it take?
3. Where do settings and secrets come from? Names and places only.
4. How do data migrations run, and when?
5. How does one see which version runs, and that it is alive?
6. Can it be rolled back, how, how fast? If not, what takes the place of a rollback?
7. Is there an outside review (a store), and how long does it take?
8. Which signals are there after the release?

| Way of delivery | Read |
|---|---|
| A server with containers | `../references/container-server.md` |
| Anything else (a cloud platform, a static site, a store, a package, an extension) | no ready answers yet: take them from the official docs, with links, and mark in `docs/release.md` what no release has proven yet |

Look at a live system only by `~/.claude/dpr/shared/live.md`.

## 2. Grill

By `~/.claude/dpr/shared/grilling.md`, only what the files left open. The defaults, which are decided without asking unless something speaks against them:

- **What starts a deploy: a tag after the merge.** The merge alone releases nothing, and the artifact can be checked between the build and production. A platform that deploys on the merge is accepted, and written down as such.
- **The version:** SemVer for packages, APIs and store apps, whose number tells others something; `YYYY.M.N` for services, `N` counting the releases of the month. Both stay valid where a manifest wants SemVer.
- **A checking environment** is mandatory with money, other people's data or migrations. The same artifact run locally with test accounts is one; a copy of the server is not required.
- **Light or full gates:** light only when there is no money, no other people's data and no migration, as a rule a static site or a personal tool.

High stakes, asked with their consequences:

- **The window and the thresholds.** Propose numbers by what the project can lose: about an hour for a personal tool, a day for a public one, two or three days with payments. A threshold is something one can read ("the health check fails twice in a row", "more than N errors an hour", "a payment without its result"), and it says when to roll back, before anyone is under pressure. For a store: when to halt a staged release.
- **At least one signal must reach the user by itself** (an outside health check, an alert). Without one nobody watches the window: it is missing infrastructure, or an accepted risk with the hours at which the user looks.

## 3. The rehearsal of the way back

A rollback that never ran is a hope. Before the first release: in the checking environment, install a version, then the next one, then go back, and run the main scenario. There is no way back (a store, a published package): write what takes its place (halt the staged release, a fast new version, a feature switched off on the server, a deprecated version) and try the part that can be tried.

Not possible yet: it stays an open gate, not a line in the file that claims it was done.

## 4. Write

The branch `chore/release-setup` by `~/.claude/dpr/shared/git-flow.md` → Starting work; name the session `release-setup: Release`. Write `docs/release.md` by `../references/templates.md`. A procedure that has a runbook is linked, not copied. Add one line to the Docs section of `CLAUDE.md`, if there is one.

Then the test of the file: a fresh `Agent` (`subagent_type: "general-purpose"`, `model: "opus"`, `description: "Review: release"`) gets only the path of `docs/release.md` and this prompt:

> You are to release the next version of this project with nothing but this file and the repository. Change nothing and touch no live system. List, most serious first and at most eight: every place where you would have to guess or ask; every step without a check you could carry out; every way back that would not work, and why; every threshold that cannot be read. For each, what is missing in one line. No praise.

Correct what proves right.

## 5. What is missing

One list, each line with the gate it holds open and its command, `/dpr-chore <name>` as a rule: the pipeline, a backup and its restore, the outside health check, the checking environment. With a roadmap: say which phase covers each line already; for the others suggest `/dpr-roadmap` in revision mode. Never edit the plan here.

Finish by `flow/finish.md` without its step 2: `docs(release): how the project is released`, pull request into `develop`, `--flow release --size S`.
