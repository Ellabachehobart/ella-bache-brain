# Facebook Sources: what every Facebook rule in this plugin rests on

Every platform fact in the `fb-*` files carries a source code like [S3]. This file lists each source, the date it was read in full, and what it supports. Meta changes these pages often: when a rule matters (money, legal, a published post), re-open the source first.

Research done 27/11/2026 (Hobart). Pages were read in full in Chrome; Meta's ranking and policy pages load with JavaScript and do not show their text to a plain fetch.

## Official Meta sources

| Code | Source | Page date | Supports |
|---|---|---|---|
| S1 | Meta Transparency Center, "Facebook Feed AI system", https://transparency.meta.com/features/explaining-ranking/fb-feed/ | Updated 06/10/2026 | How connected content is ranked; ~500 posts scored; content-type mix; predictions incl. scroll past, link click and time on site, comment relevance |
| S2 | Meta Transparency Center, "Facebook Feed Recommendations AI system", https://transparency.meta.com/features/explaining-ranking/fb-feed-recommendations/ | Updated 24/06/2026 | How suggested (unconnected) content is ranked; shares, private shares, screenshots, RSVP with distance to venue |
| S3 | Meta Transparency Center, "Facebook Reels AI system", https://transparency.meta.com/features/explaining-ranking/fb-reels/ | Updated 19/06/2026 | Reel ranking: completions and watch time by others, reel length, author, hides |
| S4 | Meta Transparency Center, "Facebook Stories AI system", https://transparency.meta.com/features/explaining-ranking/fb-stories/ | Updated 01/04/2026 | Story ranking: 24-hour window, exits, skips, replies via Messenger, balance of people and Pages |
| S5 | Meta Transparency Center, "Types of Content We Demote", https://transparency.meta.com/features/approach-to-ranking/types-of-content-we-demote/ | Updated 02/07/2025 | Current demotion categories: clickbait links, engagement bait, fact-checked misinformation, likely violating content |
| S6 | Meta Transparency Center, "Engagement Bait" guideline, https://transparency.meta.com/features/approach-to-ranking/content-distribution-guidelines/engagement-bait/ | Not dated | Definition of engagement bait and what is exempt |
| S7 | Meta Transparency Center, "Clickbait Links" guideline, https://transparency.meta.com/features/approach-to-ranking/content-distribution-guidelines/clickbait-links/ | Not dated | Definition of clickbait links ("You won't believe...", ALL CAPS, excessive "!") |
| S8 | Facebook Help Centre, "About recommendations on Facebook" (Recommendations Guidelines), https://www.facebook.com/help/1257205004624246 | Not dated | What Facebook won't recommend: unoriginal content, long unrelated captions, bought likes, cosmetic surgery and weight-loss promotion (teen protections) |
| S9 | Meta Advertising Standards, "Health and Wellness", https://transparency.meta.com/policies/ad-standards/restricted-goods-services/health-wellness | Change log 22/07/2026 | Boosts and ads: cosmetic procedures 18+, laser or light treatments, peels, microneedling, before and after 18+; no "statements of inferiority"; no health clickbait |
| S10 | Meta for Creators blog, "Making it easier to create videos on Facebook", https://creators.facebook.com/blog/making-it-easier-to-create-videos-on-facebook | 17/06/2025 | All videos become reels; no length or format limits; 10 to 30 s reels drive reach, 30 s to 3 min drive engagement; 3-second and 1-minute views kept |
| S11 | Meta for Creators blog, "Cracking down on spammy content", https://creators.facebook.com/blog/cracking-down-on-spammy-content | 24/04/2025 | Original content and authentic engagement prioritised; no more than 5 hashtags; long distracting or unrelated captions limited to followers |
| S12 | Meta for Creators blog, "Combating Unoriginal Content", https://creators.facebook.com/blog/combating-unoriginal-content | 14/07/2025 | Reduced distribution for repeated reuse; duplicates demoted; best practices incl. captions with no links, minimal capitals, no more than five hashtags; avoid third-party watermarks |
| S13 | Meta for Creators blog, "Supporting Creators Who Post Original Content on Facebook", https://creators.facebook.com/blog/supporting-original-content-on-facebook | 13/03/2026 | Definition of original; re-uploading posts you weren't involved in creating is unoriginal and deprioritised |
| S14 | Meta for Developers, "Reels Publishing API", https://developers.facebook.com/docs/video-api/guides/reels-publishing | Updated 30/07/2026 | Reels posted through apps and schedulers (Metricool): 9:16, 1080 x 1920 (min 540 x 960), 24 to 60 fps, 3 to 90 s; reel as Page story max 60 s; 30 API posts per 24 h |
| S15 | Facebook Help Centre, "Create a reel on Facebook", https://www.facebook.com/help/2862139500770200/ | Update note September 2025 | In-app reels: any length, any aspect ratio; all videos except Stories and Live are reels |
| S16 | Facebook Help Centre, "Facebook Page profile picture and cover photo dimensions", https://www.facebook.com/help/125379114252045 | Not dated | Profile 320 x 320, circle crop; cover 851 x 315 sRGB JPG under 100 KB loads fastest; min 400 x 150; 16:9 desktop, 2.4:1 mobile; profile picture overlaps cover by about 40 px on mobile |
| S17 | Facebook Help Centre, Page Stories pages: https://www.facebook.com/help/425367811379971/ ; https://www.facebook.com/help/969908633148028/ ; https://www.facebook.com/help/249460088951927/ | Not dated | Page stories public, 24 hours, stickers and music, insights kept 28 days |
| S18 | Facebook Help Centre, "Create an event for your Facebook Page", https://www.facebook.com/help/116346471784004/ | Not dated | Page events are public; how to create |
| S19 | Facebook Help Centre, Insights pages: https://www.facebook.com/help/268680253165747/ ; https://www.facebook.com/help/131809553587433/ ; https://www.facebook.com/help/274400362581037/ ; https://www.facebook.com/help/1058921104854595/ | Not dated | Business Dashboard and Meta Business Suite insights; 2 years of data; demographics need 100+ people; definitions of Page views, reach (estimated), impressions; reel insights |
| S20 | Facebook Help Centre, reviews: https://www.facebook.com/help/500762053364226/ ; https://www.facebook.com/help/548274415377576/ | Not dated | Rating needs 5+ reviews; only public recommendations count; not verified purchases; recommendations may help Facebook search |
| S21 | Facebook Help Centre, "About branded content and paid partnerships on Facebook", https://www.facebook.com/help/233665870791913/ | Not dated | Paid Partnership label; branded content vs ads |
| S22 | Meta Business Help Centre, "Branded Content Policies", https://www.facebook.com/business/help/221149188908254/ | Not dated | Branded content tool required; tag partner with permission; cosmetic procedures age-gated 18+; no title card in first 3 seconds |
| S23 | Facebook Help Centre, comments: https://www.facebook.com/help/111845295668907/ ; https://www.facebook.com/help/1494019237530934/ ; https://www.facebook.com/help/297845860255949/ ; https://www.facebook.com/help/131671940241729/ ; https://www.facebook.com/help/1017549069082358/ | Not dated | Reply publicly or privately; comment ranking; hide vs delete; up to 1,000 blocked keywords; profanity filter |
| S24 | Facebook Help Centre, messages: https://www.facebook.com/help/1698046970464236/ ; https://www.facebook.com/help/475643069256244/ ; https://www.facebook.com/help/1625715647696553/ | Not dated | Instant reply; Very responsive badge (90% response rate and 15-minute response time over 7 days) |
| S25 | Facebook Help Centre, "Add an action button to your Facebook Page", https://www.facebook.com/help/977869848936797/ | Not dated | How to add or edit the Page button |
| S26 | Meta, "Pages, Groups and Events Policies", https://www.facebook.com/policies/pages_groups_events/ | Not dated | Promotions: official rules, release Meta, no requirement or incentive to share, repost or tag; data collection consent; event costs |
| S27 | Facebook Help Centre, "Share your Instagram posts to Facebook", https://www.facebook.com/help/2808345489420767/ | Not dated | Per-post and automatic sharing from Instagram via Accounts Centre |
| S28 | Facebook Help Centre, "How to use hashtags on Facebook", https://www.facebook.com/help/587836257914341/ | Not dated | Hashtags clickable; single word; no punctuation |
| S29 | Facebook Help Centre, "How to share a post from your Facebook Page to a Facebook group", https://www.facebook.com/help/308681899565007/ | Not dated | Pages can share posts into groups |
| S30 | Facebook Newsroom, "Fighting Engagement Bait on Facebook", https://about.fb.com/news/2017/12/news-feed-fyi-fighting-engagement-bait-on-facebook/ | 18/12/2017, updates to 30/01/2019 | Example "LIKE this if you're an Aries!"; Page-level demotions for repeat use; advice and recommendation requests are fine; bait in comments and video audio demoted |

