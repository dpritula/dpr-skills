# Grilling: card discipline

Shared by every dpr skill that grills the user (installed at `~/.claude/dpr/shared/grilling.md`). The goal is a grilling that stays thorough while the user's attention goes where it matters: confirmation fatigue turns a grilling into rubber-stamping, and then the model decides alone.

## Cards

- Ask with `AskUserQuestion`: up to 4 questions per round, 2–4 options each. The recommended option first, marked in the chat language (e.g. "(Рекомендую)"); "Other" is added automatically. Each option's description says what it means and its trade-off.
- Each question names its subject: the dialog may hide your text.
- Before each round, write the context the questions need and why you recommend what you recommend.
- Open values (names, numbers, limits) go as text with a proposal: "I suggest X — ok?".

## Fewer, sharper questions

Probe everything the agenda or the change needs; only the channel differs. Sort each open point:

- **High stakes**: hard to reverse, or it materially changes scope, cost, timeline, security or data. A card, its question starting with a marker in the chat language (e.g. "⚠ Важное: "). Before the round, give each option's consequences, not just its label. At most two high-stakes questions per round, never mixed with trivia, so they get full attention.
- **Normal**: the answer depends on the user's context or taste, and a wrong guess costs noticeable rework. A card.
- **Low stakes**: you can decide with confidence, or a wrong guess is cheap to fix later. No card: decide, record it as an assumption, and list it at the next checkpoint.

Before asking, check that the options lead to different outcomes. If every answer leads to the same design, do not ask. Merge related points into one question where one choice settles them.

## Checkpoints

At the end of each block or topic, post the block summary and a numbered list "decided without asking" (the low-stakes assumptions). The user changes any of them by number; silence accepts them. The list stays short: a long one means some of its items were not low stakes.

## Honest recommendations

- When your confidence in the recommended option is low, say so in its description ("low confidence: ..."), so the default is not taken as certain.
- The "defaults" command never settles a high-stakes question silently: list those and ask them, or confirm them in one card.

## Rubber-stamp watch

If the user has taken the recommended option on about eight cards in a row without a comment, put one line before the next high-stakes card: this one is expensive to change, look at it closely. Say it once per streak, without nagging.
