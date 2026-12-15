---
name: ig-calendar
description: "Weekly or monthly Instagram content calendar for Ella Baché Hobart. Balances content mix against the salon's targets, uses Hobart posting times and the Australian retail calendar, spaces partner posts, and only schedules in Metricool after the user approves. "
allowed-tools:
- mcp__Metricool_Social_Media_Management__createScheduledPostForReview
- mcp__Metricool_Social_Media_Management__createScheduledPost
- mcp__Metricool_Social_Media_Management__getScheduledPosts
- mcp__Metricool_Social_Media_Management__getBestTimeToPostByNetwork
- Read
- Write
- Grep
- Glob
- Skill
---

> Reference files named `references/*.md` live in the main content skill: `${CLAUDE_PLUGIN_ROOT}/skills/content/references/`.

## Step 0: plan from approved campaigns (before anything else)

A calendar places **pieces from approved campaigns' content maps** and any standalone posts a person has made (Notion **Campaigns** and **Pieces**, listed in `${CLAUDE_PLUGIN_ROOT}/skills/content/references/method-settings-ella-bache.md` Section 11). It never invents pieces or fills slots from generic pillars or percentages.
1. List the approved campaigns that run in the period and their content maps (piece, channel, audience job, objections, date).
2. Place those pieces at this channel's best times. Check the balance of audience jobs across the period (Discovery, Branding, Conversion, Obsession) and the lens's burnout flags; flag gaps to the owner as "a campaign is needed for X", never by adding a stray post.
3. Operational posts (hours, closures) go in as Operational pieces.
4. Each slot links to its piece record; a piece is only scheduled after its record passes the method check and the approver has approved the exact words.

## Before you start

1. Read `references/ella-bache-hobart.md` (brand voice, services, team, claims and disclosure rules, Australian calendar, approval rules).
2. Load the `skin-care-expert` skill (Skill tool) for every skin, ingredient, Ella Baché product or treatment fact.
3. Load the `ella-bache-brand-voice` skill (Skill tool) and apply it: it is the salon's brand voice. Section 3 of `ella-bache-hobart.md` adds the social-media rules that sit on top of it (no emoji, no exclamation marks).
4. Never invent prices, stock, product features, results or reviews: write `[TO CONFIRM]`.
5. Australian English, DD/MM/YYYY dates, Hobart times, southern-hemisphere seasons, no em dashes.
6. **Content method:** Step 0 above. It runs before this list.


# IG Calendar -- Editorial content calendar generation

**Key references:**
- `references/account-baseline.md` -- current content mix, posting frequency, audience activity times
- `references/content-rules.md` -- content pillars, banned topics, voice guidelines
- `references/affiliate-compliance.md` -- affiliate spacing rules, partner rotation, disclosure requirements

---

## Phase 1: Baseline Review

1. Load `references/account-baseline.md` to understand the current state:
   - Current posting frequency (posts per week)
   - Content type distribution (reels vs carousels vs single images)
   - Content pillar distribution (educational, personal, promotional, entertaining)
   - Best-performing days and times
   - Recent topics covered (to avoid repetition)

2. Load `references/content-rules.md` for:
   - Allowed content pillars and their target percentages
   - Banned topics and claims
   - Voice and tone guidelines

3. Load `references/affiliate-compliance.md` for:
   - Active affiliate partners
   - Spacing rules (max frequency, consecutive day restrictions)
   - Disclosure requirements

4. Ask the user for calendar scope:
   - Weekly (7 days) or monthly (28-31 days)?
   - Any specific campaigns, launches, or events to include?
   - Any topics to prioritize or avoid this period?

## Phase 2: Mix Validation

Before generating the calendar, validate the target content mix:

### Content Type Targets
| Format | Target % | Min/Week (5 posts) | Min/Week (7 posts) |
|--------|----------|--------------------|--------------------|
| Reels | 50-60% | 3 | 4 |
| Carousels | 25-35% | 1-2 | 2 |
| Single Image | 10-15% | 0-1 | 1 |
| Stories | Daily | 1-3 sequences | 1-3 sequences |

### Audience job balance (replaces the old generic pillar percentages)
Pieces come only from approved campaigns' content maps (Step 0). Check the period's balance of audience jobs across all campaigns: Discovery, Branding, Conversion, Obsession (content-method.md Section 2). If one job is missing or one takes over, flag it to the owner as "a campaign is needed for X"; never add a stray post to fix the balance. The formats above are a guide for how pieces are made, not slots to fill.

## Phase 3: Calendar Generation

Build the calendar with these fields per post:

