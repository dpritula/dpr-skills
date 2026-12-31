# Principles of the factory

The one source for what this project is and how its skills are written. Read it before changing or adding a skill, a shared rule or a script. Known departures from it are in [backlog.md](backlog.md).

## What it is

A software factory: a set of skills that takes a project from a raw idea, the user's or the AI's, to production and back. Each station removes its own share of uncertainty and leaves an artifact the next one can work from without guessing. After the release, signals from the live product return to the roadmap and are judged against the project's own success criterion.

It is built for its author's daily work and kept clean and clear enough for others to use.

## When principles conflict

**Quality of the product → the user's attention → tokens → speed.** A saving that costs evidence, tests or checks is not a saving. A question that spares tokens but wastes the user's attention is not one either.

## Principles

1. **Clarity first.** Grill until nothing material is open, before anything is specified or built. Ask only when the answers lead to different outcomes; decide the rest and list it.
2. **One owner per question.** Each question of the project belongs to one station. The others take its answer from the artifact and never redo the work.
3. **Stations are independent.** Any station can be the first. What the artifacts do not hold, it asks the user. Stations are joined only by files.
4. **The user decides.** Every stop asks for a real decision, not a formal "ok". Commits, pushes and changes of live systems need an explicit yes.
5. **Evidence over plausibility.** A claim has a source or is labelled an assumption. Work is reviewed by someone who did not do it and sees only the result.
6. **Simple, not primitive.** Proven practice, technical and creative; current versions and facts from the primary source. Deferred complexity is recorded with the trigger that brings it back. In creative work: several different directions first, then a choice, then polish.
7. **Tokens go to thinking and checking.** Save on reading, retelling and ceremony. Cost is measured, not guessed.
8. **Ceremony by size and risk.** Small, safe changes take a light path; the full flow is for work that needs it.
9. **Programs do mechanical work.** What a script or a CLI can do exactly is not generated as text.
10. **One way to do one thing.** The second use of a rule, a step, a card, a prompt or an artifact form moves it to `shared/`. Names of skills, phases, files and sessions follow one scheme.
11. **The factory learns from its runs.** Findings go to a journal, a review looks for repeats, and a change of a skill names the fact behind it. The next real run shows whether it helped.
12. **Clean and portable.** Windows, macOS and Linux. No personal data and no project names; preferences live in the profile.

## Method

How the principles are carried out in every flow:

- **Spec-driven, with tests.** Requirements live in specs; every scenario has a test; tests ship with the change.
- **One phase per session.** Files on disk carry everything between phases; a new session gets a pointer, not a retelling. A short closing phase stays in the session of the work it closes.
- **One source per fact.** Specs hold requirements, ADRs hold decisions, docs explain and link.
- **The least model that gets it right**, by the difficulty of the piece of work; strong models for grilling and review.
- **Measured.** Every change logs its cost and quality counters: review findings, remarks at the user's check, questions that surfaced after the grilling, later fixes of the same feature. A cheaper version of a skill counts as better only if these do not get worse.

## Stations

| Station | The question it owns |
|---|---|
| `/dpr-hunch` (optional) | Is there anything in this one thought, and what is its strongest form? |
| `/dpr-idea` (optional) | What is worth building, because people need it and, for a commercial project, pay enough for it? |
| `/dpr-discovery` | What do we build, under which constraints, and what do we assume? |
| `/dpr-prototype` (optional) | How does it look, read and feel? |
| `/dpr-roadmap` | In which order and in which pieces? |
| `/dpr-bootstrap` | What does the project stand on? |
| `/dpr-spike` (when needed) | What is the answer to this one question, and what proves it? |
| `/dpr-feature`, `/dpr-fix`, `/dpr-chore` | How does one change get done right? |
| `/dpr-explain` (at any point) | How is the project built, and why that way? |
| `/dpr-release` | Is this version ready, how does it reach its users, and is it healthy there? |
| `/dpr-retro` | What must change in the factory itself, and did the last change help? |

Outside the factory: the cost of labour, merging pull requests, and syncing `main` and `develop`. `/dpr-release` prepares a release; the user merges it.

## Contracts

### Project type and demand

The first station that runs asks for the project type and records it; later ones read it. `/dpr-hunch` only guesses it at the start and settles it after the research, which may change it. The type sets a default, which the user can change:

