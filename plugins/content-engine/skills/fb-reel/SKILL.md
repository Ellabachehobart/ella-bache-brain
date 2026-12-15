---
name: fb-reel
description: "Complete Facebook Reel production for Ella Baché Hobart's Facebook Page: hook variants, timed script, Facebook post text (no Instagram leftovers), cover, route check (Metricool 3 to 90 s, 9:16, or longer posted in the app), and the Facebook Post Quality Score. Built on Meta's published Reels ranking (watch time, completion, originality). Use for \"Facebook reel\", \"FB video\", \"video for Facebook\"."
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

1. Read `references/ella-bache-hobart.md` (voice, services, team, claims and disclosure rules, calendar, approval rules).
2. Read `references/fb-ranking.md` Sections 4 and 6, `references/fb-format-specs.md` Sections 1, 2 and 7, `references/fb-content-rules.md`, `references/fb-scoring-system.md`.
3. Load the `skin-care-expert` skill for every skin, ingredient, product or treatment fact.
4. Load the `ella-bache-brand-voice` skill (Skill tool) and apply it: it is the salon's brand voice. Section 3 of `ella-bache-hobart.md` adds the social-media rules that sit on top of it (no emoji, no exclamation marks).
5. Never invent prices, stock, features, results or reviews: `[TO CONFIRM]`.
6. Australian English, DD/MM/YYYY, Hobart times, no em dashes, no emoji.
7. Nothing is scheduled or published without the approver's approval of the exact reel, text, date and time.
8. **Content method:** Step 0 above (routing, piece record, method check). It runs before this list.
9. **Design:** once the approver approves the words, the image, slides, cover or document is made with `canva-design` (Ella Bache brand kit, the salon's own photos, this channel's sizes and safe zones). This skill writes the on-image text; `canva-design` never changes it.

# FB Reel: a Facebook-native reel package

## Phase 1: Source and route

1. **New reel or an existing Instagram reel?** If the salon already made it for Instagram, keep the video (the salon's own content can go on any of its profiles [S12]) and do Phases 4 to 7 only. If it's head-office or someone else's video, stop: re-uploading content the salon wasn't involved in creating is deprioritised [S13]. Plan a salon-filmed version instead.
2. **Route:** through Metricool (scheduled) = 9:16, 1080 x 1920, 3 to 90 seconds [S14]. Longer than 90 seconds = posted by hand in the Facebook app [S15]. Default target 15 to 60 seconds.
3. **Goal and length** [S10]:

| Goal | Length |
|---|---|
| Reach people who don't follow the Page (myth-bust, one tip) | 10 to 30 s |
| Engage followers (client story, treatment walk-through, meet the therapist) | 30 to 90 s |
| Long explainer (rare) | Over 90 s, app only |

4. If the topic is vague, ask the owner one question.

## Phase 2: Hooks

Use `fb-hook` rules. Generate 3 variants (spoken line, on-screen text, first frame). Facebook-specific: the hook must state the point, not withhold it (clickbait [S7]); no "Like if..." or "Tag a friend" in speech or on screen (engagement bait in video audio is demoted [S30]). A comment keyword stays only if the approver chooses it (flag it: `conversion-pipeline.md Section 6`).

## Phase 3: Script

| Segment | Time (30 s reel) | Purpose |
|---|---|---|
| Hook | 0 to 3 s | The point and who it's for |
| Why it matters | 3 to 10 s | The problem the viewer recognises |
| The useful part | 10 to 24 s | Specific steps, checked with `skin-care-expert` |
| Payoff and action | 24 to 30 s | One takeaway; "Call (03) 6234 2379" or "Message us" |

Rules: one person speaking to camera (a therapist who has agreed); short spoken sentences; mark on-screen text separately; no filler opener; no title card in the first 3 seconds; text inside X 70 to 1010, Y 150 to 1570 (`fb-format-specs.md` Section 2). Watch-time and completion by others are named Reels predictions [S3]: cut anything that doesn't earn its seconds.

## Phase 4: Facebook post text

Follow `fb-content-rules.md` Section 2: first line states the point; 40 to 120 words; one bait-free CTA; phone number if booking is the goal; 0 to 3 hashtags; no link; no emoji; no "link in bio"; a comment keyword only if the approver chooses it (flag it: `conversion-pipeline.md Section 6`). If adapting an Instagram reel, rewrite the text, don't paste the caption.

## Phase 5: Cover and production notes

- Cover: a clear frame of the therapist or result with 3 to 5 words, chosen at upload [S15].
- Export: MP4, H.264, 1080 x 1920, fixed frame rate, AAC 48 kHz [S14]. No watermarks from other apps [S12].
- Music: licensed audio only; a copyright match can restrict the reel [S14].
- Location: tag 7 Criterion Street, Hobart [S14].
- Consent: every client and therapist shown has agreed; before-and-after needs written consent and head-office approval.

## Phase 6: Score

1. Run `python3 ${CLAUDE_PLUGIN_ROOT}/skills/content/scripts/score_facebook.py <text-file> --record <piece-record>` on the post text (and on the spoken script) and record the result.
2. Score the full Facebook Post Quality Score (`fb-scoring-system.md`). Any gate failure blocks delivery. Under 80: fix the weakest category and re-score.

## Phase 7: Deliver

```
## Facebook Reel: [topic]
Route: [Metricool, 3 to 90 s | Facebook app, long]   Length: [s]   Goal: [reach | engage]
Source: [new salon footage | salon's Instagram reel of DD/MM/YYYY]

### Hooks (3)
### Script (timed: spoken, on-screen, visual)
### Facebook post text
### Cover
### Production notes
### Facebook Post Quality Score (with script check)
### Suggested time: [from fb-account-baseline.md Section 7]
Approval: draft only. Nothing is scheduled until the approver approves; then it goes to Metricool for review.
```
