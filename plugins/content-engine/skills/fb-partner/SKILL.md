---
name: fb-partner
description: "Paid, gifted, partner and giveaway content on Facebook for Ella Baché Hobart, plus boost checks: Meta's branded content tool and Paid Partnership label, 18+ age-gating for cosmetic procedures, Meta's promotion rules (no share or tag to enter, Meta release line), Tasmanian trade promotion rules, Australian disclosure, and Meta's health ad rules for boosted posts. Use for \"Facebook giveaway\", \"collab on Facebook\", \"gifted treatment post\", \"boost this post\"."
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

1. Read `references/ella-bache-hobart.md` Section 5, `references/affiliate-compliance.md`, `references/fb-partners-promotions-boosts.md` (all).
2. Load the `skin-care-expert` skill for any claim.
3. Not legal advice: flag unclear cases for the owner.
4. Australian English, no em dashes, no emoji.
5. **Content method:** Step 0 above (routing, piece record, method check). It runs before this list.
6. **Brand voice:** load the `ella-bache-brand-voice` skill (Skill tool) whenever this skill writes, rewrites or judges any wording; it is the salon's only brand voice. Section 3 of `${CLAUDE_PLUGIN_ROOT}/skills/content/references/ella-bache-hobart.md` adds the social-media rules on top (no emoji, no exclamation marks).

# FB Partner: branded content, giveaways and boosts

## Phase 1: What kind of job is this?

Ask the owner in one message if unknown:
1. Who's involved, and what's being given (money, product, a free or discounted treatment, a swap, prizes)?
2. Whose Page or profile will it post on?
3. Is there a written agreement or approved wording?
4. Is it a giveaway? Free to enter or linked to a purchase? Who can enter?
5. Will any of it be boosted? Budget, audience, dates?

## Phase 2: Branded content (`fb-partners-promotions-boosts.md` Section 1)

- Salon's own services, vouchers, Ella Baché products: no disclosure needed; hand to `fb-post` or `fb-reel`.
- Anything of value exchanged: "Ad" or "Gifted" in the first line (Australian rules) AND Meta's branded content tool tagging the partner with permission [S22].
- Cosmetic procedure (SHR/IPL, peels, microneedling, skin rejuvenation): the branded post must be age-gated 18+ [S22].
- Partner video: no title card in the first 3 seconds; mid or end cards 3 seconds max [S22].

## Phase 3: Giveaways (`fb-partners-promotions-boosts.md` Section 2)

- Entry methods allowed: answer a real question in the comments; a form (with notice and consent); a purchase in the salon at the usual price.
- Never: like, share, repost or tag to enter, or extra entries for sharing [S26].
- Terms: use the checklist; include the Meta release and non-association line [S26]; limit to Tasmanian residents 18+ unless the owner has checked other states.
- Tasmania: free-to-play games and trade promotions are permitted; purchase-linked ones at the usual price with no entry fee [S31].

## Phase 4: Boosts (`fb-partners-promotions-boosts.md` Section 3)

- 18+ targeting for cosmetic procedures, light-based treatments, peels, microneedling, skin rejuvenation and before-and-after images [S9].
- No appearance-shaming wording; no outcome promises with timeframes [S9].
- The approver approves the exact post, budget, audience and dates. Before any lookup in the Meta ads account, say what check and why, and wait for their yes.

## Phase 5: Write and check

1. Write the post with `fb-post` structure, disclosure first where needed.
2. Run `score_facebook.py --record <piece-record>` on the text; fix every BLOCK.
3. Partner checklist (`fb-partners-promotions-boosts.md` Section 5).
4. Facebook Post Quality Score (`fb-scoring-system.md`); FG5 and FG7 are the critical gates here.

## Phase 6: Deliver

```
## Facebook partner / giveaway / boost brief
Type: [branded | giveaway | boost]   Partner: [...]   Given: [...]
Disclosure first line: "[...]"   Branded content tool: [yes, partner tagged]   Age-gate 18+: [yes/no and why]
Giveaway entry method: [...]   Terms: [attached, for the owner to check]
Boost: [audience incl. 18+, budget, dates: for the approver's approval]
Post text:
Script check:
Score:
Approval: draft only; nothing posted, entered or boosted without the approver's yes.
```
