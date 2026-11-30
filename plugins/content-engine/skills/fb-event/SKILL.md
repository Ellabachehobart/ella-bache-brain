---
name: fb-event
description: "Create Facebook Page events for Ella Baché Hobart (skin diagnosis days, open evenings, formal-week pop-ups, launches): event name, details, costs, cover, schedule of supporting posts and reminders. Facebook-only: events are public and recommended to nearby people by distance. Use for \"Facebook event\", \"event page\", \"open day on Facebook\"."
allowed-tools:
- Read
- Write
- Skill
---

> Reference files named `references/*.md` live in the main content skill: `${CLAUDE_PLUGIN_ROOT}/skills/content/references/`.

## Before you start

1. Read `references/ella-bache-hobart.md`, `references/fb-format-specs.md` Section 6, `references/fb-ranking.md` Section 3, `references/fb-partners-promotions-boosts.md` (if there's a prize or partner).
2. Confirm with Rory: date, start and end time, what happens, cost, who runs it, capacity, any partner or prize. Anything unconfirmed is `[TO CONFIRM]`.
3. Australian English, Hobart times, no em dashes, no emoji.
4. **Content method:** read `${CLAUDE_PLUGIN_ROOT}/skills/content/references/content-method.md` (where this skill sits, how much of the method the piece needs). If a content brief (backward design quick mode), a Card A research sheet or a Card C story already exists for this topic, use it and don't redo the research. Section 2 of that file says how much of the method this piece needs (a single post is quick mode; a Reel or video adds Card A and Card C's 7-beat spine; Card D only for sales pieces). This skill's own rules, gates and score still decide the finished piece.
5. **Brand voice:** load the `ella-bache-brand-voice` skill (Skill tool) whenever this skill writes, rewrites or judges any wording; it is the salon's only brand voice. Section 3 of `${CLAUDE_PLUGIN_ROOT}/skills/content/references/ella-bache-hobart.md` adds the social-media rules on top (no emoji, no exclamation marks).
6. **Design:** once Rory approves the words, the image, slides, cover or document is made with `canva-design` (Ella Bache brand kit, the salon's own photos, this channel's sizes and safe zones). This skill writes the on-image text; `canva-design` never changes it.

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
- [ ] Facts confirmed by Rory
- [ ] No prize or promotion wording without `fb-partner`
- [ ] Claims and consent rules met
- [ ] Rory approves before the event is created (creating it publishes it)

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
