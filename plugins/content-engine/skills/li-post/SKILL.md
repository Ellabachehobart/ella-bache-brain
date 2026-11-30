---
name: li-post
description: "Write LinkedIn posts for Ella Baché Hobart's Page, or for Rory or Katie to post as themselves: text, single-image and multi-image posts with a first line that works before 'see more', a real salon-specific detail (LinkedIn holds back generic AI content), one genuine question or next step, 0 to 3 hashtags, a mechanical check with score_linkedin.py and the LinkedIn Post Quality Score. Adapts content from other channels into LinkedIn-native posts. Use for \"LinkedIn post\", \"post for LinkedIn\", \"write this for LinkedIn\"."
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

## Before you start

1. Read `references/ella-bache-hobart.md`.
2. Load the `skin-care-expert` skill for every skin, product or treatment fact.
3. Load the `ella-bache-brand-voice` skill (Skill tool) and apply it: it is the salon's brand voice. Section 3 of `ella-bache-hobart.md` adds the social-media rules that sit on top of it (no emoji, no exclamation marks). For a post Rory or Katie will publish as themselves, use their writing-style profile if one exists, and write in their voice.
4. Never invent numbers, prices, quotes or results: `[TO CONFIRM]`. Never use the salon's financial figures unless Rory asks at the time.
5. Australian English, DD/MM/YYYY, no em dashes, no emoji.
6. Draft only: nothing is posted or scheduled without Rory's approval. Posts as Rory or Katie are theirs to send.
7. Read `references/li-ranking.md`, `references/li-content-rules.md` (all), `references/li-format-specs.md` Sections 1 and 2, `references/li-scoring-system.md`.
8. **Content method:** read `${CLAUDE_PLUGIN_ROOT}/skills/content/references/content-method.md` (where this skill sits, how much of the method the piece needs). If a content brief (backward design quick mode), a Card A research sheet or a Card C story already exists for this topic, use it and don't redo the research. Section 2 of that file says how much of the method this piece needs (a single post is quick mode; a Reel or video adds Card A and Card C's 7-beat spine; Card D only for sales pieces). This skill's own rules, gates and score still decide the finished piece.
9. **Design:** once Rory approves the words, the image, slides, cover or document is made with `canva-design` (Ella Bache brand kit, the salon's own photos, this channel's sizes and safe zones). This skill writes the on-image text; `canva-design` never changes it.

# LI Post

## Phase 1: Context

1. **Who posts:** the Page, Rory, or Katie (`li-ranking.md` Section 4).
2. **Reader:** one from `li-content-rules.md` Section 1 (employers, business owners, therapists, partners, professionals as clients).
3. **The real detail:** what happened, what was decided, a number or quote. Ask Rory for it if he hasn't given one. No real detail, no post [L5].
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

1. Run `python3 ${CLAUDE_PLUGIN_ROOT}/skills/content/scripts/score_linkedin.py post.txt` (`--with-image` if there's an image or video). Fix every BLOCK and HIGH.
2. Score with `li-scoring-system.md`. Gate failure blocks delivery. Deliver at 80+.

## Phase 5: Deliver

```
## LinkedIn post: [topic]
Posted by: [Page / Rory / Katie]   Reader: [...]   Goal: [...]
Visual: [...; alt text]
Real detail: [what; confirmed by Rory: yes/needed]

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
