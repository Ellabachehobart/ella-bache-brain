---
name: fb-hook
description: "Write and score Facebook openers for Ella Baché Hobart: the first line of a Facebook post and the first 3 seconds of a Facebook reel. Plain-point hooks that pass Meta's clickbait and engagement-bait rules, aimed at local Hobart readers. Use for \"Facebook hook\", \"first line\", \"opening line for Facebook\", \"Facebook reel opener\"."
allowed-tools:
- Read
- Write
- Bash
- Skill
---

> Reference files named `references/*.md` live in the main content skill: `${CLAUDE_PLUGIN_ROOT}/skills/content/references/`.

## Step 0: the method gate (before anything else, every time)

Hooks and first lines are written **from Card B** of an approved campaign (a standalone post, the person's choice: from what the person asked for), for a piece whose record passes the method check (`${CLAUDE_PLUGIN_ROOT}/skills/content/references/content-method.md` Sections 2 and 4, `${CLAUDE_PLUGIN_ROOT}/skills/content/references/piece-record.md`, `scripts/check_method.py`). Card B's Callout, Main Promise and Hook say *what* the opening must say; this skill decides *how* it works on this platform and scores it. Use Card A's Vocabulary and Burning Questions word for word where they fit. No approved campaign or no Card B: stop and say so; offer to build them. Never write hooks from a blank page or from an old caption.

## Before you start

1. Read `references/ella-bache-hobart.md`, `references/fb-ranking.md` Section 6 and `references/fb-content-rules.md` Sections 2 and 3.
2. Load the `skin-care-expert` skill for any skin fact in a hook.
3. Australian English, no em dashes, no emoji, no promises.
4. **Content method:** Step 0 above. It runs before this list.
5. **Brand voice:** load the `ella-bache-brand-voice` skill (Skill tool) whenever this skill writes, rewrites or judges any wording; it is the salon's only brand voice. Section 3 of `${CLAUDE_PLUGIN_ROOT}/skills/content/references/ella-bache-hobart.md` adds the social-media rules on top (no emoji, no exclamation marks).

# FB Hook: openers that work on Facebook

## Why Facebook hooks differ from Instagram hooks

Instagram hooks in `hook-library.md` lean on curiosity gaps and bold claims for watch time. On Facebook:
- Link and post teasers that withhold the point are clickbait ("withholding information or using sensationalist phrasing" [S7]).
- Feed predicts whether people scroll past [S1]; a clear first line that names the reader and the point stops the scroll without baiting.
- Bait in spoken audio is demoted too [S30].

Curiosity is fine when the answer arrives in the same post or reel. It isn't fine when the reader has to click a link to find out.

## Phase 1: Context

Topic, format (photo post, reel, link post, event), reader (who exactly), goal (reach, book, RSVP). Ask one question if missing.

## Phase 2: Five Facebook hook types

| Type | Pattern | Example |
|---|---|---|
| Plain point | State the useful thing | "Spray tan two days before a formal, not the day before." |
| Who it's for | Name the person or moment | "Formal this Friday? Here's what to book, and when." |
| Real question (asks for experience) | A question people can answer from their own life | "What does your skin do when the Hobart wind turns cold?" |
| Local and seasonal | Hobart, the weather, the calendar | "Hobart's UV is high from spring, even on cool days." |
| Real person | A client (consented) or therapist (agreed) | "Mikayla wanted peachy tones with a hint of gold for her formal." |

For reels, each hook has three parts: spoken line, on-screen text (5 to 8 words), first frame.

## Phase 3: Score each hook (out of 20)

| Criterion | Points |
|---|---|
| States the point (no withheld answer) | 5 |
| Names the reader or moment | 5 |
| Local or real detail | 4 |
| Short and spoken-sounding (under 15 words) | 3 |
| Passes bait, clickbait and claims checks (`score_facebook.py`) | 3 |

Any bait, clickbait or claims failure scores 0 regardless of the rest.

## Phase 4: Deliver

```
## Facebook hooks: [topic]
A (__/20) [type] "[line]"  | Reel: spoken "[...]", on-screen "[...]", first frame [...]
B (__/20) ...
C (__/20) ...
Recommended: [A/B/C] because [...]
```

## Never

"You won't believe...", "You'll never guess...", "Like if...", "Tag someone who...", ALL CAPS words, "!!!", fear or shame about appearance ("Embarrassed by your skin?"), promises.
