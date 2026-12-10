# LinkedIn Page baseline: Ella Baché Hobart

The real starting point for the salon's LinkedIn Page, and how to measure it. Source D3 (`li-sources.md`): Metricool brand 7970288, pulled 27/11/2026.

## 1. Live data sources (Metricool field IDs)

Metricool network `linkedin`, Page urn:li:organization:143970896. Data available from 06/10/2026.

| Use | Field IDs |
|---|---|
| Page trend | LIEV01 followers, LIEV08 new followers (net), LIEV18 posts impressions, LIEV22 total content impressions, LIEV27 total content (posts + newsletters), LIEV28 total interactions, LIEV10 interactions, LIEV19 posts shares, LIEV07 post clicks, LIEV29 page button clicks, LIEV30 page unique impressions, LIEV31 page impressions, LIEV9998 engagement |
| Each post | LIPO02 date and time, LIPO04 text, LIPO08 URL, LIPO19 type, LIPO12 impressions, LIPO13 reactions, LIPO10 comments, LIPO18 shares, LIPO09 clicks, LIPO16 video views, LIPO14 time watched, LIPO9999 engagement |
| Reactions by type | LIPO21 to LIPO26 |
| Audience | LIDC01/02 country, LIDA01/02 area, LIDI01/02 industry, LIDF01/02 function, LIDS01/02 seniority, LIDZ01/02 company size |
| Newsletters (once eligible) | LIST* |

LIEV03 (impressions) is deprecated: use LIEV22. Metricool does not track LinkedIn competitors. The owners' personal profiles are not in Metricool; their post analytics are in LinkedIn.

## 2. Starting point (27/11/2026)

| Measure | Value | Source |
|---|---|---|
| Followers | 1 (unchanged 07/10 to 25/11/2026) | LIEV01 |
| Posts | 0 | LIPO* (no rows 01/01/2025 to 27/11/2026); LIEV27 = 0 |
| Page impressions | 3 on 06/10/2026 (when created) | LIEV31 |
| Logo, cover, Overview, button | Unknown | Ask the owner |
| Admins | Unknown | Ask the owner |

## 3. Milestones LinkedIn names

- **150 followers:** LinkedIn recommends Pages have at least 150 to help growth [L15], and says growth becomes much easier after it [L9]. Page newsletters need more than 150 to be evaluated [L17].
- **Weekly posting:** Pages that post weekly grow faster than monthly [L4].

## 4. Measures that matter

1. **Followers** (LIEV01, LIEV08), toward 150.
2. **Impressions per post** (LIPO12) and **engagement rate** = (reactions + comments + shares) / impressions x 100. Say which formula is used.
3. **Comments** (LIPO10): conversation quality matters [L1].
4. **Clicks** (LIPO09) on gift-voucher, hiring and partnership posts.
5. **Outcomes:** corporate voucher enquiries, job applications, partnership conversations (ask the owner; note the source).

## 5. Posting times: test windows (no data yet)

Metricool's LinkedIn best-time curve (queried 27/11/2026) puts Monday low and Saturday high, which looks like a US audience shifted by the time difference. Not usable for Hobart. Start with these labelled test windows (Hobart time, working hours):
- Tuesday to Thursday, 8 am to 9:30 am
- Tuesday to Thursday, 12 pm to 1 pm

After 8 or more posts, compare impressions in the first 48 hours by slot and replace this section with the Page's own data.

## 6. First 90 days: process targets

| By | Target |
|---|---|
| 31/12/2026 | Page set up (`li-page`); the owners decide whether they'll post as themselves; 4 Page posts (1 a week) |
| 31/01/2027 | 8 Page posts; invitations sent to relevant 1st-degree connections; first `li-analyze` |
| 28/02/2027 | 12 Page posts; 150 followers as the stretch target; first `li-audit` |

## 7. How to update this file

Monthly with the other channels: pull LIEV* and LIPO*, add a row below, replace Section 5 once there are 8 posts.

| Month | Posts | Followers (end) | Median impressions | Median engagement % | Notes |
|---|---|---|---|---|---|
| Nov 2026 | 0 | 1 | n/a | n/a | Page created 06/10/2026; no posts yet |
