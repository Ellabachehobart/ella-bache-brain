---
name: ig-analyze
description: "Instagram performance analysis for @ellabachehobart using live Metricool data (posts, Reels, Stories, followers, audience). Calculates reach, saves, shares, watch time and engagement, finds patterns, and compares against the salon's account baseline. Use for \"how did this post do\", monthly results and performance questions. "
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
- mcp__Meta_management__ads_get_ig_accounts
- mcp__Meta_management__ads_get_ig_media
- Skill
---

> Reference files named `references/*.md` live in the main content skill: `${CLAUDE_PLUGIN_ROOT}/skills/content/references/`.

## Before you start

1. Read `references/ella-bache-hobart.md` (brand voice, services, team, claims and disclosure rules, Australian calendar, approval rules).
2. Load the `skin-care-expert` skill (Skill tool) for every skin, ingredient, Ella Baché product or treatment fact.
3. Load the `ella-bache-brand-voice` skill (Skill tool) and apply it: it is the salon's brand voice. Section 3 of `ella-bache-hobart.md` adds the social-media rules that sit on top of it (no emoji, no exclamation marks).
4. Never invent prices, stock, product features, results or reviews: write `[TO CONFIRM]`.
5. Australian English, DD/MM/YYYY dates, Hobart times, southern-hemisphere seasons, no em dashes.
6. **Content method:** results report into the one four-R scorecard in `backward-design-content` Step 7 (Reach, Reaction, Response, Results, by path: booking path and in-salon path). Map this channel's numbers to the four Rs and say which R moved. Results come from GA4, Google profile calls and Shortcuts booking counts, never takings unless the owner asks. See `${CLAUDE_PLUGIN_ROOT}/skills/content/references/content-method.md`.


# IG Analyze -- API-driven Instagram performance analysis

**Key references:**
- `references/account-baseline.md` -- current benchmarks, follower count, historical averages
- `references/scoring-system.md` -- metric definitions, scoring thresholds, weighted formulas

**CRITICAL RULE:** This skill MUST use live Metricool data. Never guess, estimate, or fabricate metrics. If an API call fails, report the failure. Do not fill in placeholder numbers.

---

## Phase 1: Data Collection

Pull live data from Metricool (brand ID 7970288, handle `ellabachehobart`) with `getAnalyticsDataByMetrics`; field IDs are listed in Section 1 of `references/account-baseline.md`. Run independent calls in parallel.

1. **Account trend:** IGEV01 (followers), IGEV43/IGEV44 (gained/lost), IGEV06 (reach), IGEV05 (views), IGEV37 (posts + reels), IGEV16 (stories), IGEV42 (accounts engaged) for the period.
2. **Feed posts:** IGPO02, IGPO03, IGPO06, IGPO07, IGPO14 (reach), IGPO28 (views), IGPO13, IGPO08, IGPO15 (saves), IGPO27 (shares), IGPO29 (follows).
3. **Reels:** IGRE02, IGRE03, IGRE06, IGRE11 (reach), IGRE23 (views), IGRE10, IGRE07, IGRE12 (saves), IGRE21 (shares), IGRE24 (avg watch time), IGRE28 (3-second view rate).
4. **Stories:** IGST02, IGST03, IGST10 (reach), IGST11 (replies), IGST08 (exits).
5. **Audience:** IGAG01 to IGAG03 (age, gender), IGDC01 to IGDC02 (city); best times with `getBestTimeToPostByNetwork` (instagram, Australia/Hobart).

If fewer than 20 posts fall in the period, widen it (up to 12 months) and say so. The Meta connector (`ads_get_ig_accounts`, `ads_get_ig_media`) can list media if Metricool is unavailable. Never estimate a missing figure: report it as unavailable. Metricool's follower history starts 09/10/2026.

## Phase 2: Metric Calculation

Calculate the following metrics from the collected data:

### Per-Post Metrics
| Metric | Formula |
|--------|---------|
| Engagement Rate | (likes + comments + saves + shares) / reach * 100 |
| Save Rate | saves / reach * 100 |
| DM-Send Rate | shares / reach * 100 |
| Completion Rate (Reels) | average watch time / duration * 100 |
| Reach-to-Follower Ratio | reach / follower_count * 100 |

### Account-Level Metrics
| Metric | Formula |
|--------|---------|
| Average Engagement Rate | mean of per-post engagement rates |
| Save Rate Trend | save rate comparison: last 7 posts vs prior 7 |
| Reach Growth | (current period reach - prior period reach) / prior * 100 |
| Content Mix | % reels vs % carousels vs % single images |

Round all percentages to 2 decimal places.

## Phase 3: Pattern Detection

Analyze the calculated metrics to identify patterns:

1. **Best performers:** Top 3 posts by engagement rate. Note format, hook category, posting day/time.
2. **Worst performers:** Bottom 3 posts. Note format, hook category, posting day/time.
3. **Format comparison:** Average engagement rate per format (reel, carousel, image).
4. **Hook category analysis:** If hook-library.md categories are identifiable in captions, group performance by category.
5. **Posting time analysis:** Group by day of week and hour. Identify best and worst windows.
6. **Save rate leaders:** Top 3 posts by save rate (these indicate high-value content).

## Phase 4: Benchmark Comparison

Load `references/account-baseline.md` and compare current metrics:

| Metric | Baseline | Current | Delta | Status |
|--------|----------|---------|-------|--------|
| Engagement Rate | X% | Y% | +/-Z% | Above/Below |
| Save Rate | X% | Y% | +/-Z% | Above/Below |
| Reach-to-Follower | X% | Y% | +/-Z% | Above/Below |
| Reel Completion | X% | Y% | +/-Z% | Above/Below |

Flag any metric that is more than 20% below baseline as a warning.

## Phase 5: Quality Check

Before delivering the report, verify:

- [ ] All metrics are based on actual API data (no estimates)
- [ ] Per-post and account-level metrics are both included
- [ ] At least one actionable insight per pattern detected
- [ ] Benchmark comparison uses current account-baseline.md values
- [ ] Numbers are internally consistent (engagement rate matches component metrics)

## Phase 6: Report Output

Deliver as a structured Markdown report:

```
## Instagram Performance Report

**Period:** [date range]
**Posts analyzed:** [count]
**Follower count:** [current]

### Key Metrics (Account Average)
| Metric | Value | vs Baseline |
|--------|-------|-------------|
| Engagement Rate | X% | +/-Y% |
| Save Rate | X% | +/-Y% |
| Reach-to-Follower | X% | +/-Y% |

### Top Performers
1. [Post description] -- [engagement rate] -- [why it worked]
2. ...
3. ...

### Format Breakdown
| Format | Avg Engagement | Avg Save Rate | Count |
|--------|---------------|---------------|-------|

### Patterns Detected
- [pattern 1 with actionable recommendation]
- [pattern 2 with actionable recommendation]

### Warnings
- [any metric >20% below baseline]

### Recommendations
1. [specific, actionable recommendation]
2. [specific, actionable recommendation]
3. [specific, actionable recommendation]
```

If the user requests a specific post analysis (single post), skip account-level metrics and deliver only per-post analysis with benchmark comparison.
