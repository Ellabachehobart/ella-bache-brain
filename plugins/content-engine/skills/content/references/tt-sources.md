# TikTok Sources: what every TikTok rule in this plugin rests on

Every platform fact in the `tt-*` files carries a source code like [T3]. This file lists each source, its date, and what it supports. TikTok changes its pages often (the Community Guidelines were last rewritten 25/08/2026, effective 24/09/2026). When a rule matters (money, legal, a published post), re-open the source first.

Research done 27/11/2026 (Hobart). TikTok's guideline and help pages load with JavaScript and hide detail behind "More information" buttons. They were read in Chrome with every section expanded. Research notes are in the build workspace, not in the plugin.

## Official TikTok sources

| Code | Source | Page date | Supports |
|---|---|---|---|
| T1 | TikTok, "Introduction to the TikTok recommendation system", https://www.tiktok.com/transparency/en/recommendation-system | Not dated (read 27/11/2026) | How For You works: prediction score from likes, shares, comments, skips, Not Interested, follows, profile visits, finishing, favourites, time spent, tapping the sound; similarity check (too-similar videos, e.g. same sound, swapped out); rule to include creators from the viewer's region; video signals: time posted, region, author's language, sound, length, hashtags |
| T2 | TikTok Community Guidelines, "Integrity and Authenticity", https://www.tiktok.com/community-guidelines/en/integrity-authenticity | Released 25/08/2026, effective 24/09/2026 | Not recommended (FYF ineligible): reused or unoriginal content without creative edits, "such as clips that show someone else's watermark or logo"; low-quality or minimally edited content; "Like-for-like" promises; false incentives for following; misleading claims to boost views. AI-generated realistic content must be labelled. Spam rules |
| T3 | TikTok Community Guidelines, "Regulated Goods, Services, and Commercial Activities", https://www.tiktok.com/community-guidelines/en/regulated-commercial-activities | Released 25/08/2026, effective 24/09/2026 | Invasive cosmetic procedures defined as "cutting the skin or using needles"; marketing them is not allowed except by verified business accounts in some regions. Commercial content must use the content disclosure setting, including "Promoting your own business, product, or service"; undisclosed content may lose reach |
| T4 | TikTok Community Guidelines, "Mental and Behavioral Health" (Body Image), https://www.tiktok.com/community-guidelines/en/mental-behavioral-health | Released 25/08/2026 | Not recommended and 18+: products or services with "exaggerated or harmful claims, such as those promising fast or dramatic results"; promoting body types as "ideal"; cosmetic surgery without explaining risks. Not allowed: body comparison trends |
| T5 | TikTok Community Guidelines, "Sensitive and Mature Themes", https://www.tiktok.com/community-guidelines/en/sensitive-mature-themes | Released 25/08/2026 | Not recommended and 18+: significant adult body exposure (underwear that doesn't cover most of the buttocks); in some regions moderate exposure. Not recommended: young people in clothing that reveals cleavage; significant bleeding; shock effects. Not allowed: significant body exposure of young people |
| T6 | TikTok Business Help Centre, "How to turn on the Commercial Content Disclosure setting in TikTok", https://ads.tiktok.com/help/article/how-to-turn-on-the-commercial-content-disclosure-setting-in-tiktok | Last updated January 2026 | Where the setting is (post screen, after posting, LIVE, web upload); "Your brand" vs "Branded content"; labels "Commercial content" and "Paid partnership". Creator article: disclosure "will not affect the way TikTok recommends content" |
| T7 | TikTok, "Branded Content Policy", https://www.tiktok.com/legal/page/global/bc-policy/en | Not dated (read in full 27/11/2026) | Paid or gifted creator content: disclosure toggle; product named in the video or caption; no misleading claims; no content that exploits insecurities about beauty ideals. Prohibited industries include "Cosmetic clinics, including tattoo services, laser hair removal services and cosmetics making medicinal claims" and "Any medical institutions, treatments or devices" |
| T8 | TikTok Advertising Policies, "Healthcare and Pharmaceuticals", https://ads.tiktok.com/help/article/tiktok-ads-policy-healthcare-pharmaceuticals | Last updated September 2026 | Australia: "Cosmetic clinics: Not allowed." Medical-related services not allowed, examples include "Skin tanning boosters or accelerators" and "Invasive cosmetic procedures such as rhinoplasty, face or lip fillers, and microdermabrasion" |
| T9 | TikTok For Business blog, "Data-driven tips to make your organic content stand out", https://ads.tiktok.com/business/en-US/blog/data-driven-tips-make-organic-content-stand-out | 14/12/2021 (old) | TikTok's own data: 720p or higher; 93% of top videos use audio; 1 in 4 top videos are 21 to 34 seconds; full-screen 9:16 (+60.5% impressions); vertical (+40.1%) |
| T10 | TikTok For Business blog, "TikTok Creative Strategy Guide for Small Businesses", https://ads.tiktok.com/business/en-AU/blog/tiktok-creative-strategy-small-business | Not dated (cites 2021 studies) | Consistency over daily posting; behind-the-scenes series; auto captions; Creative Center for trends; hook, unique point, call to action |
| T11 | TikTok for Developers, "Content Posting API: Media Transfer Guide", https://developers.tiktok.com/doc/content-posting-api-media-transfer-guide | Not dated (read 27/11/2026) | Scheduled uploads (Metricool uses this): MP4 or MOV, H.264, 23 to 60 fps, 360 to 4096 px per side, up to 4 GB; "All TikTok creators can post 3-minute videos", some 5 or 10 minutes; images JPEG or WebP, up to 1080p, 20 MB |
| T12 | TikTok for Developers, "Content Posting API: Photo post", https://developers.tiktok.com/doc/content-posting-api-reference-photo-post | Not dated | Photo posts: title up to 90 characters, description up to 4,000, up to 35 photos; own-business disclosure flag; AI-generated label; 5 unposted uploads per 24 hours |
| T13 | TikTok for Developers, "Content Posting API: Direct Post", https://developers.tiktok.com/doc/content-posting-api-reference-direct-post | Last updated 04/08/2026 | Video caption up to 2,200 characters through the API; own-business and paid-partnership flags; AI label; cover frame; daily post cap exists (number not published) |
| T14 | TikTok Business Help Centre, "About TikTok account entitlements", https://ads.tiktok.com/help/article/about-tiktok-account-entitlements | Last updated May 2026 | Bio link, address, phone and email can only be shown on the profile by a Verified Business Account; Advanced Access can edit them but not display them; scheduler, auto messages |
| T15 | TikTok Business Help Centre, business verification, https://ads.tiktok.com/help/article/about-business-registration and https://ads.tiktok.com/help/article/how-to-register-a-business-account | June 2026 / May 2026 | Verification is optional, available in Australia, needs a business registration document and identity document; breaking the guidelines can trigger re-verification |
| T16 | TikTok Help Centre, "Discover and search", https://support.tiktok.com/en/using-tiktok/exploring-videos/discover-and-search | Not dated | Search covers posts, people, sounds, hashtags; inappropriate content left out. TikTok does not publish how search ranks |
| T17 | TikTok Newsroom, "Introducing the Local Feed", https://newsroom.tiktok.com/introducing-the-local-feed | 11/02/2026 | US launch (earlier "Nearby" in the UK, Italy, Germany); ranks by location, topic, recency. Not confirmed for Australia |
| T18 | TikTok Business Help Centre, "How to use the Commercial Music Library", https://ads.tiktok.com/help/article/how-to-use-the-commercial-music-library ; TikTok Business blog, https://ads.tiktok.com/business/en-US/blog/audio-library-royalty-free-music | Not dated | Business Accounts see only Commercial Sounds; General Music Library songs "are not pre-cleared for commercial content ... and are not available for use by any brand or business" |
| T19 | TikTok Newsroom, "New tools to promote kindness" and Safety Center "Community controls", https://newsroom.tiktok.com/en-us/new-tools-to-promote-kindness ; https://www.tiktok.com/safety/community-controls/ | 2021 / not dated | Filter All Comments (hold until approved), spam and keyword filters, who can comment, per-video settings |
| T20 | TikTok Community Guidelines, "Accounts and Features", https://www.tiktok.com/community-guidelines/en/accounts-features | Released 25/08/2026, effective 24/09/2026 (read expanded 27/11/2026) | Accounts that "post a lot of content that's ineligible for the FYF" may have the account and its content made ineligible and "harder to find"; some allowed content "might not appear as a top result" in search; search results are personalised by past searches and what you've watched. LIVE sessions are not recommended if they show low-quality screens (black, blank, blur) or graphic material that may cause disgust |

