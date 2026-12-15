---
name: li-calendar
description: "Monthly LinkedIn calendar for Ella Baché Hobart: one Page post a week at labelled weekday test windows, a mix of team, owner lessons, corporate gift vouchers, hiring and community posts, who posts each (Page, the owners), the real detail needed from the owner for each, the Australian calendar (end-of-financial-year, Christmas), and scheduling only after approval. Use for \"LinkedIn calendar\", \"plan LinkedIn posts\"."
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

## Step 0: plan from approved campaigns (before anything else)

A calendar places **pieces from approved campaigns' content maps** and any standalone posts a person has made (Notion **Campaigns** and **Pieces**, listed in `${CLAUDE_PLUGIN_ROOT}/skills/content/references/method-settings-ella-bache.md` Section 11). It never invents pieces or fills slots from generic pillars or percentages.
1. List the approved campaigns that run in the period and their content maps (piece, channel, audience job, objections, date).
2. Place those pieces at this channel's best times. Check the balance of audience jobs across the period (Discovery, Branding, Conversion, Obsession) and the lens's burnout flags; flag gaps to the owner as "a campaign is needed for X", never by adding a stray post.
3. Operational posts (hours, closures) go in as Operational pieces.
4. Each slot links to its piece record; a piece is only scheduled after its record passes the method check and the approver has approved the exact words.

## Before you start

1. Read `references/ella-bache-hobart.md` (Sections 4 and 6), `references/li-account-baseline.md` (Sections 5 and 6), `references/li-content-rules.md`, `references/li-partners-and-rules.md`, and `references/repurpose-playbook.md` if the calendar spans channels.
2. Australian English, DD/MM/YYYY, no em dashes, no emoji. Nothing scheduled without the approver's yes.
3. **Content method:** Step 0 above. It runs before this list.
4. **Brand voice:** load the `ella-bache-brand-voice` skill (Skill tool) whenever this skill writes, rewrites or judges any wording; it is the salon's only brand voice. Section 3 of `${CLAUDE_PLUGIN_ROOT}/skills/content/references/ella-bache-hobart.md` adds the social-media rules on top (no emoji, no exclamation marks).

# LI Calendar

## Phase 1: Rhythm

One Page post a week [L4]. The owners post as themselves only if they want to (their choice; suggest one a fortnight at most to start).

## Phase 2: Mix (starting split, plugin guidance to test)

_Content-engine 5.0.0: this split is a check on the balance of pieces placed from approved campaigns' content maps (Step 0), never a source of new slots. A gap goes to the owner as "a campaign is needed for X"._


| Type | Share | Reader |
|---|---|---|
| Team and craft (spotlights, training) | 30% | Therapists, partners, professionals |
| Owner lessons (the owners) | 25% | Business owners |
| Corporate and workplace (vouchers, group bookings) | 20% | Employers, office managers |
| Community and partners (agreed only) | 15% | Partners, local professionals |
| Hiring (when hiring) | 10% | Therapists |

Seasonal: corporate vouchers from mid-November to Christmas; end of financial year (June) for staff rewards; Mother's Day (May).

## Phase 3: Times

Test windows in `li-account-baseline.md` Section 5 (Tuesday to Thursday, 8 am to 9:30 am or 12 pm to 1 pm, Hobart). Rotate across them for the first 8 posts.

## Phase 4: Table

```
| Date | Time | Posted by | Type | Reader | Topic | Real detail needed from the owner | Format | Status |
```

## Phase 5: Scheduling

Prefer `createScheduledPostForReview`. Posts as the owners: hand them the final text to post themselves unless they ask otherwise.

## Phase 6: Deliver

The table, the list of real details to collect from the owner, and the one post to write first.
