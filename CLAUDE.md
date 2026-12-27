# dpr-skills

A software factory: Claude Code skills that take a project from a raw idea to production and back. The project flow is in `skills/project-flow/`; other groups may follow. Overview and install: [README.md](README.md). The repository is public.

## Principles
**Before changing or adding a skill, a shared rule or a script, read [docs/principles.md](docs/principles.md)** and hold the change to it. In short:
- Conflicts are settled in this order: quality → the user's attention → tokens → speed.
- One owner per question; stations are independent and joined only by files.
- The second use of a rule, step, prompt or artifact form moves it to `shared/`.
- A change of a skill names the fact behind it (a journal entry, an audit number, a remark of the user).
- Everything works on Windows, macOS and Linux: no new PowerShell-only or GNU-only scripts.

Known departures and planned work: [docs/backlog.md](docs/backlog.md). Take the item's text from there, delete it when done, add what you find on the way instead of fixing it unasked. A request that contradicts a principle: say so before doing it; a changed principle is edited in `docs/principles.md` first.

## Conventions
- Chat: Russian. Everything in the repository (skills, docs, commit messages): English.
- Commits only on the user's command; Conventional Commits. No pushes without the user's command.
- An edit of `docs/backlog.md` left uncommitted by `/dpr-retro` goes along with the next commit of the branch's work, as a commit of its own, without another question.
- Branches and pull requests follow [shared/git-flow.md](shared/git-flow.md): work in `feat/`, `fix/` or `chore/` branches cut from `develop`; every pull request goes into `develop`. Syncing `main` and `develop` is the user's job.

## Installed copy
Sessions do not read this folder. `install.py` keeps a clone of `develop` in `~/.claude/dpr/repo` and links it into `~/.claude`: every skill as `~/.claude/skills/<name>`, `shared/` as `~/.claude/dpr/shared`, `agents/` as `~/.claude/agents/dpr`.
- Edit only here, never in the copy: the installer stops when it finds edits there.
- **After a merge into `develop`** the user runs `python install.py` (or asks for it); only then do sessions get the change.
- To try a branch before the merge: `python install.py --here` links this folder instead. Then every saved edit and every switch of a branch reaches all sessions at once, other projects included, so do it only on the user's word, keep each skill consistent after each edit, and go back with `python install.py`.

## Layout rules
- One skill per folder: `skills/<group>/<name>/SKILL.md`, its own `references/`, `phases/`, `scripts/`. Skill names are unique across groups (the skills folder is flat); after adding or renaming a skill, re-run `install.py`.
- A rule used by more than one skill lives once in `shared/` and is linked as `~/.claude/dpr/shared/<file>`; skills point to it, never copy it.
- Inside a skill, refer to its own files by relative path (`references/agenda.md`, `phases/apply.md`); to other locations only through the installed paths (`~/.claude/skills/<name>/...`, `~/.claude/dpr/...`).
- The user's preferences live in `~/.claude/dpr/profile.md`, outside the repository; `profile.example.md` is its public example. Keep the two in step when a stable preference changes.

## Writing skills
- `SKILL.md` holds the process; anything needed only at one step goes to a reference file read at that step, so it does not sit in the context all session.
- Imperative, compact, concrete; tables and lists over prose. Recommended options first; questions through `AskUserQuestion` following `shared/grilling.md`.
- Mechanical work goes to deterministic commands and scripts in the skill (`scripts/`), not to generated text.
- No personal data and no project-specific names (paths with user names, e-mails, client or project names): the repository is public. This covers `docs/` too: evidence is cited without naming the project.
- When a skill changes status or a new one appears, update the table in `README.md`.

## Checking a change
**Run `bash shared/scripts/py.sh scripts/lint.py` before every commit**; commit only when it reports no errors. What it checks is in its header. A new entry in `scripts/lint_exceptions.txt` needs the user's yes; a removed repeat takes its entry with it. By hand, check what it cannot see: that the files a skill says to read at a step are the ones it needs there, and that no paragraph is a reworded copy. After a change of a script or of the installer run `bash shared/scripts/py.sh scripts/test_scripts.py`; GitHub Actions runs both on Windows, macOS and Linux. The real test is a run in a fresh session on a real or realistic project; findings come back through the journal (`docs/principles.md` → Journal of findings).

## Token economy
Read only the skill being changed, and only the parts the change touches (`grep -n`, then a range). Do not load other skills "for context".
