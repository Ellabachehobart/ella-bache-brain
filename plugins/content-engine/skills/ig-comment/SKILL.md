---
name: ig-comment
description: "Comment and DM reply strategy and drafts for Ella Baché Hobart's Instagram. Sorts comments by category, drafts replies in the salon's voice under Australian claims rules, and flags anything medical, a complaint or a booking. Replies are drafts for the user to approve.\n"
allowed-tools:
- Read
- Write
- Grep
- Glob
- Skill
---

> Reference files named `references/*.md` live in the main content skill: `${CLAUDE_PLUGIN_ROOT}/skills/content/references/`.

## Step 0: replies are operational pieces

Replies to comments, messages and reviews are the **operational path** (`${CLAUDE_PLUGIN_ROOT}/skills/content/references/content-method.md` Section 2): no campaign, but the hub still applies (verified facts, brand voice, claims rules, the approver's approval). For a batch of replies, one piece record with `audience_job: Operational` and `campaign: OPERATIONAL` covers the batch. Each doubt about booking is named with `online-objection-handling` Respond mode and logged back to Card A. A reply that turns into an offer or a promotion is not operational: it needs an approved campaign.

## Before you start

1. Read `references/ella-bache-hobart.md` (voice, services, team, rules).
2. Load the `skin-care-expert` skill before answering any skin, product or treatment question.
3. Load the `ella-bache-brand-voice` skill (Skill tool) and apply it: it is the salon's brand voice. Section 3 of `ella-bache-hobart.md` adds the social-media rules that sit on top of it (no emoji, no exclamation marks).
4. Never state prices, availability or offers unless the user confirmed them: write `[TO CONFIRM]`.
5. Australian English, no em dashes, no emoji (the business's standing rule).
6. **Content method:** when a comment, message or review raises a doubt about booking (price, trust, "is it right for my skin", "will it hurt"), use `online-objection-handling` Respond mode to name the objection (1 to 10), then log it in Card A's Empathy Map (Listening) and the content-gap list. This skill still sets the reply's tone, length and platform rules. Replies are drafts until the approver says yes.


# IG Comment: reply strategy and drafts

**Key references:**
- `references/comment-responder.md`: reply prompt, categories, examples, DM templates
- `references/account-baseline.md`: comment volume (2 comments in the 12 months to 26/10/2026)

---

## Phase 1: Targets

- Reply to every question, booking enquiry and complaint within one business day; aim for the first hour after a post goes up.
- Like single-emoji comments and friend tags; reply only if there's something to add.
- Hide or delete spam; never engage with abuse.

At current volume every comment can be answered by hand.

## Phase 2: Voice

Sound like an experienced Tasmanian skin therapist: warm, expert, plain-spoken. Under 50 words per reply. Use the commenter's first name when visible.

Avoid template phrases ("Thanks for your feedback!", "We appreciate your comment"). Avoid spa fluff and promises.

Good: "Not at all! It's a camera that photographs your skin under different lights so we can see what's going on underneath. Takes a few minutes."
Bad: "Thank you so much for your comment!! Our amazing machine will transform your skin!!"

## Phase 3: Categories

Use the table in `comment-responder.md`:

| Category | Action |
|---|---|
| Praise | Thank them, short and genuine |
| Skin question | One plain answer (checked with the skin skill), then invite a skin diagnosis |
| Price or booking | Price only if confirmed; otherwise phone (03) 6234 2379 or DM |
| Medical-sounding | Kind, no promises; GP or dermatologist first; the salon works alongside their doctor |
| Complaint | Apologise and move to DM or phone straight away; flag to the user |
| Competitor mention | Never knock them; talk about Ella Baché Hobart |
| Spam | Hide or delete |

## Phase 4: Automation

None is set up, and none is needed at current volume. The original Make.com and Supabase blueprint has been removed. If the user asks for automation, explain that every reply would still go to them for approval, and use the reply prompt in `comment-responder.md`.

## Phase 5: Quality check

- [ ] Every draft follows the voice and is under 50 words
- [ ] No diagnosis, no promises, no unconfirmed prices or slots
- [ ] Medical-sounding comments point to a GP or dermatologist
- [ ] Complaints moved to DM or phone and flagged
- [ ] Therapists named only if they've agreed
- [ ] Drafts only: nothing posted without approval

## Phase 6: Delivery

**Reply drafts**
```
## Comment Replies: [post, DD/MM/YYYY]

| Comment | Category | Draft reply | Priority |
|---|---|---|---|
| "[comment]" | Question | "[draft]" | High |
```

**Strategy**
```
## Comment Strategy: Ella Baché Hobart
- Response target: every question within one business day
- Categories and examples: [table]
- Voice dos and don'ts: [list]
```

If the user wants comments pulled automatically, note that Metricool provides comment counts but not comment text; ask them to paste the comments or a screenshot.
