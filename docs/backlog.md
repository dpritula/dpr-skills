# Backlog of the factory

Departures of the skills from [principles.md](principles.md) and planned improvements. P1–P12 are its principles. Delete an item when it is done; git keeps the history.

First audit: 2026-12-27, all skills, shared rules and scripts read; numbers from 14 logged changes of one real project and the insights in its pull requests. No path named by a skill is broken.

## A. Wrong or contradictory now

| # | Finding | Where | Fix | P |
|---|---|---|---|---|
| A1 | Works on Windows only. The installer and two scripts are PowerShell, called as `powershell`; the audit is called as `python`, which many macOS and Linux systems lack. `check_context.sh` puts `\t` in a `sed` replacement, which BSD `sed` is expected to write as the letter `t` (not tried on a Mac) | `install.ps1`, `dpr-bootstrap/scripts/`, `token-audit.md`, `shared/scripts/check_context.sh` | one Python installer and Python versions of both scripts; one way to call Python; tab from `printf` or Python | 12 |
| A2 | Demand departs from the contract. Idea fits commercial projects only: a $500/month threshold and a required money signal, with "hobby" as a workaround. Discovery judges demand for every project and never asks the type. Roadmap adds the M0 gate whenever evidence is missing, a personal project included | `dpr-idea/SKILL.md` steps 1, 2, 5 and 8, `references/demand.md`, `scorecard.md`, `economics.md`; `dpr-discovery/SKILL.md` steps 0.6 and 4, `references/agenda.md` block 1, `critic.md`; `dpr-roadmap/references/planning.md` → Ordering | `shared/demand.md` with the types and the Demand block; all three use it | 2, 3 |
| A3 | Discovery must "never suggest `/dpr-idea` mid-session"; the contract says it offers it when evidence is wanted | `dpr-discovery/SKILL.md` step 0.6 | reword with A2 | 2 |
| A4 | Roadmap calls every phase "one change for `/dpr-feature`". The real plan held a deploy pipeline, backups with monitoring and a restore drill, which are chores | `dpr-roadmap/SKILL.md`, `references/planning.md`, `templates.md` | a Flow column (feature or chore) in the overview; the handoff follows it | 2 |
| A5 | S and M mean different things: days of work in roadmap, lines and kinds of risk in feature, reversibility in chore. A roadmap S with a migration is an M in feature | `planning.md` → Sizes, `dpr-feature/SKILL.md`, both `routing.md` | roadmap gives effort under another name, or one definition in `shared/` | 10 |
| A6 | Bootstrap writes a link to `~/.claude/dpr/shared/git-flow.md` into the project's `CLAUDE.md`, which by discovery's rule must work for anyone who clones the project | `dpr-bootstrap/references/templates.md` → CLAUDE.md edits | write the rule itself in one line | 3, 12 |
| A7 | `In progress` is a roadmap status that `/dpr-feature` checks, but no skill sets it. The real roadmap also needed `Postponed` and `Waits for #N` | `dpr-roadmap/references/templates.md`, `flow/start.md` | set it when the branch is created, or drop it; add the two statuses | 10 |
| A8 | `check_scenarios.sh … tests` finds a scenario's name anywhere in a test file; a project that requires exact titles failed only after the archive, at the cost of an extra fix and two full runs | `shared/scripts/check_scenarios.sh` | match test titles; run the project's own coverage check before the archive | 5 |
| A9 | `profile.example.md` lacks the Environment section of the real profile, though the two must be kept in step | `profile.example.md` | add it in neutral form; let the linter compare headings | 12 |
| A10 | The repository is public and has no licence, so nobody may legally reuse it | `README.md`, no `LICENSE` | the user picks a licence | 12 |

## B. Missing parts of the factory

