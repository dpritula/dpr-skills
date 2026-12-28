# Token rules

Shared by the dpr skills (installed at `~/.claude/dpr/shared/token-rules.md`). `/dpr-feature`, `/dpr-fix`, `/dpr-chore`, `/dpr-spike`, `/dpr-explain` and `/dpr-release` follow them; `/dpr-discovery` and `/dpr-bootstrap` copy the list into the project's `CLAUDE.md`, so that every session and subagent of the project has it.

- Read only what the task touches: locate first (`grep -n`, or a search with a limit), then read that range; no whole large files, no second reading of an unchanged one.
- Follow the links in `CLAUDE.md` to the docs the task needs; never load all docs "for context". Archived changes (`openspec/changes/archive/`) only for a rationale found nowhere else, one file by path.
- Send wide sweeps of the code to an Explore subagent.
- Run tests and builds with quiet output and read only the failures; one module's tests while iterating, the full checks at the end.
- In the browser, page text before screenshots.
- One source per fact: link to it, do not retell it.
