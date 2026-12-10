# TikTok profile, setup and the path to a booking

Source codes refer to `tt-sources.md`. Every setting change here is a recommendation for the owner; nothing is changed without their yes.

## 1. Current state (27/11/2026, D2)

Handle `ellabachehobart6`, display name `ellabachehobart6`, no bio, no videos, 1 follower, following 0. Account type and verification status unknown.

## 2. Setup checklist (for `tt-profile` and `tt-audit`)

| # | Item | Recommendation | Why |
|---|---|---|---|
| 1 | Account type | Business Account | Commercial Music Library, analytics, scheduler, auto messages; the music rule applies to brands anyway [T14, T18] |
| 2 | Verification | Apply for business verification (Australia is supported; needs the business registration document and an identity document) | Only a Verified Business Account can show the website link, phone, address and email on the profile [T14, T15] |
| 3 | Display name | "Ella Baché Hobart" | People search the name; matches Instagram and Facebook |
| 4 | Username | Consider `ellabachehobart` if free (the "6" looks like a duplicate). The owner's decision; changing it later breaks shared links | Recognition |
| 5 | Profile photo | The salon logo from the Canva brand kit, or the shopfront | Same as other channels |
| 6 | Bio (80 characters is a practical target) | e.g. "Skin-first salon, 7 Criterion St Hobart. Facials, brows, lashes, SHR/IPL. Book (03) 6234 2379" (check length in the app) | Says what, where, how to book |
| 7 | Website link | ellabachehobart.com.au with UTM (Section 4), once verified | Tracks bookings |
| 8 | Contact (phone, email, address) | Show once verified | Booking path |
| 9 | Auto messages | Welcome message and auto-reply with phone and hours (Advanced Access or verified) [T14] | DMs answered after hours |
| 10 | Comment settings | Filter spam and offensive comments on; keyword filter list (Section of `tt-community.md`) [T19] | Protects the comments |
| 11 | Privacy | Public account; Duet and Stitch allowed or off by choice | Public is needed for For You |
| 12 | Linked accounts | Instagram linked on the profile | Cross-discovery |

## 3. Paths from TikTok to a booking

| Path | Works now? | Notes |
|---|---|---|
| Phone number in the caption | Yes | "(03) 6234 2379"; most reliable |
| Phone in a pinned comment | Yes | Pin one comment per video [T19] |
| Website link on the profile | Only once verified [T14] | Use the UTM below |
| DM | Yes | Reply within business hours; auto message with phone after hours |
| Online booking | Via the website | Say which category to look under (the widget can't open on a service) |
| Walk-in | Yes | Address in bio and caption |

## 4. UTM tags for TikTok

```
https://ellabachehobart.com.au/[page]?utm_source=tiktok&utm_medium=[medium]&utm_campaign=[campaign]&utm_content=[content]
```

| Parameter | Values |
|---|---|
| utm_source | `tiktok` |
| utm_medium | `organic` (profile link), `bio`, `paid` |
| utm_campaign | e.g. `formal-packages-2026`, `christmas-vouchers-2026` |
| utm_content | e.g. `profile`, `video-hydrate-walkthrough` |

GA4 (read through the Genie connection) then shows TikTok traffic.

## 5. Measuring TikTok bookings

| Measure | Source |
|---|---|
| Profile views | Metricool TKEV09 |
| Website visits from TikTok | GA4, source = tiktok (once the link shows) |
| DMs and calls | Ask "How did you hear about us?" at booking; note TikTok in Shortcuts |
