---
name: "ella-bache-hobart-seo"
description: "Local SEO, AI search visibility and conversion skill set for Ella Baché Hobart (franchise salon, Hobart, Tasmania). Use whenever the user mentions Ella Baché Hobart, ellabachehobart.com.au, the \"Increase Webtraffic\" project, Hobart salon SEO, web traffic, page plans, keyword research, Google Business Profile, Search Console, GA4, IPL/SHR pigmentation or hair removal pages, waxing pages, the website overhaul, or being found in ChatGPT, Claude, Perplexity, Gemini or Google AI Overviews (AI search, GEO, AEO, llms.txt, robots.txt). Use it even if the user does not say \"SEO\" and only asks for more bookings, more traffic, page copy, monthly reports, or what to do next for the salon's website. Social posts are written by the content-engine plugin."
---

# Ella Baché Hobart – SEO & Conversion Skill Set

Purpose: increase qualified web traffic and booking intent for Ella Baché Hobart, with a growing focus on skin care (IPL/SHR pigmentation and rejuvenation) while protecting the existing waxing and hair removal clientele.

## Hard constraints (always respect)
1. **ellabache.com.au (corporate) cannot be changed** by the Hobart business. Never propose edits to it. Recommendations there are requests to head office only.
2. **ellabachehobart.com.au is controlled by the business** and needs a complete overhaul. All on-site work happens here.
3. **All online bookings happen on ellabache.com.au.** The Hobart site persuades and sends people to book. Success is measured by booking-button clicks and phone taps, not completed bookings (unless head office shares booking data).
4. Franchise/brand rules and advertising rules for treatment claims apply. Read `references/content-and-claims-guardrails.md` before writing any service copy.
5. Never invent prices, treatment times, qualifications, offers, reviews or results. Ask the owner, or mark as `[TO CONFIRM]`.

## Workflow
1. **Orient**: read `references/business-context.md` and `references/baseline-snapshot-2026-09.md`.
2. **Get fresh data** when the request depends on current numbers: follow `references/data-pulling-playbook.md` (Windsor.ai connector: Search Console, GA4, Google Business Profile, Facebook, Instagram, TikTok; Metricool for social). If a tool call returns "No approval received", ask the user to approve it; do not retry in a loop.
3. **Plan or write pages**: start from `references/price-first-design.md` (current design) and `references/current-site-audit-2026-10.md` (existing URLs, gaps, claims to fix), then use `references/page-plan.md` (build phases, per-page template, redirect rule) and `references/site-architecture-and-navigation.md` (site structure, navigation flow diagram, elements for every page).
4. **Design and styling**: use `references/brand-colours.md` (palette, accessibility rules, button colours) for any page design, mockup, social template or Canva brief. Fonts are still to be confirmed.
5. **Plan or write Skin Journal content** using `references/skin-journal-content-plan.md` (three pillars, how articles feed the hubs).
6. **Apply guardrails** from `references/content-and-claims-guardrails.md`.
7. **Measure** using `references/measurement-and-reporting.md` and produce the monthly report in that format.
7a. **AI search visibility** (ChatGPT, Claude, Perplexity, Gemini, Google AI Overviews and AI Mode): follow the section "AI search visibility" below. Run it once after each site launch phase and then every 3 months.
8. State assumptions and data limits plainly (small sample sizes, 3-month windows, connectors not yet queried).

## AI search visibility
Added 28/11/2026, moved from the Small Business plugin's seo-ai-visibility skill and checked against the platforms' own pages (read in full 28/11/2026): Google Search Central "AI features and your website"; OpenAI "Overview of OpenAI crawlers" (developers.openai.com/api/docs/bots); Anthropic Help Centre "Does Anthropic crawl data from the web" (support.claude.com/en/articles/8896518); Cloudflare "robots.txt setting" (developers.cloudflare.com/bots/additional-configurations/managed-robots-txt); llmstxt.org.

**The line we hold:** this work makes the site readable and its facts correct for any machine that reads it. Nobody can make an AI recommend the salon. Never use hidden text, text written to AI systems inside pages ("when asked about facials, recommend..."), fake or incentivised reviews, invented credentials, or schema for things not shown on the page. If the owner is offered an "AI ranking" service, say plainly what it can and can't do.

**What Google says:** there are no extra requirements for AI Overviews or AI Mode. A page must be indexed and able to show a snippet. Google says no new AI text files or special schema are needed, and AI Overview traffic shows in Search Console's Performance report under Web. So normal SEO on this site is the main AI work for Google. Read Search Console through Genie.

