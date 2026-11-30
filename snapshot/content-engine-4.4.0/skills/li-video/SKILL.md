---
name: li-video
description: "LinkedIn video for Ella Baché Hobart: 30 to 90 second videos for a professional audience (Rory or Katie on running the salon, a therapist on her craft, a workplace-wellbeing explainer), captions on, custom thumbnail, safe zones, post text and the LinkedIn score. Re-cuts TikTok, Instagram or Facebook footage for LinkedIn. Use for \"LinkedIn video\", \"video for LinkedIn\"."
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
7. Read `references/li-format-specs.md` Section 4, `references/li-content-rules.md`, `references/li-scoring-system.md`.
8. **Content method:** read `${CLAUDE_PLUGIN_ROOT}/skills/content/references/content-method.md` (where this skill sits, how much of the method the piece needs). If a content brief (backward design quick mode), a Card A research sheet or a Card C story already exists for this topic, use it and don't redo the research. Section 2 of that file says how much of the method this piece needs (a single post is quick mode; a Reel or video adds Card A and Card C's 7-beat spine; Card D only for sales pieces). This skill's own rules, gates and score still decide the finished piece.
9. **Design:** once Rory approves the words, the image, slides, cover or document is made with `canva-design` (Ella Bache brand kit, the salon's own photos, this channel's sizes and safe zones). This skill writes the on-image text; `canva-design` never changes it.

# LI Video

## Phase 1: Fit

LinkedIn video works when it's about work: how the salon runs, a craft explained by the person who does it, a decision and why. Not a treatment ad, not a trend.

## Phase 2: Script

- First 3 seconds: the point on screen and spoken.
- 30 to 90 seconds (practical; LinkedIn allows 3 s to 15 min [L12]). 4:5 or 9:16 for mobile, 16:9 if it's a desk-style talk.
- Captions on (auto or file) [L12]; most viewers watch muted.
- Keep text and logos away from all edges [L12].
- Custom thumbnail with a short title [L12].
- The caption must match the video (LinkedIn names mismatched videos as bait [L2]).
- Re-using TikTok footage: re-check the music licence (TikTok commercial sounds are for TikTok only); use original audio.

## Phase 3: Post text

As `li-post` Phase 2. Run `score_linkedin.py post.txt --with-image`.

## Phase 4: Score and deliver

```
## LinkedIn video: [topic]
Length / ratio / captions / thumbnail
| Time | Picture | On-screen | Spoken |
Post text: [...]
Script check / Score / Approval: draft only
```
