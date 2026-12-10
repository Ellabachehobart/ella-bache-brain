# TikTok format specs

Sizes, lengths and limits for TikTok. Source codes refer to `tt-sources.md`. Where TikTok publishes no figure, the line says "practical" and gives the reason.

## 1. Two routes, two sets of limits

| | Posted in the TikTok app | Scheduled through Metricool (Content Posting API) |
|---|---|---|
| Video length | Depends on the account (the app shows the options) | "All TikTok creators can post 3-minute videos", some 5 or 10 minutes [T11] |
| Caption | Check the app | Up to 2,200 characters [T13] |
| Photo post | Up to 35 photos | Up to 35 photos, title up to 90 characters, description up to 4,000 [T12] |
| Sound | Commercial Sounds for a Business Account [T18] | Whatever is in the uploaded file; check its licence. Photo posts can have recommended music added automatically [T12] |
| Disclosure | Toggle on the post screen [T6] | Own-business flag set in the API [T12, T13]; confirm Metricool sets it, otherwise turn it on in the app after posting [T6] |
| Daily limit | Not published | A daily cap exists, number not published; at most 5 uploads waiting to be posted per 24 hours [T12, T13] |

Default for the salon: keep videos to 3 minutes or less and captions to 2,200 characters or less, so either route works.

## 2. Video

| Item | Spec | Source |
|---|---|---|
| Aspect ratio | 9:16, full screen, no black bars | T9 (full screen: +60.5% impressions, TikTok's 2021 data) |
| Resolution | 1080 x 1920 recommended; 720p minimum for quality | T9 (720p+: +5.4%); T11 allows 360 to 4,096 px per side |
| Frame rate | 23 to 60 fps (30 fps is fine) | T11 |
| File | MP4 (H.264) preferred; MOV accepted | T11 |
| File size | Up to 4 GB through the API | T11 |
| Length to start with | 15 to 35 seconds for education, 7 to 15 seconds for a quick reveal | Practical: TikTok's 2021 figure (21 to 34 s for 1 in 4 top videos) [T9]; adjust from our own average watch time |
| Sound | Always some audio: voice, commercial sound, or both | T9 (93% of top videos use audio, 2021) |
| Captions (subtitles) | Turn on auto captions and check them | T10 |
| Cover | Choose a frame that shows the subject and the on-screen title | T13 allows a cover frame |

## 3. Safe zone for on-screen text (practical)

TikTok's buttons sit on the right side and the caption and account name at the bottom. TikTok's official safe-zone pixels are published for ads in Ads Manager, not for organic posts. Practical rule used by the plugin: keep text and faces inside the central area, about 120 px from the left, 150 px from the right, 250 px from the top and 400 px from the bottom on a 1080 x 1920 frame. Check the preview in the app before posting.

## 4. Photo posts (photo mode)

| Item | Spec | Source |
|---|---|---|
| Photos | 2 to 35 per post | T12 |
| Title | Up to 90 characters | T12 |
| Description | Up to 4,000 characters (API) | T12 |
| Image files | JPEG or WebP, up to 1080p, 20 MB each | T11 |
| Size | 1080 x 1920 (9:16) for full screen; 1080 x 1350 also works | Practical |
| Cover | Choose which photo is the cover | T12 |

Use photo posts for step-by-step routines, "what to bring" checklists, price and package explainers. One clear line of text per photo.

## 5. Profile

| Item | Rule | Source |
|---|---|---|
| Username | Short and searchable. Current handle `ellabachehobart6` (the "6" is not ideal); changing it is the owner's decision | D2 |
| Display name | Should read "Ella Baché Hobart" (currently shows `ellabachehobart6`) | D2 |
| Bio | Currently empty. What the salon does, where, how to book | D2 |
| Website link, address, phone, email on the profile | Shown only on a Verified Business Account | T14 |
| Profile photo | Logo or salon photo, recognisable at small size; 200 x 200 px minimum is practical | Practical |

## 6. Comments and replies

Reply to a comment with a new video (good for real client questions). Pin one comment. Settings: who can comment, filter keywords, filter spam, hold all comments for approval [T19].

## 7. Other formats (not used yet)

TikTok Stories (24 hours) and LIVE exist. LIVE is not recommended for a new account without a plan; LIVE sessions with blank or blurry screens or graphic material are not recommended [T20]. Revisit after the first 20 videos.

## 8. Music licence reminder [T18]

Commercial sounds are cleared for TikTok only. Export a clean copy without music if the same footage will go to Instagram or Facebook, and add that platform's own licensed music there.
