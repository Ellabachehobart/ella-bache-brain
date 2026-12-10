---
name: fb-comment
description: "Facebook comment, Messenger and review replies for Ella Baché Hobart's Page: drafts in the salon's voice under Australian claims rules, public vs private replies, hide vs delete, moderation settings to recommend (blocked words, profanity filter), the Messenger instant reply, and replies to Page recommendations and reviews. Drafts for the approver. Use for \"Facebook comments\", \"reply on Facebook\", \"Messenger reply\", \"Facebook review reply\"."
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

1. Read `references/fb-community-and-messaging.md` (all), `references/comment-responder.md` (voice and categories), `references/conversion-pipeline.md` Section 5 (message templates).
2. Load the `skin-care-expert` skill before answering any skin, product or treatment question.
3. Never state prices, availability or offers unless confirmed: `[TO CONFIRM]`.
4. Australian English, no em dashes, no emoji, under 50 words per reply.
5. **Content method:** when a comment, message or review raises a doubt about booking (price, trust, "is it right for my skin", "will it hurt"), use `online-objection-handling` Respond mode to name the objection (1 to 10), then log it in Card A's Empathy Map (Listening) and the content-gap list. This skill still sets the reply's tone, length and platform rules. Replies are drafts until the approver says yes.
6. **Brand voice:** load the `ella-bache-brand-voice` skill (Skill tool) whenever this skill writes, rewrites or judges any wording; it is the salon's only brand voice. Section 3 of `${CLAUDE_PLUGIN_ROOT}/skills/content/references/ella-bache-hobart.md` adds the social-media rules on top (no emoji, no exclamation marks).

# FB Comment: comments, messages, reviews

## Phase 1: Get the comments

Metricool gives comment counts, not comment text. Ask the owner to paste the comments, messages or reviews (or a screenshot). Note the post each comment is on.

## Phase 2: Sort

| Category | Public reply | Then |
|---|---|---|
| Praise | Short, genuine thanks by first name | None |
| Skin question | One plain answer, checked | Offer to message or book a skin diagnosis |
| Price or booking | Short helpful line; price only if confirmed | "We've sent you a message" (private reply [S23]) |
| Medical-sounding | Kind; GP or dermatologist first; no diagnosis | Flag to the owner if worrying |
| Complaint | One brief apology; invite to call or message | Flag to the owner today |
| Spam or scam | None | Hide (writer still sees it) or delete; block words if repeated [S23] |
| Abuse | None | Hide, then ban or report [S23]; tell the owner |
| Competitor mention | Never knock them; talk about the salon | None |

## Phase 3: Reviews and recommendations

Use `fb-community-and-messaging.md` Section 4: thank by first name; mention the treatment only if they did; negative review: apologise, no argument, no treatment details in public, invite contact; fake or abusive: report, the owner decides. Never offer anything in exchange for a review.

## Phase 4: Messenger

- Draft replies using `conversion-pipeline.md` Section 5 templates, adapted for Messenger.
- Instant reply text: draft in `fb-community-and-messaging.md` Section 3; the approver approves before it's switched on (it's a Page setting).
- Never ask for card details in messages.

## Phase 5: Check

- [ ] Voice right, under 50 words, no emoji
- [ ] No diagnosis, no promise, no unconfirmed price
- [ ] Medical-sounding comments point to a GP or dermatologist
- [ ] No bait in replies ("Tag a friend!")
- [ ] Therapists named only with their agreement
- [ ] Drafts only

## Phase 6: Deliver

```
## Facebook replies: [post or review, DD/MM/YYYY]
| Comment | Category | Public reply | Private follow-up | Priority |
Moderation suggestions (the owner decides): [blocked words to add, if any]
```
