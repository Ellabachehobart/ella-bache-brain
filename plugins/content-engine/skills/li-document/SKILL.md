---
name: li-document
description: "Plan LinkedIn document posts (swipeable PDF carousels) for Ella Baché Hobart: title, 5 to 10 pages with one point and one salon detail each, page size, the post text, and the LinkedIn score. Good for gift-voucher guides for employers, team culture stories and 'what we learned' pieces. Use for \"LinkedIn carousel\", \"LinkedIn document\", \"LinkedIn PDF\"."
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
7. Read `references/li-format-specs.md` Section 3, `references/li-content-rules.md` (template E), `references/li-scoring-system.md`.
8. **Content method:** read `${CLAUDE_PLUGIN_ROOT}/skills/content/references/content-method.md` (where this skill sits, how much of the method the piece needs). If a content brief (backward design quick mode), a Card A research sheet or a Card C story already exists for this topic, use it and don't redo the research. Section 2 of that file says how much of the method this piece needs (a single post is quick mode; a Reel or video adds Card A and Card C's 7-beat spine; Card D only for sales pieces). This skill's own rules, gates and score still decide the finished piece.
9. **Design:** once Rory approves the words, the image, slides, cover or document is made with `canva-design` (Ella Bache brand kit, the salon's own photos, this channel's sizes and safe zones). This skill writes the on-image text; `canva-design` never changes it.

# LI Document

## Phase 1: Plan

- Title (required [L14]): specific, under 60 characters (practical).
- 5 to 10 pages (limit 300 pages, 100 MB [L14]). 1080 x 1350 or 1080 x 1080 per page (practical; not published).
- Page 1: the question or promise to the reader. One point per page with a salon detail. Last page: who the salon is and how to contact.
- Fonts large enough to read on a phone; the salon's Canva brand kit; real salon photos where possible.
- Viewers can download the PDF [L14]: nothing private in it, no client names without consent.
- Can't be edited after posting [L14]: proof every page.

## Phase 2: Post text

2 to 4 sentences: why the salon made it, what's in it, the next step. Run `score_linkedin.py post.txt --document`.

## Phase 3: Build

Draft page text here. For the design, use Canva (brand kit) as a PDF; Rory approves the PDF before posting.

## Phase 4: Score and deliver

Score the document and post together with `li-scoring-system.md`. Deliver at 80+:
```
## LinkedIn document: [title]
| Page | Heading | Text | Visual |
Post text: [...]
Script check / Score / Approval: draft only
```
