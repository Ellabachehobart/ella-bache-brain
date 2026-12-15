---
name: tt-video
description: "Complete TikTok video production for Ella Baché Hobart: scored hook, timed script with on-screen text and spoken lines, sound plan from TikTok's Commercial Music Library or original audio, searchable caption, disclosure setting, cover frame, filming rules, a mechanical check with score_tiktok.py and the TikTok Video Quality Score. Also turns an Instagram Reel or Facebook reel into a TikTok-native video. Use for \"TikTok\", \"TikTok video\", \"script for TikTok\", \"make this a TikTok\"."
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
2. Read `references/tt-ranking.md`, `references/tt-content-rules.md` (all), `references/tt-format-specs.md` Sections 1 to 3, `references/tt-scoring-system.md` and `references/tt-account-baseline.md` Sections 2 to 4.
3. Load the `skin-care-expert` skill for every skin, product or treatment fact.
4. Load the `ella-bache-brand-voice` skill (Skill tool) and apply it: it is the salon's brand voice. Section 3 of `ella-bache-hobart.md` adds the social-media rules that sit on top of it (no emoji, no exclamation marks).
5. Never invent prices, dates, results or reviews: `[TO CONFIRM]`.
6. Australian English, DD/MM/YYYY, no em dashes, no emoji.
7. Draft only: nothing is posted or scheduled without the approver's approval.
8. **Content method:** Step 0 above (routing, piece record, method check). It runs before this list.
9. **Design:** once the approver approves the words, the image, slides, cover or document is made with `canva-design` (Ella Bache brand kit, the salon's own photos, this channel's sizes and safe zones). This skill writes the on-image text; `canva-design` never changes it.

# TT Video: TikTok-native video

## Phase 1: Context

1. **Topic and viewer:** what it's about, and the stranger in Hobart it's for (`tt-content-rules.md` Section 1).
2. **Search phrase:** the words someone would type (use `tt-search` for anything important).
3. **Who is on camera:** therapist (with her agreement), Katie, or a consenting client. Under-18 clients: avoid (`tt-content-rules.md` Section 8).
4. **Allowed subject?** Check `tt-content-rules.md` Section 8 and `tt-ranking.md` Section 4. Stop and say so if it's microneedling promotion, intimate waxing, extractions, or a before-and-after without consent.
5. **Goal:** learn, book, ask a question.
6. **Source footage:** filmed for TikTok, or adapting an Instagram or Facebook video? If adapting, plan a re-cut of the first 2 seconds, a clean export with no watermark, and new sound [T2, T18].

Ask the owner once for anything missing.

## Phase 2: Hook

Run `tt-hook` (or follow it inline): 3 hook options, scored; pick the best. The hook = first picture + first on-screen text + first spoken words, all saying the same thing in 2 seconds.

## Phase 3: Script

Use the structure in `tt-content-rules.md` Section 2 and a template from Section 11.

```
| Time | Picture | On-screen text | Spoken |
|---|---|---|---|
| 0-2 s | ... | [search phrase] | [point] |
| 2-5 s | ... | ... | ... |
| ... | ... | ... | ... |
| last 2-3 s | ... | ... | [next step or loop] |
```

Length: 15 to 35 seconds for education unless our own watch-time data says otherwise [T9]. 3 minutes or less so Metricool can post it [T11].

## Phase 4: Sound

- Original audio (the therapist talking) is the default.
- Background music: a **Commercial Music Library** sound only (a Business Account sees only these) [T18]. Name the sound if the owner has picked one; otherwise write "commercial sound, calm, low under voice".
- Never a chart or trending song. Commercial sounds are cleared for TikTok only: if the footage will also go to Instagram or Facebook, export a version without music.

## Phase 5: Caption, cover and settings

- Caption per `tt-content-rules.md` Section 5: searchable first line, one useful detail, one safe call to action (Section 6), phone number if booking is the goal, 3 to 5 hashtags. 2,200 characters or less [T13].
- Cover: the frame that shows the subject with the on-screen title.
- Disclosure: **Your brand** on if the video promotes a service, price, offer or booking [T3, T6].
- Auto captions on; check names and Ella Baché spelling.
- AI label only if any realistic AI imagery is used (default: none).

## Phase 6: Check and score

1. Save as a labelled file (CAPTION, ON-SCREEN, SPOKEN, NOTES with `sound:` and `disclosure:`) and run `python3 ${CLAUDE_PLUGIN_ROOT}/skills/content/scripts/score_tiktok.py video.txt --record <piece-record>`. Fix every BLOCK and HIGH item.
2. Score with `tt-scoring-system.md`. Any gate failure blocks delivery. Deliver at 80+.

## Phase 7: Deliver

```
## TikTok video: [topic]
Search phrase: [...]   Goal: [...]   Length: [s]
On camera: [who; consent: confirmed/needed]

### Hook
[picture / on-screen / spoken]

### Script
[table]

### Sound
[original audio / commercial sound name]

### Caption (ready to paste)
[caption]

Cover: [frame]   Disclosure: Your brand [on/off and why]   Auto captions: on
Script check: [result]
TikTok Video Quality Score: __/100 [band] (category breakdown)
Suggested time: [test window, tt-account-baseline.md Section 5]
Approval: draft only.
```

## Anti-patterns

- Uploading an Instagram Reel as it is (watermark, Instagram caption, licensed-for-Instagram music) [T2, T18]
- "Hi guys" intros, logo intros, slow pans before the point
- Trending chart songs [T18]
- "Follow for part 2" without a part 2 [T2]
- Fast or dramatic result promises, "laser", microneedling promotion [T3, T4]
- Bodies in underwear, intimate waxing, minors in formal dresses [T5]
