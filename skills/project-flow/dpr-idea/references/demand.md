# Pains and demand

Read at step 4 when demand is researched; the research subagents read it too. What the project type asks for: `~/.claude/dpr/shared/demand.md`. The search is for **pains, not ideas**: what people already lose time, money or nerves on, ask for, and cannot get. An idea is an answer to a proven pain.

## Source groups

Every sweep covers all four groups. Pick the named sites that fit the domain and add its specialist forums and marketplaces: a niche professional forum beats a large general one.

| Group | Where | What to look for |
|---|---|---|
| **Paid-product reviews** | G2, Capterra, Trustpilot, App Store, Google Play, Chrome Web Store, Shopify, WordPress, Atlassian and similar marketplaces | 1–3★ reviews by paying users: the same missing function, poor quality, a price jump, abandoned support; "switched from X because", "X alternative" |
| **Wishlists** | Public request boards (Canny, UserVoice, vendor forums and roadmaps), GitHub issues sorted by 👍, "is there an app for", "I wish there was", "looking for a tool that" | Votes and age: a much-voted request open for years, or declined, is a measured, unserved demand |
| **Communities** | Reddit, Hacker News, Indie Hackers, Stack Exchange, professional forums, public Discord and Telegram chats | The same complaint from different people; home-made workarounds (spreadsheets, scripts, templates); long threads with no good answer |
| **Money** | Upwork, Fiverr and other freelance boards; job posts for the manual work; public revenue of small products; business listings (Acquire, Flippa) | Repeated orders for the same task and their price; revenue of clumsy products; what companies pay people to do by hand |

**Local sites** come from the profile's `## Idea research`, handed over in the prompt, plus the domain's own, and every research subagent uses them, not only the local scout; none named: find the ones of the target market by a search.

Search interest (keyword volume and trend for the problem, not for a solution) supports a pain but does not prove one. A shift (regulation, a platform change, a product shut down or repriced) explains why now.

**A project that is not commercial** looks for users, not payers: the Money group is optional, and paid manual work or a paid product counts only as a sign of the need.

**Audience balance.** English-language sources are the main search: mature markets, more data, a habit of paying. Local-language sources get one scout of their own in every sweep. A local pain meets the same demand bar and then competes on equal terms; its smaller market shows in Demand breadth, not in a lower bar.

## What does not count

- Vendor blogs, "top 10 ideas" lists, generated articles, and founders promoting their own product.
- The same post copied to several sites, or several posts by one author: one source.
- "Cool, I would use it": an opinion about an idea is not a pain.
- A complaint already fixed: check the product's current version or changelog.

## Pain score

| Criterion | 1 | 3 | 5 |
|---|---|---|---|
| **Acuteness** | An annoyance | Regular loss of time; workarounds exist | Frequent and costly (money, clients, deadlines, health); people actively search for a way out |
| **Breadth** | A few people | Hundreds of visible people (votes, reviews, comments) or a clear, countable segment | Thousands, or a large segment with the same process |
| **Payment** | Users expect free | They pay for something adjacent, or say they would | They pay now, for a poor product or for manual work |
| **Effort** (instead of Payment when the project is not commercial) | They shrug and move on | They ask for it, or work around it now and then | They keep up a home-made or poor free substitute |
| **Gap** | Solved well by an affordable product | Solutions exist, with a recurring defect or an unserved segment | No fitting solution, or all of them fail at the same point |

Count what is visible and link to it. "Many users complain" without a number or links scores 1.

## Demand bar

A pain **passes** when all four hold:

1. It is seen on **at least 3 independent sources**: different sites and different authors, from at least 2 source groups.
2. At least one is a **money signal**: people pay for a poor alternative, pay for the manual work, or state in their own words that they would pay (the weakest form; mark it "stated"). Not commercial: a **use signal** instead: people keep up a workaround, use a poor free substitute, or vote for the request.
3. It is **fresh**: at least one source from the last 12 months, and nothing shows it was solved since.
4. There is an answer to **"why is it still unsolved?"** that leaves room for this founder. "Nobody thought of it" is not an answer; look for a failed attempt, a segment too small for the big players, a recent change.

Verdicts: **passed**, **short** (say which condition is missing), **refuted** (solved, stale, or nobody pays; not commercial: nobody bothers). A claim that rests on a search snippet, not on the opened page, is marked `[snippet]`; a pain whose every source is a snippet is at most **short**.

## Pain map

One table for the user, sorted by the sum of the four scores, 12–20 rows, duplicates across scouts merged:

| # | Pain (plain words, whose) | Acuteness | Breadth | Payment | Gap | Strongest evidence (number, link) | Sources | Market |

Under it: which pains recur across source groups, which sites could not be read, and which 6–8 you would verify and why.