| Type | Demand by default |
|---|---|
| Commercial | a verdict and a validation test, always |
| Client work | taken from the client's words and labelled so; ask whether a check is wanted |
| Non-commercial, public | ask whether to look for the audience; no economics |
| Internal, personal, learning | only "how will we know it worked?"; a check on request |

One **Demand** block, of the same form everywhere, joins the stations: type, for whom, the assumption, evidence and its strength, the test and its threshold.

- **Hunch** looks for evidence that one given thought has money, a need or an interest behind it. Starting it is the yes to the search. No economics.
- **Idea** looks for evidence in outside sources: pains, market or audience, competitors, economics.
- **Discovery** records the assumption the project stands on, the cheapest test and its threshold. It takes the block from `docs/idea.md` when that exists, whichever station wrote it, otherwise fills it from the user's words. It does no market research; if evidence is wanted, it offers `/dpr-idea` for a commercial project and `/dpr-hunch` for the others. Evidence that was already searched for is not searched for again.
- **Roadmap** puts the test into the plan. It does not judge demand.

All other stations are agnostic to the type.

### Hunch and idea

Both may run before discovery and leave the same `docs/idea.md`, which names its author. A project rarely needs both.

| | `/dpr-hunch` | `/dpr-idea` |
|---|---|---|
| Starts from | one thought, always | an idea, a domain or nothing |
| Bar | one proven pillar of three: money, need, interest | a pain that passes a strict bar; for a commercial project also an income threshold |
| Money | what similar products charge, in words | economics in three scenarios |
| Ends with | take, not proven or reject | the best of several candidates, with go-to-market |

Hunch develops and judges the thought it is given and never looks for another one from scratch. An idea that lives on people's interest, not on a pain, belongs there. When the money pillar is proven and the user wants the income worked out, the brief goes on to idea, which checks it against its own bar.

### Prototype

Runs between discovery and roadmap, or right after idea. Discovery owns platforms, scenarios and constraints; the prototype owns look, wording and tone; the product's name is the user's. It takes over a design made elsewhere. It leaves design rules that features follow, in `docs/design.md`, and throwaway prototypes; a project without that file has nothing to follow, and nobody asks for it. Once a screen is built, the code holds the exact values and the file the rules. Its code never goes into the product, and requirements it puts in question go back to discovery's revision mode.

### Spike

Runs at any point, for the roadmap, for work that waits, or for the user. It owns the answer to one question and its evidence, in `docs/spikes/`. It never changes product code, requirements or the plan: a "no" holds back the roadmap phases that rested on it, and `/dpr-roadmap` replans. For work that waits, that work takes the decision and writes the ADR.

### Explain

Runs at any point, on any project. Its page is derived and stays out of git: the facts live in the code, the specs and the ADRs, and where these disagree the page follows the code. It changes nothing: disagreements and bugs it meets go to a list for `/dpr-chore`, `/dpr-fix` or the user. The page serves a handover as it is; the change of owner (accounts, keys, payments) is nobody's yet.

### Release

Runs after merged changes, the first time as soon as there is somewhere to release to. It owns the readiness, the rollout, the rollback and the record of a version; `docs/release.md` says how this project is released, `docs/releases.md` what was released and how it went. The core is the same for every project; what differs by the way of delivery is an adapter, written only when a real project needs it.

It builds and repairs nothing: missing infrastructure goes to `/dpr-chore`, a fault to `/dpr-fix`, an urgent one in a `hotfix/` branch. It reads the signals of the live product and names what they say about the plan; `/dpr-roadmap` changes the plan. Checks of the live product are started by the user until it is known which signals are worth a schedule.

### Journal of findings

`.dpr/journal.md` in the folder of the project being worked on, kept out of git. Each flow appends what it learned about the skills themselves: the user's remarks at once, the rest at its finish. The user hands the journals to `/dpr-retro`, which takes only the entries it has not seen, looks for repeats across projects and proposes changes with their evidence. It never edits a skill: what the user accepts goes to the [backlog](backlog.md), each with its own measure of success, and later reviews say whether it was met. The decisions stay in `~/.claude/dpr/retro.jsonl`, outside the repository.

## Changing a skill

1. Name the fact behind the change: a journal entry, an audit number, a user's remark.
2. Check that the question has one owner and the mechanism does not exist in `shared/` already.
3. Keep every skill consistent in every commit: once merged into `develop`, it reaches all sessions with the next run of `install.py`.
4. Run the linter, `bash shared/scripts/py.sh scripts/lint.py`, before every commit.
5. The next real run confirms the change or refutes it.
