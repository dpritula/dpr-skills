# Research tasks

How a task is started, and the common rules to append to every prompt: `~/.claude/dpr/shared/research/subagents.md`. Its placeholders, plus `<evidence>` (absolute path of this skill's `references/evidence.md`), `<context>` (3–6 lines from the draft: the target markets and languages, what is essential in the thought, the user's hard no, the local sites of the profile's `## Idea research`) and the task fields. Append after the common rules:

```
- Free sources only; no Russian search engines or their tools. Do not sign in anywhere.
- <the rules of "Opening pages", word for word>
- Tell apart "searched and found nothing" and "could not look": the second goes under `## Not read` with the reason.
```

## Opening pages

- Fetch a page the ordinary way first. If the site refuses the fetch or returns an empty page and you have the built-in browser, open the page there **once**, as an ordinary visitor, in a tab of your own, and close the tab afterwards.
- A captcha, a check of the visitor, a sign-in wall or a refusal in the browser ends it: the page goes under `## Not read`. No second try, no other address of the same page, no cache or mirror.
- A site the tools say you may not access is closed for good: do not reach it another way.
- Decline optional cookies. Do not submit forms other than a search.

## Channels

Choose by the idea; a channel that cannot tell anything about it is skipped with a reason. How they opened was checked on 2026-12-31 without signing in; when a page behaves differently, believe the page.

| Channel | What it gives | Opens with a fetch | In the browser only | Closed or partial |
|---|---|---|---|---|
| **Search demand** | is there interest, does it grow, seasons, the words people use | suggestions of Google (`suggestqueries.google.com/complete/search?client=firefox&q=`, with `&ds=yt` for YouTube) and Bing (`api.bing.com/osjson.aspx?query=`); page views of Wikipedia articles | Google Trends (answers "too many requests" at times), result pages of Google and Bing with "people also ask" | Bing Webmaster Tools: a free sign-in; not checked what it shows without a site of one's own |
| **Communities** | pains, wishes, workarounds, the language of the audience | Hacker News (`hn.algolia.com/api/v1/search?query=`), public Telegram channels (`t.me/s/<name>`), specialist forums | Stack Exchange, Indie Hackers | Reddit: closed to the tools, ask the user to paste; Discord: only the size of public servers |
| **Stores and reviews** | competitors, their audience, their failures | App Store (also `itunes.apple.com/search?term=&entity=software`), Trustpilot, Product Hunt, AlternativeTo, WordPress plugins, Chrome Web Store, Steam search | Google Play, G2, Steam reviews | Capterra: a check of the visitor |
| **Open source** | the interest of developers, abandoned projects | GitHub (`api.github.com/search/repositories?q=`), issues by 👍, life of the forks | | |
| **Social networks** | living interest, formats that catch | Instagram by tag | YouTube, TikTok by tag | TikTok Creative Center: three top tags; X: a sign-in |
| **Ads** | who pays for this audience and for how long | | the ad libraries of Meta and Google | TikTok ad library: a captcha |
| **Money** | do people pay for this already | price pages, TrustMRR | Upwork, Fiverr, Kickstarter, Indie Hackers | Acquire: no prices without a sign-in |
| **Past attempts** | why it did not work for others | Failory, Killed by Google, old posts of Product Hunt and Hacker News | | |

- Google Keyword Planner is not used: it asks for payment data.
- Google Trends is a relative index, 0 to 100, never a number of searches. No exact volume: write so.
- Numbers of search results are not a measure of anything.

## Scout

Step 3, one subagent; standard search; file `research/scout.md`.

```
Scout this product thought before a deeper study: <the thought in plain words: what, for whom, what the person gets>
Context: <context>
Read <sources> and <evidence> first.
Method: 8–12 short searches and only the pages that matter. Answer: is the subject alive; who does this already, free products included; in which words people speak of it; was it tried and dropped; does any stop factor show.
Report format:
# Scout: <thought>
## Alive?
The strongest signals so far, each with its pillar, number, date and link.
## Who does it already
Up to 8: name, link, free or price, one line on what it does well and where it fails, a sign of its size.
## Words
How the audience names the subject, the problem and the wish; ready queries.
## Stop factors
Each suspected one with its source, or "none seen".
## Openings
2–5 places where people are served badly or not at all, each with what shows it.
## Not read
```

## Aspects

Step 5, one subagent per aspect, in parallel, on the chosen variant; extended search; files `research/deep-<aspect>.md`. Start only those that can change the verdict or the shape of the idea: a free product for fun rarely needs `money` beyond what `competitors` brings.

| Aspect | Channels | Task |
|---|---|---|
| `demand` | search demand, open source | how much interest, for how long, rising or falling, seasons, the words; for the subject and, apart from it, for products like this one |
| `people` | communities, social networks | who they are, what they complain of, ask for, build themselves and come back to; where they gather, how a newcomer reaches them, what the rules there say about it |
| `competitors` | stores and reviews, past attempts | who does it, for whom, at what price, how large and how alive; what users praise and hate; the free ones first; who tried and stopped, and why; the place that stays open |
| `money` | money, ads | who pays now, for what and how much; orders for the manual work; ads that run long; how similar free products earn |

```
Study one side of this product idea. Try to refute it as hard as you try to confirm it.
Idea: <the chosen variant: what, for whom, the hook>
Your aspect: <aspect>: <its task>
Your channels: <channels, with how each opens, from the table>
Queries to start from: <the list of the draft>
Known already: <the path of the scout's report, which you may read; do not repeat it>
Context: <context>
Read <sources> and <evidence> first.
Report format:
# Deep search: <aspect>
## Signals
Table: what people do · number · date · link · pillar (money, need, interest) · about the subject or about a similar product · opened or [snippet].
## Against
What speaks against the idea, with links.
## Findings
The answers to your task, in sections of your choice.
## Not found
What you searched for in channels you could read, and did not find.
## Not read
In your summary name the strongest signal for each pillar you touched, the strongest one against, and what you could not read.
```
