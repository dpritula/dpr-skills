# Research: sources

Shared by `/dpr-hunch` and `/dpr-idea` and read by their research subagents (installed at `~/.claude/dpr/shared/research/sources.md`): where people show what they need, and what does not count as evidence. The skill says how much evidence is enough.

## Source groups

Pick the named sites that fit the domain and add its specialist forums and marketplaces: a niche professional forum beats a large general one.

| Group | Where | What to look for |
|---|---|---|
| **Paid-product reviews** | G2, Capterra, Trustpilot, App Store, Google Play, Chrome Web Store, Shopify, WordPress, Atlassian and similar marketplaces | 1–3★ reviews by paying users: the same missing function, poor quality, a price jump, abandoned support; "switched from X because", "X alternative" |
| **Wishlists** | Public request boards (Canny, UserVoice, vendor forums and roadmaps), GitHub issues sorted by 👍, "is there an app for", "I wish there was", "looking for a tool that" | Votes and age: a much-voted request open for years, or declined, is a measured, unserved demand |
| **Communities** | Reddit, Hacker News, Indie Hackers, Stack Exchange, professional forums, public Discord and Telegram chats | The same complaint from different people; home-made workarounds (spreadsheets, scripts, templates); long threads with no good answer |
| **Money** | Upwork, Fiverr and other freelance boards; job posts for the manual work; public revenue of small products; business listings (Acquire, Flippa) | Repeated orders for the same task and their price; revenue of clumsy products; what companies pay people to do by hand |

**Local sites** come from the profile's `## Idea research`, handed over in the prompt, plus the domain's own, and every research subagent uses them, not only a local scout; none named: find the ones of the target market by a search.

## What does not count

- Vendor blogs, "top 10 ideas" lists, generated articles, and founders promoting their own product.
- The same post copied to several sites, or several posts by one author: one source.
- "Cool, I would use it": an opinion about an idea is not a pain and not an interest.
- A complaint already fixed: check the product's current version or changelog.