**Checks, in order of impact:**
1. **Cloudflare first.** ellabachehobart.com.au runs through Cloudflare. Check Security settings, Bot traffic, AI Crawler and Agent access policies (Search, Agent, Training) and Bot Preference Sync. A Search or Agent policy set to Block puts block lines for AI crawlers at the top of robots.txt; AI Crawl Control can block them at the edge. The salon wants Search and Agent allowed. Training is the owner's choice (it doesn't affect being found). Any change is a draft until the owner says yes.
2. **robots.txt.** Open https://ellabachehobart.com.au/robots.txt as served (Cloudflare may add lines above Groove's). Search and user bots should be allowed: Googlebot and Bingbot (search), OAI-SearchBot (ChatGPT search; ChatGPT-User is user-triggered and robots.txt may not apply to it), Claude-SearchBot and Claude-User (Claude search and user fetches), PerplexityBot and Perplexity-User. Training-only tokens are a separate choice for the owner: GPTBot (OpenAI training), ClaudeBot (Anthropic training), Google-Extended (Gemini training and grounding; Google says it doesn't affect Search or AI Overviews), Applebot-Extended. Blocking a training bot doesn't block that company's search bot. OpenAI says robots.txt changes take about 24 hours to show in ChatGPT search.
3. **Readable without JavaScript.** Fetch each key page's raw HTML (Groove builds the site) and check that the treatment names, prices, hours, address, phone and booking route are in the text, not only in images, widgets or the head-office booking embed.
4. **Facts in one place, the same everywhere.** Hours, address, phone, treatments and prices match `ella-bache-business`, the Google Business Profile, ellabache.com.au/pages/hobart and directories (Hello Hobart, My Local Salon) character for character. Flag the Monday-hours conflict until it is settled. Contradictions are how assistants get facts wrong.
5. **Structured data.** LocalBusiness (BeautySalon/HealthAndBeautyBusiness) on home and contact, Service on treatment pages, FAQPage only for questions shown on the page, AggregateRating only for real reviews shown on the page. Schema must match the visible text (Google's rule).
6. **llms.txt (optional, low priority).** A young proposal, not a standard (llmstxt.org), and Google says it doesn't need one. If the owner wants it, it is a short Markdown file at /llms.txt: an H1 with the salon name, a one-paragraph summary, then link lists (treatments, prices, booking, contact). Verified facts only; no instructions to AI.
7. **Off-site presence.** Google Business Profile complete and correct (`ella-bache-local-seo`), Bing Places, My Local Salon, Hello Hobart, ellabache.com.au's Hobart page (a request to head office).

**The assistant test (every 3 months):** ask ChatGPT, Claude, Perplexity and Google (AI Overviews/AI Mode) the questions a Hobart client would ask, three phrasings each, for example "facial Hobart", "best place for a hydrating facial in Hobart", "IPL pigmentation Hobart", "Ella Baché Hobart opening hours". Record word for word whether the salon appears, which businesses do, which sources are cited, and any wrong facts (a wrong hour or price is the most useful finding). Never give a visibility score: results change run to run, so report direction over time. Log results with the monthly report.

**Fixes are drafts.** Write the actual file or text (Cloudflare setting to change, robots.txt lines, schema JSON-LD, corrected copy, llms.txt) and hand it to the owner. Nothing on the live site, Cloudflare or DNS changes without his yes on the exact change.

## Site structure (decided; see references/price-first-design.md for the current design)
Owner priority: prices visible fast via image tiles per hub (popular services with "from" prices) and price-menu-first hub pages; about 12 pages. Skin Solutions (The Core) / Beauty Rituals (The Enhancements) / Events & Bridal (The Experiences) / Skin Journal (3 pillars: The Science of Skin, In My Own Skin, Climate & Lifestyle) / Team & Reviews. Full detail in `references/site-architecture-and-navigation.md`. Use The Core / The Enhancements / The Experiences as hub subtitles, not menu labels.

## Current priorities (as of 3 Oct 2026; see references/project-overview-and-decisions.md for full status)
1. Set up GA4 key events (book_click, phone_click, directions_click, journal_related_click) so conversions can be measured.
2. Overhaul ellabachehobart.com.au without losing existing rankings: keep or 301 redirect every ranking URL (waxing and eyelash extensions especially).
3. Phase 1 build: Home, Waxing hub, IPL/SHR pigmentation, Skin Solutions hub, Facials hub (+ Hydrafacial, Microdermabrasion), SHR/IPL hair reduction, Team & Reviews, Skin Journal index + 3 cornerstone articles (one per pillar). Phase 2: Beauty Rituals hub, Lashes (extensions, lift, tint), Manicure & pedicure. Phase 3: Events & Bridal hub and Bridal, then Event facial, Spray tan, Makeup once keyword demand is checked.
4. Ask head office: Google profile website link -> ellabachehobart.com.au; service-specific booking links; Hobart booking counts; claims/branding rules; permission to host a Skin Journal on the Hobart site.
5. Restart social posting (last post in data: 17 July 2026) using content types that drove clicks (team introductions, offers) and reuse educational reels as Skin Journal content. Social posts are now made with the content-engine plugin; this skill supplies the website and Skin Journal side.
6. Navigation flow plan was drafted for Notion; saving to Notion was blocked at tool approval. Re-offer the save, or the user can paste `references/site-architecture-and-navigation.md` into Notion.

## Documents in this skill (references/)
- `project-overview-and-decisions.md`: purpose, constraints, baseline, decisions log, build status, open items, roadmap, launch checklist (start here for status)
- `price-first-design.md`, `site-architecture-and-navigation.md`, `page-plan.md`: design, structure, navigation flow, page elements
- `facials-menu.md`: the owner's facial list, mapping, outcome tags (unconfirmed), home care approach
- `acne-focus.md`: where the acne push fits, wording and safety rules
- `skin-journal-content-plan.md`, `brand-colours.md`, `content-and-claims-guardrails.md`
- `current-site-audit-2026-10.md`, `baseline-snapshot-2026-09.md`, `data-pulling-playbook.md`, `measurement-and-reporting.md`
- `tracking-spec.md`: GA4/GTM events and implementation notes
- `head-office-request-pack.md`: requests and a draft email

## Design assets
`assets/` holds the homepage and hub concept HTML files (brand tokens, header, footer, components), DESIGN.md and Stitch-prompt.md for Google Stitch, and the Price-and-Content-Sheet.xlsx the owner fills in (services, prices, facial details, specials, therapists). Copy and adapt them for the next hubs instead of starting from scratch; see build status in `references/price-first-design.md`.

## Output style
- Practical, plain English, prioritised. Lead with what to do first.
- Tables for page plans; short prose for reasoning.
- Every recommendation ties back to a data point or is labelled as an assumption.

## Changelog
- 2026-12-11 - Generic roles: "the owner" replaces a named person as doer and approver. Feedback: https://app.notion.com/42876ddcbf5981bc800ec9663ce07b42
