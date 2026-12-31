# Plan: ground rules

Shared by the skills that plan a project, `/dpr-hunch`, `/dpr-idea`, `/dpr-discovery`, `/dpr-prototype`, `/dpr-roadmap` and `/dpr-bootstrap` (installed at `~/.claude/dpr/shared/plan/rules.md`). Read before the first step, and again after a compaction. The skill adds its own rules and wins where it says more.

## Ground rules

- **Nothing in the project before the final yes.** Until then you and your subagents write only to the work folder.
- **Work folder:** `~/.claude/dpr/work/<key>/<skill>/`, where `<skill>` is the name of this skill (`dpr-idea`) and `<key>` is the project folder's absolute path with every character other than a letter or digit replaced by `-` (e.g. `C--Projects-Foo`).
- **Languages.** Chat and artifact languages come from the project's `CLAUDE.md` → Conventions, else from the profile, else: chat in the user's language, artifacts in English. `/dpr-hunch` and `/dpr-idea` run from any folder, whose `CLAUDE.md` may be another project's: they take the artifact language from the profile and, without one, ask. Skill references are in English; translate what you show.
- **Profile.** `~/.claude/dpr/profile.md`, if it exists, holds the user's standing preferences. It shapes your recommended options when they fit the project; the alternatives always stay. The project's `CLAUDE.md`, artifacts and ADRs win over it. Where you recommend against it, say why in one line.
- **Cards** follow `~/.claude/dpr/shared/grilling.md`: card format, high / normal / low stakes, checkpoints with the "decided without asking" list, honest recommendations, the rubber-stamp watch.
- **"I don't know"** is never a blocker: record your recommended value as an assumption tagged `[risk]` and go on.
- **References** of the skill are read only at the step that names them.
- Always offer the best option you can see. A question the user can answer with "ok" beats an open one.
- Never start the next skill without the user's yes.

## The draft

The main file of the work folder, `<work folder>/draft.md` (in `/dpr-bootstrap` it is `plan.md`). It is the memory of the session: it survives a compaction and lets the skill resume in a new session.

- Update it after every round. If the conversation was compacted, re-read it before the next question.
- Write it in the artifact language. Every statement in its main part is settled or tagged; the discussion lives in the Audit.
- `[risk]` marks an unconfirmed value the plan or the verdict depends on. Where the artifact has a Risks section, every `[risk]` assumption also stands there.

The Audit has one form; the skill may add sources and sections:

```markdown
## Audit
### Raw input
<the user's original message, verbatim; later raw thoughts, dated>
### Decision trail
- <topic>: asked | user's own | assumption | assumption [risk] | from critic
### Critic review
- <points where the session disagreed with the critic, and why>
```

## Session commands

Name them in the opening message; recognize them in any wording:

- **defaults**: accept the recommended options for the rest of the current block or, if said so, of the whole session; record them as assumptions. High-stakes questions are still asked or confirmed (`grilling.md`).
- **pause**: stop here; the draft keeps everything, and the same skill in the same folder resumes.

## Preflight

1. **Model.** If you are not Opus (or cannot tell the effort and suspect it is low), say in one line why a mistake at this stage is expensive (the skill gives the reason) and suggest Opus at high effort or above. Continue on the user's choice.
2. **Draft.** If the work folder has one, show its state in two lines and ask: continue (recommended) or start over (rename the whole work folder to `<skill>-<date>`, so no old report or questionnaire mixes with the new run).
3. **Read** the profile and `~/.claude/dpr/shared/grilling.md`, then the source material named in the user's input: large files and pages through a subagent's summary.

A new draft starts with the user's input, verbatim, in its Audit.

## Opening message

Text, in the chat language. Besides what the skill lists: comments on the user's input (agree, disagree, improve, with reasons), answers to their questions, and the session commands.

## Rounds

- Do not ask what the input, the artifacts or earlier answers settle: state it as understood and let the user correct it.
- Follow the answers: one often opens new questions. Go deeper where the user is unsure.
- After each round update the draft and post a short summary: decided, assumed, still open.
- At the end of each block: a checkpoint (`grilling.md`).

## Revision mode

For the skills that have one; when it starts, what it reads and what it must not touch is in the skill.

- Say that this is a revision. Find out what changes (from the input, or ask).
- Grill only the delta and what it touches; name the affected items. The draft holds only these.
- The critic runs when the delta is as large as the skill says; otherwise skip it and say so.
