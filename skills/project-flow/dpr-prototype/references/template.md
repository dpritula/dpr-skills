# Template of docs/design.md

Read at step 2 for the draft, and again at step 9 if the conversation was compacted. About 150 lines or less, a page on the light path: features read it by section, so the headings stay as they are and each section stands alone. Rules, not reasons at length. A section that does not apply is left out.

- A colour stands once, in the Colours table; everything else uses its name. The script reads that table and the Pairs table: keep their columns. One theme: one value column.
- Every pair that really meets on a screen is in Pairs. Kind: `text` (4.5:1), `large` (at least 24 px, or 18.66 px bold; 3:1), `ui` (borders of fields, icons, focus; 3:1).

```markdown
# Design: <product>

<date> · Made by /dpr-prototype · Example screens: `docs/prototype/` (a snapshot; where it differs, this file is right)

**Where the values live.** The first change that builds a screen moves the values below into the product's theme file and replaces them here with a link to it. From then on the code holds the values, this file the names, the rules and the reasons. A change that departs from a rule changes the rule here, in the same pull request.

## Question and answer
<what the prototype had to clear up> → <the answer, and what showed it>

## Character
<2–4 lines: what it is like, for whom, in what situation; what it must never feel like>

## Voice
- <a checkable rule: how the user is addressed, length, what an error says>

| We say | We do not say |
|---|---|

- Terms: <the word used for a thing in the interface>, never <its synonyms>

## Colours
| Name | Light | Dark | Use |
|---|---|---|---|
| text | #1a1a1a | #f2f2f2 | body text |

### Pairs
| Foreground | Background | Kind |
|---|---|---|
| text | surface | text |

## Type and space
- Fonts: <family, fallback, licence> · Sizes: <the scale> · Weights: <..>
- Spacing: <the scale> · Radius: <..> · Widths and breakpoints: <..>

## Layout
- <what comes first on a screen; one primary action; what happens on a narrow screen>

## Components
| Component | When, and when not | States |
|---|---|---|
| Primary button | the one main action of a screen | default, hover, focus, disabled, busy |

## States of a screen
- Empty: <..> · Loading: <..> · Error: <..> · No access: <..> · Long content: <..>

## Accessibility
- WCAG AA; <what this product adds: target size, keyboard order, movement, screen reader texts>

## Pictures
- <style, what never appears; prompts for an outside generator>

## Questions for discovery
- <the question; what the prototype assumed meanwhile; where it shows>

## Rejected directions
- <name>: <the idea in a few words>. Why not: <reason>
```
