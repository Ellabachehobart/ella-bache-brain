# Facebook Account Baseline: Ella Baché Hobart Page

Last updated: 27/11/2026 (first Facebook baseline). Refresh monthly, in the first week of each month.
Data source: Metricool (brand ID 7970288, Facebook Page ID 150824054951849) [D1]. Never guess a metric: if a figure is not here and can't be pulled live, say it is unavailable.

## 1. Live data sources (Metricool field IDs)

| Need | Fields | Notes |
|---|---|---|
| Feed posts | FBPO02 (date and time), FBPO03 (text), FBPO06 (link), FBPO07 (type), FBPO12 (reach), FBPO13 (reactions), FBPO08 (comments), FBPO14 (shares), FBPO09 (link clicks), FBPO23 (clicks), FBPO16 (video times watched), FBPO10 (engagement per 1,000 reached), FBPO24 (spend) | Organic/paid split fields (FBPO17 to FBPO22) returned 0 on 27/11/2026: treat as unavailable, not zero |
| Reels | FBRE02 (date), FBRE05 (text), FBRE06 (link), FBRE08 (likes), FBRE07 (actions), FBRE10 (video views), FBRE13 (average time watched, s), FBRE12 (total time watched) | FBRE11 (reach) returned 0 for every reel: unavailable. FBRE09 (engagement) returned empty |
| Stories | FBST02 (date), FBST04 (type) | Metricool gives no story performance figures; use Meta Business Suite > Insights > Content > Stories (kept 28 days) [S17] |
| Page trend | FBEV17 (followers), FBEV47 (gained), FBEV48 (lost), FBEV33 (feed posts + reels), FBEV21 (reels), FBEV35 (stories), FBEV49 (page media views), FBEV03 (page views), FBEV10 (feed interactions), FBEV34 (all content interactions) | Daily rows. FBEV01, 02, 05, 06, 07, 09, 32, 36 to 46 are deprecated in Metricool |
| Audience | FBDC03/FBDC04 (city share), FBDP03/FBDP04 (country) | Age and gender fields are deprecated in Metricool; use Meta Business Suite (needs 100+ people) [S19] |
| Competitors | FBCO02, FBCO13, FBCO06, FBCO07, FBCO10 (engagement per 1,000 followers); FBCP* for their posts | **No Facebook competitors set up in Metricool** (empty on 27/11/2026) |
| Best time | `getBestTimeToPostByNetwork`, network `facebook`, timezone `Australia/Hobart` | Max one week per call |
| Ads and boosts | Meta connector | Ask the owner first: say what check and why, then wait for their yes |

Metricool's brand timezone is set to Australia/Sydney. Hobart and Sydney share the same time and daylight saving, so times match, but ask the owner if they want it changed to Australia/Hobart for clarity.

Engagement in this plugin's Facebook files = (reactions + comments + shares) / reach x 100, using Metricool reach. Metricool's own "engagement" figure is interactions per 1,000 reached: don't mix the two.

## 2. Page overview (27/11/2026)

| Metric | Value |
|---|---|
| Followers | 2,042 (2,035 on 03/10/2026) |
| Followers gained / lost | October: 8 / 5. 1 to 26 November: 6 / 4 |
| Feed posts with data, 12 months | 42 (plus 4 older posts with no data in Metricool) |
| Posting pattern (posts with data) | 2 in June, 3 in July, 0 in August, 14 in September, 13 in October, 10 in 1 to 26 November; often several photos within minutes on one day (seven on 28/09/2026) |
| Reels, 12 months | 8 with views (plus 4 empty rows) |
| Stories | Not measured in Metricool |
| Average reach per feed post | 212 (median 118) |
| Reach: posts with written text vs none | median 200 (22 posts) vs 74 (20 posts) |
| Engagement rate (feed) | 1.13% (101 reactions, comments and shares on 8,916 reach) |
| Comments, 12 months | 3 on feed posts |
| Shares, 12 months | 21 |
| Link clicks, 12 months | 24 |
| Reels: median views (7 with at least a week of data) | 787 |
| Reels: average time watched | 3 to 11 s (best: 11 s, cleansers part 1) |
| Page media views | October 11,933; 1 to 26 November 7,880 |
| Page views | October 311; 1 to 26 November 195 |
| Facebook Health Score | Not yet audited (run `fb-audit`) |

## 3. Top and bottom posts (feed)

