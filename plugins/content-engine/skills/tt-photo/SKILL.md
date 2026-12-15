---
name: tt-photo
description: "Plan TikTok photo posts (photo mode carousels) for Ella Baché Hobart: up to 35 images, a 90-character title, a description up to 4,000 characters, one line of text per photo, Commercial Music Library or auto-added music, disclosure setting and the TikTok score. Use for \"TikTok carousel\", \"TikTok photo post\", \"photo mode\", \"TikTok slideshow\"."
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

1. Read `references/ella-bache-hobart.md`, `references/tt-format-specs.md` Section 4, `references/tt-content-rules.md` Sections 5 to 10 and template D, and `references/tt-scoring-system.md`.
2. Load `skin-care-expert` for every fact.
3. Australian English, no em dashes, no emoji. Draft only.
4. **Content method:** Step 0 above (routing, piece record, method check). It runs before this list.
5. **Brand voice:** load the `ella-bache-brand-voice` skill (Skill tool) whenever this skill writes, rewrites or judges any wording; it is the salon's only brand voice. Section 3 of `${CLAUDE_PLUGIN_ROOT}/skills/content/references/ella-bache-hobart.md` adds the social-media rules on top (no emoji, no exclamation marks).
6. **Design:** once the approver approves the words, the image, slides, cover or document is made with `canva-design` (Ella Bache brand kit, the salon's own photos, this channel's sizes and safe zones). This skill writes the on-image text; `canva-design` never changes it.

# TT Photo: TikTok photo posts

Use for checklists, step-by-step routines, package explainers and "what to expect" guides. Not for stock photo slideshows: low-quality or unoriginal material isn't recommended [T2].

## Phase 1: Plan

- Title (90 characters or less [T12]): the searchable point. "Before your spray tan in Hobart: 5 things".
- 5 to 10 photos is the practical range (up to 35 allowed [T12]). Photo 1 is the cover and carries the title text.
- One idea per photo, one short line of text, large and inside the central area.
- Photos are the salon's own (therapists, products on the salon's bench, the room). Head-office images only as a background with new text and a salon photo alongside.
- Last photo: how to book (phone, address).
- Size: 1080 x 1920 (or 1080 x 1350), JPEG, up to 20 MB each [T11].

## Phase 2: Description

Up to 4,000 characters [T12]; most should be 2 to 5 sentences: the steps in text, then booking details, then 3 to 5 hashtags. Safe call to action (`tt-content-rules.md` Section 6).

## Phase 3: Sound and settings

Music: a commercial sound, or leave TikTok's auto-added music on (the scheduler can turn it on [T12]); check it's a commercial sound before posting. Disclosure: Your brand if it promotes a service [T3].

## Phase 4: Check and score

Run `python3 ${CLAUDE_PLUGIN_ROOT}/skills/content/scripts/score_tiktok.py photo.txt --photo --record <piece-record>` (put the title under TITLE: and the description under CAPTION:). Score with `tt-scoring-system.md` (judge the Hook on photo 1 and the title). Deliver at 80+.

## Phase 5: Deliver

```
## TikTok photo post: [topic]
Title: [...] ([n]/90)
| # | Photo | Text on photo |
Description (ready to paste): [...]
Music: [...]   Disclosure: [...]
Script check / Score / Suggested time / Approval: draft only
```
