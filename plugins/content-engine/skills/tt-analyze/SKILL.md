---
name: tt-analyze
description: "TikTok performance analysis for Ella Baché Hobart (@ellabachehobart6) using live Metricool data: views, average watch time as a share of length, full-video rate, For You vs Search vs Following traffic, shares, comments, followers gained and lost. Finds which hooks, topics and lengths hold attention and compares with the TikTok baseline. Use for \"how did our TikTok do\", \"TikTok results\", \"TikTok analytics\"."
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

1. Read `references/tt-account-baseline.md` (field IDs, measures, history) and `references/tt-ranking.md`.
2. Never guess a number. If a call fails or a field is empty, say it's unavailable.
3. Australian English, DD/MM/YYYY, no em dashes.
4. Metricool only. The TikTok ads account is out of scope unless the owner agrees to a specific check first.
5. **Content method:** results report into the one four-R scorecard in `backward-design-content` Step 7 (Reach, Reaction, Response, Results, by path: booking path and in-salon path). Map this channel's numbers to the four Rs and say which R moved. Results come from GA4, Google profile calls and Shortcuts booking counts, never takings unless the owner asks. See `${CLAUDE_PLUGIN_ROOT}/skills/content/references/content-method.md`.
6. **Brand voice:** load the `ella-bache-brand-voice` skill (Skill tool) whenever this skill writes, rewrites or judges any wording; it is the salon's only brand voice. Section 3 of `${CLAUDE_PLUGIN_ROOT}/skills/content/references/ella-bache-hobart.md` adds the social-media rules on top (no emoji, no exclamation marks).

# TT Analyze: TikTok performance from Metricool

## Phase 1: Collect (brand ID 7970288)

Run in parallel with `getAnalyticsDataByMetrics`:
1. **Videos:** TKPO02, TKPO03, TKPO05, TKPO06, TKPO07, TKPO08, TKPO09, TKPO10, TKPO11, TKPO13, TKPO14, TKPO15, TKPO22.
2. **Traffic source per video:** TKPO16 (For You), TKPO17 (Following), TKPO18 (Hashtag), TKPO19 (Sound), TKPO20 (Profile), TKPO21 (Search).
3. **Account trend:** TKEV07, TKEV08, TKEV09, TKEV11, TKEV12, TKEV16, TKEV17.
4. **Audience:** TKDC01, TKDC02, TKDG01, TKDG02.

If there are no videos in the period, say so plainly, report followers and profile views, and point to `tt-strategy` and `tt-profile`. Don't stretch a 1-video period into patterns.

Exclude videos under 3 days old from averages, or mark them. TikTok Studio shows more (search terms, retention curve): ask the owner for screenshots if a question needs them.

## Phase 2: Calculate

| Metric | Formula |
|---|---|
| Watch share | average time watched (TKPO15) / duration (TKPO06) x 100 |
| Full video rate | TKPO13 as reported |
| For You share | TKPO16 (as reported, percentage of views) |
| Engagement rate | (likes + comments + shares) / views x 100 |
| Share rate | shares / views x 100 |
| Net followers | TKEV16 minus TKEV17 |

Report medians and averages. Say which engagement formula is used.

## Phase 3: Patterns to test (once there are 6+ videos)

1. Hook type (from the script or caption) vs watch share.
2. Length bands (under 15 s, 15 to 35 s, over 35 s) vs watch share and full video rate.
3. Topic pillar vs views and shares.
4. Original audio vs commercial sound.
5. Search share: which topics get found in search.
6. Videos with For You share near zero: check each against `tt-ranking.md` Section 4.
7. Posting slot vs views in the first 24 hours (to replace the test windows in `tt-account-baseline.md` Section 5).

## Phase 4: Compare

With `tt-account-baseline.md` Sections 4 and 6 (targets and alert thresholds). Add the month's row to the history table in Section 7 (propose the edit; the approver approves file changes to the plugin).

## Phase 5: Report

```
## TikTok Performance Report: [DD/MM/YYYY to DD/MM/YYYY]
Source: Metricool brand 7970288 (TikTok ellabachehobart6), pulled [date]
Videos: [n]   Followers: [n] ([+/- n])
### Key numbers (median, average)
### Best and worst videos (watch share, For You share, why)
### What held attention (patterns)
### Not recommended? (any near-zero For You videos and the likely reason)
### Next 3 actions
```
