---
name: fb-event
description: "Create Facebook Page events for Ella Baché Hobart (skin diagnosis days, open evenings, formal-week pop-ups, launches): event name, details, costs, cover, schedule of supporting posts and reminders. Facebook-only: events are public and recommended to nearby people by distance. Use for \"Facebook event\", \"event page\", \"open day on Facebook\"."
allowed-tools:
- Read
- Write
- Skill
---

> Reference files named `references/*.md` live in the main content skill: `${CLAUDE_PLUGIN_ROOT}/skills/content/references/`.

## Step 0: the method gate (before anything else, every time)

This skill writes channel wording, so it is step 10 of the content method (`${CLAUDE_PLUGIN_ROOT}/skills/content/references/content-method.md`). It never starts from a blank page or an old draft.

1. **Routing.** Answer the three questions in content-method.md Section 2: is it operational; which approved campaign is it part of; what audience job does it do. No approved campaign: stop, say so, and ask whether the person wants a campaign or a standalone post. A campaign runs stage 1 (brief, lens, Card A, objections, Cards B to D, idea map, handover) and stage 2 (clusters), each with the approver's yes (content-method.md Section 1). Any offer is Conversion.
2. **Piece record.** Fill `${CLAUDE_PLUGIN_ROOT}/skills/content/references/piece-record.md` from the campaign, its approved cluster list (the content map) and the stage 1 codes the piece uses. An existing draft, pasted caption or head-office post goes into Card A as research; `starting_text` is `none`. A standalone post (the person's choice, no campaign) uses `campaign: STANDALONE` and may name the existing text it starts from (`piece-record.md`).
3. **Method check.** Run `python3 ${CLAUDE_PLUGIN_ROOT}/skills/content/scripts/check_method.py <record>`. BLOCKED means stop and fix the record or the campaign. Write nothing until it says PASS.
4. **Write from the cards** (a standalone post has no cards: write from the hub and what the person asked for). Card B says what the opening must say (this skill makes it work on the platform); Card A gives the clients' own words and questions; Card C gives the story, only from a real narrator who agreed; Card D gives the close for Conversion pieces. Answer every objection in `objections_answered`.
5. **Score with the record.** The scoring script takes `--record <record>`; it refuses without a passing check (gate 0). Deliver the record with the draft, and tick Method ready on the piece in Notion **Pieces**.

## Before you start

1. Read `references/ella-bache-hobart.md`, `references/fb-format-specs.md` Section 6, `references/fb-ranking.md` Section 3, `references/fb-partners-promotions-boosts.md` (if there's a prize or partner).
2. Confirm with the owner: date, start and end time, what happens, cost, who runs it, capacity, any partner or prize. Anything unconfirmed is `[TO CONFIRM]`.
3. Australian English, Hobart times, no em dashes, no emoji.
4. **Content method:** Step 0 above (routing, piece record, method check). It runs before this list.
5. **Brand voice:** load the `ella-bache-brand-voice` skill (Skill tool) whenever this skill writes, rewrites or judges any wording; it is the salon's only brand voice. Section 3 of `${CLAUDE_PLUGIN_ROOT}/skills/content/references/ella-bache-hobart.md` adds the social-media rules on top (no emoji, no exclamation marks).
6. **Design:** once the approver approves the words, the image, slides, cover or document is made with `canva-design` (Ella Bache brand kit, the salon's own photos, this channel's sizes and safe zones). This skill writes the on-image text; `canva-design` never changes it.

# FB Event: Facebook Page events

## Why events matter on Facebook

- "All events hosted by Pages are public" [S18].
- Facebook recommends events using "An approximate distance between your location and event venue" [S2]: an in-person event at 7 Criterion Street can reach nearby people who don't follow the Page.
- Meta requires that you "clearly and prominently disclose any actions or expenses required to attend or participate", and invitations must not be automated [S26].

## Phase 1: Event details

| Field | Rule |
|---|---|
| Name | Plain and specific: "Free skin diagnosis afternoon, Ella Baché Hobart" (no ALL CAPS, no "!!!") |
| Type | In person, 7 Criterion Street, Hobart TAS 7000 |
| Date and time | DD/MM/YYYY, Hobart time; recurring only if it really repeats |
| Details | What happens, who it's for, how long, what to bring, how to book a spot |
| Costs | Free, or the price and what it includes; any booking or deposit stated up front [S26] |
| Co-host | A partner business's Page only with their agreement (and partner rules if anything of value changes hands) |
| Cover | Real salon photo, 1.91:1 landscape; little text |

## Phase 2: Supporting posts

| When | What |
|---|---|
| Day the event is created | `fb-post`: announce it, share the event |
| A week before | Reel or photo: what people will get (a real therapist, a real result) |
| Two days before | Story with event link |
| Day of | Story: "Today, 2 pm to 5 pm" |
| After | Thank-you post with photos (consent); what's next |

Never "Share this event to go in the draw" or "Tag friends to come" [S6, S26]. "RSVP so we know you're coming" is a specific call to action and is fine.

## Phase 3: Check

- [ ] Costs and any conditions stated in the details
- [ ] Facts confirmed by the owner
- [ ] No prize or promotion wording without `fb-partner`
- [ ] Claims and consent rules met
- [ ] the approver approves before the event is created (creating it publishes it)

## Phase 4: Deliver

```
## Facebook event draft
Name:
Date and time:
Location: 7 Criterion Street, Hobart TAS 7000
Cost:
Details: [text]
Cover: [description]
Supporting posts: [table with dates]
Approval: draft only. Creating the event publishes it.
```
