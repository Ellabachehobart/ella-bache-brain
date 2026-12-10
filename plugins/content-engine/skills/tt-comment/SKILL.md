---
name: tt-comment
description: "TikTok comment and message replies for Ella Baché Hobart: sorts comments (questions, prices, bookings, medical, complaints, spam), drafts short replies or video-reply ideas in the salon's voice under Australian claims rules, and recommends comment filter settings. Replies are drafts for the approver. Use for \"TikTok comments\", \"reply to TikTok\", \"TikTok DMs\"."
allowed-tools:
- Read
- Write
- Bash
- Skill
---

> Reference files named `references/*.md` live in the main content skill: `${CLAUDE_PLUGIN_ROOT}/skills/content/references/`. Scripts live in `${CLAUDE_PLUGIN_ROOT}/skills/content/scripts/`.

## Step 0: replies are operational pieces

Replies to comments, messages and reviews are the **operational path** (`${CLAUDE_PLUGIN_ROOT}/skills/content/references/content-method.md` Section 2): no campaign, but the hub still applies (verified facts, brand voice, claims rules, the approver's approval). For a batch of replies, one piece record with `audience_job: Operational` and `campaign: OPERATIONAL` covers the batch. Each doubt about booking is named with `online-objection-handling` Respond mode and logged back to Card A. A reply that turns into an offer or a promotion is not operational: it needs an approved campaign.

## Before you start

1. Read `references/tt-community.md` (all), `references/comment-responder.md` (categories and escalation), `references/ella-bache-hobart.md` Sections 3 and 5.
2. Load `skin-care-expert` for any skin answer.
3. No emoji, no em dashes, Australian English. Drafts only.
4. **Content method:** when a comment, message or review raises a doubt about booking (price, trust, "is it right for my skin", "will it hurt"), use `online-objection-handling` Respond mode to name the objection (1 to 10), then log it in Card A's Empathy Map (Listening) and the content-gap list. This skill still sets the reply's tone, length and platform rules. Replies are drafts until the approver says yes.
5. **Brand voice:** load the `ella-bache-brand-voice` skill (Skill tool) whenever this skill writes, rewrites or judges any wording; it is the salon's only brand voice. Section 3 of `${CLAUDE_PLUGIN_ROOT}/skills/content/references/ella-bache-hobart.md` adds the social-media rules on top (no emoji, no exclamation marks).

# TT Comment

## Phase 1: Get the comments

The owner pastes them or shares screenshots (Metricool doesn't return TikTok comment text). Note the video each belongs to.

## Phase 2: Sort

Use the reply-type table in `tt-community.md` Section 2: question, price, booking, medical, complaint, spam, competitor.

## Phase 3: Draft

- Text replies: 1 to 3 sentences, plain, useful, booking line when it helps.
- Video replies: for questions several people ask. Give the hook, 3 script beats and the on-screen text, then hand to `tt-video` for a full script and score.
- Medical and complaints: escalation wording from `comment-responder.md`; tell the owner.
- Pin suggestion: the one reply most viewers need (price or booking) [T19].
- Run any reply that mentions a service through `score_tiktok.py --record <operational record>` for claims words.

## Phase 4: Settings (only if asked or something is going wrong)

Recommend filter settings from `tt-community.md` Section 4. The owner changes settings.

## Phase 5: Deliver

```
| Video | Comment | Type | Draft reply | Video reply? | Pin? |
Escalations for the owner: [...]
```
