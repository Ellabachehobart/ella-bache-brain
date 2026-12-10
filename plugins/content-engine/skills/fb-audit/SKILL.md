---
name: fb-audit
description: "Full Facebook Page audit for Ella Baché Hobart: live Metricool data plus a Page setup checklist, reviewed across six dimensions (content, distribution, creative, growth, community, compliance and setup) by parallel agents, giving a Facebook Health Score (0 to 100) and a prioritised action plan. Use for \"Facebook audit\", \"audit our Facebook\", \"FB health check\"."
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

1. Read `references/ella-bache-hobart.md`, `references/fb-audit-briefs.md`, `references/fb-account-baseline.md`, `references/fb-ranking.md`, `references/fb-content-rules.md`, `references/fb-page-and-conversion.md`.
2. Never guess a number; report gaps.
3. Australian English, DD/MM/YYYY, no em dashes.
4. The audit reads and recommends. It changes nothing on the Page.
5. **Content method:** results report into the one four-R scorecard in `backward-design-content` Step 7 (Reach, Reaction, Response, Results, by path: booking path and in-salon path). Map this channel's numbers to the four Rs and say which R moved. Results come from GA4, Google profile calls and Shortcuts booking counts, never takings unless the owner asks. See `${CLAUDE_PLUGIN_ROOT}/skills/content/references/content-method.md`.
6. **Brand voice:** load the `ella-bache-brand-voice` skill (Skill tool) whenever this skill writes, rewrites or judges any wording; it is the salon's only brand voice. Section 3 of `${CLAUDE_PLUGIN_ROOT}/skills/content/references/ella-bache-hobart.md` adds the social-media rules on top (no emoji, no exclamation marks).

# FB Audit: Facebook Health Score

## Phase 1: Collect

1. Metricool (brand 7970288): the `fb-analyze` Phase 1 field sets for the last 12 months (feed posts, reels, trend, audience, best times).
2. Save the post texts and run `python3 ${CLAUDE_PLUGIN_ROOT}/skills/content/scripts/score_facebook.py` with `--audit` on each post with text (one file per post); collect gate failures and issues.
3. Page checklist (`fb-page-and-conversion.md` Section 2): Metricool can't see Page settings. Ask the owner, in one message, for what you can't check: current action button, whether recommendations are on and the rating, whether an instant reply is on, profanity filter and blocked words, Instagram auto-sharing on or off, cover and profile photos (a screenshot is fine), Meta Business Suite response rate and time. Anything they skip is "not checked".
4. Note whether any big posts were boosted (ask; Metricool may not show it).

## Phase 2: Parallel review

Spawn six general-purpose agents in parallel, one per dimension brief in `fb-audit-briefs.md` (FB-A1 to FB-A6). Give each: its brief, the collected data, the script results, the checklist answers, and the reference files listed in the brief. Each returns: dimension score (0 to 100), findings with the data behind each, fixes.

## Phase 3: Combine

1. Merge findings; resolve disagreements between agents by going back to the data.
2. Facebook Health Score = weighted sum (`fb-audit-briefs.md`). If a dimension couldn't be scored, say so and share its weight across the rest in proportion.
3. Rank findings by impact.

## Phase 4: Action plan

- **This week (max 3):** high impact, low effort, each tied to a finding (for example: stop posting bare photos; remove "laser" wording from future posts; turn on the instant reply after the approver approves the text).
- **Next 30 days (3 to 5):** with the metric each should move.
- **60 to 90 days (2 or 3):** structural (a reel a week; Facebook events for open days; Facebook competitors added in Metricool).
- Any Page setting change is a recommendation for the owner, not an action.

## Phase 5: Check

- [ ] All six dimensions present (or marked not scored with the reason)
- [ ] Weights sum to 100%
- [ ] Every finding traces to data or a checklist answer
- [ ] Claims breaches listed with dates, not just counted
- [ ] No Page change made

## Phase 6: Report

```
## Facebook Audit: Ella Baché Hobart
Period: [dates]   Posts: [n]   Reels: [n]   Followers: [n]
Facebook Health Score: __/100 [band]

| Dimension | Score | Key finding |
### Strengths
### Critical issues (claims and compliance first)
### Action plan (this week / 30 days / 60 to 90 days)
### Not checked (and why)
### Sources: Metricool pull date; the owner's checklist answers; fb-sources.md codes for every platform rule cited
```

Save the report where the owner asks, or `/tmp/fb-audit-report.md`. Add the score and date to the history table in `fb-account-baseline.md` when the plugin is next updated.
