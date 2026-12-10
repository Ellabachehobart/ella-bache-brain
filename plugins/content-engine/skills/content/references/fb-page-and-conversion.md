# Facebook Page Setup and the Path to a Booking (Ella Baché Hobart)

The Facebook equivalent of `conversion-pipeline.md` (Instagram bio, link stickers, DMs). Source codes refer to `fb-sources.md`. Any change to the live Page (name, button, photos, settings) is a draft until the approver says yes.

## 1. Paths from Facebook to a booking

| Path | Starts | Ends | Notes |
|---|---|---|---|
| Phone | Post text, Page button, About | (03) 6234 2379 | Most direct; put it in every booking post |
| Messenger | "Message us" in posts, Page button, comment replies | Staff book it in Shortcuts | Instant reply on; answer within the business day [S24] |
| Online booking | Page button or a link post | ellabache.com.au booking (Hobart) | The widget can't open on a service: say which category to look under |
| Salon website | Link post, About | ellabachehobart.com.au | UTMs on every link (Section 4) |
| Event | Facebook event | RSVP then booking | Events reach nearby non-followers [S2] |
| Walk-in | Local posts | 7 Criterion Street | Hours as in `ella-bache-hobart.md` |

## 2. Page checklist (for `fb-page` and `fb-audit`)

| Item | Good looks like | Source |
|---|---|---|
| Name | "Ella Baché Hobart" (matches Google and Instagram) | Salon rule; S26 (don't change a name in a way that alters the Page's purpose) |
| Profile picture | Salon logo, 320 x 320, works inside a circle | S16 |
| Cover photo | Real salon or team photo (or brand image), 851 x 315 sRGB JPG under 100 KB; nothing important at the bottom left (profile picture overlaps about 40 px on phones) | S16 |
| Action button | Call or Book (whichever the owner prefers); check what's there now first | S25 |
| Category, address, phone, email, hours | Match the `ella-bache-business` skill; one customer email only (hobart@ellabachesalons.com.au) | Salon facts |
| Website field | ellabachehobart.com.au (the salon's own site), with a UTM | Salon facts |
| Recommendations | On (they may help Facebook search [S20]); reply to every one | S20 |
| Instant reply | On, with hours and phone | S24 |
| Profanity filter and blocked words | On, with an approved list | S23 |
| Instagram connection | Connected in Accounts Centre; automatic sharing OFF (Facebook gets its own text) | S27 |
| Pinned or featured post | The current best offer or a "Start here: what we do" post | Practical |
| No fake verified tick | Never in the profile or cover image | S26 |

## 3. Facebook groups (Hobart community)

A Page can share its posts into Facebook groups [S29]. Many Hobart community and buy-swap-sell groups ban business posts or allow them only on set days.
- Read each group's rules first; post only where business posts are allowed.
- Share genuinely useful posts (an event, a seasonal skin tip), not repeated ads.
- Never post the same thing in many groups at once (looks like spam; coordinated repetition is a named spam pattern [S11]).
- The approver approves each group post.

## 4. UTM tags for Facebook

```
https://ellabachehobart.com.au/[page]?utm_source=facebook&utm_medium=[medium]&utm_campaign=[campaign]&utm_content=[content]
```

| Parameter | Values |
|---|---|
| utm_source | `facebook` |
| utm_medium | `organic`, `page-button`, `about`, `messenger`, `event`, `group`, `paid` |
| utm_campaign | e.g. `formal-packages-2026`, `christmas-vouchers-2026` |
| utm_content | e.g. `post-mikayla-formal`, `reel-cleanser-q` |

GA4 (read through the Genie connection) then shows Facebook traffic by campaign.

## 5. Measuring Facebook bookings

| Measure | Source |
|---|---|
| Website visits from Facebook | GA4, source = facebook |
| Link clicks per post | Metricool FBPO09 |
| Messages and response time | Meta Business Suite inbox |
| Calls and walk-ins from Facebook | Ask "How did you hear about us?" at booking; note it in Shortcuts |
| Event RSVPs | The event's own insights |
