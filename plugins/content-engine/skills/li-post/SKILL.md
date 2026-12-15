---
name: li-post
description: "Write LinkedIn posts for Ella Baché Hobart's Page, or for the owners to post as themselves: text, single-image and multi-image posts with a first line that works before 'see more', a real salon-specific detail (LinkedIn holds back generic AI content), one genuine question or next step, 0 to 3 hashtags, a mechanical check with score_linkedin.py and the LinkedIn Post Quality Score. Adapts content from other channels into LinkedIn-native posts. Use for \"LinkedIn post\", \"post for LinkedIn\", \"write this for LinkedIn\"."
allowed-tools:
- Read
- Write
- Edit
- Bash
- Grep
- Glob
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
7. Read `references/li-ranking.md`, `references/li-content-rules.md` (all), `references/li-format-specs.md` Sections 1 and 2, `references/li-scoring-system.md`.
8. **Content method:** Step 0 above (routing, piece record, method check). It runs before this list.
9. **Design:** once the approver approves the words, the image, slides, cover or document is made with `canva-design` (Ella Bache brand kit, the salon's own photos, this channel's sizes and safe zones). This skill writes the on-image text; `canva-design` never changes it.

# LI Post

## Phase 1: Context

1. **Who posts:** the Page or an owner (`li-ranking.md` Section 4).
2. **Reader:** one from `li-content-rules.md` Section 1 (employers, business owners, therapists, partners, professionals as clients).
3. **The real detail:** what happened, what was decided, a number or quote. Ask the owner for it if they haven't given one. No real detail, no post [L5].
4. **Goal:** voucher orders, hires, partnerships, trust, a booking.
5. **Visual:** salon's own photo(s), a document (`li-document`), a video (`li-video`), or text only. A link or an image, not both [L12, L13].
6. **Adapting from Instagram, Facebook or the blog?** Keep the fact; rewrite for a professional reader; drop "link in bio", Reel wording, hashtag blocks, offers framed as giveaways.

## Phase 2: Write

1. First line (within about 140 characters): the point or the situation, for the reader (`li-hook` for options).
2. The real detail.
3. The lesson or use.
4. One genuine question or one next step (`li-content-rules.md` Section 4).
5. Contact line if the goal is an order or booking.
6. 0 to 3 topic hashtags [L19].

Short paragraphs, blank lines between. 600 to 1,300 characters for a story; 200 to 500 for news. Up to 3,000 [L18].

## Phase 3: Visual guidance

- Single image: 1080 x 1350 (4:5) or 1080 x 1080; alt text written [L13].
- Collage: 3 or 4 of the salon's own photos [L9]; the first image sets the layout [L13].
- No stock image as the only visual; no client photos without consent; no body or waxing images.

## Phase 4: Check and score

1. Run `python3 ${CLAUDE_PLUGIN_ROOT}/skills/content/scripts/score_linkedin.py post.txt --record <piece-record>` (`--with-image` if there's an image or video). Fix every BLOCK and HIGH.
2. Score with `li-scoring-system.md`. Gate failure blocks delivery. Deliver at 80+.

## Phase 5: Deliver

```
## LinkedIn post: [topic]
Posted by: [Page / the owner / Katie]   Reader: [...]   Goal: [...]
Visual: [...; alt text]
Real detail: [what; confirmed by the owner: yes/needed]

[Post text, ready to paste]

Script check: [result]
LinkedIn Post Quality Score: __/100 [band]
Suggested time: [test window, li-account-baseline.md Section 5]
Approval: draft only.
```

## Anti-patterns

- Generic tip lists with no salon detail [L5]
- "Excited to announce", buzzwords
- "Comment to agree", "Agree?", like or repost requests, reaction polls [L2, L7]
- Giveaways of any kind [L6]
- Financial figures; invented numbers
- Hashtag blocks
