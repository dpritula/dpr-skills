# Plan: the independent critic

Shared by `/dpr-hunch`, `/dpr-idea`, `/dpr-discovery`, `/dpr-prototype`, `/dpr-roadmap` and `/dpr-bootstrap`, and by `/dpr-spike` for a decision that is hard to reverse (installed at `~/.claude/dpr/shared/plan/critic.md`). Your judgment is bent by a long, agreeable dialogue; the critic sees only the result. The skill gives the prompt, the files the critic may read, and what always goes to the user.

## Start

A fresh `Agent`: `subagent_type: "general-purpose"`, `model: "opus"`, `description: "Review: draft"` (`"Review: plan"` in `/dpr-bootstrap`, `"Review: prototype"` in `/dpr-prototype`, `"Review: spike"` in `/dpr-spike`), with the skill's prompt. Fill its placeholders: files by absolute path, `<language>` by the artifact language. Give it nothing else: no conversation, no justification.

## The answer

- **Settle every point.** Fix what you agree with. Where you disagree, keep the critic's point and add your reason; the disagreement goes into the draft's Audit.
- **Questions the session missed:** ask them, or record an assumption.
- **Pros and contras,** where the skill keeps them: 5–10 each, the critic's and your own. Do not soften the contras: moderate, not weak.
- **Show the user** the list of changes and disagreements. A change of a decision they made, or of anything the skill names, goes as a card.
