# Phase 4: Finish

Input: the name and the branch (or "no git" and the work folder, or "live only"); the user has accepted the result. Follow `~/.claude/dpr/shared/flow/finish.md` with:

- **Artifacts,** beyond the shared table:

  | Artifact | When |
  |---|---|
  | Runbook in the project's docs (`docs/runbooks/<procedure>.md`, or where the project keeps them) | a procedure that will be repeated: a deploy, a restore, a rotation, an upgrade. When to use it, steps with their checks, the way back; commands as they really ran, from `live-log.md`. A one-off step gets none: the pull request records it |
  | `CLAUDE.md` Commands and Stack, `openspec/config.yaml`, `.env.example` | they name a changed command, version, path or variable |

- **Roadmap:** a chore that is a roadmap phase: its row and card as for a feature. Otherwise only if it changes the scope or the assumptions of a planned phase: propose the edit, make it only on a yes.
- **Commit:** the type and the series by `references/routing.md` → Commits; the body says why in two or three lines.
- **Pull request:** the reason; what changed; what stays the same and how it was checked; how to undo it. If live systems were or will be changed, a section `## Live changes`: done (target, what, check, way back) and still to do after the merge. Never hosts, addresses, account names or secrets in a public repository: name the environment only.
- **After the push,** if "Done when" depends on a CI run: the pull request's own run shows it. Read its result by the app's rules for pull requests and report it; do not call the chore done before it is green.
- **Audit:** `--flow chore`. More to look for:

  | Signal | Effective | Overhead |
  |---|---|---|
  | Plan against apply | the research found what would have broken later | a long research for a change that is easy to undo; docs of a vendor read broadly |
  | Route | one session for a small chore | a session or OpenSpec phases costing more than the work itself |
  | Model of the work | the least model that got it right at the first attempt | Opus on configuration and mechanical edits |

- **Live only:** no commit and no pull request, unless a runbook was written. The report and `live-log.md` in the work folder are the record; offer to put the report where the user wants it.

## Live steps after the merge

If the plan has any, write `rollout.md` in the work folder before closing: the pull request, what must be true before the first step (merged; `main` synced; the deploy finished), the live steps verbatim, the open statements of "Done when" and "Must stay the same", and the paths of the plan and `live-log.md`. Tell the user what to do next, in one line: merge, then `/dpr-chore <name>`. The chore is not done until then; say so in the close.
