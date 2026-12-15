---
name: li-partner
description: "LinkedIn partnerships, endorsements, offers and paid promotion for Ella Baché Hobart: LinkedIn bans giveaways and contests outright, endorsements for any benefit need a clear notice, partner tags need agreement, employees can't be put on a like rota, and health advertising is restricted. Use for \"LinkedIn partner post\", \"LinkedIn giveaway\", \"LinkedIn collab\", \"boost on LinkedIn\", \"LinkedIn ads\"."
allowed-tools:
- Read
- Write
- Bash
- Skill
---

> Reference files named `references/*.md` live in the main content skill: `${CLAUDE_PLUGIN_ROOT}/skills/content/references/`. Scripts live in `${CLAUDE_PLUGIN_ROOT}/skills/content/scripts/`.

## Step 0: the method gate (before anything else, every time)

This skill writes channel wording, so it is step 10 of the content method (`${CLAUDE_PLUGIN_ROOT}/skills/content/references/content-method.md`). It never starts from a blank page or an old draft.

1. **Routing.** Answer the three questions in content-method.md Section 2: is it operational; which approved campaign is it part of; what audience job does it do. No approved campaign: stop, say so, and ask whether the person wants a campaign or a standalone post. A campaign runs stage 1 (brief, lens, Card A, objections, Cards B to D, idea map, handover) and stage 2 (clusters), each with the approver's yes (content-method.md Section 1). Any offer is Conversion.
2. **Piece record.** Fill `${CLAUDE_PLUGIN_ROOT}/skills/content/references/piece-record.md` from the campaign, its approved cluster list (the content map) and the stage 1 codes the piece uses. An existing draft, pasted caption or head-office post goes into Card A as research; `starting_text` is `none`. A standalone post (the person's choice, no campaign) uses `campaign: STANDALONE` and may name the existing text it starts from (`piece-record.md`).
3. **Method check.** Run `python3 ${CLAUDE_PLUGIN_ROOT}/skills/content/scripts/check_method.py <record>`. BLOCKED means stop and fix the record or the campaign. Write nothing until it says PASS.
4. **Write from the cards** (a standalone post has no cards: write from the hub and what the person asked for). Card B says what the opening must say (this skill makes it work on the platform); Card A gives the clients' own words and questions; Card C gives the story, only from a real narrator who agreed; Card D gives the close for Conversion pieces. Answer every objection in `objections_answered`.
5. **Score with the record.** The scoring script takes `--record <record>`; it refuses without a passing check (gate 0). Deliver the record with the draft, and tick Method ready on the piece in Notion **Pieces**.

## Before you start

1. Read `references/li-partners-and-rules.md` (all), `references/ella-bache-hobart.md` Section 5, `references/li-content-rules.md` Sections 5, 8 and 9.
2. Not legal advice: flag uncertainty. No ads-account lookups or spend without the approver's yes on the exact check or spend.
3. Australian English, no em dashes, no emoji.
4. **Content method:** Step 0 above (routing, piece record, method check). It runs before this list.
5. **Brand voice:** load the `ella-bache-brand-voice` skill (Skill tool) whenever this skill writes, rewrites or judges any wording; it is the salon's only brand voice. Section 3 of `${CLAUDE_PLUGIN_ROOT}/skills/content/references/ella-bache-hobart.md` adds the social-media rules on top (no emoji, no exclamation marks).

# LI Partner

## Phase 1: What kind of thing is it?

| Request | Answer |
|---|---|
| Giveaway, competition, raffle, "comment to win" | Not allowed on LinkedIn [L6, L8]. Offer an alternative: an offer with a deadline, or run the giveaway on Facebook or Instagram (`fb-partner`, `ig-affiliate`) |
| Partner or swap post | Phase 2 |
| Staff sharing or spotlights | Phase 3 |
| Boost or LinkedIn Ads | Phase 4 |

## Phase 2: Partner post

Agreement to tag; disclosure if anyone receives a benefit ("a clear and conspicuous notice" [L6]; "Ad" or "Gifted" [S32]); the Tasmania Devils proposal stays private until agreed. Score with `li-post`.

## Phase 3: Staff

Invite, never require; no like rotas [L6]; spotlights only with the person's approval of the words; employee notifications at most weekly [L9].

## Phase 4: Paid

Health claims and treatment ads are restricted [L16]; vouchers, workplace offers and hiring are the realistic uses. Say what and why, wait for the approver's yes, 18+ audience, no health-data targeting.

## Phase 5: Deliver

The plan or post, disclosure, the checklist in `li-partners-and-rules.md` Section 5, and the decisions for the owner.
