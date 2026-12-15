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
7. Read `references/li-format-specs.md` Section 3, `references/li-content-rules.md` (template E), `references/li-scoring-system.md`.
8. **Content method:** Step 0 above (routing, piece record, method check). It runs before this list.
9. **Design:** once the approver approves the words, the image, slides, cover or document is made with `canva-design` (Ella Bache brand kit, the salon's own photos, this channel's sizes and safe zones). This skill writes the on-image text; `canva-design` never changes it.

# LI Document

## Phase 1: Plan

- Title (required [L14]): specific, under 60 characters (practical).
- 5 to 10 pages (limit 300 pages, 100 MB [L14]). 1080 x 1350 or 1080 x 1080 per page (practical; not published).
- Page 1: the question or promise to the reader. One point per page with a salon detail. Last page: who the salon is and how to contact.
- Fonts large enough to read on a phone; the salon's Canva brand kit; real salon photos where possible.
- Viewers can download the PDF [L14]: nothing private in it, no client names without consent.
- Can't be edited after posting [L14]: proof every page.

## Phase 2: Post text

2 to 4 sentences: why the salon made it, what's in it, the next step. Run `score_linkedin.py post.txt --document --record <piece-record>`.

## Phase 3: Build

Draft page text here. For the design, use Canva (brand kit) as a PDF; the approver approves the PDF before posting.

## Phase 4: Score and deliver

Score the document and post together with `li-scoring-system.md`. Deliver at 80+:
```
## LinkedIn document: [title]
| Page | Heading | Text | Visual |
Post text: [...]
Script check / Score / Approval: draft only
```