| Field | Description |
|-------|-------------|
| Date | Posting date (day of week + date) |
| Time | Optimal posting time (from baseline data) |
| Format | Reel, Carousel, Single Image, or Story |
| Campaign and audience job | The approved campaign the piece belongs to, and its audience job (or Operational) |
| Piece record | Link to the piece record; scheduled only after the method check passes and the approver approves the words |
| Topic | Specific topic description |
| Hook Category | From hook-library.md (contrarian, numbered list, question, etc.) |
| CTA Type | Save, Share, Comment, DM, Follow, or Link |
| Notes | Production notes, asset needs, or campaign tie-in |

### Calendar Rules
- No two posts of the same format on consecutive days
- Alternate between content pillars (never 3 educational posts in a row)
- Vary hook categories across the week
- Place highest-effort content (reels) on best-performing days
- Include at least one community/engagement post per week
- Stories should complement but not duplicate feed posts

### Other Channels

When the user wants a calendar across channels, add each piece's follow-on versions using the timing in `references/repurpose-playbook.md` (scenario A by default, or the scenario that matches where the piece starts). Pieces marked "single channel: X" get no follow-on versions. Show each row's channel, and hand the writing of non-Instagram versions to the `repurpose` sub-skill.

### Topic Selection
Draw topics from content pillars. Ensure:
- No topic is repeated within the same week
- Seasonal or timely topics are placed on appropriate dates
- Educational topics build on each other when possible (series potential)

## Phase 4: Affiliate Spacing Check

If the calendar includes affiliate or sponsored content:

1. **Max 2 affiliate posts per week.** If exceeded, remove or reschedule.
2. **Never on consecutive days.** Minimum 2 non-affiliate posts between affiliate posts.
3. **Partner rotation.** Do not feature the same partner more than once per week.
4. **Disclosure placement.** Every paid, gifted or partner post has its disclosure ("Ad" or "Gifted", first line) noted in the plan. The salon's own offers need none.
5. **Approval before scheduling.** Show the calendar first. Only after the user approves specific posts, send them to Metricool with `createScheduledPostForReview`; use `createScheduledPost` only if the user says to schedule directly.
6. **Australian dates.** Use the calendar in `ella-bache-hobart.md` Section 4 (Mother's Day, EOFY, Father's Day in September, formal season, Christmas, Boxing Day, back to school) and southern-hemisphere seasons.

Run through the calendar and flag any violations. Fix before delivery.

## Phase 5: Quality Check

Validate the completed calendar:

- [ ] Content type distribution matches targets (within 10% tolerance)
- [ ] Content pillar distribution matches targets (within 10% tolerance)
- [ ] No consecutive same-format posts
- [ ] No consecutive same-pillar posts (max 2)
- [ ] Affiliate spacing rules are met
- [ ] Every post has a defined hook category
- [ ] Every post has a defined CTA type
- [ ] Best-performing days have the strongest content
- [ ] No banned topics or claims in any post plan
- [ ] Total post count matches target frequency

## Phase 6: Delivery

Output as a structured Markdown calendar:

```
## Content Calendar: [Week/Month of DATE]

**Posts planned:** [count]
**Content mix:** [X reels, Y carousels, Z images]
**Pillar mix:** [X% skin education, Y% team and client stories, Z% community, W% offers (max one in three feed posts)]
**Australian dates this period:** [from ella-bache-hobart.md Section 4]
**Approval:** nothing is scheduled until you approve each post; approved posts go to Metricool for review

### Week [N]

| Day | Date | Time | Format | Pillar | Topic | Hook | CTA |
|-----|------|------|--------|--------|-------|------|-----|
| Mon | DD/MM | 8 pm | Reel | Skin education | [topic] | Correction | Save |
| Tue | DD/MM | -- | Stories only | Behind the scenes | [topic] | -- | Reply |
| Wed | DD/MM | 8 pm | Reel | Therapist or client story | [topic] | Relatable Pain | Send |
| Thu | DD/MM | -- | Stories only | Poll or question | [topic] | Question | Reply |
| Fri | DD/MM | -- | Stories only | Offer or booking gap | [topic] | -- | Book |
| Sat | DD/MM | 8 pm | Photo or carousel | Seasonal tip or offer (problem first) | [topic] | Curiosity Gap | Save or book |
| Sun | DD/MM | -- | -- | -- | Rest (salon closed) | -- | -- |

### Story Plan
| Day | Topic | Type | Interactive Element |
|-----|-------|------|-------------------|

### Notes
- [campaign tie-ins, asset preparation deadlines, etc.]
```

If the user requests a monthly calendar, repeat the weekly structure for each week and add a monthly summary at the top.
