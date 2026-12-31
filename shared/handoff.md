# Handoff to a new session

Shared by every dpr skill that starts a session (installed at `~/.claude/dpr/shared/handoff.md`): the one place that says how. Read it only when a phase or a skill ends, or for its section on the roadmap. The skills name only what comes next and the inputs of its prompt.

**Before any handoff: is everything on disk?** The new session knows only its prompt and the files. Whatever it needs and only this conversation holds (a late decision, a deviation, a declined step, a result the user reported) goes into the file it will read: the brief, the plan, the artifacts. Enough to work without guessing or repeating, and no more: point to a source instead of retelling it. The prompt names each input file by its path; a file with an `## Audit` is read up to that line.

## The next phase of the same change

For `/dpr-feature`, `/dpr-fix`, `/dpr-chore` and `/dpr-bootstrap`.

1. Ask the user with `AskUserQuestion` whether to start the next phase in a new session (recommended), or not yet, unless the phase's own last question already got that yes. Do not start it without a yes.
2. If `mcp__ccd_session__start_session` is not loaded, load it with `ToolSearch` (`select:mcp__ccd_session__start_session`, alone in its message).
3. Call `start_session`:
   - `initiation`: `"user_asked"`; `context`: `"fresh"`; `use_worktree`: `false` (same folder and branch: phases run one after another, never at the same time);
   - `title`: by `~/.claude/dpr/shared/session-names.md`; `name`: `<phase>-<name>`, cut to 24 characters;
   - `model`, `effort`, `permission_mode`: by the table below. Omitted means inherited;
   - `prompt`: `Phase <phase> of the <skill> flow for change \`<name>\` on branch \`<branch>\`. Read \`<absolute path of the skill>/phases/<phase>.md\` and follow it.` (without git: "no git, work folder `<path>`" instead of the branch) plus the inputs the skill names, then the detach line: `First load mcp__ccd_session_mgmt__detach_session with ToolSearch and call it with session_id "self"; if it is refused, go on.`, nothing else. Detached, the new session no longer wakes this finished one with a note after each of its turns, which cost about 14% of a feature;
   - `background`: one paragraph: the project, the change and what the earlier phases left on disk (paths). Do not retell the brief or the artifacts.
4. If the app refuses the start because this turn was not started by the user, call it again with `initiation: "own_initiative"` (a card) and tell the user in one line to click it.
5. Tell the user in one line that the phase runs in its own session, with its link. Then stop: this session's work is done. If a note from that session still arrives, answer in one line and make no tool calls.

| Next phase | `model` and `effort` | `permission_mode` |
|---|---|---|
| Propose | inherited | inherited |
| Apply | `/dpr-feature`, `/dpr-bootstrap`, and any change with more than two task groups: Sonnet as a conductor, `"high"`. Otherwise what the brief's header line says. Neither above this session's | `"acceptEdits"`, or inherited if yours is stricter |

## The next phase of a roadmap

For whoever picks a phase of a `/dpr-roadmap` roadmap or names the next one. Read only the overview table; open a card only where a rule below needs it.

**Which phase.** The first row, in the order of rows, that can start:

- its status is empty, or `Waits for #N` and #N is finished;
- every phase in Depends is finished. Finished: `Done`; `Merged into #N` once #N is; `Dropped`, but then name it, the phase may have lost its base.

`In progress`, `Postponed`, `Done`, `Dropped` and `Merged` are never next. None can start: say what holds the first open one back, or that the plan is finished. A phase the user names that is postponed or waits: say so and ask before starting it.

**Which skill.** The Skill column: `feature` → `/dpr-feature <name>`, `chore` → `/dpr-chore <name>`, `bootstrap` → `/dpr-bootstrap`, `spike` → `/dpr-spike <name>`.

**A roadmap of an older version** is read as it is and not rewritten:

- No Skill column: phase 0 is `bootstrap`; for another phase take the skill from its card: only an answer to a question → `spike`; the product behaves as before (deployment, backups, a restore drill, CI, dependencies, refactoring) → `chore`; anything else → `feature`. Name the skill and the reason in one line, so the user can correct it.
- A Size column holds effort, not the size of the change: S a day or less, M 2–5 days, L up to 10. The skill sizes the change itself.
- No cards or no Depends column (a roadmap not made by `/dpr-roadmap`): the skill comes from the text of the row, the dependencies are those its text names, the order is that of the tables.
- A header that says a spike is done by hand: `/dpr-spike` does it.
- Statuses written by hand are read by their meaning ("on hold" is `Postponed`).

## The next skill

When a skill is over and the next one of the chain follows (`/dpr-hunch` or `/dpr-idea`, optional → `/dpr-discovery` → `/dpr-prototype`, optional → `/dpr-roadmap` → `/dpr-bootstrap` → `/dpr-feature`, `/dpr-fix`, `/dpr-chore`, `/dpr-spike`). The same steps 1–5, with these differences:

- With a roadmap, the skill after `/dpr-bootstrap` or `/dpr-roadmap` is the one of the next phase (above).
- The question: start `/<next skill>` in a new session (recommended), or "later, myself".
- **Never from a weaker model.** These skills begin with a grilling on the strongest model, and a session cannot start one above its own. If this session is not on it, start nothing: give the user the line to type in a new session.
- `title`: `/dpr-discovery`: `Discovery: <idea>`; `/dpr-prototype`: `Prototype: <project>`; `/dpr-roadmap`: `Roadmap: <project>`; the others by `session-names.md` (`bootstrap: Plan`; `<change>: Feature`, `<change>: Chore` or `<change>: Spike` with the change's name from the roadmap). No `name`, `model`, `effort` or `permission_mode`.
- `prompt`: `/<next skill>` followed by one line naming its inputs, then the detach line.
- `background`: one paragraph: the project and the paths this skill left. No retelling.

## Models

- A session cannot start another one above its own model or effort, so sessions only step down. Subagents are not bound by this: a Sonnet session starts Opus subagents where the work needs them.
- Model ids: Opus `claude-opus-5-6`, Sonnet `claude-sonnet-5-6`, Haiku `claude-haiku-5-5`. If the app refuses an id, take the one of the same family from its model list.
