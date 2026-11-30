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

## Before you start

1. Read `references/li-partners-and-rules.md` (all), `references/ella-bache-hobart.md` Section 5, `references/li-content-rules.md` Sections 5, 8 and 9.
2. Not legal advice: flag uncertainty. No ads-account lookups or spend without Rory's yes on the exact check or spend.
3. Australian English, no em dashes, no emoji.
4. **Content method:** read `${CLAUDE_PLUGIN_ROOT}/skills/content/references/content-method.md` (where this skill sits, how much of the method the piece needs). If a content brief (backward design quick mode), a Card A research sheet or a Card C story already exists for this topic, use it and don't redo the research. Section 2 of that file says how much of the method this piece needs (a single post is quick mode; a Reel or video adds Card A and Card C's 7-beat spine; Card D only for sales pieces). This skill's own rules, gates and score still decide the finished piece.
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

Health claims and treatment ads are restricted [L16]; vouchers, workplace offers and hiring are the realistic uses. Say what and why, wait for Rory's yes, 18+ audience, no health-data targeting.

## Phase 5: Deliver

The plan or post, disclosure, the checklist in `li-partners-and-rules.md` Section 5, and the decisions for Rory.
