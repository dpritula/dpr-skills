# Kinds of chore: what to find out, what proves it, where it goes wrong

Read only the section of the kind at hand (`grep -n '^## '`).

## Infrastructure

- **Find out:** how it is set up now and by whom (by hand, a script, code); what the repository says against what really runs; environments and their differences; ports, volumes, networks, users; where secrets come from; backups and the last restore; what monitoring would notice.
- **Proves it:** the service answers from outside as its clients use it; it survives a restart; logs show no new errors; the setup can be repeated from the repository or a runbook.
- **Goes wrong:** the live system has drifted from the repository, and the change overwrites a manual fix; a default opens a port to the world; an unpinned image; no limits on logs or memory. Read `~/.claude/dpr/shared/live.md`.

## CI/CD

- **Find out:** which workflows run on what, their duration and last results (`gh run list`); which checks are required for a merge; secrets and permissions of the jobs; caches; what the local check command covers and CI does not.
- **Proves it:** a real run on the branch is green (it needs a push, so the user's yes: ask for it in the plan); a deliberately broken check turns it red, then is undone; the duration against the baseline.
- **Goes wrong:** a renamed job stays in the required checks and blocks every merge; a skipped or `continue-on-error` job looks green; third-party actions on a moving tag, pin them; wider token permissions than the job needs; a deploy triggered by a test push.

## Dependencies and runtimes

- **Find out:** current against latest version, end of support, the release notes between the two (breaking changes, deprecations, migration guide); who uses the changed API in the code; peer requirements; whether the lock file, CI, containers and docs name the same version.
- **Order:** patches and minors together; each major alone, with its own check and, in a series, its own commit. A database or a runtime is a chore of its own.
- **Proves it:** a clean install from the lock file, the build, the full tests, the app starts and its main path works; no new deprecation warnings; the vulnerability audit is not worse.
- **Goes wrong:** green tests that mock the very library; a changed default without an error; a transitive major hidden in the lock file; a new licence; data written by the new version that the old one cannot read, so the way back is closed.

## Tooling

- **Find out:** what the tool is for here, who runs it (people, hooks, CI, agents), the configuration in force, the current number of findings.
- **Proves it:** the project's one check command works from a clean checkout; the tool catches a deliberate violation; its duration against the baseline.
- **Goes wrong:** a reformat of the whole tree mixed with real edits (separate commit, and other open branches will conflict); rules disabled to get green; a tool that works on one operating system only; two tools for one job.

## Refactoring

- **Find out:** the concrete pain and what will be easier afterwards; who calls the code; what the tests cover; the conventions and ADRs that shape the target; open branches that touch the same files.
- **Safety net first.** Where the tests do not cover the behaviour of the code to be changed, the first step writes tests that record what it does now, odd cases included, and they pass before the change. A bug found on the way is reported and recorded as it is, not fixed: `/dpr-fix`.
- **Steps:** small, each leaving the tests green; moves and renames apart from edits, so the diff stays readable; mechanical edits by the language's tools or a script.
- **Proves it:** the same tests pass, unchanged except for imports and names; public contracts, schemas and stored data are the same; no leftover of the old structure.
- **Goes wrong:** tests rewritten together with the code prove nothing; "while at it" changes; an abstraction for a need that does not exist; a changed log, error or ordering that someone relied on.

## Docs and repository

- **Find out:** who reads it and for what; what the code really does; what else says the same (one source per fact); links into the files to be moved.
- **Proves it:** every command in the changed docs runs, every path and link exists; nothing removed is still referenced (`git grep`); for agent files, a fresh session finds what it needs.
- **Goes wrong:** a doc that retells the code or a spec and goes stale; a deleted file used by a script or CI; `CLAUDE.md` growing with what is needed once a month (link it instead).
