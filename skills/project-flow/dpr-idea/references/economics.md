# Economics

Read at step 6, for a commercial project only (or client work whose user asked for it). The verdict rests on the bottom-up funnel; the top-down market size is context only.

## Funnel (the verdict)

For month 12 after launch, three scenarios: pessimistic, realistic, optimistic. One row per channel the founder will really work (step 7), then the total:

| Step | Meaning | Source |
|---|---|---|
| Reach | People from the target segment exposed per month through this channel | `deep-channels` |
| Visit / install | Share who come to the product | benchmark |
| Activation | Share who try it (sign-up, trial, first use) | benchmark |
| Paid | Share who pay | benchmark |
| Price | Monthly price, or one-time price ÷ expected months of use, or ARPU for ads and usage | `deep-money` |
| Churn | Monthly share of payers who leave (subscriptions) | benchmark |

Paying customers accumulate: payers(m) = payers(m−1) × (1 − churn) + new payers(m). A simple month-by-month table (or a short script for it) beats a guess.

**Net per month** = revenue − payment and store fees − running costs (hosting, APIs, tools, at a rough range; discovery refines them) − ad spend, if any.

State:
- net per month at month 12 in each scenario;
- the month the realistic scenario crosses the threshold, or "does not cross within 12 months";
- what must be true for the realistic scenario (the two or three assumptions it hangs on), and which of them the validation test checks.

Rules: every rate comes from a source or is labeled `[estimate]` with its reasoning; a pessimistic scenario where the idea earns close to nothing is normal and must be shown; reach is limited by the founder's hours, so a channel that needs daily posting cannot carry more than the founder's capacity allows.

## Market size (context)

TAM / SAM / SOM from published sources, each with its source and date. SOM is the realistic scenario's yearly revenue, not a percentage of TAM. Say in one line what the market size does and does not tell about this idea.

## Ceiling and base rate

- Revenue of comparable products, where public: a ceiling and a sanity check for the optimistic scenario.
- The base rate: published data on how many products of this kind reach meaningful revenue; if none is found, say that most small software products never reach $500/month and why this one may or may not differ.

## Time to first money

Weeks from the start of work to the first payment: build time from the size and the founder's hours, plus the time the channel needs to produce the first payer. Compare with the founder's horizon.
