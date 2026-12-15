---
name: tt-calendar
description: "Weekly or monthly TikTok calendar for Ella Baché Hobart: 1 to 3 videos a week at labelled test windows (no TikTok data yet), a mix of therapist education, treatment walk-throughs, real questions and photo posts, filming batches, the Australian calendar, disclosure and sound notes per video, and Metricool scheduling only after approval. Use for \"TikTok calendar\", \"plan TikToks\", \"TikTok schedule\"."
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

> Reference files named `references/*.md` live in the main content skill: `${CLAUDE_PLUGIN_ROOT}/skills/content/references/`. Scripts live in `${CLAUDE_PLUGIN_ROOT}/skills/content/scripts/`.

## Step 0: plan from approved campaigns (before anything else)

A calendar places **pieces from approved campaigns' content maps** and any standalone posts a person has made (Notion **Campaigns** and **Pieces**, listed in `${CLAUDE_PLUGIN_ROOT}/skills/content/references/method-settings-ella-bache.md` Section 11). It never invents pieces or fills slots from generic pillars or percentages.
1. List the approved campaigns that run in the period and their content maps (piece, channel, audience job, objections, date).
2. Place those pieces at this channel's best times. Check the balance of audience jobs across the period (Discovery, Branding, Conversion, Obsession) and the lens's burnout flags; flag gaps to the owner as "a campaign is needed for X", never by adding a stray post.
3. Operational posts (hours, closures) go in as Operational pieces.
4. Each slot links to its piece record; a piece is only scheduled after its record passes the method check and the approver has approved the exact words.

## Before you start

1. Read `references/ella-bache-hobart.md` (Section 4 Australian calendar, Section 6 approval), `references/tt-account-baseline.md` (Sections 5 and 6), `references/tt-content-rules.md`, `references/tt-partners-and-promotions.md` Section 2, and `references/repurpose-playbook.md` if the calendar spans channels.
2. Australian English, DD/MM/YYYY, no em dashes, no emoji.
3. Nothing is scheduled without the approver's yes on each video (file, caption, date, time).
4. **Content method:** Step 0 above. It runs before this list.
5. **Brand voice:** load the `ella-bache-brand-voice` skill (Skill tool) whenever this skill writes, rewrites or judges any wording; it is the salon's only brand voice. Section 3 of `${CLAUDE_PLUGIN_ROOT}/skills/content/references/ella-bache-hobart.md` adds the social-media rules on top (no emoji, no exclamation marks).

# TT Calendar

## Phase 1: Rhythm

- Start: 1 to 2 videos a week (`tt-account-baseline.md` Section 6). TikTok's own advice is consistency, not daily posting [T10].
- Batch filming: one 60-minute session films 3 to 4 videos (same therapist, same room, different topics). Plan the batch, not just the posts.
- Never two videos within 4 hours; space topics so the same sound or format isn't repeated back to back (TikTok swaps out look-alike videos [T1]).

## Phase 2: Mix (starting split, plugin guidance to test)

_Content-engine 5.0.0: this split is a check on the balance of pieces placed from approved campaigns' content maps (Step 0), never a source of new slots. A gap goes to the owner as "a campaign is needed for X"._

| Type | Share | Notes |
|---|---|---|
| Therapist answers a real question | 40% | Hook type "real question"; search phrase on screen |
| Treatment walk-through | 25% | Consenting adult client; no intimate waxing, no extractions |
| Local and seasonal (Hobart weather, formals, Christmas vouchers) | 20% | Region signal [T1] |
| Photo post checklist | 15% | `tt-photo` |

Offers go inside these formats (end with price and booking), not as stand-alone ads.

## Phase 3: Times

Use the test windows in `tt-account-baseline.md` Section 5 (labelled: not our data yet). Rotate across them so the first 8 videos give a fair comparison.

## Phase 4: Calendar table

```
| Date | Time | Type | Topic | Search phrase | On camera | Sound | Disclosure | Status |
```
Status: idea, scripted (`tt-video`), filmed, edited, scored, approved, scheduled.

## Phase 5: Scheduling (only after approval)

- Prefer `createScheduledPostForReview` (sends to Metricool for review); `createScheduledPost` only if the owner says to schedule directly.
- Captions 2,200 characters or less; videos 3 minutes or less [T11, T13].
- Disclosure: confirm Metricool sets the own-business flag; if it can't, note "turn on Your brand in the app after posting" for the owner [T6].
- Videos with a commercial sound added in the app can't be scheduled with that sound from Metricool; post those in the app.

## Phase 6: Deliver

The calendar table, the filming batch list, and the one video to make first.
