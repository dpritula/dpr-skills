# Plan: a folder for a new project

Shared by `/dpr-hunch` and `/dpr-idea` (installed at `~/.claude/dpr/shared/plan/project-folder.md`): they run from any folder and leave the first files of a project. Read at the confirmation step.

## Choose

Propose where the future project lives:

- The root and the naming format come from the profile's `## Projects`. Without it, take the parent of the current folder as the root and the dominant naming style of its subfolders, and say so.
- The name is English and says what the product is, so it reads well as a repository name for years: no pun, no codename, no version. One recommended name and 2–3 alternatives.
- The current folder is an option only if it is empty or is already this project. With a paused discovery in it, it is the recommended one: discovery resumes there.
- If the chosen folder exists: with `docs/idea.md` in it, the old files will be renamed to `docs/idea-<date>.md` and `docs/idea-research-<date>.md`; with `CLAUDE.md` or `docs/discovery.md`, warn that it is a project past the idea stage and recommend another name.

**File plan:** the folder, `docs/idea.md`, `docs/idea-research.md`, old files to rename.

**Ask** in one round: the folder (the recommended path first, the alternatives, "Other" for the user's own) and the go-ahead to create the artifacts.

## Write

1. Create the project folder and its `docs/`; rename old idea files there, if any. Nothing else goes into the folder: no `git init`, no `CLAUDE.md`.
2. Write both files in the artifact language, by `~/.claude/dpr/shared/templates/idea.md` and the skill's own template. `docs/idea-research.md` takes the report files verbatim under its Research reports section; build that part by concatenating the files (a shell command), not by retyping them.
3. Follow `~/.claude/dpr/shared/plan/confirm.md` → After writing. The checks: `docs/idea.md` has no feature list, MVP scope or stack; every number has a source or an assumption tag; every link to `docs/idea-research.md` points to an existing heading. For the profile, only preferences such as the projects' root, naming, languages and research sources: facts about the user (capacity, budget, skills, markets) stay in the artifacts.

## Hand over to discovery

Follow `~/.claude/dpr/shared/handoff.md` → The next skill: `/dpr-discovery`, input `docs/idea.md` and, if the test was run, its results as the user gave them, and `cwd` = the project folder. If the app refuses the folder, tell the user to open the project folder in a new session and run `/dpr-discovery` there. Then stop.

**The test needs a screen or a page to show** (a clickable prototype, a landing page): say that `/dpr-prototype` can make it, with `docs/idea.md` as its input; the user starts it in the project folder.