## Australian sources

| Code | Source | Date | Supports |
|---|---|---|---|
| S31 | Tasmanian Department of Treasury and Finance, "Exempt games", https://www.treasury.tas.gov.au/liquor-and-gaming/gambling/permits/exempt-games | Not dated (read 27/11/2026) | Free-to-play games and trade promotions are permitted; trade promotion conditions |
| S32 | `ella-bache-hobart.md` Section 5 (Ad Standards Code, AANA guidance, ACCC influencer guidance, Australian Consumer Law, TGA) | Plugin file | Australian claims and disclosure rules; these apply on Facebook exactly as on Instagram |

## Salon data

| Code | Source | Date | Supports |
|---|---|---|---|
| D1 | Metricool brand 7970288, Facebook Page 150824054951849, feed posts, reels, evolution, city, best times | Pulled 27/11/2026 | `fb-account-baseline.md` |

## Known gaps (not confirmed from an official source)

| Topic | What we use instead | Status |
|---|---|---|
| Feed photo pixel sizes | 2048 px on the long edge, 4:5 or 1:1 (old Help Centre answer quoted by third parties: 720, 960 or 2048 px wide) | Practical guidance, not a current Meta spec |
| Link preview image size | 1.91:1, 1200 x 630 (Open Graph convention; set by the website's og:image) | Convention, not confirmed from Meta in this research |
| Characters shown before "See more" | Write the point into the first line (no official number published) | Not published by Meta |
| Facebook Reels and Stories safe zones | Keep text and faces inside X 70 to 1010 px, Y 150 to 1570 px of a 1080 x 1920 frame (the same map as Instagram in `format-specs.md`; Facebook also overlays the Page name, caption and an action column) | No official Facebook safe-zone map found |
| Page story video length | Under 60 s (matches the API limit for a reel shared as a Page story [S14]) | Help Centre gives no limit |
| Response rate definition | Meta's summary line: first messages answered after a 24-hour gap, over 30 days [S24] | Detail sections would not open |
| Metricool Facebook Reel scheduling limits | Assume the API limits [S14] | Check in Metricool before scheduling a long reel |
