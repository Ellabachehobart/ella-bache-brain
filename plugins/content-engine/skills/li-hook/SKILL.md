---
name: li-hook
description: "Write and score LinkedIn first lines for Ella Baché Hobart: the first 140 characters before 'see more', for a named professional reader, with no hype, no bait and no withheld point. Gives 3 options scored out of 15 with the best 2 as A/B. Use for \"LinkedIn hook\", \"LinkedIn opening line\", \"first line for LinkedIn\"."
allowed-tools:
- Read
- Write
- Skill
---

> Reference files named `references/*.md` live in the main content skill: `${CLAUDE_PLUGIN_ROOT}/skills/content/references/`. Scripts live in `${CLAUDE_PLUGIN_ROOT}/skills/content/scripts/`.

## Step 0: the method gate (before anything else, every time)

Hooks and first lines are written **from Card B** of an approved campaign (a standalone post, the person's choice: from what the person asked for), for a piece whose record passes the method check (`${CLAUDE_PLUGIN_ROOT}/skills/content/references/content-method.md` Sections 2 and 4, `${CLAUDE_PLUGIN_ROOT}/skills/content/references/piece-record.md`, `scripts/check_method.py`). Card B's Callout, Main Promise and Hook say *what* the opening must say; this skill decides *how* it works on this platform and scores it. Use Card A's Vocabulary and Burning Questions word for word where they fit. No approved campaign or no Card B: stop and say so; offer to build them. Never write hooks from a blank page or from an old caption.

## Before you start

1. Read `references/li-ranking.md` Sections 3 to 5, `references/li-content-rules.md` Sections 1 to 4, and the First line category in `references/li-scoring-system.md`.
2. Australian English, no em dashes, no emoji.
3. **Content method:** Step 0 above. It runs before this list.
4. **Brand voice:** load the `ella-bache-brand-voice` skill (Skill tool) whenever this skill writes, rewrites or judges any wording; it is the salon's only brand voice. Section 3 of `${CLAUDE_PLUGIN_ROOT}/skills/content/references/ella-bache-hobart.md` adds the social-media rules on top (no emoji, no exclamation marks).

# LI Hook: the first 140 characters

Most people see only the first line or two before "see more" (about 140 characters on mobile, observed). The line has to make sense alone and tell the reader it's for them.

## Hook types that fit the salon

| Type | Example |
|---|---|
| The reader and their situation | "For Hobart office managers still sorting end-of-year gifts:" |
| The decision | "We stopped discounting facials in winter. Here's why." (only if true) |
| The number (confirmed) | "[Confirmed number] new clients started with a free 15-minute skin check this year." |
| The lesson | "The best hire we made had never worked in a salon." (only if true) |
| The question a professional asks | "Is a gift voucher a lazy staff gift? Not if you do this." |

Reject: "Excited to announce", "Agree?", withheld points ("You won't guess what happened"), ALL CAPS, invented numbers.

## Score each out of 15

| Criterion | Points |
|---|---|
| Point or situation clear within 140 characters | 8 |
| Reader named or obvious | 4 |
| No hype, no withheld point | 3 |

## Deliver

```
| # | Type | First line | Characters | Score /15 |
A/B pick: #_ and #_ (why). Facts needing the owner's confirmation: [...]
```
