# Directions

Read at step 4.

## What makes directions different

Take each idea from a different source, so that they cannot be one screen in three colours:

- **what comes first:** the one number, the next action, the whole picture, the conversation;
- **a model from life:** a form at a counter, a cockpit, a notebook, a map, a shop window, a letter;
- **density:** everything at once for a daily expert, or one thing at a time for a rare guest;
- **the relation:** a tool that keeps silent, an assistant that explains, a companion with a character;
- **the material:** type alone, pictures, data, a strong shape, movement.

Test: describe two ideas without naming colours or fonts. If the descriptions could be swapped, they are one idea.

## Signs of a template

A design with several of these was not decided, it was defaulted to. Each may stay only with a reason from the project:

- a violet or blue gradient, glowing blobs, glass panels;
- a centred headline with two buttons, then three cards with icons;
- everything in rounded cards with the same shadow, cards in cards;
- emoji as icons; a small coloured label above every heading;
- one neutral sans-serif in one weight for everything;
- every block of the same size and weight, so nothing comes first;
- texts that fit any product: "Welcome back", "Unlock your potential", "Something went wrong".

## Prompt of a version

`Agent`, `subagent_type: "general-purpose"`, `model: "opus"`, `description: "Direction: <name>"`. One per idea, started together. Give it nothing about the other ideas.

> Build one screen of a product as a prototype: a single HTML file `<work folder>/screens/<direction>.html`. Write no other file, start no subagents.
>
> The product, its users and their situation: <3–5 lines>. The question this prototype must answer: <question>. The idea of this version: <the idea, what is noticed first, whom it suits, what it risks>. Its voice: <a line>. Fixed: <brand, fonts, platform, themes, sizes>. To avoid: <the user's anti-examples with their reasons>, and the signs of a template listed in `<absolute path of this file>`, section Signs of a template.
>
> The content of the screen: <the texts and data of step 3>. Keep the facts and the data; word the texts in the voice of this version. No filler, no invented features.
>
> Carry the idea through: layout, hierarchy, type and wording all follow from it. No network: styles inside the file, system fonts, pictures as SVG or labelled placeholders. Contrast at least 4.5:1 for text and 3:1 for large text and controls, a visible focus, real buttons and links, targets of at least 24 by 24 px. It must work at <widths>. Do not polish: no animation, no other screens or states.
>
> Report in at most 8 lines: how the idea shows in the screen, the colours and fonts used, what you had to assume.
