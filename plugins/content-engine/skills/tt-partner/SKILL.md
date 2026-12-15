---
name: tt-partner
description: "TikTok creator collaborations, gifted treatments, giveaways and paid promotion for Ella Baché Hobart under TikTok's Branded Content Policy (no creator posts for cosmetic clinic, laser hair removal or medical treatments), the disclosure setting, Australian disclosure rules and Tasmanian promotion law, plus TikTok's Australian ad restrictions on cosmetic clinics. Use for \"TikTok influencer\", \"TikTok collab\", \"gifted TikTok\", \"TikTok giveaway\", \"TikTok ads\", \"Promote on TikTok\"."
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

1. Read `references/ella-bache-hobart.md` Section 5, `references/tt-partners-and-promotions.md` (all), `references/tt-content-rules.md` Sections 8 to 10.
2. Load `skin-care-expert` for any claim in a brief.
3. Not legal advice: flag uncertainty for the owner.
4. No ads-account lookups and no spend without the approver's yes on the exact check or spend.
5. Australian English, no em dashes, no emoji.
6. **Content method:** Step 0 above (routing, piece record, method check). It runs before this list.
7. **Brand voice:** load the `ella-bache-brand-voice` skill (Skill tool) whenever this skill writes, rewrites or judges any wording; it is the salon's only brand voice. Section 3 of `${CLAUDE_PLUGIN_ROOT}/skills/content/references/ella-bache-hobart.md` adds the social-media rules on top (no emoji, no exclamation marks).

# TT Partner

## Phase 1: What kind of deal is this?

| Situation | Go to |
|---|---|
| Creator gets a free or discounted treatment, payment, commission or code | Phase 2 (branded content) |
| A giveaway or competition on the salon's TikTok | Phase 3 |
| Paying TikTok to promote a video (Promote or Ads Manager) | Phase 4 |
| Swap with another Hobart business | Phase 2 (both sides disclose) |

## Phase 2: Branded content

1. **Check the service is allowed** (`tt-partners-and-promotions.md` Section 1 table). SHR/IPL, laser-type, microneedling, peels, microdermabrasion, LED and clinical facials: not allowed as creator content on TikTok [T7]. Facials generally: grey area, the owner decides. Waxing, brows, lashes, nails, tan, makeup, vouchers, Ella Baché products without medicinal claims: allowed.
2. **Brief** the creator (template in Section 1 of the reference).
3. **Disclosure:** creator turns on Branded content (shows "Paid partnership") [T6, T7] and starts the caption with "Ad" or "Gifted" [S32].
4. **Check their draft** with `score_tiktok.py --record <piece-record>` (NOTES: `creator: yes`, `disclosure: branded content`).

## Phase 3: Giveaway

1. Entry by a real comment answer; never follow or like to enter [T2].
2. Free to enter or linked to a normal purchase; Tasmanian residents 18+ [S31].
3. Terms with the TikTok non-association line (`tt-partners-and-promotions.md` Section 2).
4. Disclosure: Your brand [T3].
5. The approver approves terms and prize.

## Phase 4: Paid promotion

1. Say what would be promoted and why; wait for the approver's yes before any ads-account lookup.
2. Australia: cosmetic clinic ads are not allowed, nor microdermabrasion or tanning accelerators [T8]. Expect skin-treatment ads to be rejected; beauty services and vouchers may pass.
3. Audience 18+ only. Budget, dates and the exact video approved by the owner.
4. A rejection is final: never reword to get past review.

## Phase 5: Deliver

The brief, terms or promotion plan, the disclosure settings, the script result, and the open decisions for the owner.
