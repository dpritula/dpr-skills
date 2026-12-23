# Handoff to the next phase

Shared by the dpr skills that run one change in several sessions, `/dpr-feature` and `/dpr-fix` (installed at `~/.claude/dpr/shared/handoff.md`). Read it only when a phase ends. The phase file says which phase comes next, what to ask, and its model, effort and permission mode.

1. Ask the user with `AskUserQuestion` whether to start the next phase in a new session (recommended), with the alternative the phase file gives, unless the phase's own last question already got that yes. Do not start it without a yes.
2. If `mcp__ccd_session__start_session` is not loaded, load it with `ToolSearch` (`select:mcp__ccd_session__start_session`, alone in its message).
3. Call `start_session`:
   - `initiation`: `"user_asked"`; `context`: `"fresh"`; `use_worktree`: `false` (same folder and branch: phases run one after another, never at the same time);
   - `title`: `<Phase>: <name>` (the token audit finds the sessions by it); `name`: `<phase>-<name>`, cut to 24 characters;
   - `model`, `effort`, `permission_mode`: as the phase file says. Omitted means inherited;
   - `prompt`: `Phase <phase> of the <skill> flow for change \`<name>\` on branch \`<branch>\`. Read \`<absolute path of the skill>/phases/<phase>.md\` and follow it.` plus the inputs the phase file names, nothing else;
   - `background`: one paragraph: the project, the change and what the earlier phases left on disk (paths). Do not retell the brief or the artifacts.
4. If the app refuses the start because this turn was not started by the user, call it again with `initiation: "own_initiative"` (a card) and tell the user in one line to click it.
5. Tell the user in one line that the phase runs in its own session, with its link. Then stop: this session's work is done. If a note from that session arrives later, answer in one line and make no tool calls.

## Models

- A session cannot start another one above its own model or effort, so sessions only step down. Subagents are not bound by this: a Sonnet session starts Opus subagents where the work needs them.
- Model ids: Opus `claude-opus-5-6`, Sonnet `claude-sonnet-5-6`, Haiku `claude-haiku-5-5`. If the app refuses an id, take the one of the same family from its model list.
