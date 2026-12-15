---
name: li-video
description: "LinkedIn video for Ella Baché Hobart: 30 to 90 second videos for a professional audience (the owners on running the salon, a therapist on her craft, a workplace-wellbeing explainer), captions on, custom thumbnail, safe zones, post text and the LinkedIn score. Re-cuts TikTok, Instagram or Facebook footage for LinkedIn. Use for \"LinkedIn video\", \"video for LinkedIn\"."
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

1. Read `references/ella-bache-hobart.md`.
2. Load the `skin-care-expert` skill for every skin, product or treatment fact.
3. Load the `ella-bache-brand-voice` skill (Skill tool) and apply it: it is the salon's brand voice. Section 3 of `ella-bache-hobart.md` adds the social-media rules that sit on top of it (no emoji, no exclamation marks). For a post the owners will publish as themselves, use their writing-style profile if one exists, and write in their voice.
4. Never invent numbers, prices, quotes or results: `[TO CONFIRM]`. Never use the salon's financial figures unless the owner asks at the time.
5. Australian English, DD/MM/YYYY, no em dashes, no emoji.
6. Draft only: nothing is posted or scheduled without the approver's approval. Posts as the owners are theirs to send.
7. Read `references/li-format-specs.md` Section 4, `references/li-content-rules.md`, `references/li-scoring-system.md`.
8. **Content method:** Step 0 above (routing, piece record, method check). It runs before this list.
9. **Design:** once the approver approves the words, the image, slides, cover or document is made with `canva-design` (Ella Bache brand kit, the salon's own photos, this channel's sizes and safe zones). This skill writes the on-image text; `canva-design` never changes it.

# LI Video

## Phase 1: Fit

LinkedIn video works when it's about work: how the salon runs, a craft explained by the person who does it, a decision and why. Not a treatment ad, not a trend.

## Phase 2: Script

- First 3 seconds: the point on screen and spoken.
- 30 to 90 seconds (practical; LinkedIn allows 3 s to 15 min [L12]). 4:5 or 9:16 for mobile, 16:9 if it's a desk-style talk.
- Captions on (auto or file) [L12]; most viewers watch muted.
- Keep text and logos away from all edges [L12].
- Custom thumbnail with a short title [L12].
- The caption must match the video (LinkedIn names mismatched videos as bait [L2]).
- Re-using TikTok footage: re-check the music licence (TikTok commercial sounds are for TikTok only); use original audio.

## Phase 3: Post text

As `li-post` Phase 2. Run `score_linkedin.py post.txt --with-image --record <piece-record>`.

## Phase 4: Score and deliver

```
## LinkedIn video: [topic]
Length / ratio / captions / thumbnail
| Time | Picture | On-screen | Spoken |
Post text: [...]
Script check / Score / Approval: draft only
```
