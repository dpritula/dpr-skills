# Flow: research and the grilling session

Shared by `/dpr-feature`, `/dpr-fix` and `/dpr-chore`; `/dpr-spike` uses the research part, `/dpr-discovery` the section on spikes (installed at `~/.claude/dpr/shared/flow/grill-session.md`). Read before the research. What to research and what to probe is in the skill; card rules are in `~/.claude/dpr/shared/grilling.md`.

## Research before asking

Do not ask what the project can answer. Read only the areas the change touches:

- the code, by `grep -n` and range; a wide sweep goes to an Explore subagent, so the file dumps stay out of this conversation;
- the docs `CLAUDE.md` links for these areas, and the accepted ADRs;
- the main specs (`openspec/specs/`) of the area. Not the archived changes: their specs duplicate the main ones. Open one archived `design.md` only when a rationale you need is in no ADR or doc.

**An outside page is fetched once.** Vendor docs, an API reference, a long issue: save it to `pages/<short-name>.md` in the work folder (`curl -sL <url> -o <file>`, the plain-text or Markdown version where the site has one; the URL and the date go in a first line), then search the file with `grep -n` and read ranges. Look into `pages/` before any fetch. No work folder yet: use the scratchpad and move the file once the folder exists. A page `curl` cannot get as text (built by scripts, behind a login) is read once by other means, and the facts taken from it are written to that file. The facts the change relies on go to the brief, each with the file and its anchor as a Context pointer.

**Record precise pointers as you go.** The next phase starts in a new session and reads only what the brief's Context points to, so each source you used goes there in the form `brief.md` gives.

## When only an experiment can answer

A question that decides scope, approach or cost, and that neither the project, nor a primary source, nor the user can answer: offer a spike, with your recommendation, by `AskUserQuestion`: a spike first; go on with an assumption, and what it costs if it proves wrong. Not for what a few minutes of looking settle.

On a spike: write down where this work stands (the brief or the draft), give the user the line to type in a new session, `/dpr-spike <the question>, for <this work>, <path of the brief or draft>`, and stop. Change no files meanwhile: the spike runs in the same folder. When the user is back, read the first screen of its file in `docs/spikes/`, take the answer over and point to the file instead of retelling it.

## Opening message

- your understanding of the request in a few sentences;
- answers to the user's questions and comments on their ideas: agree, disagree, improve, with reasons;
- contradictions: within the input, and against the docs, ADRs, specs, roadmap or code. A conflict with an accepted ADR is named, with a proposal for a new one;
- what is missing, or the agenda of topics when there is more than one round to come.

## Rounds

- Offer likely answers as options, taken from the project and the input, not open questions.
- After each answer update the brief, if the flow keeps one, and post a short summary: decided in this round, still open.
- Follow the answers: one often opens new questions. Go deeper where the user shows uncertainty.
- Ask about everything that materially changes scope, observable behaviour, compatibility, risk or acceptance criteria. Minor details you decide yourself and record as assumptions.
- "I don't know" about a fact is an answer: find it out. About what counts as done it is not: propose variants.
- Input that already settles everything gets no questions: restate it in two lines and go on. Otherwise continue until nothing material is open.
