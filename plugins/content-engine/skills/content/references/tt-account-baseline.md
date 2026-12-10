# TikTok account baseline: @ellabachehobart6

The real starting point for the salon's TikTok, and how to measure it. Source D2 (`tt-sources.md`): Metricool brand 7970288 and the public profile, checked 27/11/2026.

## 1. Live data sources (Metricool field IDs)

Metricool network `tiktok`, account `ellabachehobart6`. Data available from 25/10/2026 (when it was connected).

| Use | Field IDs |
|---|---|
| Account trend (daily) | TKEV01 videos, TKEV02 views, TKEV07 followers, TKEV08 new followers (net), TKEV09 profile views, TKEV11 reach, TKEV12 video views in period, TKEV16 followers gained, TKEV17 followers lost, TKEV9998 engagement |
| Each video | TKPO02 published with time, TKPO03 URL, TKPO05 description, TKPO06 duration, TKPO07 views, TKPO08 likes, TKPO09 comments, TKPO10 shares, TKPO11 reach, TKPO13 full video watched rate, TKPO14 total time watched, TKPO15 average time watched, TKPO22 type |
| Where views came from (each video) | TKPO16 For You, TKPO17 Following, TKPO18 Hashtag, TKPO19 Sound, TKPO20 Profile, TKPO21 Search |
| Account-wide distributions | TKDS01/02 impression source, TKDV01/02 average view metrics |
| Audience | TKDC01/02 country, TKDG01/02 gender |

Metricool does not support TikTok competitors (only Instagram, Facebook, Twitch, YouTube, X and Bluesky). TikTok Studio in the app shows more (search queries, retention curve), which the owner can screenshot.

## 2. Starting point (27/11/2026)

| Measure | Value | Source |
|---|---|---|
| Followers | 1 (unchanged 08/11 to 26/11/2026) | Metricool TKEV07 |
| Videos | 0 | Metricool TKPO (no rows 2024 to 27/11/2026); public profile |
| Likes | 0 | Public profile |
| Display name | `ellabachehobart6` (should be "Ella Baché Hobart") | Public profile |
| Bio | Empty ("No bio yet.") | Public profile |
| Following | 0 | Public profile |
| Account type (Business or personal) | Unknown | Ask the owner |
| Verified Business Account | Unknown (needed to show a website link and phone on the profile [T14]) | Ask the owner |

Ella Baché franchise peers seen on TikTok (useful to study, never copy): Bairnsdale (`ella.bache.bairns`), Coomera (`ellabachecoomera`), Perth City (`ellabacheperthcity`), Perth (`ellabacheperth`), Carindale, Port Macquarie (`ellabacheportmacq`), Whitfords (`ellabachewhitfords`), Tamworth, Charlestown, Gunnedah (`EllaBache_Gunnedah`). Hobart competitors Escape and White Sage: check with `tt-competitor`.

## 3. What we know works for the salon elsewhere (to test on TikTok, not assume)

From Instagram (`account-baseline.md`) and Facebook (`fb-account-baseline.md`): real client stories, therapists on camera and skin education did best; offers do well on Facebook; bare photos and carousels did poorly. These are hypotheses for TikTok only.

## 4. Measures that matter on TikTok (in order)

1. **Average watch time as a share of length** (TKPO15 / TKPO06). The clearest sign the hook and edit work.
2. **Full video watched rate** (TKPO13).
3. **For You share of views** (TKPO16). High means TikTok is showing it to non-followers.
4. **Search share** (TKPO21). Shows whether searchable topics work.
5. **Shares** (TKPO10) and **comments** (TKPO09).
6. **Profile views** (TKEV09) and **followers gained** (TKEV16).
7. **Bookings**: ask "How did you hear about us?" and note TikTok in Shortcuts; GA4 source `tiktok` once a link is possible (`tt-profile-and-conversion.md`).

Engagement rate (TikTok) = (likes + comments + shares) / views x 100. Say which formula is used in every report.

## 5. Posting times: test windows (no data yet)

Metricool's best-time curve for TikTok (queried 27/11/2026) is a general pattern, not this account's audience: peaks around 10 am, 12 pm and 6 pm, weekends lower. Start with these labelled test windows, Hobart time:
- Weekdays 12 pm to 1 pm
- Weekdays 6 pm to 8 pm
- Saturday 9 am to 11 am

After 8 or more videos, compare views in the first 24 hours by slot and replace this section with the salon's own data.

## 6. First 90 days: process targets (not number guesses)

There is no baseline to set view targets from. Targets are about doing the work and learning:

| By | Target |
|---|---|
| 31/12/2026 | Profile set up (`tt-profile`); account type and verification decided; 6 videos posted |
| 31/01/2027 | 14 videos (1 to 2 a week); first monthly `tt-analyze` report; first number targets set from real data |
| 28/02/2027 | 22 videos; one repeatable series identified (the format with the best watch time); first `tt-audit` |

Alert thresholds once there are 10 videos: average watch time under 30% of length for 3 videos in a row (hook problem); For You share under 50% (not being recommended, check `tt-ranking.md` Section 4).

## 7. How to update this file

Monthly, with the Facebook and Instagram refresh:
1. Pull TKEV* for the month and TKPO* for each video.
2. Add a row to the history table below.
3. Update Section 5 once there are 8 or more videos.
4. Note any video that was not recommended (For You share near zero) and why.

| Month | Videos | Followers (end) | Median views | Median avg watch % | Median For You % | Notes |
|---|---|---|---|---|---|---|
| Nov 2026 | 0 | 1 | n/a | n/a | n/a | Account connected to Metricool 25/10/2026; no videos yet |
