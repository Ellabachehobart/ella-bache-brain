---
name: tt-competitor
description: "TikTok competitor and peer research for Ella Baché Hobart: Hobart competitors (Escape, White Sage and others the owner names) and other Ella Baché franchise salons on TikTok. Public profile checks, formats, hooks, sounds, posting rhythm and what to adapt (never copy). Metricool can't track TikTok competitors, so this is manual. Use for \"TikTok competitors\", \"what are other salons doing on TikTok\"."
allowed-tools:
- Read
- Write
- WebSearch
- WebFetch
- Skill
---

> Reference files named `references/*.md` live in the main content skill: `${CLAUDE_PLUGIN_ROOT}/skills/content/references/`. Scripts live in `${CLAUDE_PLUGIN_ROOT}/skills/content/scripts/`.

## Before you start

1. Read `references/ella-bache-hobart.md`, `references/tt-account-baseline.md` Section 2 (franchise peers), `references/tt-content-rules.md` Sections 8 and 9, `references/competitor-framework.md` Section 0.
2. Load `skin-care-expert` before judging any competitor claim.
3. Never guess a competitor's numbers; a figure you can't see is "not available".
4. Australian English, DD/MM/YYYY, no em dashes.
5. **Content method:** findings also feed Card A (`fibs-offer-research`): competitor menus and prices go to Price LOW / MED / HIGH, their weaknesses to the Cast File (never name a competitor in salon content), and search suggestions and comment questions to Vocabulary and Burning Questions, copied word for word with the date. See `${CLAUDE_PLUGIN_ROOT}/skills/content/references/content-method.md`.
6. **Brand voice:** load the `ella-bache-brand-voice` skill (Skill tool) whenever this skill writes, rewrites or judges any wording; it is the salon's only brand voice. Section 3 of `${CLAUDE_PLUGIN_ROOT}/skills/content/references/ella-bache-hobart.md` adds the social-media rules on top (no emoji, no exclamation marks).

# TT Competitor: research

## Phase 1: Targets

1. Hobart competitors: Escape and White Sage by default. Ask the owner for each one's TikTok handle; never assume one from a search result.
2. Franchise peers (useful because they sell the same treatments under the same brand rules): pick 2 or 3 from `tt-account-baseline.md` Section 2 that post regularly.
3. 3 to 6 accounts in total.

## Phase 2: Collect

Metricool doesn't support TikTok competitors. For each account, from its public profile (WebFetch may not load TikTok; if it doesn't, ask the owner for screenshots of the profile grid and 3 recent videos):
- Followers, likes, number of videos, date of the most recent video
- Posting rhythm in the last 30 days
- Formats (talking therapist, treatment walk-through, photo posts, trends)
- Hooks used in the first 2 seconds
- Sound (original audio vs music)
- Bio, link, how to book
- Views shown on the grid for the last 10 videos (TikTok shows these publicly)

Record every figure with source and date.

## Phase 3: Compare

```
| | Ella Baché Hobart | [Account] | [Account] |
| Followers | 1 (27/11/2026) | | |
| Videos in last 30 days | | | |
| Median views, last 10 | | | |
| Main format | | | |
| Talking-head therapist | | | |
| Original audio | | | |
| Booking path on profile | | | |
```

## Phase 4: Synthesis

- **Ideas to adapt (never copy):** their pattern (source), the salon's version passing `tt-content-rules.md` Sections 8 and 9.
- **What to avoid:** anything they do that breaks TikTok rules (watermarks, intimate waxing, chart songs, laser wording) so the salon doesn't follow it.
- **Gaps the salon can own:** Observ skin diagnosis, Tasmanian-born team, Hobart weather and skin, acne approach alongside the doctor.
- **Claims watch (private, for the owner only).**

## Phase 5: Deliver

```
## TikTok Competitor Analysis: [date]
Accounts: [...]   Sources: [...]
### Comparison  ### Ideas to adapt  ### Avoid  ### Gaps  ### 30-day actions  ### Sources
```
Competitors are never named in suggested public posts.
