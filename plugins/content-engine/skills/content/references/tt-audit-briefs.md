# TikTok Audit: dimension briefs for parallel review

Used by `tt-audit`. Each brief goes to one general-purpose agent with the collected Metricool data, the profile checklist answers and the script results. Each agent returns a score (0 to 100) for its dimension, findings with the data behind each, and fixes. Agents read `ella-bache-hobart.md`, `tt-ranking.md`, `tt-content-rules.md` and `tt-account-baseline.md` first. Australian English, no em dashes, never guess a number.

If the account has fewer than 6 videos, run the audit as a **setup audit**: score only TT-A4 (profile and setup) and TT-A6 (compliance) and give the first-month plan; mark the others "not enough videos to score".

## TT-A1 Hooks and watch-through (weight 25%)
- Average watch time as a share of length (TKPO15 / TKPO06) for each video; median; the 3 lowest.
- Full video watched rate (TKPO13): median and range.
- For the 3 lowest: watch the first 2 seconds (the owner shares links or screenshots) and score the Hook category in `tt-scoring-system.md`.

## TT-A2 Distribution (weight 20%)
- Views per video; median; trend by month.
- Traffic sources per video (TKPO16 to TKPO21): For You, Following, Search, Profile, Hashtag, Sound.
- Videos with near-zero For You share: check each against `tt-ranking.md` Section 4 (watermark, unoriginal, body exposure, fast-result claims, undisclosed promotion).

## TT-A3 Content and originality (weight 20%)
- Topic mix vs the pillars in `tt-strategy`; which topics hold attention best.
- Originality: any re-uploads, watermarks, head-office clips, stock slideshows [T2].
- Sound: original audio vs commercial sounds; any chart songs [T18].
- Score a sample of up to 10 videos with `tt-scoring-system.md`; report the average and the 3 weakest.

## TT-A4 Profile and setup (weight 15%)
- Each item in `tt-profile-and-conversion.md` Section 2, marked done, not done, or not checked.
- Path to a booking: is there a working way to book from the profile?

## TT-A5 Community and consistency (weight 10%)
- Comments per video; share answered (ask the owner or look at the videos).
- Posting rhythm: videos per week, gaps over 14 days, clusters.
- Followers gained and lost (TKEV16, TKEV17).

## TT-A6 Compliance (weight 10%)
- Run `score_tiktok.py` with `--audit` on every caption; list every BLOCK and HIGH item with the video date.
- Disclosure setting on promotions (ask the owner; Metricool doesn't show it).
- Filming rules [T5], microneedling [T3], creator posts in prohibited categories [T7].
- Any boosts or ads (ask), against `tt-partners-and-promotions.md` Section 3.

## Weights

| Dimension | Weight |
|---|---|
| TT-A1 Hooks and watch-through | 25% |
| TT-A2 Distribution | 20% |
| TT-A3 Content and originality | 20% |
| TT-A4 Profile and setup | 15% |
| TT-A5 Community and consistency | 10% |
| TT-A6 Compliance | 10% |
| Total | 100% |

TikTok Health Score = weighted sum. If a dimension can't be scored, share its weight across the rest in proportion and say so.

Bands: 80+ strong, 60 to 79 working, 40 to 59 needs work, under 40 starting out.
