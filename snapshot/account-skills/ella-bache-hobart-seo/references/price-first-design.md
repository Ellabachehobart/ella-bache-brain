# Price-first, tile-hub design (supersedes the earlier page-by-page tree where they differ)

Owner priority: people should see prices quickly. The menu is long, so use image tiles that each represent a hub and show the most common services with prices. Hobart sets its own prices and can publish them. [stated]

## Principles
1. Prices visible within one tap of the home page, and above the fold on every hub page.
2. Real text price tables (not images or PDFs) so Google can read them.
3. One price sheet feeds every page, so prices never conflict. Prices must also match the booking system.
4. Show "from" prices on tiles; full price menu on the hub page with duration and a Book button on every row.
5. Fewer, richer pages. Standalone pages only where explanation sells or search demand is clear.
6. Booking is off-site, so every price row links to the booking page; track book_click per row.

## Home page: three bands of tiles
- Skin Solutions (The Core): tile "Facials" and tile "Advanced skin treatments" (IPL/SHR, microneedling, LED, peels).
- Beauty Rituals (The Enhancements): tiles "Waxing and hair reduction" (waxing plus SHR/IPL hair reduction together), "Lashes and brows", "Nails", and a Massage and body tile [TO CONFIRM where massage belongs].
- Events and Bridal (The Experiences): one tile (bridal makeup, spray tan, event facial).
- Quiet link band to the Skin Journal; team and reviews strip; location and hours; phone and Book always visible.
Each tile: image, hub name, one line, 3 popular services with "from $" prices, "Full menu and prices" link. Use brand-colour tiles with a simple icon where a photo is missing.

## Hub page template: price menu first
1. Title and one-line intro with the Book and Call buttons
2. Jump chips (e.g. Waxing | Hair reduction | First visit)
3. Price table: service, duration, price, Book button, 1-line description; expand for detail
4. First-time guidance and what to expect
5. FAQs, reviews for that service, therapist
6. Next step links and a From the Skin Journal block

## Page list (about 12)
1. Home (tile hubs)
2. Facials hub (price menu) – keep /hobart_facial or redirect
3. Advanced skin treatments hub: IPL/SHR pigmentation and rejuvenation, microneedling, LED, peels (price menu; IPL/SHR gets its own page)
4. Hydrafacial (new standalone)
5. Microdermabrasion (standalone)
6. IPL/SHR pigmentation and skin rejuvenation (standalone)
7. Waxing and hair reduction hub (price menu) – keep /hobart_waxing_ella_bache or redirect
8. SHR/IPL hair reduction (new standalone)
9. Lashes and brows hub (extensions, lift, tint, brow lamination) – keep /hobart_eyelash_extensions or redirect
10. Nails
11. Events and Bridal hub (single page until demand is proven)
12. Team and reviews (keep /the-team) plus Skin Journal index and articles
Massage and body: section or tile until the owner decides.

## Price governance
- Single source: one spreadsheet or price sheet owned by the salon, updated on a set schedule, with the same figures in the booking system.
- Mark "from" prices clearly; show durations; date-stamp offers and remove expired ones.
- Never publish a price not confirmed by the owner. Placeholder prices are written $__ in mockups.

## Photos (owner has some, with gaps)
Likely gaps: Hydrafacial, SHR/IPL hair reduction, bridal, team portraits, treatment room. Shot list: one consistent landscape hero per hub; team portraits; treatment room and equipment in use (no before/after without consent); close-ups of lashes, nails and waxing results with client consent. Interim: brand-colour tiles with icons so photos do not block launch. Confirm ownership of existing images.

