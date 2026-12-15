---
name: tt-hook
description: "Write and score TikTok hooks for Ella Baché Hobart: the first 2 seconds (picture, on-screen text, spoken line) for a stranger scrolling For You, with the search phrase on screen, no tricks TikTok won't recommend, and Australian claims rules. Gives 3 options scored out of 25 with the best 2 as A/B. Use for \"TikTok hook\", \"TikTok opener\", \"first line for TikTok\"."
allowed-tools:
- Read
- Write
- Skill
---

> Reference files named `references/*.md` live in the main content skill: `${CLAUDE_PLUGIN_ROOT}/skills/content/references/`. Scripts live in `${CLAUDE_PLUGIN_ROOT}/skills/content/scripts/`.

## Step 0: the method gate (before anything else, every time)

Hooks and first lines are written **from Card B** of an approved campaign (a standalone post, the person's choice: from what the person asked for), for a piece whose record passes the method check (`${CLAUDE_PLUGIN_ROOT}/skills/content/references/content-method.md` Sections 2 and 4, `${CLAUDE_PLUGIN_ROOT}/skills/content/references/piece-record.md`, `scripts/check_method.py`). Card B's Callout, Main Promise and Hook say *what* the opening must say; this skill decides *how* it works on this platform and scores it. Use Card A's Vocabulary and Burning Questions word for word where they fit. No approved campaign or no Card B: stop and say so; offer to build them. Never write hooks from a blank page or from an old caption.

## Before you start

1. Read `references/tt-ranking.md` Sections 1 to 4, `references/tt-content-rules.md` Sections 2 to 4, 6 and 9, and the Hook category in `references/tt-scoring-system.md`.
2. Load `skin-care-expert` for any skin fact in a hook.
3. Australian English, no em dashes, no emoji.
4. **Content method:** Step 0 above. It runs before this list.
5. **Brand voice:** load the `ella-bache-brand-voice` skill (Skill tool) whenever this skill writes, rewrites or judges any wording; it is the salon's only brand voice. Section 3 of `${CLAUDE_PLUGIN_ROOT}/skills/content/references/ella-bache-hobart.md` adds the social-media rules on top (no emoji, no exclamation marks).

# TT Hook: the first 2 seconds

A TikTok hook is three things at once: what's on screen in the first second, the first on-screen text, and the first spoken words. All three make the same point. The viewer doesn't follow the salon, so the hook has to make sense to a stranger [T1].

## Phase 1: Inputs

Topic, search phrase (from `tt-search` if available), who is on camera, the payoff at the end.

## Phase 2: Hook types that fit the salon

| Type | Pattern | Example |
|---|---|---|
| Real question | The question as people search it | "Is IPL a laser? A Hobart therapist answers" |
| Show the result | The result on screen at 0 s, then explain | (lash lift finished) "This is a lash lift, 8 weeks in" |
| Local problem | Hobart weather or life in the first line | "Hobart wind is wrecking your skin barrier. Here's why" |
| Mistake | What people commonly get wrong | "Stop doing this the day before a spray tan" |
| Behind the scenes | Something viewers never see | "What happens in the first 10 minutes of a facial" |
| Person | A therapist with a specialty | "I've done brows for 15 years. This is the one thing..." (only with her agreement and true facts) |

## Phase 3: Write 3 options

For each: picture at 0 s, on-screen text (8 words or less), spoken first line.

## Phase 4: Score each out of 25

| Criterion | Points |
|---|---|
| Point clear by 2 s (picture, text and voice agree) | 8 |
| Something to see at once (no logo, no intro) | 6 |
| Searchable on-screen words | 6 |
| No trick: nothing withheld, no false promise, no ALL CAPS or "!!!" [T2] | 5 |

Reject outright: fast or dramatic result promises [T4], "laser", like-for-like or follow tricks [T2], body comparison [T4].

## Phase 5: Deliver

```
## TikTok hooks: [topic]
| # | Type | Picture (0 s) | On-screen | Spoken | Score /25 |
A/B pick: #_ and #_ (why)
```
