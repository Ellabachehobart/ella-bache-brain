---
name: fb-competitor
description: "Facebook competitor research for Ella Baché Hobart (Escape, White Sage and others the owner names): their Facebook Pages, posting, offers, events and reviews, Metricool Facebook competitor data when set up, and the Meta Ad Library, compared with the salon's own Facebook baseline. Hooks and formats to adapt, never copy. Use for \"Facebook competitors\", \"what are Escape doing on Facebook\"."
allowed-tools:
- Read
- Write
- Grep
- Glob
- WebSearch
- WebFetch
- mcp__Metricool_Social_Media_Management__getAnalyticsDataByMetrics
- mcp__Metricool_Social_Media_Management__getAnalyticsAvailableMetrics
- Skill
---

> Reference files named `references/*.md` live in the main content skill: `${CLAUDE_PLUGIN_ROOT}/skills/content/references/`.

## Before you start

1. Read `references/ella-bache-hobart.md`, `references/fb-account-baseline.md`, `references/fb-content-rules.md` Section 6 (claims), `references/competitor-framework.md` Section 0.
2. Load the `skin-care-expert` skill before judging any competitor claim.
3. Never guess a competitor's numbers. A figure you can't source is "not available".
4. Australian English, DD/MM/YYYY, no em dashes.
5. **Content method:** findings also feed Card A (`fibs-offer-research`): competitor menus and prices go to Price LOW / MED / HIGH, their weaknesses to the Cast File (never name a competitor in salon content), and search suggestions and comment questions to Vocabulary and Burning Questions, copied word for word with the date. See `${CLAUDE_PLUGIN_ROOT}/skills/content/references/content-method.md`.
6. **Brand voice:** load the `ella-bache-brand-voice` skill (Skill tool) whenever this skill writes, rewrites or judges any wording; it is the salon's only brand voice. Section 3 of `${CLAUDE_PLUGIN_ROOT}/skills/content/references/ella-bache-hobart.md` adds the social-media rules on top (no emoji, no exclamation marks).

# FB Competitor: research

## Phase 1: Targets

1. Default: Escape and White Sage. Ask the owner for each one's exact Facebook Page (name and link) before researching; never assume a Page from a search result.
2. Add any the owner names. Two to five Pages.

## Phase 2: Collect

1. **Metricool Facebook competitors:** none set up (27/11/2026). If the owner adds them in Metricool, use FBCO02, FBCO13, FBCO06 (followers), FBCO07 (posts), FBCO10 (engagement per 1,000 followers), FBCO08, FBCO05, FBCO09; then FBCP* for their posts. Suggest adding them; adding is the owner's decision.
2. **Meta Ad Library** (`ads_library_search` on the Meta connector, if available): ads each business is running. The Ad Library is public, but before using the Meta connector, tell the owner what you'll look up and why, and wait for their yes.
3. **Their public Facebook Page** (if it loads): posting frequency, formats, offers, events, how they answer comments, recommendation rating. Facebook pages often don't load through fetch: don't work around that and don't scrape. Use what loads and say what didn't.
4. **Web:** their websites and service menus, current offers, Google review summaries.
5. Record every figure with its source and date.

## Phase 3: Compare

| | Ella Baché Hobart (Facebook) | [Competitor] | [Competitor] |
|---|---|---|---|
| Followers | 2,042 (27/11/2026) | | |
| Posts in last 30 days | | | |
| Reels share | | | |
| Uses Facebook events | | | |
| Offers style | | | |
| Answers comments | | | |
| Recommendation rating | | | |
| Ads running (Ad Library) | | | |

Blank rather than estimate.

## Phase 4: Synthesis

- **Ideas to adapt (never copy):** their pattern (with source), the salon's version (passing claims and bait rules), why it should work on Facebook (`fb-ranking.md`).
- **Formats to test:** two or three.
- **Gaps:** what they do on Facebook that the salon doesn't; what the salon owns (Observ skin diagnosis, Ella Baché home care, Tasmanian-born team, acne approach alongside the doctor).
- **Claims watch (private, for the owner only):** competitor claims that look non-compliant, so the salon doesn't copy them.

## Phase 5: Check and deliver

- [ ] Every number sourced and dated
- [ ] Pages confirmed by the owner
- [ ] Adapted ideas original and compliant
- [ ] Competitors never named in suggested public posts

```
## Facebook Competitor Analysis: [date]
Pages: [...]   Sources: [...]
### Comparison
### Ideas to adapt
### Formats to test
### Gaps and our strengths
### 30-day actions
### Sources
```
