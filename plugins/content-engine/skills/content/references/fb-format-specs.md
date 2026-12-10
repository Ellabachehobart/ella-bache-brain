# Facebook Format Specs (Ella Baché Hobart Page)

The Facebook equivalent of `format-specs.md`. Source codes refer to `fb-sources.md`. Where Meta publishes no number, this file says so and gives the practical value the plugin uses instead.

## 1. Two routes, two sets of limits

How a video gets onto Facebook changes the limits:

| Route | Who uses it | Reel limits | Source |
|---|---|---|---|
| Facebook app or facebook.com | The owner or the team posting by hand | "any length, any aspect ratio"; all videos except Stories and Live are reels | S15 |
| Reels Publishing API | Metricool and every other scheduler | 9:16; 1080 x 1920 recommended, minimum 540 x 960; 24 to 60 fps; **3 to 90 seconds**; a reel shared as a Page story max 60 seconds; aspect ratios between 16:9 and 9:16 accepted; 30 API posts per 24 hours | S14 |

**Plugin default:** 9:16, 1080 x 1920, 15 to 60 seconds. That fits both routes. Anything over 90 seconds is posted by hand in the Facebook app, not through Metricool.

## 2. Reels

| Spec | Value | Source |
|---|---|---|
| Aspect ratio | 9:16 (vertical) | S14 |
| Resolution | 1080 x 1920 (min 540 x 960) | S14 |
| Frame rate | 24 to 60 fps, fixed | S14 |
| File | MP4, H.264 (H.265 supported), progressive scan, chroma 4:2:0, closed GOP 2 to 5 s | S14 |
| Audio | AAC LC, stereo, 48 kHz, 128 kbps or more | S14 |
| Length (scheduler) | 3 to 90 seconds | S14 |
| Length (in app) | Any | S15 |
| Length that suits the goal | 10 to 30 s for reach; 30 s to 3 min for engagement with followers | S10 |
| Cover | Choose a cover image at upload | S15 |
| Description | Can include hashtags ("Hashtags help other people find your reel when searching") | S15 |
| Location | Can tag the salon's location | S14 |
| Collaborator | Can invite another Page to co-publish (10 invites per Page per 24 h) | S14 |
| Safe zone | Not published by Meta. Use X 70 to 1010 px, Y 150 to 1570 px (same map as Instagram, `format-specs.md`) | Gap |
| Watermarks | None from other apps (TikTok, CapCut templates with logos) | S12 |
| Copyright | Upload runs a copyright check; licensed music can restrict a reel | S14 |

**Facebook-specific reel rules:**
- If the reel was made for Instagram by the salon, it can go on Facebook unchanged in picture; write a Facebook description (Section 7) [S12].
- Don't upload head-office brand videos as they are. They count as "re-uploading posts you weren't involved in creating" [S13]. Film the salon's own version.
- Branded or partner reels: no title card in the first 3 seconds; mid or end cards no longer than 3 consecutive seconds [S22].

## 3. Stories (Page)

