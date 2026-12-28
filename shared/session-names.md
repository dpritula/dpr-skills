# Session names

Shared by every dpr skill that takes one change through a flow (installed at `~/.claude/dpr/shared/session-names.md`). Every session of a change is titled `<name>: <Label>`, the change's kebab-case name first (`report-export: Propose`), so its sessions read as one set in the sidebar and the token audit finds them.

| Session | Label |
|---|---|
| The first one, which the user started | the flow: `Feature` (`/dpr-feature`), `Fix` (`/dpr-fix`), `Chore` (`/dpr-chore`), `Spike` (`/dpr-spike`), `Explain` (`/dpr-explain`), `Release` (`/dpr-release`, whose change name is `release-<version>`), `Plan` (`/dpr-bootstrap`, whose change name is `bootstrap`); a new skill adds its own row here |
| One that writes the OpenSpec artifacts | `Propose` |
| One that does the work, in any flow | `Apply` |
| One that applies live steps after the merge (`/dpr-chore`, `/dpr-release`) | `Rollout` |
| One that ends the observation of a release (`/dpr-release`) | `Close` |

- **First session:** rename it as soon as the change's name is settled, and again if the name changes: load `mcp__ccd_session_mgmt__set_session_title` with `ToolSearch` and call it with `session_id` `"self"`. If the tool is missing or refuses, go on without a word.
- **Later sessions** get their title when they are started (`handoff.md`); a session the user starts for a later phase (a rollout, a resumed bootstrap) is renamed like a first session, with that phase's label.
