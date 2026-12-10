---
name: fb-analyze
description: "Facebook Page performance analysis for Ella Baché Hobart using live Metricool data: feed posts, reels, followers, page views, city audience, best times. Calculates reach, engagement, shares, link clicks and reel watch time, finds patterns (text vs no text, offers vs education, reels vs photos), and compares with the Facebook baseline. Use for \"how did our Facebook do\", \"Facebook results\", \"FB insights\"."
allowed-tools:
- Read
- Write
- Grep
- Glob
- Bash
- mcp__Metricool_Social_Media_Management__getAnalyticsDataByMetrics
- mcp__Metricool_Social_Media_Management__getAnalyticsAvailableMetrics
- mcp__Metricool_Social_Media_Management__getBestTimeToPostByNetwork
- mcp__Metricool_Social_Media_Management__getBrandSettings
- Skill
---

> Reference files named `references/*.md` live in the main content skill: `${CLAUDE_PLUGIN_ROOT}/skills/content/references/`.

## Before you start

1. Read `references/fb-account-baseline.md` (field IDs, definitions, baseline) and `references/fb-ranking.md`.
2. Never guess a number. If a call fails or a field is empty, report it as unavailable.
3. Australian English, DD/MM/YYYY, no em dashes.
4. Metricool only. The Meta ads account is out of scope unless the owner agrees to a specific check first.
5. **Content method:** results report into the one four-R scorecard in `backward-design-content` Step 7 (Reach, Reaction, Response, Results, by path: booking path and in-salon path). Map this channel's numbers to the four Rs and say which R moved. Results come from GA4, Google profile calls and Shortcuts booking counts, never takings unless the owner asks. See `${CLAUDE_PLUGIN_ROOT}/skills/content/references/content-method.md`.
6. **Brand voice:** load the `ella-bache-brand-voice` skill (Skill tool) whenever this skill writes, rewrites or judges any wording; it is the salon's only brand voice. Section 3 of `${CLAUDE_PLUGIN_ROOT}/skills/content/references/ella-bache-hobart.md` adds the social-media rules on top (no emoji, no exclamation marks).

# FB Analyze: Facebook performance from Metricool

## Phase 1: Collect (brand ID 7970288)

Run in parallel with `getAnalyticsDataByMetrics`:
1. **Feed posts:** FBPO02, FBPO03, FBPO07, FBPO12, FBPO13, FBPO08, FBPO14, FBPO09, FBPO23, FBPO16, FBPO10, FBPO06.
2. **Reels:** FBRE02, FBRE05, FBRE06, FBRE08, FBRE07, FBRE10, FBRE13, FBRE12.
3. **Page trend:** FBEV17, FBEV47, FBEV48, FBEV33, FBEV21, FBEV35, FBEV49, FBEV03, FBEV34.
4. **Audience:** FBDC03, FBDC04.
5. **Best times:** `getBestTimeToPostByNetwork` (facebook, Australia/Hobart, one week).

Known gaps (`fb-account-baseline.md` Section 1): organic/paid split and reel reach return 0 in Metricool; story performance isn't in Metricool; age and gender aren't either. Say so and point to Meta Business Suite (Insights > Content; demographics need 100+ people [S19]).

If fewer than 15 posts fall in the period, widen it (up to 12 months) and say so. Exclude posts under 3 days old from averages, or mark them.

## Phase 2: Calculate

| Metric | Formula |
|---|---|
| Engagement rate (per post) | (reactions + comments + shares) / reach x 100 |
| Share rate | shares / reach x 100 |
| Comment rate | comments / reach x 100 |
| Link click rate (link posts) | link clicks / reach x 100 |
| Reel watch | average time watched (s); as a share of reel length if the length is known |
| Follower change | gained minus lost, by month |

Report medians as well as averages (a few big posts skew this Page). Round to 2 decimal places. Don't mix Metricool's "engagement per 1,000 reached" with this plugin's engagement rate.

## Phase 3: Patterns to test every time

1. Posts with written text vs bare photos (median reach).
2. Offers vs education vs real results vs team vs community questions.
3. Reels vs photos vs albums vs link posts.
4. Day and hour (Hobart time) vs Metricool best times.
5. Same-day clusters vs spread-out posts.
6. Any post with very low reach in its first 48 hours: check it against `fb-ranking.md` Section 6 (bait wording, clickbait, repost, unrelated caption).
7. Boosted or not: Metricool spend (FBPO24) may miss Ads Manager boosts; ask the owner before treating a big post as organic.

## Phase 4: Compare with the baseline

Use `fb-account-baseline.md` Sections 2 and 8. Flag anything more than 20% below baseline, and any alert threshold hit.

## Phase 5: Check

- [ ] Every number traces to a Metricool response (date range stated)
- [ ] Unavailable fields named, not filled
- [ ] Young posts excluded or marked
- [ ] At least one action per pattern

## Phase 6: Report

```
## Facebook Performance Report: [DD/MM/YYYY to DD/MM/YYYY]
Source: Metricool brand 7970288, pulled [date]
Posts: [n feed] + [n reels]   Followers: [n] ([+/- n])

### Key numbers (median and average, vs baseline)
### Best and worst posts (with why)
### Format and topic breakdown
### Timing
### Patterns found, with one action each
### Warnings (alerts hit)
### Not available from Metricool (and where to find it)
```

For a single post: skip account-level sections; give that post's numbers vs the Page's medians.
