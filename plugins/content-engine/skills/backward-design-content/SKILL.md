---
name: backward-design-content
description: "Plan and measure Ella Baché Hobart content by where it lives, using the four Rs (reach, reaction, response, results) on the booking path and the in-salon path, working backwards from outcomes, whatever the starting base. The first step of the content method: writes the content brief for any campaign, season, launch or calendar (every campaign piece belongs to a campaign; a standalone post is the person's separate choice) and holds the one four-R scorecard every channel reports into. Use for \"content brief\", \"plan a campaign\", \"what should we make\", \"is our content working\"."
---

# Backward Design for Content: the Four Rs

**Brand voice:** load the `ella-bache-brand-voice` skill (Skill tool) whenever this skill writes, rewrites or judges any wording; it is the salon's only brand voice. Section 3 of `${CLAUDE_PLUGIN_ROOT}/skills/content/references/ella-bache-hobart.md` adds the social-media rules on top (no emoji, no exclamation marks).

This skill is about thinking of content in relation to **where it lives** and **how it is measured**. Every piece of content has a home (a product page, a collection, a blog post, an email, a social post, a Google Business Profile post, a sign in the shop), a path it serves (online or in store) and a job in the four Rs. Decide how success will be measured before any content is written, then work backwards to the content.

The process works for any treatment, product range, voucher or the salon as a whole. Part 1 was written for a shop with online and in-store sales: for the salon, read **online** as the **booking path** and **in store** as the **in-salon path**, and "product" as a treatment, home-care product or voucher. The full translation, tools, targets and rules are in Part 2, which points to `${CLAUDE_PLUGIN_ROOT}/skills/content/references/method-settings-ella-bache.md`. Where this skill sits in the whole method: `${CLAUDE_PLUGIN_ROOT}/skills/content/references/content-method.md`.

The four Rs are the spine of everything below:
- **Reach:** did we reach enough of the right people?
- **Reaction:** did they engage with it?
- **Response:** did they take the action we wanted?
- **Results:** did the business outcome happen?

Source: Purna Virji, "Create High-Impact Content Using Backward Design", Moz Whiteboard Friday (Sept 2025), adapted from backward design in instructional design.

## When to use
- Planning a campaign, season, launch, content calendar or any single piece of content.
- Writing a content brief.
- Reviewing whether existing content is working.
- Any time someone asks "what should we make?" before saying what it's for and how it will be measured.

