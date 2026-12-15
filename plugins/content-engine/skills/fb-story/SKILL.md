---
name: fb-story
description: "Plan Facebook Page Stories for Ella Baché Hobart: 3 to 5 cards, on-screen text, stickers, music, and a reason to reply by Messenger, built on Meta's Facebook Stories ranking (exits, skips, replies). Page stories are public for 24 hours. Use for \"Facebook story\", \"FB story\", \"Page story\"."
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

1. Read `references/ella-bache-hobart.md`, `references/fb-ranking.md` Section 5, `references/fb-format-specs.md` Section 3.
2. Load the `skin-care-expert` skill for any skin fact.
3. Australian English, no em dashes, no emoji, no promises; consent for anyone shown.
4. **Content method:** Step 0 above (routing, piece record, method check). It runs before this list.
5. **Brand voice:** load the `ella-bache-brand-voice` skill (Skill tool) whenever this skill writes, rewrites or judges any wording; it is the salon's only brand voice. Section 3 of `${CLAUDE_PLUGIN_ROOT}/skills/content/references/ella-bache-hobart.md` adds the social-media rules on top (no emoji, no exclamation marks).
6. **Design:** once the approver approves the words, the image, slides, cover or document is made with `canva-design` (Ella Bache brand kit, the salon's own photos, this channel's sizes and safe zones). This skill writes the on-image text; `canva-design` never changes it.

# FB Story: Page stories

## Facts that shape every Facebook story

- Page stories are public, last 24 hours, show at the top of followers' Feeds; you can't hide them from particular people [S17].
- Ranking predicts how many cards people watch, whether they exit ("X") or skip, whether they react, and whether they reply by Messenger; past messaging with the Page raises the chance of a reply [S4].
- Stickers and music are available [S17]. Insights stay in Meta Business Suite for 28 days [S17].
- Size 9:16, 1080 x 1920; video under 60 seconds per card [S14].

## Phase 1: Type

| Type | Use |
|---|---|
| Behind the scenes | Treatment room set-up, a product being used, the team |
| Skin tip in 3 cards | Problem, step, invite to message |
| Booking gap | "Two spots left Thursday afternoon" (only if true) |
| Question | "What's your skin question this week? Reply and we'll answer." |
| Event reminder | Countdown to a Facebook event (link to the event) |
| Share of a Page post | Put today's post in the story to give it a second look |

## Phase 2: Cards

- 3 to 5 cards. Card 1 says what this is. Last card asks for one thing (reply, call, RSVP).
- Short on-screen text inside the safe zone (X 70 to 1010, Y 150 to 1570).
- One idea per card. Fast to read.
- Reply prompts ask for a real question or experience, or a set word only if the approver chooses it (flag it: `conversion-pipeline.md Section 6`).

## Phase 3: Check

- [ ] Every fact checked; no promises
- [ ] Consent for anyone shown or named
- [ ] No emoji, no em dashes
- [ ] Booking details correct (phone, which online category)
- [ ] 3 to 5 cards; nothing important near the edges

## Phase 4: Deliver

```
## Facebook story: [topic, DD/MM/YYYY]
Type: [...]   Cards: [n]   Reply prompt: [...]
Card 1: on-screen "[...]" | visual [...] | sticker [...]
Card 2: ...
Music: [licensed track or none]
Approval: draft only.
```

If the owner cross-shares stories between Instagram and Facebook through Accounts Centre (this research confirmed the setting for feed posts [S27], not for stories), check the story has no Instagram-only stickers or wording first.
