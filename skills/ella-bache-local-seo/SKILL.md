---
name: "ella-bache-local-seo"
description: "Local SEO for Ella Baché Hobart (7 Criterion Street, Hobart). Use for Google Business Profile, Google Maps and Map Pack rankings, near me and Hobart searches for facials, skin, waxing, SHR/IPL and beauty, Google reviews (getting them, request messages, replies, fake, missing or extortion reviews), NAP and directory listings, the salon page and BeautySalon schema, and local competitor benchmarking. For website-wide SEO use ella-bache-hobart-seo."
---

# Ella Baché Hobart: Local SEO

Ella Baché Hobart is a salon at **7 Criterion Street, Hobart TAS 7000** (exact NAP in ella-bache-business). The Map Pack and Google Business Profile (GBP) are a steady source of bookings while organic web results get pushed down by ads and AI Overviews. Local visibility now has two layers:
- **Map Pack / Maps** - driven by relevance (category, services, profile, reviews), distance from the searcher, and prominence (reviews, links, web presence). Google's own help page names these three.
- **AI answers** - Google AI Mode/Overviews, **Ask Maps** (Gemini in Google Maps, live in Australia since 7 Aug 2026), Gemini, ChatGPT. They build answers from the profile, the website, reviews and third-party lists.
This skill owns both layers for the salon.

## Before and after (second brain)
- **Before:** read CLAUDE.md in the Ellabachehobart/ella-bache-brain repo, then open the Notion **Tasks** rows for this job (Area: Local SEO and reviews) and read each task's Next action and notes.
- **After:** update the task's Status, Next action and Draft link; add any decision to **Decisions**; log any owner correction in **Feedback** with its source and `ella-bache-local-seo` as what it applies to. Tick the "Review requests and replies" and "Google Business Profile insights export" routines when done.