| Spec | Value | Source |
|---|---|---|
| Who can post | Page admins or editors | S17 |
| Audience | Public; followers see it at the top of Feed; anyone can tap the profile picture | S17 |
| Lifespan | 24 hours; insights kept 28 days in Meta Business Suite | S17 |
| Tools | Stickers, music | S17 |
| Size | 9:16, 1080 x 1920 | S14 (practical match) |
| Video length | Keep under 60 seconds (Help Centre gives none; the API caps a reel shared as a Page story at 60 s) | S14 |
| Cards per set | 3 to 5 (Meta's Stories system predicts exits, skips and how many cards people watch) | S4 |
| Safe zone | Same practical map as reels | Gap |

## 4. Photos and albums

| Spec | Value | Source |
|---|---|---|
| Upload size | 2048 px on the long edge, JPG sRGB (PNG for text or logos) | Gap: old Help Centre advice (720, 960 or 2048 px) quoted by third parties; not on a current Meta page |
| Shape for mobile Feed | 4:5 portrait or 1:1 square (takes more of the screen than landscape) | Practical, not a Meta spec |
| Text on the image | Short; the post text carries the detail | Practical |
| Albums | Several photos in one post; first image is the hook | Practical |
| People shown | Consent for every client and therapist; before-and-after only with written consent and head-office approval | S32 |

**Salon finding (D1):** posts of photos with no written text had a median reach of 74 against 200 for posts with text. Never post a bare photo.

## 5. Text posts and link posts

| Type | Use | Rule | Source |
|---|---|---|---|
| Text-only post | A short notice, a question to the community | Plain, warm, one point | S10 (text posts named as lightweight) |
| Link post | Sending people to a page with the full answer (Skin Journal, a treatment page) | Say plainly what the page contains; no curiosity-gap teaser; no ALL CAPS, no "!!!"; link to a fast page | S1, S7 |
| Link preview image | 1.91:1, 1200 x 630, set by the website's og:image tag | Gap: convention, not confirmed from Meta in this research |
| Links in ordinary photo or reel posts | Avoid by default ("captions with no links... perform best"). Use the phone number or the Page action button | S12 |

## 6. Events

| Spec | Value | Source |
|---|---|---|
| Visibility | "All events hosted by Pages are public." | S18 |
| Type | In person (use 7 Criterion Street, Hobart) or Virtual | S18 |
| Reach | Recommended to people partly by "distance between your location and event venue" | S2 |
| Costs | "clearly and prominently disclose any actions or expenses required to attend" | S26 |
| Invitations | Not by automated means | S26 |
| Cover image | 1.91:1 landscape works; Meta gives no current pixel figure | Gap |
| Co-host | Another Page can co-host (request flow) | S18 related article |

## 7. Post text (all formats)

| Element | Rule | Source |
|---|---|---|
| First line | Carries the point; people decide from it (Meta publishes no "See more" character count) | Gap |
| Length | As long as it needs to be and no longer; padding and unrelated lines are named low-quality signals (S8, S11). Plugin guidance, not a Meta figure: 40 to 120 words for a photo or reel, up to about 250 words for a client story | S8, S11 |
| Capitals | Minimal; no ALL CAPS words | S12 |
| Hashtags | 0 to 3 (Meta: "no more than 5"); single words, no punctuation; local and topic only | S11, S12, S28 |
| Links | None in the text by default | S12 |
| Emoji | None (the business's standing rule for social posts) | Salon rule |
| Phone and address | Fine to include; the salon's posts with the phone number and address are common and harmless | D1 |
| Mentions | Tag a person or Page only with their agreement and only if they're in the post | S22, S32 |

## 8. Page profile and cover

| Item | Spec | Source |
|---|---|---|
| Profile picture | 320 x 320 for best quality; cropped to a circle; shows at 176 x 176 (computer) and 196 x 196 (phone) | S16 |
| Cover photo | Loads fastest as an sRGB JPG, 851 x 315, under 100 KB; at least 400 x 150; 16:9 on computers, 2.4:1 on phones; left-aligned; profile picture overlaps the bottom left by about 40 px on phones | S16 |
| Logo or text images | PNG may give a better result | S16 |
| Action button | Set from Page > Options > Add or Edit action button; check the current button with the owner before suggesting a change | S25 |

## 9. Crossposting from Instagram

Instagram can share each post to the Facebook Page ("Also share on...") or do it automatically through Accounts Centre [S27]. Automatic sharing copies the Instagram caption as it is, with Instagram hashtags and "link in bio".

**Plugin rule:** keep automatic sharing OFF. Publish a Facebook version with Facebook text (Section 7). If the owner prefers to cross-share for speed, use "Also share on..." only for posts whose caption has no Instagram-only wording, and check it on Facebook afterwards.

## 10. Format choice for this Page

| Goal | Best format here | Why |
|---|---|---|
| Reach people who don't follow the Page | Reel 15 to 30 s | Reels are recommended beyond followers [S3]; best views on this Page (D1) |
| Sell a package or voucher to locals | Photo with full post text and the phone number, or a reel | The Page's top reach came from offers with clear text (D1) |
| Show work (formal makeup, lashes, brows) | Photo of the real result, client consented, therapist named with agreement | Highest reactions on the Page (D1) |
| An event or open day | Facebook event plus a post sharing it | Distance-based event recommendations [S2] |
| A long skin explanation | Link post to the Skin Journal, or a 30 to 90 s reel | Link time-on-site is a prediction [S1] |
| A quick notice (closure, cancelled spot) | Text or photo post; Story | Lightweight formats [S10] |
