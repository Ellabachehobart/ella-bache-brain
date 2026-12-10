---
name: tt-audit
description: "Full TikTok audit for Ella Baché Hobart: Metricool data plus a profile and setup checklist, reviewed across six dimensions (hooks and watch-through, distribution, content and originality, profile and setup, community and consistency, compliance) by parallel agents, giving a TikTok Health Score (0 to 100) and an action plan. With fewer than 6 videos it runs a setup audit. Use for \"TikTok audit\", \"audit our TikTok\", \"TikTok health check\"."
allowed-tools:
- Read
- Write
- Grep
- Glob
- Bash
- Agent
- mcp__Metricool_Social_Media_Management__getAnalyticsDataByMetrics
- mcp__Metricool_Social_Media_Management__getAnalyticsAvailableMetrics
- mcp__Metricool_Social_Media_Management__getBestTimeToPostByNetwork
- mcp__Metricool_Social_Media_Management__getBrandSettings
- Skill
---

> Reference files named `references/*.md` live in the main content skill: `${CLAUDE_PLUGIN_ROOT}/skills/content/references/`. Scripts live in `${CLAUDE_PLUGIN_ROOT}/skills/content/scripts/`.

## Before you start

1. Read `references/ella-bache-hobart.md`, `references/tt-audit-briefs.md`, `references/tt-account-baseline.md`, `references/tt-ranking.md`, `references/tt-content-rules.md`, `references/tt-profile-and-conversion.md`.
2. Never guess a number; report gaps.
3. Australian English, DD/MM/YYYY, no em dashes.
4. The audit reads and recommends. It changes nothing on the account.
5. **Content method:** results report into the one four-R scorecard in `backward-design-content` Step 7 (Reach, Reaction, Response, Results, by path: booking path and in-salon path). Map this channel's numbers to the four Rs and say which R moved. Results come from GA4, Google profile calls and Shortcuts booking counts, never takings unless the owner asks. See `${CLAUDE_PLUGIN_ROOT}/skills/content/references/content-method.md`.
6. **Brand voice:** load the `ella-bache-brand-voice` skill (Skill tool) whenever this skill writes, rewrites or judges any wording; it is the salon's only brand voice. Section 3 of `${CLAUDE_PLUGIN_ROOT}/skills/content/references/ella-bache-hobart.md` adds the social-media rules on top (no emoji, no exclamation marks).

# TT Audit: TikTok Health Score

## Phase 1: Collect

1. Metricool (brand 7970288): the `tt-analyze` Phase 1 fields for the last 12 months (or since 25/10/2026, when the account was connected).
2. Run `score_tiktok.py` with `--audit` on every caption (one file per video); collect gate failures and issues.
3. Profile checklist (`tt-profile-and-conversion.md` Section 2): ask the owner, in one message, for what Metricool can't show: account type (Business or personal), verification status, current bio and display name (a screenshot is fine), comment filter settings, whether the disclosure setting was used on promotions, any Promote spend.
4. If there are fewer than 6 videos, switch to a setup audit (`tt-audit-briefs.md` intro).

## Phase 2: Parallel review

Spawn general-purpose agents in parallel, one per brief in `tt-audit-briefs.md` (TT-A1 to TT-A6; only TT-A4 and TT-A6 for a setup audit). Give each its brief, the data, the script results, the checklist answers and the reference files named in the brief. Each returns: dimension score (0 to 100), findings with the data behind each, fixes.

## Phase 3: Combine

Merge findings, resolve disagreements by going back to the data, and calculate the TikTok Health Score with the weights in `tt-audit-briefs.md` (redistribute any unscored weight and say so).

## Phase 4: Action plan

- **This week (max 3):** e.g. set the display name and bio; decide on Business Account and verification; film the first 3 videos.
- **Next 30 days (3 to 5):** with the measure each should move (watch share, For You share).
- **60 to 90 days (2 or 3):** a repeatable series; search-led videos from `tt-search`.
- Every account setting change is a recommendation for the owner.

## Phase 5: Check

- [ ] Every dimension scored or marked "not enough videos" with the reason
- [ ] Weights sum to 100%
- [ ] Every finding traces to data or a checklist answer
- [ ] Compliance issues listed with video dates
- [ ] Nothing changed on the account

## Phase 6: Report

```
## TikTok Audit: Ella Baché Hobart (@ellabachehobart6)
Period: [dates]   Videos: [n]   Followers: [n]
TikTok Health Score: __/100 [band]  (or: Setup audit)
| Dimension | Score | Key finding |
### Strengths
### Critical issues (compliance first)
### Action plan
### Not checked (and why)
```