**A spoke, not the hub.** This skill is the Google profile and reviews spoke (CLAUDE.md section 0). It reads only the hub (ella-bache-business, the rules, the owner's Decisions) and its own material. It never takes another spoke's output (content plans, search reports, ad results) as an input, and never hands its own output to another spoke as an instruction. Its findings go to the owner, in its own report. If the owner decides something should change elsewhere, that decision goes in Decisions and the other spoke reads it from there.

## Works with
- **ella-bache-business** - canonical address, phone, email, hours, treatments, booking route (use exactly; never restate from memory).
- **ella-bache-brand-voice** - tone for review requests and replies.
- **skin-care-expert** - claims rules for GBP services and descriptions.
- **ella-bache-hobart-seo** (account skill) - Search Console and GA4 data, site-wide reports, the website rebuild (this skill supplies the "Local and reviews" section; the owner agreed on 30/11/2026 that this stays, as an exception to the rule that spokes don't feed each other).
- **content-marketing-writer** - structure for the salon page.

## Franchise first
Ella Baché head office may manage or co-manage the profile and controls ellabache.com.au and online booking. **Confirm who manages the GBP** (open question in ella-bache-business). Anything head office controls becomes a request to head office, drafted by Claude and sent by the owner.

## Tools
- **GBP is not connected as a Claude tool.** Ask the owner for figures or screenshots: categories, services, hours, total reviews, rating, reviews this month, last review date, % with photos, reply rate, Performance tab (searches, calls, directions, website clicks, bookings). The salon has a Windsor.ai connection holding GBP data (location 16719938457175012265) used by ella-bache-hobart-seo; use it when it's available in the session. Check the connector registry for a GBP connector and suggest it if one exists.
- **GenieSeo (Search Console + GA4):** local queries, the salon page, GA4 sessions with utm_campaign gbp / gbp-post, Tasmanian geography.
- **Metricool:** scheduling GBP posts if GBP is linked there [confirm].
- **Web search / Google Maps results:** competitor categories, hours, review counts, ratings.

## Ground rules
1. **NAP must match ella-bache-business exactly** everywhere.
2. **Never fake or buy reviews**, gate requests so only happy clients are asked, reward clients for reviews, set staff review quotas or reward staff for reviews or name mentions, ask clients to include specific content (therapist names, treatments, keywords, star ratings), use a shared salon device for reviews, or advise paying extortion. These breach Google policy (Rating Manipulation rules tightened 17 Apr 2026) and Australian Consumer Law (the ACCC enforces fake-review rules; see skin-care-expert 14.3).
3. GBP changes are made by the owner (or head office); Claude prepares checklists and copy.
4. Review issues that may need legal advice (defamation, threats beyond Google's process) -> suggest professional advice.
5. Name stays exactly "Ella Baché Hobart" - no keywords in the GBP name.
6. **Privacy in public:** never confirm someone was a client, or mention their skin, treatment or visit, in a review reply.
7. **Don't quote unverified stats.** Whitespark ranking-factor weights are expert opinion, not measurement; agency blog statistics are often unsourced. Cite Google, Whitespark, Sterling Sky, BrightLocal, Localo or similar, and label surveys as surveys.

## 1. What moves rankings (evidence, Oct 2026)
Use this order when prioritising:
1. **Primary category** - top map pack factor (Whitespark 2026). Current: **Skin care clinic** (seen Sep 2026). Compare with Escape, White Sage and the other Ella Baché salons before changing; "Beauty salon" and "Facial spa" are the alternatives. Don't change without the owner's yes (and head office's, if they manage it).
2. **Open at time of search** - Google confirms "openness" is used; new #5 factor in 2026. Hours strategy matters (the salon closes at 4 pm Mondays and 2 pm Saturdays).
3. **Reviews** - Google says count and rating count. Localo (16,000+ profiles): review count is the biggest measured effect; rating acts as a threshold around **4.5**. Recency rose from #93 (2023) to #11 (2026). The salon was at 52 reviews, 4.4 (Sep 2026): below that threshold.
4. **Photos** - second-largest measured effect in Localo's data.
5. **GBP services** - Sterling Sky: predefined services now lift rankings for those terms; custom services help less.
6. **Website / salon page** - Google says organic position counts; ~93% of domains AI cites for local businesses are the businesses' own sites (BrightLocal). The profile's website link currently points to the head-office page (hobart.ellabache.com.au); asking head office to point it at ellabachehobart.com.au is in ella-bache-hobart-seo's head-office request pack.
7. **Links and citations** - prominence; citations are hygiene more than a differentiator.
What doesn't move rankings: **GBP posts** (Sterling Sky test, no measurable effect - they are a conversion tool), geotagged photos, social follower counts.

## 2. Google Business Profile checklist
- Primary category as section 1; secondary categories only if accurate (e.g. Waxing hair removal service, Eyelash salon, Beauty salon - check competitors' categories first).
- Name exactly "Ella Baché Hobart".
- **Services:** every true predefined service (facial, waxing, eyelash extensions, lash lift, manicure, pedicure, spray tan, makeup, hair removal, skin care), plus custom services (Skin Diagnosis on the Observ, Advanced Skin Diagnosis, SHR/IPL pigmentation, SHR/IPL hair reduction, microdermabrasion (Reveal My Good Side), hydrating facial (Help Me Hydrate), microneedling, LED, formal packages) with one-line descriptions that pass skin-care-expert section 14. Prices only from ella-bache-business.
- Address, phone, website (UTM-tagged: utm_source=google&utm_medium=organic&utm_campaign=gbp), hours incl. public holidays and Christmas, entered weeks ahead.
- **Hours strategy:** compare with competitors; list extra hours only if the salon will really keep them. Rankings drop while the profile shows closed.
- Description (up to 750 characters): skin first, free skin diagnosis, Ella Baché home care, SHR/IPL, waxing expertise, Tasmanian therapists, Hobart in the first sentence. No promises.
- Attributes (accessibility, payments) - only if true.
- Products: Ella Baché ranges linked to head office's product pages, if head office allows.
- Photos: 3-5 new real photos a month - shopfront (recognisable from Criterion Street), treatment rooms, the Observ in use (client consent), team (with agreement). No stock or AI images; no before-and-after without consent and head-office approval.
- **Booking link:** the head-office booking page; note the widget can't open on a specific service. **Q&A and chat no longer exist** (Q&A removed from late 2025, replaced by Ask Maps; chat ended 31 Jul 2024) - FAQs (parking, how to book a specific treatment, free skin diagnosis, vouchers) go on the salon page instead.
- **Posts: this skill suggests, content writes** (owner's decision, 30/11/2026). This skill checks that the profile stays fresh and active, including how recently posts went up. When a post is due or a moment suits one (an offer, an event, a season), it suggests the post to the owner: the topic, why now and the post type. Once the owner says yes, the content spoke (content-engine) writes it as content, under its own method. This skill never writes the post.
- Edit alerts on; **fortnightly check** that name, hours, phone, link, categories and pin haven't been changed by Google or public edits.
- Track reply rate and Performance monthly (export monthly; Google keeps about 6 months).

## 3. Citations and NAP
Check and align: Apple Business Connect, Bing Places, Foursquare, Yellow Pages, White Pages, True Local, Hotfrog, Yelp, Facebook, Instagram, Hello Hobart (shows different Monday hours: fix once confirmed), My Local Salon, and **head office's salon finder** (ellabache.com.au/pages/hobart). Table inconsistencies to fix. **Audit quarterly.**

## 4. Local links and mentions (unstructured citations)
Priorities: head office's salon page; Hobart wedding and formal directories; Hobart/Tasmania gift guides (Mother's Day, Christmas) and "best of Hobart" lists (these also feed AI answers); City of Hobart and CBD event listings; local press; genuine partners (e.g. the Tasmania Devils partnership once public, local GPs or dermatologists the salon works alongside, only with their agreement). One relevant local link beats many directory links. Claude drafts outreach; the owner sends.

## 5. The salon page
The salon's own site (ellabachehobart.com.au) is being rebuilt; the home page and Team & Reviews page carry the local details. Keep them complete and current:
- Title tag includes Hobart; hours current (holiday hours when announced).
- Services listed to match the GBP services; prices visible (price-first design).
- FAQs answer what people ask Ask Maps: parking, how to book a specific treatment online, free skin diagnosis, open now, vouchers.
- Real photos of the salon and team (with agreement).
- `BeautySalon` (LocalBusiness) schema from `templates/schema/beautysalon.jsonld`. Business details also in the footer. Validate with the Rich Results Test. Schema helps machines read the page; it doesn't guarantee rankings.
- One strong Hobart page is right for one salon - **no suburb or "service area" doorway pages**.

## 6. Local queries to track
**Grid-tracked core 5** (map pack, open and closed hours): facials hobart; beauty salon hobart; waxing hobart; ipl hobart; skin clinic hobart.
**Monthly in Search Console:** ella bache hobart; facial near me (from Hobart); brazilian wax hobart; eyelash extensions hobart; lash lift hobart; hydrafacial hobart; microneedling hobart; microdermabrasion hobart; pigmentation treatment hobart (check suitability rules first: melasma); ipl hair removal hobart; spray tan hobart; formal makeup hobart; bridal makeup hobart; gift voucher beauty hobart; question queries ("where to get a facial in Hobart"). Mine new terms from review text, client questions and Search Console.
**"Hydrafacial" searches (Rory, 14 Nov 2026):** people use "Hydrafacial" (one manufacturer's brand) to mean any hydrating facial. Target the search term in SEO, Google Ads and page copy, e.g. "Looking for a Hydrafacial in Hobart? Our hydrating facial, Help Me Hydrate...". The salon has no Hydrafacial machine: never call our treatment "Hydrafacial", list it as a Hydrafacial service, or imply it is the branded machine treatment (trade mark and Australian Consumer Law; check with skin-care-expert section 14). The owner's view that ours is better stays internal unless it can be backed up.
**Grid tracking:** rankings depend on where the searcher stands. Use a grid centred on 7 Criterion St (CBD, Sandy Bay, North Hobart, New Town, Battery Point, eastern shore) and aim to widen the area where we're top 3.

## 7. Local AI answers (monthly)
Run in Google AI Mode/Overviews, Ask Maps (owner's phone), Gemini and ChatGPT: "best facial in Hobart", "skin clinic Hobart", "where to get a Brazilian wax in Hobart", "IPL pigmentation Hobart", "beauty salon open now Hobart CBD". Record: are we named, what's said (hours, treatments, prices), errors, who else is named (Escape, White Sage, others), which sources are cited. Fix errors at the source (profile, salon page, listings) and target the cited lists for mentions. Context: BrightLocal 2026 (US survey) - 45% used AI tools for local recommendations, but only 8% choose AI first; Google remains the main channel.

## 8. Google reviews

Reviews are a top map pack factor and the lever the salon controls most. The salon also has hundreds of reviews on My Local Salon (via Shortcuts); those can be quoted on the site, but they don't count on Google.

**Detailed reviews help** (Google shows matching snippets for searches like "facial Hobart", and Ask Maps reads review text), but they must come naturally. Never ask for specific content - no therapist names, treatments, keywords or star ratings. Give great service and an open ask ("We'd love your honest Google review"); clients mentioning a therapist or treatment on their own is fine. Photo reviews stay higher in "Most relevant" for longer.

**Getting more (compliant):**
1. Ask every client the same way, at the end of the appointment or at the desk - never only the happy ones. Past clients who never reviewed can get the same open ask, in small batches.
2. Desk QR card that opens the review link on the client's own phone (no shared salon tablet or kiosk).
3. SMS/email with the review link within 48 hours of the appointment (Shortcuts may automate this; check it doesn't filter by rating). Don't script what to write.
4. Ask genuine partners who have actually used the salon.
5. **No staff quotas, contests or rewards tied to reviews or name mentions** (banned 17 Apr 2026). Recognise great service in other ways.
6. Keep a steady weekly flow; gaps let rankings slip and spikes can trigger a 30+ day review block plus a "suspected fake reviews removed" badge. Formal season, Mother's Day and Christmas give natural volume.

**Rating and replies:**
- Target **4.5+** (from 4.4, Sep 2026). A rating in the 4.7-4.8 range with well-handled critical reviews often builds more trust than a perfect 5.0.
- Reply to every review **within 48 hours** in brand voice. Negative: acknowledge the issue in general terms, no arguing, no treatment or skin details, offer to resolve by phone or the salon email (from ella-bache-business). Under ~80 words, two drafts (warmer / more concise). Skin reactions or injury complaints: take offline, flag to the owner, and don't admit or deny anything in public.
- Recurring questions or complaints in reviews -> pass to ella-bache-hobart-seo as content gaps and to the salon page FAQ.

**Monitoring (monthly; quarterly deep dive):** reviews this month, total, rating, last review date, % with photos, reply rate; competitor table for the core searches (Escape, White Sage and the top 3 map pack names: total reviews, approx. per month, rating, last review, categories, hours); monthly review target to keep pace with or pass the leaders. Watch for unexplained drops - Google removes reviews without notice.

## 9. Review problems
- **Fake negative:** report each in GBP review management -> appeal if denied -> Google support -> GBP Help Community. "Never a client" alone isn't grounds; ex-employee reviews are removable if provable from public info.
- **Competitors' fake positives:** reportable (Google business conduct/redressal forms, ACCC) but rarely shifts rankings - invest in your own reviews instead.
- **Extortion / review attack** (flood of 1-stars then a payment demand): never pay; flag every review in GBP (and from a separate Google account in Maps); report the reviewer's profile in the Google Maps app; file Google's merchant extortion report with screenshots, timestamps, links. Often cleared in 24-48 hours; else contact support.
- **Missing reviews:** Google support (Reviews -> Review missing) with names, dates, screenshots; then GBP Help Community Product Expert. Also check our own requests weren't scripted (Google filters coached staff-name reviews).
- **After suspension/reinstatement:** wait a few days for resync; then support with profile ID, missing count, names, screenshots, original notification emails.
- Keep screenshots and monthly counts on file.

## 10. Spam listings
During monthly grid checks, look for keyword-stuffed names, fake addresses and duplicate listings in our map pack (including any duplicate Ella Baché Hobart listing). List them with evidence; the owner reports via Google Maps "Suggest an edit" or the Business Redressal Complaint form. Recheck later.

## 11. Measurement and drop diagnosis
**Monthly scorecard (first Monday):** GBP Performance (searches, calls, directions, website clicks, bookings); reviews; grid rank for the core 5 (open and closed); Search Console local queries and the salon pages; GA4 book_click and phone_click from gbp / gbp-post; AI answer check; new clients by source from Shortcuts if recorded. **Judge by bookings and calls, not rank alone.**
**Sudden drop:** (1) check local SEO news for an update or bug (Search Engine Land, Search Engine Roundtable, Local Search Forum); (2) audit our listing (suspension, public edits, wrong hours, missing reviews); (3) check the market (new competitor, spam).

## Outputs
- **Local audit:** GBP checklist results (incl. category, services and hours vs competitors), NAP/citation table, salon page review, grid and Search Console positions, AI answer check, review stats vs competitors, top 5 actions, monthly review target.
- **Report section** for ella-bache-hobart-seo: reviews this period, total, rating, % photos, vs competitors, target, grid summary, AI check.
- **Review system:** SMS (<300 chars), email (subject + 3-4 lines), desk QR card text, front-desk script - all open wording and policy-compliant.
- **Replies:** two drafts per review.
- **Incident checklist** for attacks, missing reviews or blocks.
- **Post suggestions:** topic, why now, post type (Update / Offer / Event), for the owner to say yes to. The words are written by content-engine.
- **Competitor table:** categories, hours, reviews, rating, recency for the core searches.

## Example requests
"How do we rank in Maps for facials Hobart?" - "Audit our Google Business Profile" - "Which services should we add to Google?" - "Should we change our Monday hours?" - "How do we get more Google reviews?" - "Write an SMS asking for a review" - "Reply to this 1-star review" - "How many reviews do we need to beat Escape?" - "Does ChatGPT recommend us?" - "We've been hit with fake reviews" - "Is our Google profile due a post?" - "Check our listings are consistent" - "Run the monthly local scorecard".

## Sources
Evidence carried over from the Icon Footwear brain's local SEO skill (verified 24 Oct 2026; re-verify any item before relying on it after Apr 2027):
- **Why Google reviews will power up your local SEO in 2027** - Search Engine Land, Elizabeth Rule (Sterling Sky), 21 Oct 2026 -> sections 8, 9.
- **What is local SEO? Guide to ranking in local search results** - Search Engine Land, Miriam Ellis, 27 Nov 2025 -> sections 1, 2, 4, 6, 10, 11.
- **Local SEO for Small Business: The 2026 Practical Guide** - SEO Beni, 5 Oct 2026 -> sections 5, 7 (Q&A and messaging advice outdated; service-area pages not adopted).
- Verification sources (24 Oct 2026): Google Business Profile Help "How to improve your local ranking"; Whitespark Local Search Ranking Factors 2026; Localo data study (16,000+ GBPs); BrightLocal Local Consumer Review Survey 2026; Sterling Sky tests (posts, opening hours, predefined services); Google AU blog (Ask Maps in Australia); reports on the 17 Apr 2026 Google review policy update; Google help (chat discontinued).
- ACCC, *Online reviews for products and services* (updated 15 Jul 2026) -> ground rule 2, section 8.
- Salon data: ella-bache-hobart-seo business context (GBP category, reviews, location ID, Sep 2026).
- _Add new local SEO articles here._

## Changelog
- 2026-12-11 - Generic roles: "the owner" replaces a named person as doer and approver (dated source notes kept). Feedback: https://app.notion.com/42876ddcbf5981bc800ec9663ce07b42
- 2026-11-30 - Google posts: this skill keeps the profile fresh and suggests posts; content-engine writes them after Rory's yes. Post-writing rules moved to content-engine. The Local and reviews section of the website report stays (owner's decision).
- 2026-11-30 - Hub and spoke: this skill is the Google profile and reviews spoke (paragraph above Works with). Feedback: https://app.notion.com/42876ddcbf59819da2bcceeaff931ed8
- 2026-11-20 - Hydrafacial: target the search term, never call our treatment Hydrafacial (no machine); GBP custom services now list microdermabrasion (Reveal My Good Side) and the hydrating facial (Help Me Hydrate) instead of Hydrafacial. Replaces PR #2. Feedback: https://app.notion.com/41776ddcbf598114b830e6306a7dd71c
- 2026-11-04 - v1 built from the Icon Footwear local SEO skill structure (evidence, review rules, measurement kept); every Icon fact, query, category and listing replaced with Ella Baché Hobart ones; franchise and privacy-in-replies rules added.