## Home page hero (decided 3 Oct 2026; the tiles below it stay as designed)
Research patterns used: spa and med spa sites lead with mood imagery or video, show review counts near the first screen, and use concern-based navigation; Dermalogica-style skin analysis is the hook that signals expertise; other industries (Warby Parker, BetterHelp, Stitch Fix) use a short guided quiz placed as a primary action, and "not sure where to start?" paths convert visitors who cannot self-select.
Hero structure:
1. Headline setting the brand philosophy: "No two skins are alike. Let's start with yours." (the philosophy is Ella Baché's own; check head office on using it and the corporate "In My Own Skin" campaign name.)
2. Short promise: every visit begins with your skin, not a menu. Buttons: Book a skin diagnosis, See prices. [Confirm the complimentary skin diagnosis offer.]
3. "What would you like help with?" one-tap concern picker (Pigmentation or sun damage, Dull or tired skin, Unwanted hair, Lashes brows or nails, A special event or bridal, I am not sure). Each answer gives a one-line recommendation and a link to the right hub; "not sure" books the skin diagnosis. Avoid treatment claims in answers.
4. Trust strip: live Google rating and review count, qualified skin therapists [credentials to confirm], prices shown up front.
5. "Questions we are asked most" row linking to short Skin Journal answers (facial frequency, is IPL right for my skin, first wax, Hydrafacial vs microdermabrasion, spray tan prep, seasonal skin care). Therapists should review the answers.
Other options considered: therapist-led hero with portrait and quote (needs photos and consent), cinematic video hero (needs video), seasonal "skin check" banner (good later for Climate and Lifestyle content).
Published concept: https://claude.ai/artifact/6EwE6KnN5c9onULqnm2PPp

## Specials and focuses system (added 3 Oct 2026)
Owner runs focuses through the year (e.g. a facial bundle special, a gift with purchase on products). Keep the hero skin-led and put promotions in controlled slots.
Placements (all fed from one list of specials):
1. Slim announcement bar above the header: the single most important current special, with end date.
2. "This season at Ella Baché Hobart" band directly under the trust strip: up to 2 featured cards (type tag, name, what is included, price or saving, end date, terms, button). Maximum 3 live at once.
3. A type tag on the related hub tile (e.g. Facial bundle special on the Facials tile) and a one-line mention in the matching concern-picker answer.
4. Full details on the relevant hub page, and a short Offers page for all current specials and gift vouchers.
5. Repurpose as Google Business Profile offer posts and social posts (offer and team posts drove the most clicks in the Sept 2026 social pull).
Each special record needs: type (bundle, gift with purchase, seasonal focus), title, inclusions, price or saving, start and end date, terms, image, hub it belongs to, booking link or call-to-book, owner who approved it. Auto-expire on the end date; remove or archive after.
Rules: accurate prices and clear terms (gift with purchase: what, which products, while stocks last, limits); claims in line with the claims guardrails; check that the offer can actually be booked in the booking system or direct people to call; check with head office whether corporate runs national promotions that overlap or restrict local ones. Track clicks with an offer_click event (special name, placement).
Seasonal planning: keep a simple yearly calendar of focuses (e.g. spring skin check, summer prep, winter skin, Mother's Day, Christmas gifting, bridal season) that links to Climate and Lifestyle Journal content.

## Hub page template (built 3 Oct 2026 using Waxing and hair reduction)
Order: breadcrumb; hero (H1 with Hobart, one-line promise, Book + Call) with a "Which is right for you?" card; trust strip; in-page chips; hub specials slot; price menu(s) grouped by area with duration, price and Book per row; secondary service section with consultation-first rows and an honest comparison table; first visit steps; FAQs (details/summary); next-step cards (related hub, Skin Solutions, a Journal answer); shared footer. Data-driven rows so one price sheet can feed every hub. Build order for hubs: Waxing and hair reduction (template), then Facials, Advanced skin treatments, Lashes and brows, Nails, Events and Bridal. Concept: waxing hub file ella-bache-hobart-hub-waxing-concept.html.

## Build status (3 Oct 2026)
- Homepage concept: approved direction; file assets/ella-bache-hobart-home-concept.html; live https://claude.ai/artifact/6EwE6KnN5c9onULqnm2PPp
- Waxing and hair reduction hub: approved as the hub template; assets/ella-bache-hobart-hub-waxing-concept.html; live https://claude.ai/artifact/Tw7jf16FXa7RedAUbTsfcU
- Facials hub: reworked 3 Oct 2026 with the owner's real facial list; assets/ella-bache-hobart-hub-facials-concept.html (outcome filter chips, collapsed rows with Details, most popular first, skin diagnosis at top, advanced treatments link, After your facial block, bundle special card). See references/facials-menu.md. Live https://claude.ai/artifact/2DdripDgfxWHVzMcaRAVHJ
- To build next: Advanced skin treatments, Lashes and brows, Nails, Events and Bridal; then standalone pages (Hydrafacial, Microdermabrasion, IPL/SHR pigmentation, SHR/IPL hair reduction).
- Reuse the asset HTML files as templates: shared header, footer, tokens and CSS; swap content and the data arrays.

- Update 3 Oct 2026: Hydrafacial, microdermabrasion and AHA peels confirmed still offered; add as Facials hub rows when details arrive. Notion draft page created: Ella Baché Hobart – Website Plan and Status.

- Advanced skin treatments hub built 3 Oct 2026: assets/ella-bache-hobart-hub-advanced-skin-concept.html. Structure: concern picker, Advanced Skin Diagnosis ($60) as the start-here row, treatment menu (IPL/SHR consultation, single session, course; Microneedling $250; Advanced LED Therapy $63.70; AHA peel placement to confirm), IPL/SHR consultation-first steps and suitability wording, link to the Facials hub for Hydrafacial and microdermabrasion, FAQs. To build next: Lashes and brows, Nails, Events and Bridal, then standalone pages.

## Standalone page template (built 3 Oct 2026: IPL/SHR pigmentation)
assets/ella-bache-hobart-page-ipl-shr-pigmentation-concept.html. Order: breadcrumb; hero (H1 with Hobart, promise, Book a skin consultation + Call) with an At a glance card (starts with, time, sessions, consultation and course prices); trust strip; Is it right for you? (concerns we look at; what your therapist will check, including melasma care); What to expect (6 steps); Prices (rows with Book); Your therapist; Results (consent-based gallery only if head office approves); reviews; FAQs; Not sure where to start? band (Advanced Skin Diagnosis $60); next cards. Claims stay cautious (results vary, no "safe for all skin types"). Target searches: pigmentation treatment hobart, sunspot removal, laser for redness hobart, skin rejuvenation hobart.
Standalone pages still to build: SHR/IPL hair reduction, Hydrafacial, Microdermabrasion; then hubs for Lashes and brows, Nails, Events and Bridal.

- Acne page concept built 3 Oct 2026: assets/ella-bache-hobart-page-acne-concept.html; placement, wording and safety rules in references/acne-focus.md. Homepage concept now has a Breakouts or congested skin picker option and an Acne focus special card.

- Lashes and brows hub built 3 Oct 2026: assets/ella-bache-hobart-hub-lashes-brows-concept.html. Price menu first (extensions full set and infill, lash lift, lash tint, brow tint, lamination, shape), which-is-right card, extension style guide (natural, doll eye, cat eye, squirrel), patch test and eye-health note, aftercare, gallery, FAQs. Keep or redirect the existing /hobart_eyelash_extensions URL at launch. Prices not yet supplied. Remaining hubs: Nails, Events and Bridal, then the Beauty Rituals overview.

- Nails hub built 5 Oct 2026: assets/ella-bache-hobart-hub-nails-concept.html (hands and feet price menu, which-is-right card, finish comparison polish/Shellac/gel/Bio Sculpture to confirm, pedicures, gallery, aftercare, complete-your-ritual links, FAQs). Events and Bridal hub built 5 Oct 2026: assets/ella-bache-hobart-hub-events-bridal-concept.html (price menu: bridal makeup, event makeup, makeup trial, event facial, spray tan, bridal package; what-are-you-planning-for card; bridal beauty timeline with timings to confirm; bridal party and groups; spray tan; gallery; FAQs). No nail, makeup, spray tan or event facial prices supplied yet. Remaining: Beauty Rituals and Skin Solutions overview pages, standalone pages (SHR/IPL hair reduction, Hydrafacial, Microdermabrasion), After your facial, Skin Journal index, Team and Reviews.
