# Ella Baché Hobart: Brand, Voice and Australian Rules

Read this file before writing, scoring or planning anything. It overrides any generic example elsewhere in this plugin. Where another reference file disagrees with this one, this one wins.

## 1. Load order (every content task)

1. **This file**: brand voice, services, rules, calendar.
2. **The `skin-care-expert` skill** (load it with the Skill tool) for every fact about skin, ingredients, Ella Baché products or treatments. Never state a skin or product fact that skill does not support. Follow its ground rules: graded evidence, no promises, refer red flags to a GP or dermatologist.
3. **The `ella-bache-brand-voice` skill** (load it with the Skill tool): the salon's brand voice, the only one. Section 3 below adds the rules for social media that sit on top of it.
4. **Prices, menu and offers**: the `ella-bache-hobart-seo` skill (`references/facials-menu.md`, `references/content-and-claims-guardrails.md`, `references/acne-focus.md`). Prices change; mark any price, offer or date `[TO CONFIRM]` unless the user gave it in this conversation.
5. **Account numbers**: `account-baseline.md` (real data from the 26/10/2026 audit).

## 2. The business

- **Ella Baché Hobart**, a franchise salon at 7 Criterion Street, Hobart TAS 7000. Phone (03) 6234 2379. Owner: Katie Mackay.
- **Hours:** Mon 9 am to 4 pm, Tue and Wed 9 am to 5:30 pm, Thu and Fri 9 am to 6 pm, Sat 9 am to 2 pm, Sun closed.
- **Team (Oct 2026):** Helen, Annie, Larissa, Lisa, Hallee (spelt Hallee, not Haley), Tiana, Kathryn. Katie and all the therapists are Tasmanian born. Katie, Finn, Hayley and Bay are former staff: never name them as current therapists. Name a therapist in a post only with their agreement.
- **Focus:** skin first. Skin diagnosis on the Observ machine; every facial is tied to an Ella Baché home-care range. Also: SHR/IPL (pigmentation and hair reduction), LED, microdermabrasion, peels, Hydrafacial, waxing (large existing clientele; Kathryn, 27 years' experience), lashes (extensions, lift, tint), brows, manicure and pedicure, spray tan, makeup, formal and bridal packages, vouchers.
- **Acne approach:** protect the skin's acid mantle and use LED to target bacteria. For deep, active acne the doctor is the safe route and the salon works alongside the doctor. Aim at people with ongoing breakouts, not one-off pimples, and never promise results.
- **Booking:** phone, or online through ellabache.com.au. The online widget cannot open on a specific service, so a caption that says "book online" should also say which category to look under, or point to the phone.
- **Competitors on Instagram:** Escape (tracked in Metricool) and White Sage (Instagram handle not confirmed: their website links to the wrong account, so ask the user before using one).
- **Reviews:** hundreds of client reviews on My Local Salon (via Shortcuts), 52 on Google. Quote only real reviews, word for word, with the client's first name only if they agreed.

## 3. Brand voice

**The salon's brand voice is the `ella-bache-brand-voice` skill.** Load it for every piece: who is speaking, the voice in four words, core rules, signature moves, on-voice and off-voice examples, tone by channel, word bank and the pre-publish checklist all live there, and nowhere else in this plugin. Facts come from `ella-bache-business`; claims from `skin-care-expert`.

**Rules for content-engine that sit on top of it** (the business's standing rules; where the brand voice skill allows more, these win for social media and ads):
- **No emoji** in any social media post, caption, on-screen text, comment reply or ad. (the business's standing rule. If the brand voice skill ever allows emoji, this rule wins for social media and ads.)
- **No exclamation marks** in social posts and ads.
- **Do not reuse** these lines from the 2026 ad drafts: "clear up the acne", "without medication", "healing journey", "prescribe a routine", "never has to escalate to oral medication". They breach Section 5.
- Australian English, "Ella Baché" with the accent, DD/MM/YYYY, "7 pm" Hobart time, AUD with "$", no em dashes.
- If `ella-bache-brand-voice` can't be loaded, stop and say so rather than writing in a guessed voice.

## 4. Australian calendar (southern hemisphere)

Seasons: summer Dec to Feb, autumn Mar to May, winter Jun to Aug, spring Sep to Nov. Tasmania has high UV in spring and summer despite cool air; sun protection belongs in every season's plan.

| When | Moment | Salon angle |
|---|---|---|
| 01/01 to mid Jan | New year, Taste of Summer | Skin reset after summer, SPF habits |
| Late Jan to early Feb | Back to school (Tasmanian term 1 starts early Feb) | Teen breakout-prone skin (follow the under-18 consent policy), mums' time out |
| Feb | Valentine's Day 14/02, Royal Hobart Regatta (southern Tas holiday) | Gift vouchers, date-night lashes and brows |
| Mar to May | Autumn, Easter school holidays | Post-summer pigmentation and SHR/IPL season starts, barrier repair |
| 2nd Sunday of May | Mother's Day | Packages and vouchers (the year's strongest gifting moment) |
| Jun to Aug | Winter, Dark Mofo, EOFY 30/06 | Dry and dehydrated skin, Hydrafacial, EOFY product stock-ups |
| 1st Sunday of Sept | Father's Day | Men's facials and waxing, vouchers |
| Sept to Dec | Formal and leavers' season | Formal packages, spray tan, lashes |
| Oct | Royal Hobart Show Day (southern Tas holiday) | Spring skin, SPF |
| 1st Tue of Nov | Melbourne Cup | Event makeup, spray tan |
| Late Nov | Black Friday | Gift-with-purchase, vouchers |
| Nov to 24/12 | Christmas | Vouchers, Christmas appointments, gift sets |
| 26/12 | Boxing Day | Sale stock (check franchise rules) |

Monthly Ella Baché gift-with-purchase and head-office promotions slot into these; confirm dates with the user.

## 5. Claims and disclosure rules (Australia)

Not legal advice; when unsure, flag it and suggest checking with Ella Baché head office.

**Skin and treatment claims**
- Cosmetics cannot make therapeutic claims (TGA and Australian Consumer Law). Say "targets the appearance of", "helps", "supports", never "treats acne", "cures rosacea", "heals eczema".
- Sunscreen SPF claims must match the product label exactly.
- SHR/IPL: describe it accurately, mention a consultation and patch test, and note it does not suit every skin type or condition (melasma can be aggravated).
- Acne: use "breakout-prone", "congested"; add when to see a doctor (painful, deep or cystic, scarring, sudden onset, not improving, affecting wellbeing); ask about prescription acne medication before treatment. Do not market treatments to under-18s without the salon's consent policy.
- Before and after photos: written client consent, head office approval, unedited and representative.
- Never invent prices, stock levels, product features, results, reviews or testimonials. A missing fact becomes `[TO CONFIRM]`.

**Advertising disclosure** (Ad Standards Code of Ethics, AANA guidance, ACCC guidance for influencers, Australian Consumer Law)
- Posts about the salon's own services, Ella Baché products and head-office promotions, on the salon's own account, are obviously advertising: no "#ad" needed.
- Disclosure IS needed, clearly at the top of the caption ("Ad", "Advertisement" or Instagram's Paid Partnership label), when content is funded or rewarded by someone else: a supplier paying for a post, a joint promotion with another business that pays, or the salon paying or gifting an influencer.
- Gifted items or free or discounted treatments given in return for a post: the person posting must disclose ("Gifted" or "Ad"). If the salon reposts or quotes that person, keep the disclosure and say the treatment was complimentary.
- Testimonials must be genuine and typical. If the client received anything in return, say so.
- Cross-promotions (for example Icon Footwear, or a local gym) are a separate business: disclose any payment or swap.
- Competitions: follow Tasmanian trade promotion rules and Instagram's promotion guidelines; include terms. Flag for the user to check.

## 6. Scheduling and approval

- Never publish without the user's approval of the exact post (media, caption, date and time).
- Prefer Metricool `createScheduledPostForReview` (sends it to Metricool for review). Use `createScheduledPost` only when the user says to schedule it directly.
- Best posting windows (Metricool, Oct 2026): 7 pm to 9 pm daily, peaking around 8 pm; Monday, Wednesday and Saturday at 8 pm score highest. Mornings 7 to 9 am are a decent second window.
