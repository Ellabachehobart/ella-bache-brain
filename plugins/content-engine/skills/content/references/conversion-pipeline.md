# Conversion Pipeline: From Instagram to a Booking

How @ellabachehobart turns attention into appointments. The original author's German ManyChat freebie funnels have been removed; a salon's conversion is a booking or a phone call, not a download.

## 1. The paths to a booking

| Path | Where it starts | Where it ends | Notes |
|---|---|---|---|
| Phone | Caption, Story, bio | (03) 6234 2379 | Fastest; include the number on every booking CTA |
| Online booking | Bio link, link sticker | ellabache.com.au booking (Hobart) | The widget cannot open on one service: tell people which category to look under `[TO CONFIRM]` |
| DM | "DM us" CTA, Story replies | Staff book it in Shortcuts | Reply within one business day |
| Website | Bio link, link sticker | ellabachehobart.com.au | Use UTMs so GA4 shows Instagram traffic |
| Walk-in | Local posts | 7 Criterion Street | Hours: Mon 9 to 4, Tue to Wed 9 to 5:30, Thu to Fri 9 to 6, Sat 9 to 2 |

## 2. Bio

- Name field: "Ella Baché Hobart | Skin & Beauty" (searchable keywords).
- Bio: what the salon does, where, and one action, e.g. "Skin-first salon in Hobart. Skin diagnosis, facials, SHR/IPL, waxing, lashes. Book: (03) 6234 2379". Check the current bio with the user before suggesting changes.
- Link: one link (or a link page) to booking and the website, with UTMs.
- Contact buttons: Call, Book, Directions.

## 3. UTM tags

```
https://ellabachehobart.com.au/[page]?utm_source=instagram&utm_medium=[medium]&utm_campaign=[campaign]&utm_content=[content]
```

| Parameter | Values | Example |
|---|---|---|
| utm_source | Always `instagram` | `instagram` |
| utm_medium | `bio`, `story`, `dm`, `organic`, `paid` | `story` |
| utm_campaign | Campaign or month | `formal-packages-2026`, `skin-diagnosis-nov-2026` |
| utm_content | The post or variant | `reel-cleanser-question`, `story-cancellation` |

GA4 (property in the `ella-bache-hobart-seo` skill's references) then shows which posts send visitors.

## 4. Story link stickers

| Practice | Detail |
|---|---|
| Placement | Lower centre, above the bottom 20% |
| Text | Custom: "Book a skin diagnosis", "See formal packages" |
| Frequency | One link sticker in every five Story slides at most |
| UTM | Always |

## 5. DM reply templates (Australian English, approve before sending)

**Booking enquiry**
```
Hi [Name], thanks for getting in touch! Which treatment are you after, and what days
suit you? We're open Mon to Sat. You can also call us on (03) 6234 2379.
```

**Price question**
```
Hi [Name]! [Price if confirmed, else: "Prices depend on your skin and the treatment,
so the easiest way is a quick skin diagnosis."] Would you like us to find you a time?
```

**After a Story question sticker**
```
Great question! [One-sentence answer checked with the skin-care-expert skill]. If you'd
like a proper look at your skin, a skin diagnosis is the best place to start.
```

Never ask for card details in DMs.

## 6. Comment keyword CTAs

Only if someone will reply to every comment within a day. Keep keywords short and English: SKIN, ROUTINE, FORMAL. Reply by DM with the promised tip and an invitation to book. No automation tool is set up; replies are manual and approved by the user.

## 7. Measuring

| Measure | Source |
|---|---|
| Website visits from Instagram | GA4, source = instagram |
| Profile link taps | Metricool IGAC12 |
| Calls and DMs mentioning Instagram | Ask "How did you hear about us?" at booking; note it in Shortcuts |
| Bookings by campaign | Shortcuts, if a referral source is recorded |