## Other sources

| Code | Source | Date | Supports |
|---|---|---|---|
| S31 | Tasmanian Treasury, "Exempt games" (see `fb-sources.md`) | Read 27/11/2026 | Free-to-play competitions and trade promotions in Tasmania |
| S32 | `ella-bache-hobart.md` Section 5 | Plugin file | Australian claims and disclosure rules (Ad Standards, ACCC, ACL, TGA) |

## Salon data

| Code | Source | Date | Supports |
|---|---|---|---|
| D2 | Metricool brand 7970288, TikTok `ellabachehobart6` (TKEV*, TKPO*), plus the public profile page | Pulled 27/11/2026 | `tt-account-baseline.md` |

## Known gaps (not confirmed from an official source)

| Topic | What we use instead | Status |
|---|---|---|
| How TikTok search ranks | Keyword in the spoken line, on-screen text and caption | Industry practice; label it "our reading" |
| Caption length in the app | 2,200 characters (the API limit, which Metricool uses) | The app may allow more; stay at 2,200 or under |
| Hashtag count | 3 to 5 relevant hashtags | Not a TikTok rule; T1 only says hashtags are a signal |
| Best posting times | Test windows in `tt-account-baseline.md` Section 5 | Metricool has no data for this account yet |
| Whether the account is a Business Account | Ask the owner (`tt-profile`) | Unknown on 27/11/2026 |
| Local Feed in Australia | Not assumed | Check in the app |
