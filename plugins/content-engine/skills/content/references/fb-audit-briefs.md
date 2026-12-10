# Facebook Audit: dimension briefs for parallel review

Used by `fb-audit`. Each brief is given to one general-purpose agent together with the collected Metricool data and the Page checklist answers. Each agent returns a score (0 to 100) for its dimension, its findings with the data behind each one, and fixes. Agents read `ella-bache-hobart.md`, `fb-ranking.md`, `fb-content-rules.md` and `fb-account-baseline.md` first. Australian English, no em dashes, never guess a number.

## FB-A1 Content quality (weight 20%)
- Share of posts with real written text vs bare photos; median reach for each.
- Topic mix: education, real results, team, offers, community, events. Compare with what worked (`fb-account-baseline.md` Sections 3 to 5).
- Score a sample of 10 recent posts with `fb-scoring-system.md`; report the average and the three weakest.
- Originality: count reposted head-office or third-party material and link-outs to the head-office blog [S13].

## FB-A2 Distribution and engagement (weight 25%)
- Reach trend, reactions, comments, shares, link clicks by month.
- Engagement rate = (reactions + comments + shares) / reach x 100.
- Reels vs photos vs links vs albums: views or reach and interactions for each.
- Posts in the bottom 20% by reach: check each against `fb-ranking.md` Section 6 (bait, clickbait, unrelated caption, repost, photo dump).

## FB-A3 Creative and format (weight 15%)
- Reel specs and length vs route (Metricool 3 to 90 s) [S14]; average watch time per reel.
- Image quality, text on images, faces and consent.
- Cover and profile photo vs `fb-format-specs.md` Section 8.

## FB-A4 Growth and consistency (weight 15%)
- Followers gained and lost by month; net growth.
- Posting rhythm: posts per week, gaps over 14 days, same-day clusters.
- Timing vs Facebook best times (`fb-account-baseline.md` Section 7).

## FB-A5 Community and responsiveness (weight 10%)
- Comments answered (ask the owner or check the posts; Metricool has no reply data).
- Messages: response rate and time from Meta Business Suite if the owner shares them; badge status [S24].
- Recommendations: on or off, count, rating, replies [S20].
- Moderation settings: profanity filter, blocked words [S23].

## FB-A6 Compliance and Page setup (weight 15%)
- Claims breaches in the last 12 months of posts (`fb-content-rules.md` Section 6 lists known ones): count and list with dates.
- Disclosure on any partner or gifted content; branded content tool use [S22].
- Promotions: terms, Meta release, no share or tag entry [S26].
- Page checklist (`fb-page-and-conversion.md` Section 2): each item pass or fail.

## Competitors
Metricool has no Facebook competitors set up (27/11/2026). If the owner adds Escape and White Sage (and confirms their Facebook Pages), add an FB-A7 competitor dimension at 10% and reduce FB-A2 and FB-A1 by 5% each. Until then, competitor research for Facebook is a separate `fb-competitor` run.

## Facebook Health Score

| Dimension | Weight |
|---|---|
| FB-A1 Content quality | 20% |
| FB-A2 Distribution and engagement | 25% |
| FB-A3 Creative and format | 15% |
| FB-A4 Growth and consistency | 15% |
| FB-A5 Community and responsiveness | 10% |
| FB-A6 Compliance and Page setup | 15% |

Bands: 90 to 100 elite; 75 to 89 strong; 60 to 74 average; 40 to 59 underperforming; under 40 critical. If a dimension can't be scored (no data), say so and share its weight across the others in proportion.
