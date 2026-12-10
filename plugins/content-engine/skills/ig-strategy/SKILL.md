---
name: ig-strategy
description: "Instagram content strategy and positioning for Ella Baché Hobart. Uses live Metricool data and the salon's baseline to map audience, content pillars (skin education, client stories, therapists, offers) and gaps, then delivers a 30/60/90-day plan. "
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

## Step 0: where pillars come from (before anything else)

Content pillars, audiences and narrators come from the content foundations (Notion page **Content strategy (foundations)**, `${CLAUDE_PLUGIN_ROOT}/skills/content/references/method-settings-ella-bache.md` Sections 6, 9 and 11), never invented per channel. This skill decides how this channel serves those foundations: formats, rhythm, what the platform rewards. It reads only the hub (`ella-bache-business`, Decisions) and the content spoke's own material; it never takes the Growth System, SEO reports or ad results as inputs (content-method.md Section 0). Anything new it suggests (a pillar, an audience) goes to the owner as a proposal for the foundations.

## Before you start

1. Read `references/ella-bache-hobart.md` (brand voice, services, team, claims and disclosure rules, Australian calendar, approval rules).
2. Load the `skin-care-expert` skill (Skill tool) for every skin, ingredient, Ella Baché product or treatment fact.
3. Load the `ella-bache-brand-voice` skill (Skill tool) and apply it: it is the salon's brand voice. Section 3 of `ella-bache-hobart.md` adds the social-media rules that sit on top of it (no emoji, no exclamation marks).
4. Never invent prices, stock, product features, results or reviews: write `[TO CONFIRM]`.
5. Australian English, DD/MM/YYYY dates, Hobart times, southern-hemisphere seasons, no em dashes.
6. **Content method:** Step 0 above. It runs before this list.


# IG Strategy -- Content strategy and positioning analysis

**Key references:**
- `references/account-baseline.md` -- current metrics, content mix, audience data
- `references/competitor-framework.md` -- competitor landscape, positioning map
- `references/content-rules.md` -- brand voice, content pillars, banned topics

---

## Phase 1: Account Analysis

Pull live data from Metricool (brand ID 7970288, handle `ellabachehobart`) with `getAnalyticsDataByMetrics`; field IDs are listed in Section 1 of `references/account-baseline.md`. Run independent calls in parallel.

1. **Account trend:** IGEV01 (followers), IGEV43/IGEV44 (gained/lost), IGEV06 (reach), IGEV05 (views), IGEV37 (posts + reels), IGEV16 (stories), IGEV42 (accounts engaged) for the period.
2. **Feed posts:** IGPO02, IGPO03, IGPO06, IGPO07, IGPO14 (reach), IGPO28 (views), IGPO13, IGPO08, IGPO15 (saves), IGPO27 (shares), IGPO29 (follows).
3. **Reels:** IGRE02, IGRE03, IGRE06, IGRE11 (reach), IGRE23 (views), IGRE10, IGRE07, IGRE12 (saves), IGRE21 (shares), IGRE24 (avg watch time), IGRE28 (3-second view rate).
4. **Stories:** IGST02, IGST03, IGST10 (reach), IGST11 (replies), IGST08 (exits).
5. **Audience:** IGAG01 to IGAG03 (age, gender), IGDC01 to IGDC02 (city); best times with `getBestTimeToPostByNetwork` (instagram, Australia/Hobart).

If fewer than 20 posts fall in the period, widen it (up to 12 months) and say so. The Meta connector (`ads_get_ig_accounts`, `ads_get_ig_media`) can list media if Metricool is unavailable. Never estimate a missing figure: report it as unavailable. Metricool's follower history starts 09/10/2026.

Calculate from the data:
- Average engagement rate (overall and by format)
- Save rate trend (increasing, stable, declining)
- Reach-to-follower ratio trend
- Content type distribution (actual vs baseline targets)
- Posting frequency and consistency score

Load `references/account-baseline.md` for comparison with historical data.

**RULE:** All strategic recommendations must be grounded in actual data. Never make recommendations based on assumptions about performance.

## Phase 2: Audience Mapping

Build an audience profile from available data and niche knowledge:

### Demographics (from API insights if available)
- Age distribution
- Gender split
- Top locations (cities/countries)
- Active hours and days

### Psychographics (from content performance patterns)
- What topics get the highest save rate? (indicates what the audience values)
- What topics get the highest share rate? (indicates what they identify with)
- What gets the most comments? (indicates what they have opinions on)
- What gets ignored? (indicates misalignment)

### Audience Segments
Define 2-4 audience segments based on the data:

