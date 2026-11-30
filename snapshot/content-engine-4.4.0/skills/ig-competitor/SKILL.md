---
name: ig-competitor
description: "Competitor research for Ella Baché Hobart's Instagram using Metricool competitor data, the Meta Ad Library and web searches (Escape, White Sage and others the user names). Builds a comparison with the salon's own numbers, hooks to adapt (never copy), formats to test and content gaps.\n"
allowed-tools:
- Read
- Write
- Grep
- Glob
- WebSearch
- WebFetch
- Skill
---

> Reference files named `references/*.md` live in the main content skill: `${CLAUDE_PLUGIN_ROOT}/skills/content/references/`.

## Before you start

1. Read `references/ella-bache-hobart.md` (brand voice, services, rules, competitors).
2. Load the `skin-care-expert` skill before judging or adapting any skin claim a competitor makes.
3. Never guess a competitor's numbers. A figure you cannot source is "not available".
4. Australian English, DD/MM/YYYY, no em dashes.
5. **Content method:** findings also feed Card A (`fibs-offer-research`): competitor menus and prices go to Price LOW / MED / HIGH, their weaknesses to the Cast File (never name a competitor in salon content), and search suggestions and comment questions to Vocabulary and Burning Questions, copied word for word with the date. See `${CLAUDE_PLUGIN_ROOT}/skills/content/references/content-method.md`.
6. **Brand voice:** load the `ella-bache-brand-voice` skill (Skill tool) whenever this skill writes, rewrites or judges any wording; it is the salon's only brand voice. Section 3 of `${CLAUDE_PLUGIN_ROOT}/skills/content/references/ella-bache-hobart.md` adds the social-media rules on top (no emoji, no exclamation marks).

# IG Competitor: research with Metricool, Ad Library and web search

**Key references:**
- `references/competitor-framework.md`: Section 0 (salon competitors and sources), analysis dimensions
- `references/account-baseline.md`: the salon's own numbers

The original version delegated to an `ig-research` skill that does not exist here. This version does the research directly.

---

## Phase 1: Targets

1. Default targets: **Escape** (tracked in Metricool) and **White Sage**. White Sage's website links to the wrong Instagram account, so ask the user for the correct handle before researching it. Never assume a handle from a search result.
2. Add any accounts the user names. Aim for 2 to 5.
3. Note each account's handle and why it is a competitor.

## Phase 2: Data collection

For each target, in this order:

1. **Metricool** (`getAnalyticsDataByMetrics`, brand ID 7970288): competitor fields IGCO02 (handle), IGCO07 (followers), IGCO08 (feed posts), IGCO12 (reels), IGCO10 (engagement), IGCO09 (likes), IGCO06 (comments) for the period; then IGCP* (their posts: text, date, likes, comments, url) and IGCR* (their reels). Try the last 30 days, then 90. If rows come back empty, the competitor may have been added recently; say so.
2. **Meta Ad Library** (Meta connector `ads_library_search`): paid ads currently running for that business. Note offers, formats and messages.
3. **Web search and fetch** (WebSearch, WebFetch): their website, service menu, current offers, Google reviews summary, press. Instagram pages often will not load through fetch: do not work around that, and do not use scrapers.
4. Record every figure with its source and date.

## Phase 3: Comparison

Build a matrix of what could be sourced:

| Metric | Ella Baché Hobart | [Comp 1] | [Comp 2] |
|---|---|---|---|
| Followers | 1,099 (26/10/2026) | | |
| Posts + reels, last 30 days | | | |
| Reel share of posts | | | |
| Engagement (Metricool definition) | | | |
| Paid ads running | | | |
| Main services pushed | | | |
| Offer style | | | |

Leave a cell blank rather than estimate.

## Phase 4: Synthesis

**Hooks to adapt (never copy):**
- Competitor pattern: "[their hook, as seen]" (source)
- Our version: "[in Ella Baché Hobart's voice, passing the claims rules]"
- Why it works: [trigger, from `hook-library.md` categories]

**Formats to test:** 2 to 3, ranked by competitor evidence and fit with what already works for the salon (education and client-story Reels, therapist intros).

**Content gaps:** topics competitors cover that the salon doesn't; topics the salon owns (skin diagnosis on the Observ machine, Ella Baché home care, Tasmanian-born team, acne approach alongside the doctor).

**Claims watch:** note (privately, for the user) any competitor claims that look non-compliant, so the salon doesn't copy them. Never call this out publicly.

## Phase 5: Gap analysis

| Dimension | Ours | Competitor average | Gap | Priority |
|---|---|---|---|---|

High priority when a competitor beats the salon by more than 30% on a sourced figure. Also list what the salon does better.

## Phase 6: Quality check

- [ ] Every number has a source and date; none estimated
- [ ] White Sage handle confirmed by the user (or White Sage marked "not researched")
- [ ] Adapted hooks are original and compliant
- [ ] Recommendations tie to the salon's baseline
- [ ] Strengths listed, not only gaps
- [ ] Competitors never named in suggested public content

## Phase 7: Delivery

```
## Competitor Analysis: Ella Baché Hobart

**Accounts:** [handles]   **Date:** [DD/MM/YYYY]   **Sources:** Metricool, Meta Ad Library, [web pages]

### Comparison
[matrix]

### Hooks to adapt
1. ...

### Formats to test
1. ...

### Content gaps
- ...

### Our strengths
- ...

### 30-day actions
1. ...

### Sources
- [links to pages opened]
```

If Metricool has no data for a competitor yet, finish with the web and Ad Library findings, and suggest re-running once Metricool has a month of data.
