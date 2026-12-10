---
name: li-audit
description: "Full LinkedIn Page audit for Ella Baché Hobart: Metricool data plus a Page setup checklist reviewed across six dimensions (content and perspective, reach and engagement, conversation, Page setup and growth, outcomes, compliance) by parallel agents, giving a LinkedIn Health Score (0 to 100) and an action plan. With fewer than 4 posts it runs a setup audit. Use for \"LinkedIn audit\", \"audit our LinkedIn\", \"LinkedIn health check\"."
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

1. Read `references/ella-bache-hobart.md`, `references/li-audit-briefs.md`, `references/li-account-baseline.md`, `references/li-ranking.md`, `references/li-content-rules.md`, `references/li-page-and-conversion.md`.
2. Never guess a number; report gaps.
3. Australian English, DD/MM/YYYY, no em dashes.
4. Reads and recommends; changes nothing on the Page.
5. **Content method:** results report into the one four-R scorecard in `backward-design-content` Step 7 (Reach, Reaction, Response, Results, by path: booking path and in-salon path). Map this channel's numbers to the four Rs and say which R moved. Results come from GA4, Google profile calls and Shortcuts booking counts, never takings unless the owner asks. See `${CLAUDE_PLUGIN_ROOT}/skills/content/references/content-method.md`.
6. **Brand voice:** load the `ella-bache-brand-voice` skill (Skill tool) whenever this skill writes, rewrites or judges any wording; it is the salon's only brand voice. Section 3 of `${CLAUDE_PLUGIN_ROOT}/skills/content/references/ella-bache-hobart.md` adds the social-media rules on top (no emoji, no exclamation marks).

# LI Audit: LinkedIn Health Score

## Phase 1: Collect

1. Metricool: the `li-analyze` Phase 1 fields since 06/10/2026 (Page created).
2. `score_linkedin.py` with `--audit` on every post.
3. Page checklist (`li-page-and-conversion.md` Section 1): ask the owner in one message for what Metricool can't show (logo, cover, Overview, button, admins, invitation credits used, whether the owners post as themselves). A screenshot is fine.
4. Fewer than 4 posts: setup audit (`li-audit-briefs.md`).

## Phase 2: Parallel review

General-purpose agents in parallel, one per brief (LI-A1 to LI-A6; only LI-A4 and LI-A6 for a setup audit), each with its brief, the data, script results and checklist answers.

## Phase 3: Combine and plan

Weighted score (`li-audit-briefs.md`); findings ranked by impact; action plan: this week (max 3), next 30 days (3 to 5), 60 to 90 days (2 or 3). Every Page change is a recommendation for the owner.

## Phase 4: Check

- [ ] Every dimension scored or marked with the reason
- [ ] Weights sum to 100%
- [ ] Findings trace to data or answers
- [ ] Nothing changed on the Page

## Phase 5: Report

```
## LinkedIn Audit: Ella Baché Hobart
Period / Posts / Followers
LinkedIn Health Score: __/100 [band] (or: Setup audit)
| Dimension | Score | Key finding |
### Strengths ### Critical issues ### Action plan ### Not checked
```
