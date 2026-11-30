---
name: li-calendar
description: "Monthly LinkedIn calendar for Ella Baché Hobart: one Page post a week at labelled weekday test windows, a mix of team, owner lessons, corporate gift vouchers, hiring and community posts, who posts each (Page, Rory or Katie), the real detail needed from Rory for each, the Australian calendar (end-of-financial-year, Christmas), and scheduling only after approval. Use for \"LinkedIn calendar\", \"plan LinkedIn posts\"."
allowed-tools:
- mcp__Metricool_Social_Media_Management__createScheduledPostForReview
- mcp__Metricool_Social_Media_Management__createScheduledPost
- mcp__Metricool_Social_Media_Management__getScheduledPosts
- Read
- Write
- Grep
- Glob
- Skill
---

> Reference files named `references/*.md` live in the main content skill: `${CLAUDE_PLUGIN_ROOT}/skills/content/references/`. Scripts live in `${CLAUDE_PLUGIN_ROOT}/skills/content/scripts/`.

## Before you start

1. Read `references/ella-bache-hobart.md` (Sections 4 and 6), `references/li-account-baseline.md` (Sections 5 and 6), `references/li-content-rules.md`, `references/li-partners-and-rules.md`, and `references/repurpose-playbook.md` if the calendar spans channels.
2. Australian English, DD/MM/YYYY, no em dashes, no emoji. Nothing scheduled without Rory's yes.
3. **Content method:** read `${CLAUDE_PLUGIN_ROOT}/skills/content/references/content-method.md`. Campaigns and seasons start with `backward-design-content` (the brief and the four-R targets). Take narrators and series from `content-storytelling-character-arc` (characters, chords, universe and gravity; the salon's settings are in `method-settings-ella-bache.md` Section 6), and balance the four audience jobs (discovery, relationship, sale, loyalty) across the plan. Watch the lens's burnout flags.
4. **Brand voice:** load the `ella-bache-brand-voice` skill (Skill tool) whenever this skill writes, rewrites or judges any wording; it is the salon's only brand voice. Section 3 of `${CLAUDE_PLUGIN_ROOT}/skills/content/references/ella-bache-hobart.md` adds the social-media rules on top (no emoji, no exclamation marks).

# LI Calendar

## Phase 1: Rhythm

One Page post a week [L4]. Rory and Katie post as themselves only if they want to (their choice; suggest one a fortnight at most to start).

## Phase 2: Mix (starting split, plugin guidance to test)

| Type | Share | Reader |
|---|---|---|
| Team and craft (spotlights, training) | 30% | Therapists, partners, professionals |
| Owner lessons (Rory or Katie) | 25% | Business owners |
| Corporate and workplace (vouchers, group bookings) | 20% | Employers, office managers |
| Community and partners (agreed only) | 15% | Partners, local professionals |
| Hiring (when hiring) | 10% | Therapists |

Seasonal: corporate vouchers from mid-November to Christmas; end of financial year (June) for staff rewards; Mother's Day (May).

## Phase 3: Times

Test windows in `li-account-baseline.md` Section 5 (Tuesday to Thursday, 8 am to 9:30 am or 12 pm to 1 pm, Hobart). Rotate across them for the first 8 posts.

## Phase 4: Table

```
| Date | Time | Posted by | Type | Reader | Topic | Real detail needed from Rory | Format | Status |
```

## Phase 5: Scheduling

Prefer `createScheduledPostForReview`. Posts as Rory or Katie: hand them the final text to post themselves unless they ask otherwise.

## Phase 6: Deliver

The table, the list of real details to collect from Rory, and the one post to write first.
