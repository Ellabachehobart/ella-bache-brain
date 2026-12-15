---
name: fb-post
description: "Write Facebook posts for Ella Baché Hobart's Page: photo posts, albums, text posts and link posts, with Facebook-native text (first line states the point, one bait-free call to action, booking details, 0 to 3 hashtags, no emoji), image guidance, a mechanical check with score_facebook.py and the Facebook Post Quality Score. Also adapts an Instagram caption into a Facebook post. Use for \"Facebook post\", \"post for Facebook\", \"FB caption\", \"Facebook text\"."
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
2. Read `references/fb-content-rules.md` (all), `references/fb-format-specs.md` Sections 4, 5 and 7, `references/fb-scoring-system.md`, and `references/fb-account-baseline.md` Sections 3 and 5 (what has worked on this Page).
3. Load the `skin-care-expert` skill for every skin, product or treatment fact.
4. Load the `ella-bache-brand-voice` skill (Skill tool) and apply it: it is the salon's brand voice. Section 3 of `ella-bache-hobart.md` adds the social-media rules that sit on top of it (no emoji, no exclamation marks).
5. Never invent prices, dates, results or reviews: `[TO CONFIRM]`.
6. Australian English, DD/MM/YYYY, no em dashes, no emoji.
7. Draft only: nothing is published or scheduled without the approver's approval.
8. **Content method:** Step 0 above (routing, piece record, method check). It runs before this list.
9. **Design:** once the approver approves the words, the image, slides, cover or document is made with `canva-design` (Ella Bache brand kit, the salon's own photos, this channel's sizes and safe zones). This skill writes the on-image text; `canva-design` never changes it.

# FB Post: Facebook-native post text

## Phase 1: Context

1. **Post type:** photo, album, text-only, or link post (`fb-format-specs.md` Section 10 helps choose).
2. **Topic and reader:** what it's about and who it's for.
3. **Visual:** what the photo shows. Is it the salon's own (filmed or photographed in the salon)? Head-office images are deprioritised as unoriginal [S13]: suggest a salon photo instead.
4. **People:** client consent and therapist agreement for anyone shown or named.
5. **Goal:** book, message, RSVP, read, or simply useful.
6. **Adapting from Instagram?** Read the Instagram caption, then rewrite: keep the facts, drop Instagram hashtags, "link in bio", "Save this" and the 500-character padding; keep a comment keyword only if the approver chooses it (flag it: `conversion-pipeline.md Section 6`).

Ask the owner once for anything missing.

## Phase 2: Write

Use the structure and templates in `fb-content-rules.md` Sections 2 and 7:
1. First line: the point and who it's for (`fb-hook` types).
2. Body: one useful idea in short paragraphs.
3. Local detail.
4. One call to action from the safe list (Section 3).
5. Contact line if booking is the goal: "(03) 6234 2379 | 7 Criterion Street, Hobart"; for online booking, say which category to look under.
6. 0 to 3 hashtags, only if useful.

**Link posts:** first line says plainly what's on the page; the link carries a UTM (`fb-page-and-conversion.md` Section 4); only fast salon pages with the answer on them [S1, S7].

**Offers:** price, dates and inclusions only if confirmed; terms line. Purchase-linked draws or giveaways go to `fb-partner` (Meta promotion rules and Tasmanian law).

## Phase 3: Image guidance

- Upload 2048 px on the long edge, 4:5 or 1:1, JPG sRGB (PNG for text-heavy graphics) (`fb-format-specs.md` Section 4; practical, not a Meta spec).
- Little text on the image; the post text carries the detail.
- Albums: the first image is the hook; 3 to 6 images.
- Never a bare photo: posts without text had median reach 74 vs 200 with text on this Page (D1).

## Phase 4: Check and score

1. Save the text and run `python3 ${CLAUDE_PLUGIN_ROOT}/skills/content/scripts/score_facebook.py post.txt --record <piece-record>` (add `--link-post` for link posts). Fix every BLOCK and HIGH item.
2. Score with `fb-scoring-system.md`. Any gate failure blocks delivery. Deliver at 80+.

## Phase 5: Deliver

```
## Facebook post: [topic]
Type: [photo | album | text | link]   Goal: [...]
Image: [what it shows; salon's own: yes/no; consent: confirmed/needed]

[Post text, ready to paste]

Script check: [result]
Facebook Post Quality Score: __/100 [band] (category breakdown)
Suggested time: [Facebook best time, fb-account-baseline.md Section 7]
Approval: draft only.
```

## Anti-patterns

| Don't | Why |
|---|---|
| Paste the Instagram caption | Instagram wording and hashtags don't work on Facebook |
| Bait CTAs (like, tag, share, comment a word) | Demoted; repeat use demotes the Page [S6, S30] |
| Bare photo or several photos within minutes | Weakest posts on this Page (D1); Facebook mixes Feed content [S1] |
| Link in a photo post | Meta: captions without links perform best [S12] |
| Head-office image or blog as the whole post | Unoriginal [S13] |
| Emoji | The business's rule |