| # | Finding | Fix | P |
|---|---|---|---|
| B1 | The learning loop is open. Insights name fixes for the skills but stay in the pull requests of another project; none is collected | `flow/finish.md` and `token-audit.md` append to `.dpr/journal.md`; then the skill review, which marks what it has taken | 11 |
| B2 | Quality is not measured: the log holds cost and size only | counters in `token_audit.py --log`, filled by `review.md` and `finish.md`; the skill review compares them by skill version | 7, 11 |
| B3 | No automatic check of the skills | `scripts/lint.py`: paths and anchors, `SKILL.md` size, personal data, repeated paragraphs, the README table, profile headings; run before each commit | 9 |
| B4 | The line stops at the merge into `develop` | a release station: readiness check, release notes, rollout by chore's `live.md`, then live signals (success criterion, errors, costs) into roadmap's revision mode. Decide whether handover is part of it | 3 |
| B5 | No creative station | `/dpr-prototype` by the contract in `principles.md`; then `/dpr-feature` reads its design rules | 6 |
| B6 | After a change nobody names the next one; only bootstrap hands over to a feature | one line in `flow/finish.md` → Close: the next open phase of the roadmap | 4 |

## C. Repetition

| # | Finding | Fix | P |
|---|---|---|---|
| C1 | Idea, discovery, roadmap and bootstrap repeat the same rules in their own words: work folder and `<key>`, the draft as memory, languages, profile, card rules, session commands, "I don't know", the model warning, merging the critic's answer, the final yes, the profile update. The copies already differ: idea has no profile update and does not say what to do with "I don't know" | `shared/plan/` beside `shared/flow/`: `rules.md`, `session.md`, `critic.md`, `confirm.md`; each skill keeps only its own part | 10 |
| C2 | Two templates of the project's `CLAUDE.md` and of an ADR, already different | `shared/templates/`, used by discovery and bootstrap | 10 |
| C3 | Work folders follow three schemes: `~/.claude/dpr-<skill>/<key>/`, `.git/dpr-feature/<name>.md`, `.git/<skill>/<name>/` | `~/.claude/dpr/work/<key>/` for planning and one folder per change under `.git/dpr/` | 10 |
| C4 | The working phase is `phases/fix.md` in fix and `apply.md` elsewhere, with exceptions for it in the handoff and in the audit script | rename to `apply.md` | 10 |
| C5 | Bootstrap has its own group prompt, review and report limit beside `implement.md` and `review.md`, always on Sonnet and `general-purpose` | use `flow/implement.md`, `flow/models.md` and `flow/review.md`; keep only the check lists | 10 |
| C6 | Architecture defaults and edge cases are listed in discovery, bootstrap and feature, architecture also in the profile | one list each in `shared/` | 10 |
| C7 | The chain of skills is copied into four skills, "handover" included | one place, `shared/handoff.md` | 10 |
| C8 | Idea names the author's local sites as fixed sources | move them to the profile's Idea research | 12 |

## D. Cost, with evidence

| # | Finding | Fix | P |
|---|---|---|---|
| D1 | Before any code, M features spent 25–53% of their cost and M fixes 39–70%. The share fell in later versions of the skills, but the changes differ, so this is no proof | in fix, weigh "without OpenSpec" harder when the code is Sonnet work; shorter artifacts in propose; follow the share by version | 7, 8 |
| D2 | A small M fix cost $4.52 for 34 changed lines, 65% of it before the fix | size a fix by its change and risk, not by the need of a spec: allow S with a mini-spec as the default | 8 |
| D3 | Subagents fetched a vendor's whole API page again and again; three pull requests report it, up to 7 fetches in one change | in `grill-session.md` and `implement.md`: fetch once, save to the work folder, search it, pass on the facts found | 7 |
| D4 | Finished subagents resumed after a long wait wrote their context again ($0.32 and $0.40) | in `implement.md`: a late fix goes to a fresh subagent | 7 |
| D5 | A group with the wiring and all end-to-end tests peaked at 151K tokens and cost $1.74, against $0.15–0.82 for most others | in `flow/propose.md`: split wiring from end-to-end tests | 7 |
| D6 | One Opus reviewer read a diff of about 4,000 lines and peaked at 199K | in `review.md`: for a large diff start with the code, then the tests of risky parts | 7 |

## Order

1. **B3, A9**: the linter first, since every later edit is live at once.
2. **A1**: macOS and Linux.
3. **B1, B2**: the journal and the counters, so the later changes can be judged. The skill review follows when a journal has entries.
4. **C1, C2, C7 with A2, A3**: `shared/plan/` and `shared/demand.md` touch the same files; one pass is cheaper than two.
5. **A4–A8, C3–C6, D1–D6** in small changes, grouped by file.
6. **B5**, then **B4**.

A10 is a decision, not work, and can be taken at any time.
