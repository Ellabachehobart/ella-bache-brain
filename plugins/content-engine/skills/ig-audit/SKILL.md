---
name: ig-audit
description: "Full Instagram audit for @ellabachehobart. Pulls live Metricool data, analyses content, engagement, creative, growth, competitors and compliance (Australian rules), and delivers an IG Health Score (0 to 100) with a prioritised action plan. Compare against the 26/10/2026 baseline (score 37). "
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


# IG Audit -- Full Instagram content audit with parallel agent delegation

**Key references:**
- `references/scoring-system.md` -- metric definitions, scoring thresholds
- `references/account-baseline.md` -- current benchmarks, historical averages
- `references/format-specs.md` -- format requirements, dimension specs

---

## Phase 1: Data Collection

Pull live data from Metricool (brand ID 7970288, handle `ellabachehobart`) with `getAnalyticsDataByMetrics`; field IDs are listed in Section 1 of `references/account-baseline.md`. Run independent calls in parallel.

1. **Account trend:** IGEV01 (followers), IGEV43/IGEV44 (gained/lost), IGEV06 (reach), IGEV05 (views), IGEV37 (posts + reels), IGEV16 (stories), IGEV42 (accounts engaged) for the period.
2. **Feed posts:** IGPO02, IGPO03, IGPO06, IGPO07, IGPO14 (reach), IGPO28 (views), IGPO13, IGPO08, IGPO15 (saves), IGPO27 (shares), IGPO29 (follows).
3. **Reels:** IGRE02, IGRE03, IGRE06, IGRE11 (reach), IGRE23 (views), IGRE10, IGRE07, IGRE12 (saves), IGRE21 (shares), IGRE24 (avg watch time), IGRE28 (3-second view rate).
4. **Stories:** IGST02, IGST03, IGST10 (reach), IGST11 (replies), IGST08 (exits).
5. **Audience:** IGAG01 to IGAG03 (age, gender), IGDC01 to IGDC02 (city); best times with `getBestTimeToPostByNetwork` (instagram, Australia/Hobart).

If fewer than 20 posts fall in the period, widen it (up to 12 months) and say so. The Meta connector (`ads_get_ig_accounts`, `ads_get_ig_media`) can list media if Metricool is unavailable. Never estimate a missing figure: report it as unavailable. Metricool's follower history starts 09/10/2026.

**CRITICAL:** All analysis must be based on actual data. If a call fails, report the failure and reduce scope. Never fabricate data.

## Phase 2: Agent Delegation

Spawn **6 analysis agents in parallel**, each focused on a specific audit dimension. Each agent receives the collected data and its specific analysis brief.

### Agent 1: Content Analysis (ig-content)
- Content pillar distribution (what topics are covered, frequency)
- Caption quality (length, hook presence, CTA inclusion)
- Content type mix (educational, entertaining, promotional, personal)
- Topic gaps and oversaturation

### Agent 2: Engagement Analysis (ig-engagement)
- Engagement rate by format, topic, and posting time
- Save rate and share rate trends
- Comment sentiment overview (positive, neutral, negative, questions)
- DM generation potential (share rate as proxy)

### Agent 3: Creative Analysis (ig-creative)
- Visual consistency (brand colors, fonts, style)
- Cover/thumbnail quality assessment
- Video production quality indicators (completion rate as proxy)
- Hook effectiveness by category

### Agent 4: Growth Analysis (ig-growth)
- Follower growth rate and trajectory
- Reach-to-follower ratio trend
- Viral content identification (reach >> follower count)
- Audience growth sources (if available from insights)

### Agent 5: Competitor Benchmark (ig-competitor)
- Use Metricool competitor data (Escape is tracked) and web research; ask the user for White Sage's correct handle
- If no competitor figures can be sourced, mark Competitive Position "not scored" and spread its 10% weight across the other dimensions
- Compare key metrics against account-baseline.md benchmarks
- Identify format or content gaps vs industry standards
- Note any emerging trends the account is missing

### Agent 6: Compliance Check (ig-compliance)
- Paid, gifted and partner disclosure under Australian rules (affiliate-compliance.md)
- Claims compliance: no cure, treat, clear, fix or guaranteed; consent for clients and staff shown
- Content rule violations (check against content-rules.md)
- Posting frequency consistency
- Bio optimization status

Each agent writes its findings to a temporary file. Collect all results before proceeding.

## Phase 3: Result Aggregation

Collect outputs from all 6 agents and merge into a unified dataset:

1. Read all agent output files.
2. Identify conflicting assessments between agents and resolve.
3. Rank findings by impact (high, medium, low).
4. Group related findings across agents into themes.

## Phase 4: IG Health Score

Calculate the IG Health Score (0-100) using weighted dimensions:

| Dimension | Weight | Score Range | Source Agent |
|-----------|--------|-------------|-------------|
| Content Quality | 20% | 0-100 | ig-content |
| Engagement Performance | 25% | 0-100 | ig-engagement |
| Creative Quality | 15% | 0-100 | ig-creative |
| Growth Trajectory | 20% | 0-100 | ig-growth |
| Competitive Position | 10% | 0-100 | ig-competitor |
| Compliance | 10% | 0-100 | ig-compliance |

### Scoring Guide
- **90-100:** Elite. Top 5% of accounts in this niche.
- **75-89:** Strong. Performing above average with clear strengths.
- **60-74:** Average. Solid foundation but significant optimization potential.
- **40-59:** Underperforming. Multiple areas need immediate attention.
- **0-39:** Critical. Fundamental strategy overhaul required.

Calculate each dimension score based on the agent findings, then compute the weighted total.

## Phase 5: Prioritized Action Plan

Create a prioritized list of improvements:

### Immediate (This Week)
- Max 3 high-impact, low-effort actions
- Each must reference a specific finding from the audit

### Short-Term (Next 30 Days)
- 3-5 strategic changes
- Include expected impact on specific metrics

### Long-Term (60-90 Days)
- 2-3 structural improvements
- May require new content types, tools, or workflows

## Phase 6: Quality Check

Before delivering the report, verify:

- [ ] All 6 agent dimensions are represented in the final report
- [ ] IG Health Score is calculated correctly (weights sum to 100%)
- [ ] Every recommendation is tied to a specific data point
- [ ] No fabricated data (all numbers trace back to API responses)
- [ ] Action plan items are specific and actionable (not vague advice)
- [ ] Report is readable without prior context

## Phase 7: Delivery

Output as a comprehensive Markdown report:

```
## Instagram Audit Report

**Account:** [handle]
**Period:** [date range]
**Posts Analyzed:** [count]
**IG Health Score:** [XX / 100] -- [rating label]

### Score Breakdown
| Dimension | Score | Status |
|-----------|-------|--------|
| Content Quality | XX | [label] |
| Engagement | XX | [label] |
| Creative | XX | [label] |
| Growth | XX | [label] |
| Competitive Position | XX | [label] |
| Compliance | XX | [label] |

### Key Findings
1. [finding with data]
2. [finding with data]
3. [finding with data]

### Strengths
- [strength 1]
- [strength 2]

### Critical Issues
- [issue 1 with impact]
- [issue 2 with impact]

### Action Plan

#### Immediate (This Week)
1. [action] -- Expected impact: [metric improvement]

#### Short-Term (30 Days)
1. [action] -- Expected impact: [metric improvement]

#### Long-Term (60-90 Days)
1. [action] -- Expected impact: [metric improvement]
```

Save the report to the location specified by the user, or to `/tmp/ig-audit-report.md` by default.
