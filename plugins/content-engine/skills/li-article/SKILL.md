---
name: li-article
description: "LinkedIn articles and newsletters for Ella Baché Hobart: long-form pieces (600 to 1,500 words) for the owner, Katie or the Page, built on the salon's real experience, plus newsletter eligibility (Pages need more than 150 followers) and how to repurpose a Skin Journal blog post for LinkedIn. Use for \"LinkedIn article\", \"LinkedIn newsletter\", \"long post for LinkedIn\"."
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
7. Read `references/li-format-specs.md` Section 6, `references/li-content-rules.md`, `references/li-ranking.md` Section 3, `references/li-account-baseline.md` Section 3.
8. **Content method:** Step 0 above (routing, piece record, method check). It runs before this list.


# LI Article

## Phase 1: Where it goes

- **Page newsletter:** only when the Page has more than 150 followers and LinkedIn grants access [L17]. Not yet (D3).
- **The owner's or Katie's personal newsletter or article:** open to all members [L17]; their decision and their voice.
- **Page article:** a one-off long piece from the Page.

## Phase 2: Outline

Title (specific), the reader, the real experience it's built on, 3 to 5 sections with a salon detail each, the takeaway, how to contact. From a Skin Journal post: keep the facts, add the business or workplace angle, don't paste it (LinkedIn holds back recycled content [L2]).

## Phase 3: Write

600 to 1,500 words. Plain headings, short paragraphs. Claims rules apply (`li-content-rules.md` Section 7). Every number confirmed.

## Phase 4: Share post

A short `li-post` to share the article: the first line, why it's worth reading, the link. Run `score_linkedin.py --record <piece-record>` on both the share post and the article text.

## Phase 5: Deliver

Title, outline, full draft, share post, script results, score, approval note.
