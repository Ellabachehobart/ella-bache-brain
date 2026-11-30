# Page plan for the ellabachehobart.com.au overhaul

Structure, navigation flow and per-page elements live in `site-architecture-and-navigation.md`. Journal content lives in `skin-journal-content-plan.md`. This file holds priorities, phases and the per-page template.

## Rule 0: protect existing rankings
Waxing and eyelash extensions are the biggest current click sources (waxing hobart 22 clicks at pos 2.6; eyelash extensions hobart 19 clicks at pos 3.8). Before launch, list every ranking URL (Search Console, by page) and keep it or 301 redirect it to its new equivalent. Do not launch without the redirect list. Moving waxing under Beauty Rituals changes its address, so redirect or keep the slug.

## Build phases
**Phase 1 (core + proof of Journal)**
| Page | Main searches | Notes |
|---|---|---|
| Home / Hobart location | ella bache hobart, beauty therapist hobart, beauty salon hobart | Target for Google profile website link (ask head office). Four tiles: Skin Solutions, Beauty Rituals, Events & Bridal, Skin Journal. |
| Waxing hub (face and body) | waxing hobart, brazilian wax hobart, waxing hobart cbd | Protect existing clientele. Feature Kathryn's experience [TO CONFIRM]. Cross-sell to hair reduction, lashes, nails. |
| IPL/SHR pigmentation & skin rejuvenation | pigmentation treatment hobart, sunspot removal, laser for redness hobart, skin rejuvenation hobart | Differentiator. Consultation-first CTA. See guardrails. |
| Skin Solutions hub (The Core) | skin treatments hobart, skin concerns hobart | Concern cards route to services. Journal block (Science of Skin). |
| Facials hub + Hydrafacial + Microdermabrasion | facial hobart, best facial hobart, hydrafacial hobart, microdermabrasion hobart | Highest impressions with zero clicks. Event facial link to Events & Bridal. |
| SHR/IPL hair reduction | hair removal hobart, laser hair removal hobart | Cross-sell from waxing. Describe machine accurately. |
| Team & Reviews | supports all pages | Team posts performed best on social. |
| Skin Journal index + 3 cornerstone articles | informational skin searches | One article per pillar. |

**Phase 2:** Beauty Rituals hub (The Enhancements), Lashes (extensions, lift, tint; keep existing extensions URL), Manicure & pedicure (pedicure hobart 248 impr at pos 12.4).

**Phase 3:** Events & Bridal hub and Bridal page; then Event facial, Spray tan, Makeup. No bridal, makeup or spray tan demand appeared in the Search Console pull, so run a keyword demand check before building beyond the hub and Bridal.

## Per-page template
1. Hobart-specific title tag and H1 (e.g. "Hydrafacial Hobart | Ella Baché Hobart")
2. Above the fold: phone tap + Book button (outbound to ellabache.com.au) + one-line benefit
3. Who it suits, what to expect, duration, price [TO CONFIRM]
4. Therapist who performs it, short bio
5. 3-5 FAQs (aftercare, suitability, patch test/consult)
6. 1-2 real reviews about that service (with permission)
7. Next step module linking to the two most related pages
8. From the Skin Journal block (2-3 relevant articles) on hubs
9. Local details: Hobart address, suburb mentions, embedded map
10. Schema: LocalBusiness/HealthAndBeautyBusiness, Service, FAQ where valid

## Booking off-site
Every Book button is an outbound link. Fire GA4 events `book_click` (page, service, position) and `phone_click`. Ask head office for service-specific booking links.
