---
name: fb-calendar
description: "Weekly or monthly Facebook content calendar for Ella Baché Hobart's Page: Facebook best times (weekday mornings, not Instagram's evenings), a mix of reels, real results, education, offers, events and community questions, spacing rules (no same-day photo dumps), partner and giveaway rules, the Australian calendar, and Metricool scheduling only after approval. Use for \"Facebook calendar\", \"plan Facebook posts\", \"FB schedule\"."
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

1. Read `references/ella-bache-hobart.md` (Section 4 Australian calendar), `references/fb-account-baseline.md` (Sections 5, 7, 8), `references/fb-content-rules.md`, `references/fb-partners-promotions-boosts.md` Section 4, `references/repurpose-playbook.md` (if the calendar spans channels).
2. Australian English, DD/MM/YYYY, Hobart times, no em dashes, no emoji.
3. Nothing is scheduled until the approver approves each post.
4. **Content method:** Step 0 above. It runs before this list.
5. **Brand voice:** load the `ella-bache-brand-voice` skill (Skill tool) whenever this skill writes, rewrites or judges any wording; it is the salon's only brand voice. Section 3 of `${CLAUDE_PLUGIN_ROOT}/skills/content/references/ella-bache-hobart.md` adds the social-media rules on top (no emoji, no exclamation marks).

# FB Calendar

## Phase 1: Inputs

1. Calendar length: one week or one month.
2. Campaigns, events, offers, school holidays and Australian dates in the period (`ella-bache-hobart.md` Section 4).
3. Already scheduled: `getScheduledPosts` for Facebook.
4. Best times this week: `getBestTimeToPostByNetwork` (facebook, Australia/Hobart). As of 27/11/2026 the strongest window is weekdays 10 am to 12 pm (Wednesday 12 pm top), then 4 pm to 6 pm; weekends are weaker.
5. Which items start on Instagram and come to Facebook (repurpose scenario A), and which are Facebook-first or Facebook-only.

## Phase 2: Mix (per week, starting targets from fb-account-baseline.md Section 8)

_Content-engine 5.0.0: this split is a check on the balance of pieces placed from approved campaigns' content maps (Step 0), never a source of new slots. A gap goes to the owner as "a campaign is needed for X"._

| Slot | Format | Content |
|---|---|---|
| 1 | Reel 15 to 30 s | Skin education built on a real question (best format on this Page) |
| 2 | Photo or album with full text | Real result (consented client, named therapist) or meet the therapist |
| 3 | Photo, reel or link post | Offer or package with full details, or a Skin Journal link post |
| Optional | Text or photo | Community question (real, not bait), or a Facebook event |
| Most days | Story | Behind the scenes, booking gaps (true ones), event reminders |

Offers can sit beside education on Facebook (offers have reached furthest on this Page, unlike Instagram), but never two offers in a row and never an offer without full details.

## Phase 3: Rules

- At least a few hours between posts; never several posts within minutes (Facebook mixes Feed content [S1]; the Page's same-day photo dumps reached least, D1).
- No post without written text.
- No two partner or paid posts on consecutive days; at most one in five.
- Giveaways only through `fb-partner` (no share or tag entry [S26]).
- Every real event is a Facebook event (`fb-event`), with supporting posts.
- Facebook versions of Instagram posts go at Facebook times, with Facebook text (`fb-post`), not auto-shared.
- Salon closed Sunday: nothing that needs a reply on Sunday.

## Phase 4: Check

- [ ] Every slot is a piece from an approved campaign (or Operational) with a passing record; the mix is a balance check only
- [ ] Times from Metricool's Facebook best times
- [ ] Spacing rules met
- [ ] Every post has a format, a topic, a CTA from the safe list and a source (new, or from Instagram on DD/MM)
- [ ] Partner, giveaway and event rules applied
- [ ] Nothing scheduled yet

## Phase 5: Deliver

```
## Facebook Calendar: [week or month of DD/MM/YYYY]
Australian dates: [...]
| Day | Date | Time | Format | Content | Source | CTA | Status |
| Mon | DD/MM | 10 am | Reel | [topic] | New / from IG DD/MM | Call | Draft |
...
Stories: [plan]
Events: [any]
Approval: nothing is scheduled until you approve each post; approved posts go to Metricool for review (createScheduledPostForReview).
```

When the approver approves specific posts, schedule only those, with `createScheduledPostForReview`; use `createScheduledPost` only if they say to schedule directly. Reels scheduled through Metricool must be 3 to 90 seconds, 9:16 [S14].
