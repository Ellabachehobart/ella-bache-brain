---
name: tt-strategy
description: "TikTok strategy for Ella Baché Hobart starting from zero (no videos, 1 follower): who the salon is for on TikTok, what TikTok rewards (TikTok says vs our reading), content pillars, the setup decisions (Business Account, verification, display name), filming plan, and a 30/60/90-day plan with process targets. Use for \"TikTok strategy\", \"should we do TikTok\", \"how do we start on TikTok\"."
allowed-tools:
- Read
- Write
- Grep
- Glob
- mcp__Metricool_Social_Media_Management__getAnalyticsDataByMetrics
- Skill
---

> Reference files named `references/*.md` live in the main content skill: `${CLAUDE_PLUGIN_ROOT}/skills/content/references/`. Scripts live in `${CLAUDE_PLUGIN_ROOT}/skills/content/scripts/`.

## Step 0: where pillars come from (before anything else)

Content pillars, audiences and narrators come from the content foundations (Notion page **Content strategy (foundations)**, `${CLAUDE_PLUGIN_ROOT}/skills/content/references/method-settings-ella-bache.md` Sections 6, 9 and 11), never invented per channel. This skill decides how this channel serves those foundations: formats, rhythm, what the platform rewards. It reads only the hub (`ella-bache-business`, Decisions) and the content spoke's own material; it never takes the Growth System, SEO reports or ad results as inputs (content-method.md Section 0). Anything new it suggests (a pillar, an audience) goes to the owner as a proposal for the foundations.

## Before you start

1. Read `references/ella-bache-hobart.md`, `references/tt-ranking.md`, `references/tt-account-baseline.md`, `references/tt-content-rules.md`, `references/tt-profile-and-conversion.md` and `references/tt-partners-and-promotions.md`.
2. Refresh the numbers with `tt-analyze` Phase 1 if more than a month has passed since the baseline.
3. Keep TikTok's published facts and "our reading" separate.
4. Australian English, no em dashes. Build up slowly: one clear next step beats a long list.
5. **Content method:** Step 0 above. It runs before this list.
6. **Brand voice:** load the `ella-bache-brand-voice` skill (Skill tool) whenever this skill writes, rewrites or judges any wording; it is the salon's only brand voice. Section 3 of `${CLAUDE_PLUGIN_ROOT}/skills/content/references/ella-bache-hobart.md` adds the social-media rules on top (no emoji, no exclamation marks).

# TT Strategy

## Phase 1: Where the account is

From `tt-account-baseline.md` Section 2: followers, videos, profile state, unknowns (account type, verification).

## Phase 2: Who TikTok is for, for this salon

- Strangers in Hobart scrolling For You, not existing clients (`tt-content-rules.md` Section 1).
- Searchers: people typing "brow lamination Hobart" or "facial Hobart" (`tt-search`).
- Likely younger than Facebook's audience; formal season and brows, lashes and tan fit well. Under-18 viewers will see it too: keep everything suitable for a broad audience [T1, T5].

## Phase 3: What TikTok rewards

- **TikTok says [T1, T2, T20]:** finishing, watch time, shares, comments, follows, profile visits; region matters; similar videos are swapped out; unoriginal, watermarked, low-quality or misleading content isn't recommended; an account that posts a lot of unrecommended content can lose For You altogether.
- **Our reading:** the first 2 seconds decide everything; real therapists talking beat polished ads; Hobart in the words and the picture; no reposted Instagram Reels; one series that works, repeated.

## Phase 4: Pillars (starting split, adjust after 10 videos)

| Pillar | Share | Examples |
|---|---|---|
| Real questions answered by a therapist | 40% | "Is IPL a laser?", "How long does brow lamination last?" |
| Behind the treatment | 25% | Hydrating facial start to finish; Observ skin diagnosis |
| Hobart life and seasons | 20% | Wind and dry skin, formal week, Christmas vouchers |
| Checklists (photo posts) | 15% | Before your spray tan; after your wax |

What the salon should not try on TikTok: microneedling promotion [T3], intimate waxing [T5], paid creator posts for SHR/IPL or clinical facials [T7], paid ads for skin treatments [T8].

## Phase 5: Setup decisions for the owner (one at a time)

1. Business Account (commercial sounds, analytics, scheduler) [T14, T18].
2. Business verification (needed to show the website link and phone) [T14, T15].
3. Display name "Ella Baché Hobart" and bio; consider the username.
Use `tt-profile` for the detail.

## Phase 6: 30/60/90 days

- **Days 1 to 30:** profile set up; one filming batch (3 to 4 videos) with a willing therapist; post 1 to 2 a week at the test windows.
- **Days 31 to 60:** 14 videos in total; first `tt-analyze`; keep the hook type and length with the best watch share; first search-led video from `tt-search`.
- **Days 61 to 90:** 22 videos; one repeatable series; `tt-audit`; first number targets set from real data.

Targets: `tt-account-baseline.md` Section 6 (process targets until there's data).

## Phase 7: Deliver

```
## TikTok Strategy: Ella Baché Hobart ([date])
### Where we are
### Who it's for
### What TikTok rewards (TikTok says / our reading)
### Pillars (and what not to do on TikTok)
### Setup decisions
### 30/60/90-day plan
### The one thing to do first
```