| Post | Type | Date | Reach | Reactions | Comments | Shares | Link clicks |
|---|---|---|---|---|---|---|---|
| Winter raffle, every $25 spent | Link | 02/07/2026 | 1,973 | 4 | 1 | 1 | 10 |
| $50 off a facial with a new therapist | Photo | 17/07/2026 | 1,232 | 4 | 0 | 0 | 9 |
| Mikayla formal makeup by Tiana, packages from $195 | Photo | 14/11/2026 | 489 | 33 | 2 | 2 | 0 |
| Meet Kathryn (27 years, waxing) | Photo | 15/07/2026 | 348 | 6 | 0 | 0 | 0 |
| "Come and see us!" | Photo | 13/09/2026 | 292 | 2 | 0 | 1 | 0 |
| Three photos with no text | Photo, video, album | 24/11/2026 | 4 to 14 | 0 | 0 | 0 | 0 |
| Photo with no text | Photo | 17/11/2026 | 16 | 0 | 0 | 0 | 0 |
| "Gift the gift of skin..." (one line) | Photo | 17/11/2026 | 47 | 1 | 0 | 1 | 0 |

Notes: the 24/11 posts were three days old when pulled, so their reach was still growing. Metricool shows no spend on the July posts, but boosts run from Ads Manager may not appear here: ask the owner whether the raffle and $50-off posts were boosted before treating them as organic.

## 4. Reels

| Reel | Date | Views | Avg watched (s) |
|---|---|---|---|
| Topical skincare and sunscreen | 17/04/2026 | 1,273 | 4 |
| Cleansers part 1 (a customer's question) | 22/05/2026 | 1,128 | 11 |
| Cleansers part 2 | 30/05/2026 | 787 | 8 |
| (no description) | 24/06/2026 | 788 | 8 |
| Cleansers part 3 | 02/06/2026 | 769 | 6 |
| Eilish: rebuilding a sensitive skin barrier (client story) | 26/09/2026 | 588 | 7 |
| Mother's Day packages | 22/04/2026 | 171 | 3 |
| Summer Re-Set offer | 24/11/2026 | 33 (3 days old) | 11 |

**Pattern:** education reels built on a real question (the cleanser series) did best; the promo reel did worst. Same as Instagram.

## 5. What works on this Page vs Instagram

| | Facebook (D1) | Instagram (`account-baseline.md`) |
|---|---|---|
| Followers | 2,042 | 1,099 |
| Offers | Top two posts by reach were offers with clear details | Offer posts were the weakest content |
| Real local results | Formal makeup photo got the most reactions (33) | Therapist intros and client stories did best |
| Education reels | Strong (median 787 views) | Best repeatable format |
| Bare photos | Very weak (median reach 74) | Not measured |

Facebook's audience responds to clear, local offers in a way Instagram's doesn't. Don't copy Instagram's "offers at most one in three" rule blindly: on Facebook, offers framed with full details and a real person can sit beside education. Keep claims rules either way.

## 6. Audience (city share of followers, Metricool, 27/11/2026)

Melbourne 8.0%, Hobart 7.2%, Moonah 3.2%, Claremont 2.7%, New Norfolk 2.7%, Brighton 2.6%, Howrah 2.4%, Rokeby 2.1%, Berriedale 2.0%, Kingston 2.0%, New Town 1.9%, Glenorchy 1.7%, Montrose 1.7%, Old Beach 1.6%, Bridgewater 1.6%; dozens of other Greater Hobart suburbs at about 0.5 to 1.5% each. Age and gender: not available in Metricool (check Meta Business Suite).

## 7. Best posting times (Metricool, Facebook, week of 30/11/2026, Australia/Hobart)

- Strongest: weekdays 10 am to 12 pm. Top slot Wednesday 12 pm, then Wednesday 10 am and Monday 10 am.
- Second window: 4 pm to 6 pm on weekdays.
- Weekends are much weaker (about half of weekday levels); Saturday 10 am is the best weekend slot.
- These differ from Instagram (7 pm to 9 pm). Post Facebook versions at Facebook times.

## 8. Targets and alert thresholds (first 90 days)

| KPI | Current | 90-day target | Alert if |
|---|---|---|---|
| Posts with no written text | 20 of 42 | 0 | Any |
| Feed posts per week | Irregular (0 to 7) | 3, spread across the week | Under 2 in a week, or 3+ on one day |
| Reels per month | Under 1 | 4 | None in a month |
| Median reach per feed post | 118 | Over 200 | Under 100 for a month |
| Comments per month | 0 (Sep), 0 (Oct), 2 (Nov) | 8 or more | Zero for a month |
| Shares per month | 4 (Sep), 7 (Oct), 9 (Nov) | 10 or more | Zero for a month |
| Followers | 2,042 | Growing every month | Net loss in a month |
| Claims breaches in new posts | Several (see `fb-content-rules.md` Section 6) | None | Any |

## 9. How to update this file

Each month: pull the Section 1 fields for the previous month, update Sections 2 to 4 and 8, add a history line, and note why any new top post worked. Recheck best times once a month.

### History

| Date | Followers | Feed posts (30 days) | Median reach | Reels (30 days) | Comments | Shares |
|---|---|---|---|---|---|---|
| 27/11/2026 | 2,042 | 10 (November) | 81 (November; includes 3 posts only 3 days old) | 1 | 2 | 9 |