| Segment | Description | Content Preference | Engagement Style |
|---------|-------------|-------------------|-----------------|
| [Name] | [who they are] | [what they want] | [how they interact] |

For each segment, note:
- Which current content serves them well
- What content is missing for them
- Their likely position in the customer journey (awareness, consideration, decision)

## Phase 3: Content Pillar Review

Compare current content distribution against ideal targets:

### Current Distribution (from Phase 1 data)
Count posts per pillar from the last 30 posts and calculate percentages.

### Ideal Distribution
| Pillar | Target % | Current % | Delta | Action |
|--------|----------|-----------|-------|--------|
| Educational | 40% | ?% | ?% | Increase/Decrease/Maintain |
| Personal | 25% | ?% | ?% | Increase/Decrease/Maintain |
| Community | 20% | ?% | ?% | Increase/Decrease/Maintain |
| Promotional | 15% | ?% | ?% | Increase/Decrease/Maintain |

### Pillar Depth Analysis
For each pillar, assess:
- Topic variety within the pillar (are we repeating the same 3 topics?)
- Format variety within the pillar (is educational always carousels?)
- Performance consistency (is one pillar reliably strong or volatile?)

## Phase 4: Gap Identification

Identify underrepresented areas across three dimensions:

### Topic Gaps
- Topics relevant to the niche that have never been covered
- Topics covered once but never revisited despite good performance
- Seasonal and trending skin topics not yet addressed (southern-hemisphere seasons, Australian retail dates, Tasmanian UV)

### Format Gaps
- Formats not being used (e.g., no carousels, no collaborative posts)
- Formats underperforming due to execution, not audience disinterest
- New Instagram features not yet adopted (e.g., Threads cross-posting, Remix)

### Hook Category Gaps
- Hook patterns from hook-library.md not yet tested
- Over-reliance on one hook category
- Emerging hook trends not yet adopted

### Positioning Gap
- What does the account stand for? Is it clear from the last 30 posts?
- Could a new follower understand the value proposition within 9 grid posts?
- Is there a unique angle that differentiates from competitors?

## Phase 5: Growth Strategy

Build a phased 30/60/90-day growth strategy:

### Days 1-30: Foundation
Focus on quick wins and fixing critical gaps.
- 3-5 specific actions with expected metric impact
- Each action must address a finding from Phases 2-4
- Include: content mix adjustments, hook experiments, posting schedule optimization
- Measurable targets for each action

### Days 31-60: Expansion
Build on foundation wins and test new approaches.
- 3-5 strategic initiatives (e.g., series content, collaborations, new pillar)
- Each initiative tied to an audience segment from Phase 2
- Include: format experiments, audience growth tactics, engagement boosters
- Measurable targets for each initiative

### Days 61-90: Optimization
Refine based on 60 days of data and scale what works.
- 2-3 scaling decisions (double down on winners, cut losers)
- Long-term positioning adjustments
- Community building and loyalty strategies
- Revenue/conversion optimization (if applicable)

## Phase 6: Quality Check

Validate the strategy:

- [ ] Every recommendation traces back to a specific data point
- [ ] Audience segments are based on actual engagement patterns
- [ ] Content pillar targets are realistic given current resources
- [ ] Growth targets are ambitious but achievable (not 10x in 30 days)
- [ ] Strategy accounts for the account's niche and audience language
- [ ] No generic advice (every point is specific to this account)
- [ ] Competitor context is included where relevant

## Phase 7: Delivery

Output as a structured strategy document:

```
## Instagram Content Strategy

**Account:** [handle]
**Current Followers:** [count]
**Analysis Period:** [date range]
**Posts Analyzed:** [count]

### Current State Summary
- Engagement Rate: X% (baseline: Y%)
- Best Format: [format] at X% engagement
- Strongest Pillar: [pillar] at X% engagement
- Posting Frequency: X/week

### Audience Profile
[Segment table from Phase 2]

### Content Pillar Rebalancing
[Distribution table from Phase 3]

### Key Gaps Identified
1. [gap with impact assessment]
2. [gap with impact assessment]
3. [gap with impact assessment]

### 30-Day Plan
| Action | Expected Impact | Metric Target | Priority |
|--------|----------------|---------------|----------|

### 60-Day Plan
| Initiative | Expected Impact | Metric Target | Priority |
|------------|----------------|---------------|----------|

### 90-Day Plan
| Strategy | Expected Impact | Metric Target | Priority |
|----------|----------------|---------------|----------|

### Key Metrics to Track
| Metric | Current | 30-Day Target | 90-Day Target |
|--------|---------|---------------|---------------|
```
