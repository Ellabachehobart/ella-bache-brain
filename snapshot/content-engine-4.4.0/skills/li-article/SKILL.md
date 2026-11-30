---
name: li-article
description: "LinkedIn articles and newsletters for Ella Baché Hobart: long-form pieces (600 to 1,500 words) for Rory, Katie or the Page, built on the salon's real experience, plus newsletter eligibility (Pages need more than 150 followers) and how to repurpose a Skin Journal blog post for LinkedIn. Use for \"LinkedIn article\", \"LinkedIn newsletter\", \"long post for LinkedIn\"."
allowed-tools:
- Read
- Write
- Bash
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
7. Read `references/li-format-specs.md` Section 6, `references/li-content-rules.md`, `references/li-ranking.md` Section 3, `references/li-account-baseline.md` Section 3.
8. **Content method:** read `${CLAUDE_PLUGIN_ROOT}/skills/content/references/content-method.md` (where this skill sits, how much of the method the piece needs). If a content brief (backward design quick mode), a Card A research sheet or a Card C story already exists for this topic, use it and don't redo the research. Section 2 of that file says how much of the method this piece needs (a single post is quick mode; a Reel or video adds Card A and Card C's 7-beat spine; Card D only for sales pieces). This skill's own rules, gates and score still decide the finished piece.


# LI Article

## Phase 1: Where it goes

- **Page newsletter:** only when the Page has more than 150 followers and LinkedIn grants access [L17]. Not yet (D3).
- **Rory's or Katie's personal newsletter or article:** open to all members [L17]; their decision and their voice.
- **Page article:** a one-off long piece from the Page.

## Phase 2: Outline

Title (specific), the reader, the real experience it's built on, 3 to 5 sections with a salon detail each, the takeaway, how to contact. From a Skin Journal post: keep the facts, add the business or workplace angle, don't paste it (LinkedIn holds back recycled content [L2]).

## Phase 3: Write

600 to 1,500 words. Plain headings, short paragraphs. Claims rules apply (`li-content-rules.md` Section 7). Every number confirmed.

## Phase 4: Share post

A short `li-post` to share the article: the first line, why it's worth reading, the link. Run `score_linkedin.py` on both the share post and the article text.

## Phase 5: Deliver

Title, outline, full draft, share post, script results, score, approval note.
