---
name: li-comment
description: "LinkedIn comments and messages for Ella Baché Hobart: replies on the Page's posts, thoughtful comments as the Page on Hobart businesses' and partners' posts (never generic or automated, which LinkedIn now holds back), and message replies for voucher, job and partnership enquiries. Drafts for the approver. Use for \"LinkedIn comments\", \"reply on LinkedIn\", \"comment as our Page\"."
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

1. Read `references/li-community.md` (all), `references/comment-responder.md` (escalation), `references/ella-bache-hobart.md` Sections 3 and 5.
2. Australian English, no em dashes, no emoji. Drafts only.
3. **Content method:** when a comment, message or review raises a doubt about booking (price, trust, "is it right for my skin", "will it hurt"), use `online-objection-handling` Respond mode to name the objection (1 to 10), then log it in Card A's Empathy Map (Listening) and the content-gap list. This skill still sets the reply's tone, length and platform rules. Replies are drafts until the approver says yes.
4. **Brand voice:** load the `ella-bache-brand-voice` skill (Skill tool) whenever this skill writes, rewrites or judges any wording; it is the salon's only brand voice. Section 3 of `${CLAUDE_PLUGIN_ROOT}/skills/content/references/ella-bache-hobart.md` adds the social-media rules on top (no emoji, no exclamation marks).

# LI Comment

## Phase 1: Inputs

The owner pastes comments, messages, or the posts they'd like the Page to comment on.

## Phase 2: Draft

- On the salon's posts: by type (`li-community.md` Section 2).
- On other posts: add a real detail or question; never restate the post [L5]; no pitch; never on competitors' posts (`li-community.md` Section 3).
- Messages: next step and tell the owner (Section 4).
- Each draft written for that comment; no repeated templates [L2, L5]. Check any service mention with `score_linkedin.py --record <operational record>`.

## Phase 3: Deliver

```
| Where | Comment or post | Draft | Notes for the owner |
```
