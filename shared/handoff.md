# Handoff to a new session

Shared by every dpr skill that starts a session (installed at `~/.claude/dpr/shared/handoff.md`): the one place that says how. Read it only when a phase or a skill ends. The skills name only what comes next and the inputs of its prompt.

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
| Apply (`fix` in `/dpr-fix`) | `/dpr-feature`, `/dpr-bootstrap`, and any change with more than two task groups: Sonnet as a conductor, `"high"`. Otherwise what the brief's header line says. Neither above this session's | `"acceptEdits"`, or inherited if yours is stricter |

## The next skill

When a skill is over and the next one of the chain follows (`/dpr-idea`, optional → `/dpr-discovery` → `/dpr-roadmap` → `/dpr-bootstrap` → `/dpr-feature`, `/dpr-fix`, `/dpr-chore`). The same steps 1–5, with these differences:

- The question: start `/<next skill>` in a new session (recommended), or "later, myself".
- **Never from a weaker model.** These skills begin with a grilling on the strongest model, and a session cannot start one above its own. If this session is not on it, start nothing: give the user the line to type in a new session.
- `title`: `/dpr-discovery`: `Discovery: <idea>`; `/dpr-roadmap`: `Roadmap: <project>`; the others by `session-names.md` (`bootstrap: Plan`; `<change>: Feature` with the change's name from the roadmap). No `name`, `model`, `effort` or `permission_mode`.
- `prompt`: `/<next skill>` followed by one line naming its inputs, then the detach line.
- `background`: one paragraph: the project and the paths this skill left. No retelling.

## Models

- A session cannot start another one above its own model or effort, so sessions only step down. Subagents are not bound by this: a Sonnet session starts Opus subagents where the work needs them.
- Model ids: Opus `claude-opus-5-6`, Sonnet `claude-sonnet-5-6`, Haiku `claude-haiku-5-5`. If the app refuses an id, take the one of the same family from its model list.
