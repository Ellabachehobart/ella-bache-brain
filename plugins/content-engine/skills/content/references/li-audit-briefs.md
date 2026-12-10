# LinkedIn Audit: dimension briefs for parallel review

Used by `li-audit`. Each brief goes to one general-purpose agent with the Metricool data, the Page checklist answers and the script results. Each returns a score (0 to 100), findings with the data behind each, and fixes. Agents read `ella-bache-hobart.md`, `li-ranking.md`, `li-content-rules.md` and `li-account-baseline.md` first. Australian English, no em dashes, never guess a number.

If the Page has fewer than 4 posts, run a **setup audit**: score only LI-A4 (Page setup and growth) and LI-A6 (compliance) and give the first-month plan; mark the rest "not enough posts".

## LI-A1 Content and perspective (weight 25%)
- Score up to 10 posts with `li-scoring-system.md`; average and the 3 weakest.
- Share of posts with a real salon-specific detail [L5]; generic tip posts listed.
- Reader mix vs `li-content-rules.md` Section 1.

## LI-A2 Reach and engagement (weight 20%)
- Impressions per post (LIPO12), median and trend.
- Engagement rate = (reactions + comments + shares) / impressions x 100.
- Format comparison: text, image, multi-image, document, video.
- Posts with very low impressions: check against `li-ranking.md` Section 5.

## LI-A3 Conversation (weight 15%)
- Comments per post and replies by the Page (ask the owner or view the posts).
- Quality of the Page's comments on other posts (ask the owner for examples).

## LI-A4 Page setup and growth (weight 20%)
- Each item in `li-page-and-conversion.md` Section 1: done, not done, not checked.
- Followers (LIEV01) toward 150 [L15]; net new by month (LIEV08); invitations used.
- Posting rhythm: weekly or not [L4].

## LI-A5 Outcomes (weight 10%)
- Clicks (LIPO09), button clicks (LIEV29), GA4 sessions from linkedin.
- Enquiries, applications, partnership conversations (ask the owner).

## LI-A6 Compliance (weight 10%)
- Run `score_linkedin.py` with `--audit` on every post; list every BLOCK and HIGH item with dates.
- Giveaways, undisclosed endorsements, tags without agreement, financial figures, claims.

## Weights

| Dimension | Weight |
|---|---|
| LI-A1 Content and perspective | 25% |
| LI-A2 Reach and engagement | 20% |
| LI-A3 Conversation | 15% |
| LI-A4 Page setup and growth | 20% |
| LI-A5 Outcomes | 10% |
| LI-A6 Compliance | 10% |
| Total | 100% |

LinkedIn Health Score = weighted sum; share any unscored weight across the rest in proportion and say so. Bands: 80+ strong, 60 to 79 working, 40 to 59 needs work, under 40 starting out.
