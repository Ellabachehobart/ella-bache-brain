---
name: li-analyze
description: "LinkedIn Page performance analysis for Ella Baché Hobart using live Metricool data: followers toward 150, impressions, reactions, comments, reposts, clicks, button clicks, video views and follower industries and functions. Finds which readers, formats and topics work and compares with the LinkedIn baseline. Use for \"how did our LinkedIn do\", \"LinkedIn results\", \"LinkedIn analytics\"."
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

> Reference files named `references/*.md` live in the main content skill: `${CLAUDE_PLUGIN_ROOT}/skills/content/references/`. Scripts live in `${CLAUDE_PLUGIN_ROOT}/skills/content/scripts/`.

## Before you start

1. Read `references/li-account-baseline.md` and `references/li-ranking.md`.
2. Never guess a number; empty fields are "unavailable".
3. Australian English, DD/MM/YYYY, no em dashes.
4. Metricool covers the Page only. For the owner's or Katie's personal posts, ask for LinkedIn's post analytics screenshots.
5. **Content method:** results report into the one four-R scorecard in `backward-design-content` Step 7 (Reach, Reaction, Response, Results, by path: booking path and in-salon path). Map this channel's numbers to the four Rs and say which R moved. Results come from GA4, Google profile calls and Shortcuts booking counts, never takings unless the owner asks. See `${CLAUDE_PLUGIN_ROOT}/skills/content/references/content-method.md`.
6. **Brand voice:** load the `ella-bache-brand-voice` skill (Skill tool) whenever this skill writes, rewrites or judges any wording; it is the salon's only brand voice. Section 3 of `${CLAUDE_PLUGIN_ROOT}/skills/content/references/ella-bache-hobart.md` adds the social-media rules on top (no emoji, no exclamation marks).

# LI Analyze

## Phase 1: Collect (brand ID 7970288)

1. **Posts:** LIPO02, LIPO04, LIPO08, LIPO19, LIPO12, LIPO13, LIPO10, LIPO18, LIPO09, LIPO16, LIPO14.
2. **Page trend:** LIEV01, LIEV08, LIEV22, LIEV27, LIEV28, LIEV19, LIEV29, LIEV30, LIEV31.
3. **Audience:** LIDA01/02 area, LIDI01/02 industry, LIDF01/02 function, LIDS01/02 seniority, LIDZ01/02 company size.

If there are no posts, say so; report followers and page impressions; point to `li-strategy` and `li-page`.

## Phase 2: Calculate

| Metric | Formula |
|---|---|
| Engagement rate | (reactions + comments + shares) / impressions x 100 |
| Comment rate | comments / impressions x 100 |
| Click rate | clicks / impressions x 100 |
| Follower progress | followers / 150 |

Medians and averages; say which formula.

## Phase 3: Patterns (once there are 4+ posts)

1. Reader (employers, owners, therapists, partners) vs impressions and comments.
2. Format: text, image, collage, document, video.
3. Posts with a strong real detail vs generic ones (score them with `li-scoring-system.md`).
4. Day and time vs the test windows (`li-account-baseline.md` Section 5).
5. Who follows: area and industry (are they Hobart employers?).

## Phase 4: Compare and report

Against `li-account-baseline.md` Sections 4 and 6. Propose the month's history row.

```
## LinkedIn Performance Report: [dates]
Source: Metricool brand 7970288 (LinkedIn Page), pulled [date]
Posts: [n]   Followers: [n] / 150
### Key numbers  ### Best and worst posts  ### What worked  ### Who follows  ### Next 3 actions
```
