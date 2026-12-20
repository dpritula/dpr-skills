# dpr-skills

Claude Code skills that carry a software project from the first idea to delivered features, for a solo developer (or a small team) working with AI agents. The process is spec-driven with tests, runs one phase per session to keep contexts small, and spends tokens deliberately.

## The project flow (`skills/project-flow/`)

| Step | Skill | Status | What it does |
|---|---|---|---|
| 1 | `/dpr-discovery` | new, not yet tried on a real project | Grills the user over a raw idea: domain, demand, product, stack and architecture, NFR, security, costs, the AI-assisted process. Checks realism, gets an independent pros/contras review, then writes `CLAUDE.md`, `docs/discovery.md` and ADRs after an explicit yes. |
| 2 | `/dpr-roadmap` | planned | Plans the project from `docs/discovery.md`. |
| 3 | `/dpr-bootstrap` | planned | `git init`, OpenSpec, skeleton, CI. |
| 4 | `/dpr-feature` | in use | A feature from grilling to pull request: grill → propose → apply with review → finish, one session per phase; a light one-session path for S changes. |
| 4 | `/dpr-bugfix` | planned | The same for bug fixes. |
| 5 | handover | planned | |

## Layout

```
skills/<group>/<name>/  one folder per skill (SKILL.md plus its references, phases, scripts), grouped:
  project-flow/         the project chain above
shared/                rules shared by several skills (e.g. grilling.md: card discipline)
profile.example.md     an example of the user's preferences file
install.ps1            links everything into ~/.claude
```

## Install (Windows)

```powershell
.\install.ps1
```

It creates directory junctions (no admin rights needed):

- `~/.claude/skills/<name>` → `skills/<group>/<name>` for every skill (Claude Code's skills folder is flat, so skill names must be unique across groups; the script stops on a duplicate);
- `~/.claude/dpr/shared` → `shared`.

Edits in this repository take effect at once; re-run the script after adding a skill. Start a new Claude Code session to see a new skill.

Optional: copy `profile.example.md` to `~/.claude/dpr/profile.md` and adjust it. The skills read it to pick their recommended options; a project's own `CLAUDE.md` and ADRs win over it.

## Requirements

- Claude Code, preferably the desktop app: the skills use `AskUserQuestion` cards and start follow-up sessions with `start_session`.
- The OpenSpec CLI for `/dpr-feature`.
- Python 3 for `skills/project-flow/dpr-feature/scripts/token_audit.py`.