## How to behave while using it
- The output is a brief built by this process. Don't drift into solving the product's problems or quizzing the owner about one product beyond what the brief needs.
- **No content until outcomes, audience actions and baselines are in place.** If something only the owner knows is missing, ask.
- **All four Rs at the brief, no single "weakest R" (5.2.0).** Every R gets a measure, an expected band, notes and a fix chosen in advance; success is defined before anything is made. Fields, options, bands and the baseline ladder: `references/four-r-brief.md`.
- **Campaigns are never cut short (5.0.0; standalone posts 5.6.0).** Every campaign piece belongs to a campaign with a full brief. A standalone post (the person's choice, no campaign, `content-method.md` Section 1) needs no brief; the ongoing series (skin education, client questions, meet the therapist, client stories, Skin Journal) are campaigns with a brief refreshed each quarter. A single piece takes its home, path, main R, measure and baseline from its campaign's content map into its piece record (`content/references/piece-record.md`). Operational notices (hours, closures, replies) don't need a brief.
- **Content is a spoke.** The brief reads only the hub (`ella-bache-business`, the owner's Decisions) and the content spoke's own material. Don't take growth-system stages, levers or reviews, SEO reports or ad results in as inputs; if the owner has decided a priority because of them, cite the Decisions entry.
- **Stage 1 keeps every option (5.1.0).** In the campaign's research and brainstorm stage, the brief keeps every outcome or angle worth testing (`BR1` …) and Step 4 is an **idea map**: every possible piece, in any channel or format (post, Reel, TikTok, carousel, article, PR, blog, email, images, video), each coded `I1` … with its audience job (Discovery, Branding, Conversion, Obsession) and the objections it could answer. Every offer is Conversion. Problems are FLAGS beside the idea, not cuts. Rules: `${CLAUDE_PLUGIN_ROOT}/skills/content/references/brainstorm-and-handover.md`.
- **The approved cluster list is the contract.** The handover goes to the approver for Approval 1 (Notion **Campaigns**, Status Approved, Approved on); then `content-cluster-board` suggests clusters on the app's Clusters page, the team works on them there, and the approver's yes on the cluster list (Approval 1b) makes it the campaign's content map: every piece made in production takes its channel, audience job and objections from it.
- Every figure has its source and date range stated, or is labelled as an estimate, default or target. If two sources disagree, show both and ask.
- If a tool, page or file can't be opened, say so and stop. Never say a tool or data source isn't available without checking first.

---

# Part 1: The process

## Words used
- **Subject:** what the brief is about: one product, a range, a category or a brand.
- **Product:** one sellable item in the subject.
- **Variant:** a version of a product (size, colour, scent, finish, pack size). Not every product has variants.
- **Path:** online or in store. Both are always planned unless the owner says otherwise.
- **Home:** where a piece of content lives.

## The four Rs by path and by home

### By path
| R | Online | In store |
|---|---|---|
| **Reach** | Visits to landing pages by source, location, new vs returning; search impressions and clicks per page; social reach | Reach among local audiences; local listing views (search and maps); visits to the store page from the local area |
| **Reaction** | Engagement, saves, shares, comments; scroll depth and time on page | Same social measures, plus messages or comments asking about stock, availability or opening hours |
| **Response** | Clicks to the collection or product, add to cart, use of buying aids (guides, comparison, how-to), email clicks, checkout starts | Local listing actions (directions, calls, website clicks); clicks on map or phone links; store-page visits from campaign links |
| **Results** | Online units, revenue, margin, full-price share | In-store units, revenue, margin, full-price share |

**Store-wide vs product-level measures.** Some measures only exist for the whole store (local listing actions, store-page visits). Use them as context for the in-store path, not as Reach for one product. They help separate "fewer people coming" from "people coming but not buying this".

### By home (where the content lives)
| Home | Type | Main R it serves | How to measure it |
|---|---|---|---|
| Collection / product page | Evergreen | Response, Results | Rolling periods: visits, search impressions, add-to-cart rate, conversion, units sold of those products |
| Blog post / guide | Evergreen | Reach, Reaction | Rolling periods: search impressions and clicks, engaged time, clicks through to products |
| Email | Campaign | Response | Send window: opens and clicks by link, sales from campaign links; local vs non-local segment |
| Social post | Campaign | Reach, Reaction | Post window: reach, engagement, saves, link clicks; local reach for in-store posts |
| Local listing post | Campaign | Reach, Response (in store) | Post window: views, direction and call clicks |
| In-store display / signage / staff prompts | Campaign | Response, Results (in store) | Featured-product sales vs baseline; counter log |

Rules:
- **Evergreen content** is measured over rolling periods (for example the last 90 days vs the previous 90, or the same period last year). **Campaign content** is measured over its window against a comparable baseline window.
- Every link carries a tracking tag (UTM) naming the campaign, the home and the path, so Response and Results can be traced back to the piece.
- Use Part 2 to see which tool supplies each measure.

## Step 0. Set up, define the subject and take a baseline for every R
0. **Start from one or several picked ideas.** The subject comes from the Topic ideas list (`topic-ideation`): ideas at Status Picked, chosen by the approver. Several ideas go into one campaign when they speak to the same avatar and lead to the same outcome (three research-found angles on crepe skin, say); ideas for different avatars or different offers each get their own campaign. Carry each idea's evidence, sources and avatar into the brief and into Card A as research, labelled with its code (e.g. IDEA-12); link every idea to the campaign and set it to Used. If no idea is picked, ask the owner which idea this campaign is for, or offer to add theirs to the list first. Exploring an idea never replaces Card A.
1. **Task and existing content.** Open or create the task record (Part 2). Look for earlier work on the same subject, and list **existing or planned content in each home**. Map each piece to the R it serves. New content fills gaps; it doesn't duplicate.
2. **Define the product set.** List every product that counts as the subject (search the product system by name and check spelling variants). Mark each include or exclude with a reason (for example, an item that shares the range name but is a different category, or an accessory sold alongside it). Ask the owner to confirm the list. All figures use the confirmed list.
3. **Check what data exists.** For each R and path, list the tool that supplies it and how far its history goes back. Where there is no history or no tool, write "no baseline: first run" rather than skipping it.
4. **Pull complete reports.** Make sure no rows are cut off (set the row limit above the number of groups returned). If a report can't be pulled in full, label totals "at least".
5. **Baseline each R on each path (5.2.0: two layers and a ladder).** At the brief, baseline **Response and Results** (salon-level counts). **Reach and Reaction** get a band only; their numbers are set per channel when the content map chooses channels. For every baseline take the first rung of the ladder that exists (same thing before, nearest match, salon or channel usual, first run) and record which rung. Full rules: `references/four-r-brief.md` Sections 2 and 3. Where history exists, use the same period last year and the most recent comparable period:
   - Reach: visits, page-level search impressions, social reach, local listing views.
   - Reaction: engagement on comparable content and pages.
   - Response: add-to-carts, clicks, local listing actions.
   - Results: units, revenue, discounts, margin, returns, split by path and by product.
6. **Check availability on each path.** For every product (and variant where relevant): is it listed online and live, how much stock is available to each path, is anything oversold, hidden or in draft, and what sells in store but isn't online at all (or the reverse). A path can't sell what it doesn't show.
7. **Like-for-like.** Compare products that were available in both periods separately from products that came in or dropped out. A total can change because the range changed, not because demand did.
8. **Context.** How the subject compares with its brand, its category and the business on each path; store-wide measures for the same periods.
9. **Check the data itself.** Are online orders recorded as online? How many cancelled or returned orders, and does that count cover only this subject or the whole business? Are dates aligned across sources?

## Step 1. Read the situation through the four Rs
For each path, decide which situation it is in, then record **every R**, not just one (5.2.0). The situation decides where the effort goes and how targets are set. One subject can be in different situations on each path.

The brief looks forward (5.6.2): each R asks two questions, **what do we expect?** and **how will we measure it?**, answered from drop-downs in the Brief itself, not only on the Notion page.

For each of Reach, Reaction, Response and Results, record from the drop-down lists in `references/four-r-brief.md` (the same fields as the Notion Campaigns page):
- **Measure:** how it will be measured.
- **Baseline and its kind** (Response and Results now; Reach and Reaction per channel later).
- **Expected band:** First run / Below / About / Above our usual / Our best yet, with the reason in **Notes**.
- **If weak:** the fix chosen now, so a weak result has a ready answer.
- For Results, **Traced by:** how bookings or sales will be linked to the campaign. "Not set yet" blocks Approval 1.

Use the table below to inform each R's notes and band.

| Situation | What it looks like | Four-R questions to answer | Target approach | Content focus |
|---|---|---|---|---|
| **New or low base** | Little or no history on this path | Reach: is it available and findable here (listed, in stock, search impressions)? Reaction: is there anything to react to (pages, photos, information)? Response: can people act (stock, variants, checkout)? Results: is there demand at all (search volume, enquiries)? | Staged milestones: first reach, first responses, first sales, then the target. No % change on a tiny base. | Fix availability and pages first; then content that builds buying confidence (how to choose, how to use, what makes it worth it) |
| **Gap between paths** | One path sells strongly, the other barely | Is the gap this subject or the whole business (compare with other brands or categories)? Walk the weak path R by R: availability, demand, being found, the page, buying, price vs other sellers. Why does the strong path work (ask staff)? | Keep the default target but show the jump and what it depends on. If the gap is business-wide, raise a separate business-level task and scope this brief to what it can move. | Fix before push. Replace on the weak path what makes the strong path work (for example seeing, touching, trying or getting advice in store; reviews, detail and convenience online). Use the strong path to feed the weak (email capture and reviews in store, staff questions into online content). |
| **Growing** | Rising compared with last year | Which R is driving the growth? Is it sustainable or one-off (a single product, a sale)? | Default targets; check stock can support them | Do more of what's driving the strongest R; extend it to the other path |
| **High or mature base** | Already strong, near what stock or demand allows | Reach: saturated? New people or the same ones (new vs returning, local vs wider, brand-search share)? Reaction: is the message going stale? Response: room in average order value, add-ons, repeat purchase? Results: is growth coming from discounts? Will stock run out before demand? Would these sales have happened anyway? | Defaults, plus measures for margin, full-price sell-through, new-customer share and repeat rate. Compare featured with similar unfeatured products. | Fresh angles and new audiences; protect full price; add-ons and repeat; stock to meet demand on both paths |
| **Declining** | Falling compared with last year | Like-for-like first: did continuing products fall, or did the range change? Which R dropped first? Reach (rankings, social reach, local views)? Reaction? Response (conversion, stock, variants)? Results only (price, discounting, product)? Use store-wide measures to check whether fewer people are coming or the same people aren't buying this. | Recover to baseline first, then the default target | Fix the R that dropped first; content only if that R is a content problem |

Work through the Rs in order for each path. Where the evidence already shows an R is weak (a low or declining base), say so in that R's notes and plan ideas for it; but every R is still planned, measured and given a fix.

**Separate content work from work content can't do.** Listing products online, stock and variants, pricing, website changes, shopping feeds and supplier timing are often the real lever. List them as dependencies with an owner and an approval.

## Step 2. Business outcome and targets
- One target per path, with dates, only when the owner sets one (Part 2: there are no default targets for the salon). Until then write "baseline, no target set", or use staged milestones for a new or low base.
- Add the extra measures the situation calls for (milestones for a low base; margin, full-price share, new-customer share and repeat rate for a high base; like-for-like recovery for a decline).

## Step 3. Audience outcome per path
One primary action per path (at most one secondary) that the content can influence and that leads to the business outcome.

| | Online | In store |
|---|---|---|
| Typical actions | View collection or product, use a buying aid, add to cart, buy | Find the store, get directions, call, come in to see, try or get advice |
| What they usually need to hear | Why this product, how to choose the right one or variant, how to use or care for it, delivery cost and timing, returns or exchange terms | What they can see, try or get help with in store, what's in stock, where the store is, hours, parking |
| Common objections | "Will it suit me / work for me?" "Will it arrive in time?" "Can I return it?" "Is it cheaper elsewhere?" | "Is it worth the trip?" "Will they have it?" "Where do I park?" |
| CTA | "Shop [collection or product]" → collection or product page (tracked link) | "Come in and [see / try / ask]" → store page or map; phone number |

Adapt the "what they need to hear" row to the treatment or product. For the salon: what happens at the visit and how long it takes, who it suits (skin type, concern), what to do before and after, price, and how to book (which category to look under in the widget, or the phone).

Content serving both paths gets two separate CTAs, each with its own tracked link, and leads with the path that matters most for that piece. Prefer a version per audience over one piece trying to do both.

## Step 4. Decide the content and where it lives
Start from the existing-content list in Step 0. For each new or updated piece, set:
- **Home** and whether it's evergreen or campaign.
- **Path** it serves (online, in store, or both with a lead).
- **Main R** it leans on most, taken from the Step 1 reading.
- **Measure, baseline and target** for that R (for Reach and Reaction, set when the channel version is created; see `references/four-r-brief.md` Section 2). At stage 1 these are suggestions on the idea map; each piece copies the campaign's four Rs into its record when it is made and can change them there (`piece-record.md`, "The four Rs on a piece").
- **Audience, message and objections** it answers. Ask staff what customers ask.
- **Products featured:** only products confirmed available on that path.

Every R with an expected band of "Above our usual", "Our best yet" or "First run" needs at least one idea aimed at it. If one has none, the plan is wrong: add ideas that do (at stage 1, flag the gap and add, don't cut the others).

## Step 5. Plan by timing
**Before a season or launch:** content must be live before demand starts. Work back from that date. When the exact products or stock aren't known yet, split the content into two layers:
- **Layer 1, product-independent, start now:** brand or category story, how to choose, how to use or care, collection or category page copy, website and listing fixes, in-store service messages, tracking links and baselines, a staff log of customer questions.
- **Layer 2, product-dependent, planned as slots with triggers** ("order confirmed", "stock landed") and a production time after each trigger. Last period's best sellers can guide planning, labelled "indicator only". No product appears in live content until it's confirmed in stock on that path.

Record expected confirmation and arrival dates, or list them as open questions with a chase date.

**Already in season or always-on:** skip the layers. Use only products in stock now, fix availability first (listings, oversold, hidden or draft products), set short check intervals (for example fortnightly), and plan a review at the end of the period to feed the next brief.

## Step 6. Write the one-page brief
A finished salon brief (Our Signature Experience, 28/11/2026, with "no baseline: first run" where data couldn't be pulled) is in `references/worked-example-ella-bache.md`.

Save it as the task's draft and link it from the task record.

```
CONTENT BRIEF: <name>
Task:                   <link>
Owner / approver:       <who writes it / who approves before it goes live>
Date written:

1. Product set:         <confirmed products; excluded products and why>
2. Data available:      <tool and history start for each R; "no baseline: first run" where none>
3. Baselines (four Rs): <period + sources; complete or "at least">
                        Online:   Reach __ | Reaction __ | Response __ | Results __
                        In store: Reach __ | Reaction __ | Response __ | Results __
                        Like-for-like: <continuing products> vs <new / dropped products>
4. Availability:        <listed online / stock by path / oversold, hidden or draft / one path only>
5. Situation:           Online: <new/low | gap | growing | high | declining>
                        In store: <...>
5a. The four Rs:        (one block per R; fields and options: references/four-r-brief.md)
    Reach     measure __ | expected band __ | notes __ | if weak __
              (baseline and target per channel, set in Channel versions)
    Reaction  measure __ | expected band __ | notes __ | if weak __
              (baseline and target per channel, set in Channel versions)
    Response  measure __ | baseline __ (kind __) | expected band __ | target __
              | notes __ | if weak __
    Results   measure __ | traced by __ | baseline __ (kind __) | expected band __
              | target __ | notes __ | if weak __
6. Business outcome:    Online: <target + dates>   In store: <target + dates>
                        Extra measures: <milestones / margin / full-price / new vs repeat / like-for-like>
7. Leading path:        <and why>  (both always covered)
8. Audience outcome:    Online: <action>   In store: <action>
9. Audience:            <who, specifically, and why they're likely to act>
10. Questions & objections, by path:
11. Key message:        <one sentence>
12. Existing content:   <home | piece | R it serves | keep / update / retire>
13. Content map:        <piece | home | evergreen/campaign | path | main R | products | measure | baseline | target | date or trigger>
14. CTAs + links:       Online: <text → URL + tracking>   In store: <text → URL/map + tracking>
15. Dependencies:       <non-content work: owner, approval, date>
16. Check dates:        <mid-point or fortnightly checks> <final review>
17. Open questions:     <unknowns, who answers, chase date>
18. Facts to verify:    <prices, policies, stock by path, delivery cut-offs, product claims>
```

## Step 7. Measure, check and adjust with the four Rs
Keep a four-R scorecard for each path, and for each piece by its home. At each check, set each R's **actual band** against its expected band (Reach and Reaction from the channel versions, rolled up; Response and Results once, for the whole campaign), record the numbers, and apply the "if weak" fix chosen at the brief to the earliest R that came in below its band. Save every actual: it is the next campaign's baseline.

| What a problem looks like | Fix |
|---|---|
| Reach low, or the wrong people (for in store, not local; for a high base, only the same people); no search impressions | Change distribution, targeting, channels or audience; fix listings and page discoverability |
| Reach fine, Reaction weak (or falling on repeated themes) | Rework or refresh the message, hook or format |
| Reaction fine, Response weak | Sharpen the CTA, answer missing objections, fix the landing page or store information; check stock and variants shown |
| Response fine, Results weak (or bought with discounts) | Check offer, price, stock and variants on both paths, product page, checkout, discount reliance |

Fix the earliest broken R first.

**Honest measurement:**
- In-store visits can't be tracked from content directly. Use stand-ins and say they are stand-ins: in-store sales of featured products vs baseline and vs similar unfeatured products; store-wide local listing actions as context; a counter log if the owner agrees. Report results as moving alongside the campaign, not caused by it.
- On a **low base**, report milestones and earlier Rs; don't quote percentages on tiny numbers, and allow longer review windows.
- On a **high base**, report what is incremental (featured vs unfeatured, trend vs last year) and the margin and full-price picture, not just totals.
- On a **decline**, report like-for-like separately from range changes.

**Check-ins:**
- **Mid-point (or fortnightly when in season):** pull the scorecard, set the bands, find the earliest R below its expected band on each path, propose the fix chosen at the brief. Changes to live content or listings need the owner's yes.
- **Final review:** compare with targets and baselines for every R on both paths; record what worked and the situation for next time in the task record; log decisions.

## Reviewing existing content
1. Identify its home, path, intended action and main R. If it had none, that is the first finding.
2. Pull its four Rs for a stated period (rolling for evergreen, its window for campaign).
3. Set each R's band against its usual, find the earliest R below its usual and recommend the matching fix (`references/four-r-brief.md` Section 6).
4. Recommend keep, update, merge or retire.

## Output checklist
- [ ] Task linked; owner, approver and check dates set.
- [ ] Product set listed and confirmed by the owner.
- [ ] Data sources and history checked for every R; gaps written as "no baseline: first run".
- [ ] Reports complete (or totals labelled "at least"); baselines for every R on both paths, with sources and dates.
- [ ] Availability checked on both paths; like-for-like separated from range changes.
- [ ] Existing content listed and mapped to the four Rs.
- [ ] Situation named for each path, and all four Rs recorded: measure, expected band with notes, and the fix if weak.
- [ ] Response and Results baselined at the brief with their rung (kind); Reach and Reaction left as bands for the channel versions.
- [ ] Results "traced by" set (not "Not set yet").
- [ ] Targets set (owner's or labelled defaults), plus the extra measures the situation needs.
- [ ] Every piece has a home, a path, a main R, products available on that path, a measure, a baseline and a target.
- [ ] Every R expected above our usual, at our best yet, or on a first run has at least one idea aimed at it.
- [ ] Non-content dependencies listed with owners and approvals.
- [ ] Timing set: layers and triggers before a season or launch, or the in-season path.
- [ ] Separate CTAs and tracked links per path.
- [ ] Measurement is honest for the situation.
- [ ] Facts flagged for checking; nothing goes live without the owner's approval of the exact content.
- [ ] For each piece, the cards and companion skills to run are named (see "How this skill works with the other content skills").
- [ ] Listening evidence from check-ins is copied back into Card A's Empathy Map.

---

# How this skill works with the other content skills
This skill is the **frame around the others**: it sets what content is for before it's made, and reads whether it worked afterwards. It **adds branches and overrides nothing**. The F.I.B.S. cards stay the method for writing; brand voice and the law still decide how copy reads.

**Order of the full system**
1. **Plan** with this skill (Steps 0–4): outcome, situation, all four Rs (measure, band, baseline where salon-level, fix if weak), idea map (stage 1).
2. **Shape** each piece: content-storytelling-character-arc (audience job, narrator's character, season arc) and online-objection-handling (ranked objections, where answers live).
3. **Brainstorm, cluster, then make** with the F.I.B.S. cards (stage 1 keeps every option; stage 2, `content-cluster-board`, groups them; production makes pieces from the approved clusters): fibs-offer-research (A), fibs-headline-writing (B), fibs-story-telling (C), fibs-offer-crafting (D), then the channel skill for each version (`ig-*`, `fb-*`, `tt-*`, `li-*`, or `repurpose` for YouTube, email, SMS, the blog and Google profile). The content map says which cards each piece needs:
   - Reach or Reaction pieces (social, blog, local listing post): Cards A–C; stop before the offer.
   - Response or Results pieces (product, collection or landing page, campaign email): Cards A–D, with the objection skill placing the answers.
4. **Check:** the channel's own score and script (Instagram, Facebook, TikTok, LinkedIn), the lens's ship check and the objection skill's checklist.
5. **Measure** with Step 7 (the four-R scorecard). This is the **one scorecard** for all the skills: Card B's measure plan, the objection skill's "what to watch", the lens's ship check and the channel analyze skills (`ig-analyze`, `fb-analyze`, `tt-analyze`, `li-analyze`) all report into it.

**Which card to go back to when an R is weak**
| Weak R | Go back to |
|---|---|
| Reach | Card B channel versions and SEO; the objection skill's visibility step |
| Reaction | Card B hook and Grabber; Card C opening scene; the lens's "repeating yourself" flag |
| Response | Card D Call To Action; the objection skill's ranked answers; stock and variants shown |
| Results | Card D offer, price and business levers |

**Shared data pulls:** Step 0 and Card A use the same tools (Search Console through Genie, GA4, Shortcuts, Metricool, Google reviews). Pull each report once for the brief, and use it twice: numbers for the baselines here, words, questions and fears for Card A. Record the date range once.

**Loop back to research:** at each check-in and the final review, copy what people said (comments, replies, enquiries, questions staff were asked) into Card A's Empathy Map (Listening), and any new objections into the objection skill's log. The next brief starts from richer research.

**Labels:** "no baseline: first run", "estimate", "default" and "target" sit alongside the cards' FOUND / ASSUMPTION / NOT FOUND and [CHECK] / [OWNER] / [TO CONFIRM].

**Robustness:** Part 2 holds the business's settings (targets, tools, rules). Replace Part 2 to use the process for another business. Every figure is a dated snapshot; re-pull live data on each run.

---

# Part 2: Business settings (Ella Baché Hobart)

All settings for the salon are in `${CLAUDE_PLUGIN_ROOT}/skills/content/references/method-settings-ella-bache.md`. Use it for:
- Related skills to load (Section 1) and the Notion task record (Section 2).
- What product, variant, path, availability and results mean for a salon (Section 3).
- Which tool supplies each measure (Section 4). Financial figures only if the owner asks at the time.
- Targets (Section 5): none set by default; staged milestones and "baseline, no target set" until the approver gives one.
- Known business levers (Section 7) for Step 1's "work content can't do".
- The rules where the method gives way (Section 8).

**Channel data:** each channel's baseline file supplies its Reach and Reaction fields and history: `account-baseline.md` (Instagram), `fb-account-baseline.md`, `tt-account-baseline.md`, `li-account-baseline.md`. TikTok and LinkedIn are "new or low base" (no posts as of 27/11/2026): use milestones.

**CTAs by path:**
- Booking path: the phone (03) 6234 2379, the website page for the treatment (ellabachehobart.com.au, with UTM), or the online booking widget with the category to look under.
- In-salon path: 7 Criterion Street, Hobart, opening hours (`ella-bache-business` Section 2), what to expect at the visit.

**Approval:** nothing goes live (content, listings, booking settings, messages) without the approver's yes on the exact change.
