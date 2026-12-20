# Research subagents

Every research task goes to the `Agent` tool with `subagent_type: "general-purpose"` and `model: "sonnet"`. Independent tasks start in one message, so they run in parallel. Each subagent writes its full report to a file under `~/.claude/dpr-idea/<key>/research/` and returns only a short summary; the files later become the Research reports of `docs/idea-research.md`.

Fill the placeholders: `<file>` (absolute path of the report file), `<language>` (artifact language), `<date>` (today), `<founder>` (3–6 lines from the draft: markets, languages, payment rails, capacity and allowed sizes, hard no), and the task fields.

## Common rules (append to every prompt)

```
Rules:
- Web search mode: <standard | extended>. Prefer primary sources: vendor pricing pages, store listings, public revenue posts, job boards, the communities themselves. Fetch a page only when a search snippet is not enough.
- Every fact gets a source URL and the date you read it (<date>). A number you could not find is written as an estimate with its reasoning and the tag [estimate]. Never invent a figure, a company or a quote.
- Write the full report to <file> in <language>, in the format below. Keep it under about 120 lines.
- Return to me only: the file path, then a summary of at most 20 lines with the key facts and numbers, and your confidence (high / medium / low) with one line of why.
- Read no local files except the ones named here. Do not write any other file.
```

## Signal sweep

Step 4, one per chosen domain or segment; standard search; file `research/sweep-<slug>.md`.

```
Find demand signals for software products in: <domain or segment>.
The founder: <founder>
Look for: people paying for clumsy tools (low-star reviews of paid products), people paying for repeated manual work (freelance posts), proven products missing in another market, language, niche or platform, repeated complaints and workarounds in communities, recent shifts (regulation, platform changes, new APIs). Skip ideas that break the founder's hard no or need a license.
Report format:
# Signal sweep: <domain>
## Signals
For each of 8–12 signals: ### <short name> — what people do or say, who they are, how many (if visible), what they pay now, source links.
## Patterns
3–5 lines: problems that recur across signals.
## Gaps
Up to 5 product ideas the signals suggest, one line each, with the signal numbers they rest on.
```

## Shortlist card

Step 5.2, one per shortlisted idea; standard search; file `research/short-<slug>.md`.

```
Research this product idea for a quick go / no-go comparison.
Idea: <plain description: what, for whom, the pain, the money model, the platform>
The founder: <founder>
Report format:
# Shortlist card: <idea>
## Demand evidence
The strongest 3–5 signals that people need and pay for this, with links.
## Competitors
Up to 6: name, link, price, what users praise and hate (from reviews), rough traction if public (reviews count, installs, stated revenue).
## Money
Typical prices in this niche; who pays (user, business, advertiser); a payment rail that works for the founder's markets and its fees.
## Reach
Where these customers gather (named communities, directories, marketplaces, search terms) and how a newcomer gets in front of them.
## Risks
Legal or platform risks, dominant free alternatives, seasonality.
## Scorecard input
One line per criterion: Demand signal, Willingness to pay, Reach, Competition and room, Time to first money, Payment feasibility, Defensibility, Regulatory and platform risk — each with a 1–5 suggestion and its reason.
```

## Deep dive

Step 6: four subagents in parallel on the chosen idea; extended search; files `research/deep-<aspect>.md`. Each gets the idea's plain description, `<founder>`, and the positioning settled so far.

| Aspect | Task |
|---|---|
| `competitors` | Every relevant competitor and substitute (including spreadsheets, agencies, doing nothing): name, link, positioning, prices and plans, platform, traction signals (reviews, installs, public revenue, team size), what users praise and hate with quotes under 15 words and links, last update date. Where the gap is. Which competitor is dangerous and why. |
| `demand` | All demand evidence: paying users of analogues, review volume, freelance demand, community size and activity, search volume for the problem terms (with the tool and its date), growth or decline. Market size from published sources for TAM/SAM context, each figure with its source. Revenue of comparable indie or small products where public (founder posts, open dashboards, acquisition listings). Base rates where published. |
| `channels` | Where the customers are and how to reach them: named communities with size and rules on self-promotion, directories and marketplaces, SEO terms and their difficulty, content formats that work in the niche, partnerships, launch platforms, paid ads costs if published (CPC ranges with sources). Conversion benchmarks relevant to this model (visitor to trial, trial to paid, install to paid, churn), each with a source. |
| `money` | Pricing of the niche and a recommended price range with reasons; the payment path for the founder's markets: rails available, merchant of record options, store and marketplace fees, payout constraints, taxes the rail handles, all with current pricing pages. Regulatory and platform risks (store rules, API terms, data rules in the target markets). |

Report format for each: `# Deep dive: <aspect>` then sections of your choice, a `## Sources` list at the end, and a `## For the economics` section with the numbers the funnel needs (audience sizes, conversion rates, prices, fees, churn) as ranges with sources.
