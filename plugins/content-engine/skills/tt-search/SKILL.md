---
name: tt-search
description: "TikTok search research for Ella Baché Hobart: find the phrases Hobart people type into TikTok (facial Hobart, brow lamination, spray tan, IPL hair reduction, formal makeup), check what already ranks, and turn them into on-screen text, spoken lines and captions. Labels what is TikTok's published rule versus industry practice. Use for \"TikTok SEO\", \"TikTok keywords\", \"what do people search on TikTok\"."
allowed-tools:
- Read
- Write
- WebSearch
- WebFetch
- Skill
---

> Reference files named `references/*.md` live in the main content skill: `${CLAUDE_PLUGIN_ROOT}/skills/content/references/`. Scripts live in `${CLAUDE_PLUGIN_ROOT}/skills/content/scripts/`.

## Before you start

1. Read `references/tt-ranking.md` Section 6, `references/tt-sources.md` (known gaps), `references/tt-content-rules.md` Sections 3 to 5.
2. TikTok does not publish how search ranks [T16]. Everything here is "our reading" unless a source code says otherwise. Say so in the output.
3. Never invent search volumes. TikTok shows none publicly.
4. Australian English, no em dashes.
5. **Content method:** findings also feed Card A (`fibs-offer-research`): competitor menus and prices go to Price LOW / MED / HIGH, their weaknesses to the Cast File (never name a competitor in salon content), and search suggestions and comment questions to Vocabulary and Burning Questions, copied word for word with the date. See `${CLAUDE_PLUGIN_ROOT}/skills/content/references/content-method.md`.
6. **Brand voice:** load the `ella-bache-brand-voice` skill (Skill tool) whenever this skill writes, rewrites or judges any wording; it is the salon's only brand voice. Section 3 of `${CLAUDE_PLUGIN_ROOT}/skills/content/references/ella-bache-hobart.md` adds the social-media rules on top (no emoji, no exclamation marks).

# TT Search: phrases people search on TikTok

## Phase 1: Seed list

Start from the salon's services (`ella-bache-hobart.md` Section 2) and seasons (Section 4): facial, hydrating facial, skin check, brow lamination, brow tint, lash lift, spray tan, waxing, SHR/IPL hair reduction (never "laser"), formal makeup, gift vouchers. Add "Hobart" and "Tasmania" versions.

## Phase 2: Real suggestions (the owner or the app)

TikTok's search suggestions only show in the app. Ask the owner, once, to type 5 seed words into TikTok search and screenshot the suggestions and the top results. Record them as given. If they can't, use Google results for site:tiktok.com plus the phrase as a weaker signal, and label it so.

## Phase 3: Check what ranks

For each phrase: who shows up (local salons, franchise peers, creators), their format and hook, how old the videos are. Note gaps the salon can fill with something better and local.

## Phase 4: Turn phrases into content

For each chosen phrase:
- On-screen text at 0 s that contains it
- A spoken line that says it naturally
- The caption's first line
- 1 or 2 hashtags that match (#hobartbeauty if it shows up in suggestions, #hobart)

Never stuff phrases; one phrase per video.

## Phase 5: Deliver

```
## TikTok search phrases: [date]
Source of suggestions: [app screenshots from the owner / Google site search]
| Phrase | Seen in | Who ranks now | Gap | Video idea | On-screen text |
Note: TikTok doesn't publish search ranking; this is our reading [T16].
```
