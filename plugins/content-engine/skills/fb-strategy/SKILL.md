---
name: fb-strategy
description: "Facebook strategy for Ella Baché Hobart's Page: who the Facebook audience is (local, larger than Instagram, offer-responsive), what Meta's Facebook systems reward, content pillars, the role of reels, events, messages and reviews, and a 30/60/90-day plan with targets from the Facebook baseline. Use for \"Facebook strategy\", \"what should we do on Facebook\", \"FB plan\"."
allowed-tools:
- Read
- Write
- Grep
- Glob
- mcp__Metricool_Social_Media_Management__getAnalyticsDataByMetrics
- mcp__Metricool_Social_Media_Management__getBestTimeToPostByNetwork
- Skill
---

> Reference files named `references/*.md` live in the main content skill: `${CLAUDE_PLUGIN_ROOT}/skills/content/references/`.

## Step 0: where pillars come from (before anything else)

Content pillars, audiences and narrators come from the content foundations (Notion page **Content strategy (foundations)**, `${CLAUDE_PLUGIN_ROOT}/skills/content/references/method-settings-ella-bache.md` Sections 6, 9 and 11), never invented per channel. This skill decides how this channel serves those foundations: formats, rhythm, what the platform rewards. It reads only the hub (`ella-bache-business`, Decisions) and the content spoke's own material; it never takes the Growth System, SEO reports or ad results as inputs (content-method.md Section 0). Anything new it suggests (a pillar, an audience) goes to the owner as a proposal for the foundations.

## Before you start

1. Read `references/ella-bache-hobart.md`, `references/fb-ranking.md`, `references/fb-account-baseline.md`, `references/fb-content-rules.md`, `references/fb-community-and-messaging.md`, `references/fb-page-and-conversion.md`.
2. Refresh the numbers with `fb-analyze` Phase 1 if the baseline is over a month old.
3. Keep Meta's published facts and "our reading" separate in what you tell the owner.
4. Australian English, no em dashes. Build up slowly: the owner prefers one clear next step over long lists.
5. **Content method:** Step 0 above. It runs before this list.
6. **Brand voice:** load the `ella-bache-brand-voice` skill (Skill tool) whenever this skill writes, rewrites or judges any wording; it is the salon's only brand voice. Section 3 of `${CLAUDE_PLUGIN_ROOT}/skills/content/references/ella-bache-hobart.md` adds the social-media rules on top (no emoji, no exclamation marks).

# FB Strategy

## Phase 1: Where the Page is

From `fb-account-baseline.md`: followers, reach (median and average), posts with text vs without, reels vs photos, offers vs education, comments, shares, timing, audience by suburb.

## Phase 2: Who's on the salon's Facebook

- Larger than Instagram (2,042 vs 1,099 followers on 27/11/2026); Greater Hobart suburbs plus Melbourne.
- Responds to clear local offers and real results; ignores bare photos.
- Many are existing or past clients: messages and comments are a booking channel, not just engagement.
- Age and gender aren't in Metricool: ask the owner to check Meta Business Suite if needed.

## Phase 3: What Facebook rewards (from fb-ranking.md)

Summarise for the owner in plain words, separating:
- **Meta says:** relationships (past interactions with the Page), time spent, comment quality, shares including private ones, reel watch time and completion, original content; demotes engagement bait, clickbait, unoriginal reposts, padded captions; recommends events by distance.
- **Our reading:** answer every comment and message; post the salon's own photos and reels; ask real questions; use events; drop bait and reposts.

## Phase 4: Pillars

Starting split (plugin guidance from this Page's results, not a Meta figure; adjust after each `fb-analyze`):

| Pillar | Share | Examples |
|---|---|---|
| Skin education (mostly reels) | 35% | Real client questions, myth-busts, seasonal skin |
| Real results and team | 30% | Formal makeup, lashes, brows (consented); meet the therapist |
| Offers and packages | 20% | Full details, real people, terms |
| Community and events | 15% | Real questions, Facebook events, thank-yous |

## Phase 5: Gaps

Content (no reels for months at a time), format (no events), community (comments and messages not built up), setup (`fb-page-and-conversion.md` Section 2), compliance (claims wording in past posts, `fb-content-rules.md` Section 6).

## Phase 6: 30/60/90 days

- **Days 1 to 30:** stop bare photos and same-day dumps; three spaced posts a week at Facebook times; one reel a week; claims-safe wording; instant reply and recommendations checked (the owner decides).
- **Days 31 to 60:** a Facebook event for a real salon moment; a monthly community question that leads to a reel; Facebook competitors added in Metricool (the owner decides).
- **Days 61 to 90:** review with `fb-analyze`; keep what worked; run `fb-audit` and compare.

Targets: `fb-account-baseline.md` Section 8.

## Phase 7: Deliver

```
## Facebook Strategy: Ella Baché Hobart ([date])
### Where we are (numbers with dates)
### Who our Facebook audience is
### What Facebook rewards (Meta says / our reading)
### Pillars
### Gaps
### 30/60/90-day plan
### Targets
### The one thing to do first
```
