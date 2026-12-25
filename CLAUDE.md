# dpr-skills

Claude Code skills for running a software project with AI agents: the project flow (`skills/project-flow/`) and, later, other groups. Overview and install: [README.md](README.md). To be published on GitHub.

## Conventions
- Chat: Russian. Everything in the repository (skills, docs, commit messages): English.
- Commits only on the user's command; Conventional Commits. No pushes without the user's command.
- Branches and pull requests follow [shared/git-flow.md](shared/git-flow.md): work in `feat/`, `fix/` or `chore/` branches cut from `develop`; every pull request goes into `develop`. Syncing `main` and `develop` is the user's job.

## Edits are live
`install.ps1` links every skill into `~/.claude/skills/<name>`, `shared/` into `~/.claude/dpr/shared` and `agents/` into `~/.claude/agents/dpr` (directory junctions). A saved edit changes the skill for every Claude Code session at once, including sessions running a flow in other projects. Keep a skill consistent after each edit; do not leave it half-changed.

## Layout rules
- One skill per folder: `skills/<group>/<name>/SKILL.md`, its own `references/`, `phases/`, `scripts/`. Skill names are unique across groups (the skills folder is flat); after adding or renaming a skill, re-run `.\install.ps1`.
- A rule used by more than one skill lives once in `shared/` and is linked as `~/.claude/dpr/shared/<file>`; skills point to it, never copy it.
- Inside a skill, refer to its own files by relative path (`references/agenda.md`, `phases/apply.md`); to other locations only through the installed paths (`~/.claude/skills/<name>/...`, `~/.claude/dpr/...`).
- The user's preferences live in `~/.claude/dpr/profile.md`, outside the repository; `profile.example.md` is its public example. Keep the two in step when a stable preference changes.

## Writing skills
- `SKILL.md` holds the process; anything needed only at one step goes to a reference file read at that step, so it does not sit in the context all session.
- Imperative, compact, concrete; tables and lists over prose. Recommended options first; questions through `AskUserQuestion` following `shared/grilling.md`.
- Mechanical work goes to deterministic commands and scripts in the skill (`scripts/`), not to generated text.
- No personal data and no project-specific names (paths with user names, e-mails, client or project names): the repository will be public.
- When a skill changes status or a new one appears, update the table in `README.md`.

## Checking a change
There are no automated tests. After changing a skill: check that every path it names exists (relative and installed), and that the files it says to read at a step are the ones it needs there. The real test is a run in a fresh session on a real or realistic project; findings come back here.

## Token economy
Read only the skill being changed, and only the parts the change touches (`grep -n`, then a range). Do not load other skills "for context".
