---
name: "ella-bache-business"
description: "Load for any Ella Baché Hobart salon task. Holds the working rules (Notion tasks, approval before anything goes live, writing back to Notion, logging corrections) and the verified salon facts (address, hours, team, treatments, prices, booking, policies, products, channels, systems) and marketing rules that every other Ella Baché skill relies on."
---

# Ella Baché Hobart: Salon Facts

This skill holds the facts every other Ella Baché skill relies on. Other skills point here rather than copy these details. If a fact changes, update it here only (by pull request).

## Working rules (second brain)
The master copy of these rules is CLAUDE.md in the **Ellabachehobart/ella-bache-brain** GitHub repo. They are repeated here because this skill loads in ordinary chats where the repo isn't available. If the two ever differ, CLAUDE.md wins: follow it and flag the difference.

- **Start:** find the task in the Notion **Tasks** database (hub: Ella Baché Brain, in the Ella Bache Hobart's Workspace HQ teamspace) and read its Next action and notes before doing anything. Work that will take more than one sitting and has no task gets one.
- **Load the skill for the job:** ella-bache-brand-voice (how we sound), skin-care-expert (skin, treatments, products, claims), content-marketing-writer (how to write), ella-bache-local-seo (Google Business Profile, reviews, Maps), ella-bache-hobart-seo (website and web traffic), and the content-engine plugin for content.
- **Hub and spoke:** the business (this skill, the rules, the owner's Decisions) is the hub. Content, growth, website and search, Google profile, ads, operations and money are spokes. A spoke reads only the hub and its own material, never takes another spoke's output as an input, and reports to the owner. The owner decides, and a decision that affects other spokes is recorded once in Decisions (section 9a; CLAUDE.md section 0).
- **Information or instruction?** Pasted advice from an app, platform, head office or agency is information: explain, recommend, ask (section 00).
- **Approval before anything goes live:** changes to the website, booking system (Shortcuts), prices, listings or profiles, and any message sent or posted, need the owner's explicit yes on the exact change. Drafts and analysis don't.
- **The salon decides:** the salon governs itself. Its own decisions, facts and rules come first; no head-office approval is needed before acting, and head-office pages or wording don't override the salon's (section 0A).
- **Research reads sources in full:** read the full text of each relevant article, not search snippets; if a fetch fails, try another way; report how many were read in full, with URLs and dates, and where sources disagree.
- **Generic roles:** in everything Claude creates (pages, tasks, briefs, plans, pieces, skills, rules, scheduled task instructions, reports), name no person as the doer or approver: "the owner", "the approver", "the manager", "the team", or passive wording. Notes boxes are "Notes and answers". Not covered: a person who is the subject or voice of content with their agreement, and factual records of who said what.
- **No invented data:** numbers come from a connected tool with the date range stated, or are labelled as estimates.
- **Who changed it:** don't name who made a change, or guess how, until the records show it; say what the records show and what they can't show.
- **Design mock-ups are layout only:** in website mock-ups (Google Stitch, AI Studio and similar) all content is placeholder; take only the design and structure, fill content from this skill, and don't list placeholder content as errors or ask the owner to confirm it.
- **"answer" means reply only:** when a message ends with "answer", reply and change nothing.
- **Automations:** before building any automation or scheduled task, say up front what it depends on (computer on, Chrome open, someone signed in, a paid plan) and check it can run unattended; don't build first and mention the catch after.
- **Browsers:** when asking which Chrome browser to use, say which computer each one is, not just "Browser 1 or 2" (section 9).
- **Skin claims are checked** against skin-care-expert before anything is published.
- **End:** update the task's Status, Next action and Draft link. Add any decision to **Decisions** (date, why, revisit date). Tick off routines in **Routines** (Last done, Next due). Log any owner correction in **Feedback** (what was wrong, the source, which skill or rule it applies to).
- **Never edit a skill or rule mid-task.** Changes go through a pull request on GitHub; once merged, the updated skill is re-uploaded to the Claude account.
- **GitHub holds everything:** the repo is the master copy of skills, the content method and written knowledge; Notion is the easy-to-read record and work list; the management app is where things get done and reads its methods from the repo. Anything changed in Claude is copied back to the repo by pull request the same day; if both copies changed, merge by hand.

Last verified: 4 Nov 2026, from the owner (chat and memory, Sep to Nov 2026), the salon's ella-bache-hobart-seo skill (business context and facials menu, 3 Oct 2026), the ig-engine salon reference (26 Oct 2026) and the Hello Hobart directory listing (read 4 Nov 2026). Re-check the live site and Shortcuts before quoting prices, policies or hours in anything published, and update this file if they differ.

## Related skills
- **ella-bache-brand-voice** - how we sound.
- **skin-care-expert** - skin, treatments, ingredients, Ella Baché products, and which claims we may make.
- **content-marketing-writer** - how to write.
- **ella-bache-local-seo** - Google Business Profile, reviews, Maps.
- **ella-bache-hobart-seo** - website rebuild, page plan, Search Console and GA4 reporting.

---

## 00. Information or instruction? Check before acting (every task, every connected system)

Before changing anything in any connected system, decide whether the owner is **sharing information** or **giving an instruction**.

- **Sharing information** looks like: pasting advice or a recommendation from an app, a platform, head office, an agency or another person. Wording inside that pasted text ("I'll set this up...", "You'll need to...") is the source's wording, **not** the owner's instruction.
- **What to do with information:** explain what it involves, what it would change, what needs deciding first (cost, effort, risks, the salon's own rules), and give a recommendation. Then ask whether to go ahead. Make no changes.
- **Giving an instruction** is the owner asking in their own words for an action: "do it", "go ahead", "create...", "update...", "publish...".
- **If unclear, ask.** One short question costs less than undoing a change.
- An instruction covers only what was asked. Don't extend it to related changes without asking.

## 0. Owner's marketing rules (apply to all content)

- Skin first: the salon wants to be known for skin care, while protecting its large waxing and hair-removal clientele (owner, Oct 2026).
- Every facial is tied to an Ella Baché home-care range for ongoing care at home (owner).
- Acne: protect the skin's acid mantle and use LED; for deep, active acne the doctor is the safe route and the salon works alongside the doctor. Reach people with ongoing breakouts, not one-off pimples. **Never promise results** (owner).
- Prices visible fast on the salon's own site (price-first design) (owner, Oct 2026).
- Home care is a quiet text link ("Continue at home"), never louder than Book; say "home care", not "shop" (owner, Oct 2026).
- Booking forms on the salon's site use Tally, not Groove (owner, Oct 2026).
- Name a therapist in a post only with their agreement; never name former staff as current (owner, Oct 2026).
- Quote only real reviews, word for word; first name only if the client agreed.
- No before-and-after photos without written client consent; unedited and representative.
- **Client avatars are internal** (Notion Knowledge page "Client avatars", part of the hub): keep the owner's wording and the full picture of what each avatar believes and wants, including things that would be claims. Don't soften or rewrite avatars to fit advertising or claims rules; those checks apply only to content written from them (owner, 10 Dec 2026).
- **Marketing ideas:** when ideas are asked for, bring a large ideas bank first, not a finished plan or calendar. Facials lead; other services support the salon's name and lead back to skin (owner, 22 Dec 2026).
- **Marketing spreadsheets:** no "Start here" tab; use a full Findings tab with many findings, not five (owner, 22 Dec 2026).
- Never reuse these lines from the 2026 ad drafts: "clear up the acne", "without medication", "healing journey", "prescribe a routine", "never has to escalate to oral medication" (ig-engine reference, Oct 2026).

## 0A. The salon and head office
- The salon uses the Ella Baché brand and sells Ella Baché products, but **governs itself**. Its own decisions take priority and it does not need to check with Ella Baché Australia (head office) or get their approval before acting. Don't add head-office approval steps, and don't treat head-office pages or wording as overriding the salon's own facts and choices (Rory, 14 Nov 2026).
- Claims: follow skin-care-expert section 14 and the claims rules in this file (Australian law still applies), and flag anything uncertain to the owner.
- Brand values in head office's words: vision "Empower every individual to feel confident in their own skin"; purpose "Skin Solutions as individual as you are"; values Bold, Energetic, Collaborative, Family, Curious; founded on 80+ years of skin science, formulated in Australia (ig-engine reference, from Ella Baché's own materials).
- **Head office's own website:** ellabache.com.au (including the Hobart page, hobart.ellabache.com.au) and its booking widget belong to head office. Hobart cannot change them; suggestions there are requests to head office (owner).
- **The salon controls:** ellabachehobart.com.au, its own prices, local social accounts, local promotions, the Google Business Profile [who manages the GBP is to confirm].
- Salon email is a Rackspace mailbox provided by head office (owner).

## 1. Identity

| Item | Fact | Source |
|---|---|---|
| Trading name | Ella Baché Hobart | Owner; Google Business Profile |
| Legal entity / ABN | [TO CONFIRM] | - |
| Owner | Katie Mackay (owner); Rory Mackay runs the business day to day | Owner |
| Website (salon's own) | ellabachehobart.com.au, being rebuilt in Groove (Oct 2026); old pages 301-redirected in Cloudflare | Owner |
| Website (head office) | ellabache.com.au; Hobart page hobart.ellabache.com.au / ellabache.com.au/pages/hobart | Owner; directory listing |
| Positioning | Skin first: skin diagnosis on the Observ machine, facials tied to Ella Baché home care, SHR/IPL and advanced treatments, alongside waxing, lashes, brows, nails, tanning and makeup | Owner |
| Market | Hobart and greater Hobart, Tasmania; no online shop of its own | Owner |

**People:** Katie Mackay owns the salon. Katie and all the salon's therapists are Tasmanian born (owner). Team (Oct 2026): Helen, Annie, Larissa, Lisa, Haley, Tiana, Kathryn. Kathryn: waxing, 27 years' experience (seen in social posts; confirm before publishing). Former staff, never named as current: Finn, Hayley, Bay, and a former therapist named Katie [confirm this is not the owner]. Year opened: [TO CONFIRM].

**Brand pillars (salon):** skin science made simple; a plan, not a pamper; local Tasmanian therapists who know your name; honest, no promises.

## 2. Salon

| Item | Fact |
|---|---|
| Address | 7 Criterion Street, Hobart TAS 7000 |
| Phone | (03) 6234 2379 |
| Email | hobart@ellabachesalons.com.au (the ONE customer email; never invent another) |
| Hours | Mon 9 am to 4 pm; Tue and Wed 9 am to 5:30 pm; Thu and Fri 9 am to 6 pm; Sat 9 am to 2 pm; Sun closed (owner, Oct 2026). **Conflict:** the Hello Hobart directory shows Mon 9 am to 5:30 pm; see section 10 |
| Public holidays | [TO CONFIRM] |
| Parking / access | [TO CONFIRM] |
| Booking | Phone, or online at ellabache.com.au (head office's widget). The widget can't open on a specific service: online booking copy must say which category to look under, or point to the phone. Bookings can also be made in the Shortcuts web console. **Coming:** direct online booking through the salon's own software, writing straight into Shortcuts; once live, ads will send people there. Keep using the current route until Rory says it is live, then update this row and use the new booking link in ads (Rory, 14 Nov 2026). Walk-ins and deposits: [TO CONFIRM] |

## 3. Treatments and prices

**Facials and skin** (prices supplied by the owner, 3 Oct 2026; durations not yet supplied):

| Treatment | Duration | Price (AUD) | Notes |
|---|---|---|---|
| Skin Diagnosis (Observ) | 15 min | Free | The advertised free 15-minute skin diagnosis (owner) |
| Advanced Skin Diagnosis | [TO CONFIRM] | $60 | Paid, longer, more in-depth (owner) |
| Our Signature Experience | [TO CONFIRM] | $135 | Price to re-confirm (sheet anomaly) |
| Help Me Hydrate | [TO CONFIRM] | $164.90 | Price to re-confirm (sheet anomaly) |
| Brighten Me Up | [TO CONFIRM] | $166 | |
| Clear My Complexion | [TO CONFIRM] | $171 | |
| Stop the Clock Facial | [TO CONFIRM] | $190 | |
| Regeneration Facial | [TO CONFIRM] | $158 | |
| Regeneration Facial Express | [TO CONFIRM] | $99 | |
| Reawaken My Rejuvenation | [TO CONFIRM] | $99 | |
| Find My Balance | [TO CONFIRM] | $115 | |
| Defend My Resilience | [TO CONFIRM] | $123 | Price to re-confirm (sheet anomaly) |
| Give Me Strength | [TO CONFIRM] | $171 | |
| Sort My Skin Facial | [TO CONFIRM] | $94 | |
| Turn Back Time Facial | 60 min | $190 | |
| Turn Back Time Facial | 75 min | $210 | |
| Young Skin Essentials Facial | [TO CONFIRM] | $110 | Under-18 consent policy to confirm |
| Radiance Intensive Eye Treatment | [TO CONFIRM] | [TO CONFIRM] | Standalone or add-on to confirm |
| Advanced LED Therapy | [TO CONFIRM] | $63.70 | |
| Microneedling | [TO CONFIRM] | $250 | Council skin-penetration licence: see skin-care-expert 14.2 |
| Microdermabrasion (Reveal My Good Side) | [TO CONFIRM] | [TO CONFIRM] | Offered (owner) |
| AHA peels | [TO CONFIRM] | [TO CONFIRM] | Offered (owner) |
| SHR/IPL: pigmentation and skin rejuvenation | [TO CONFIRM] | [TO CONFIRM] | Not a laser; consultation and patch test; Tasmanian radiation licence |
| SHR/IPL: hair reduction | [TO CONFIRM] | [TO CONFIRM] | As above |

**Beauty rituals and events** (offered; prices [TO CONFIRM]): face and body waxing (including Brazilian, intimate and men's), lash extensions, lash lifts and tints, brows, manicure and pedicure (Shellac, Bio Sculpture), massage, spray tan, makeup, formal packages (Summer Formal Packages, 2026), bridal. Source: owner; Google Business Profile services list.

**Equipment:** Observ 320 skin analysis (leased via GRENKE), UltraLux [what it does: TO CONFIRM], SHR/IPL machine, LED (owner, Oct 2026).

**Gift vouchers (bought from the salon):** any amount the buyer chooses; bought in the salon or by phone on (03) 6234 2379; can be used on any service (facials, waxing, lashes and brows, nails, massage, formal packages); valid for 3 years from purchase; can be shared between people (owner, answer sheet 12/11/2026; the salon's packages and gifts page, ellabachehobart.com.au/packages-gifts-hobart, read 29/11/2026). Head office also sells Ella Baché e-gift cards online (ellabache.com.au, $50 to $500, usable at participating salons); their terms are head office's and no expiry is shown, so don't quote them as the salon's. The ACL requires the expiry date to be shown clearly on the voucher (skin-care-expert 14.3).

**Hydrafacial:** the salon has **no Hydrafacial machine** and never calls its treatment "Hydrafacial". Its hydrating facial is Help Me Hydrate, and it does target the search term "Hydrafacial" for people looking for a hydrating facial (rules in ella-bache-local-seo section 6; Rory, 14 Nov 2026).

**Not offered:** the branded Hydrafacial machine treatment, cosmetic injectables, laser (the machine is SHR/IPL), medical treatment of skin disease. Online product sales by the salon [TO CONFIRM: products are bought in salon; product pages link to ellabache.com.au].

## 4. Retail products
Ella Baché face care (home-care ranges; product knowledge in skin-care-expert section 11). Each facial is linked to a home-care range. Monthly Ella Baché gift-with-purchase and head-office promotions run through the year [dates from head office]. Online shop: head office's ellabache.com.au, not the salon.

## 5. Policies
- Cancelling or changing a booking: at least 24 hours' notice is needed; cancelling on the day loses the deposit (owner, 10/12/2026). Deposit amount, late arrival and no-show: [TO CONFIRM]
- Refunds and exchanges on products: [TO CONFIRM] (faulty goods are handled under the Australian Consumer Law; don't describe store policy as limiting those rights)
- Gift vouchers bought from the salon: any amount, any service, valid 3 years from purchase, can be shared (section 3). Whether the expiry date is printed on the in-salon vouchers: [TO CONFIRM]
- Consultation / patch-test requirements: consultation before treatment; patch test before SHR/IPL; ask about prescription acne medication (e.g. isotretinoin), pregnancy and photosensitising drugs before active treatments (skin-care-expert)
- Stamp card (owner, 23/12/2026): "Collect 10 stamps and receive 50% off your next service or product". "Maximum $75 off, one item only. One stamp per transaction, minimum $50 spend. Not for gift vouchers, online orders or with other offers. No stamp when reward is used. Expires 4 years from first stamp." Cards already printed with the old terms are honoured as printed. The online version is in Testing: don't mention it to clients until the owner says it's live.
- Age rules for treatments: under-18 consent policy [TO CONFIRM]

## 6. Payments
[TO CONFIRM: methods accepted; buy-now-pay-later only if confirmed]

## 7. Channels
| Channel | Handle / link | Notes |
|---|---|---|
| Instagram | @ellabachehobart | content-engine plugin (replaced ig-engine 28/11/2026); Metricool connected |
| Facebook | page ID 150824054951849 | Meta business consolidation in progress |
| TikTok | @ellabachehobart6 | |
| YouTube | [handle TO CONFIRM] | |
| LinkedIn | new company page (2026) | |
| Google Business Profile | "Ella Baché Hobart", primary category Skin care clinic, location 16719938457175012265 | 52 reviews, 4.4 average (seen Sep 2026); website link points to the head-office page |
| Reviews | My Local Salon (via Shortcuts): https://www.mylocalsalon.com.au/ella-bache-hobart.html | Hundreds of reviews; may be quoted on the site's Team and Reviews page |
| Website | ellabachehobart.com.au | Skin Journal planned (3 pillars: The Science of Skin, In My Own Skin, Climate & Lifestyle) |
| Email newsletter | [TO CONFIRM] | |

## 8. Clients and context
Large existing waxing and hair-removal clientele; growing skin-care focus (pigmentation, ongoing breakouts, hydration, age care). Southern hemisphere seasons: summer Dec to Feb (formal and leavers' season Sep to Dec), Tasmania has high UV in spring and summer despite cool air. Strongest gifting moments: Mother's Day and Christmas. Competitors for skin and facials in Hobart: Escape, White Sage, and a few others (owner). Escape, White Sage and the others also have an Observ machine, they just don't show it: never claim competitors lack one. Our edge is showing the skin check, not owning the machine (owner, 20/11/2026). Partnership in discussion: Tasmania Devils AFL club (preferred salon / Official Supplier) - not public until agreed.

## 9. Systems
| System | Use | What Claude can do |
|---|---|---|
| Shortcuts (desktop, SQL Server; web console pos.shortcutssoftware.com/site/11723) | Bookings, POS, client records | Read via the synced copy / management app when available; never change bookings without the owner's yes |
| ellabache.com.au booking widget | Online bookings (head office) | Nothing; link to it |
| Groove.cm | ellabachehobart.com.au site builder | Draft pages; publish only with approval |
| Cloudflare | Redirects, Access for the management app | Changes need approval |
| Tally | Booking request forms on the salon site | Draft forms |
| Xero | Accounts (incl. Observ 320 GRENKE lease and UltraLux finance) | Read reports (connected) |
| Metricool | Social scheduling and analytics | Read; schedule only approved posts |
| Meta Business (ads) | Facebook/Instagram ads | Read; changes need approval |
| GA4 (property 379022137) and Search Console (sc-domain:ellabachehobart.com.au) | Web analytics | Read (GenieSeo, Ella Bache GA4 MCP) |
| Canva | Designs, brand kit (logo) | Create drafts |
| Google Drive | Ad assets ("Advert - BLEO Facial" folder) | Read and create |
| Notion | Ella Baché Brain hub; Dashboard Ella Bache | Read and write |
| Claude in Chrome | Two connected Chrome browsers. Browser 2 is the computer used for the Shortcuts web console on 7 Dec 2026; Browser 1's computer [TO CONFIRM] | When asking which to use, name the computer for each |
| Rackspace mail (head office) | Salon email | Not connected; Claude drafts, owner sends |
| GitHub (Ellabachehobart) | ella-bache-brain: master copy of rules, skills, the content method and written knowledge | Branches and pull requests only |
| Management app (manage.ellabachehobart.com.au) | Where the team does things: day sheets, online requests, texts, social posts and campaigns; member pages and online stamp cards (in Testing, not open to clients) | Changes need approval; reads its methods from ella-bache-brain |

## 9a. Hub and spokes
This skill is part of the hub. Each spoke below reads this skill and the owner's Decisions, keeps its own material, and reports to the owner. Spokes never take each other's output as an input.

| Spoke | Skill or tool | Notion area |
|---|---|---|
| Content (every channel, including Google profile posts) | content-engine plugin (with content-marketing-writer) | Social and marketing |
| Growth | ella-bache-growth-system | Growth System |
| Website and search | ella-bache-hobart-seo (account skill) | Website |
| Google profile and reviews (profile, reviews, listings; suggests posts) | ella-bache-local-seo | Local SEO and reviews |
| Ads | ad skill (being built); Meta and Google ads | Social and marketing (ads) |
| Operations | management app, Shortcuts copy, stock, licences | Salon operations, Bookings and client care, Retail products, Team and training |
| Money | Xero, only when the owner asks | Finance and suppliers |

Rules every spoke applies (part of the hub, not spokes): ella-bache-brand-voice, skin-care-expert, this skill.

## 10. Open questions for the owner
- Legal entity name and ABN.
- **Monday hours:** owner said 9 am to 4 pm; Hello Hobart directory shows 9 am to 5:30 pm. Which is right, and does Google show the right hours?
- Public holiday hours; parking and access tips.
- Durations for every facial; prices for microdermabrasion, AHA peels, SHR/IPL, waxing, lashes, brows, nails, tan, makeup, Radiance Intensive Eye Treatment.
- Re-confirm prices for Help Me Hydrate, Defend My Resilience and Our Signature Experience.
- Late arrival and no-show policy; deposit amount; walk-ins (the cancellation notice was confirmed 10/12/2026, section 5).
- Gift vouchers: is the expiry date printed on the in-salon vouchers (the ACL requires it shown clearly)?
- Under-18 consent policy (Young Skin Essentials, breakout-prone teens).
- Payment methods and buy-now-pay-later.
- Who holds the Tasmanian radiation licence for the SHR/IPL, and the council licence position for microneedling and waxing.
- Who manages the Google Business Profile (salon or head office)?
- What the UltraLux machine is used for.
- Year the salon opened; therapist bios and permission to name them.
- "Katie" listed as former staff: confirm this is a former therapist, not the owner.
- YouTube handle; email newsletter platform.

## Changelog
- 2026-12-25 - Section 5: cancellation notice (24 hours; on the day loses the deposit); section 10 narrowed. Working rules: design mock-ups are layout only; who changed it only from the records (repeats of CLAUDE.md section 2). Section 0: marketing ideas bank first, facials lead; marketing spreadsheets with no "Start here" tab and a full Findings tab. Feedback: https://app.notion.com/p/43276ddcbf59810c9b6feac9f3f46c15, https://app.notion.com/p/43276ddcbf59819e865ed5f890e41bfd, https://app.notion.com/p/43576ddcbf598149a51edd40b05e2820, https://app.notion.com/p/43d76ddcbf598142b503e8e26b77262f, https://app.notion.com/p/43d76ddcbf5981a3b693df276c2ae6de
- 2026-12-23 - Section 5: stamp card terms. Section 9: member pages and online stamp cards in Testing. Decision: https://app.notion.com/p/43e76ddcbf59817c887bc8f525c64896
- 2026-12-18 - Section 0: client avatars are internal; keep the owner's wording, apply claims rules only to content written from them. Feedback: https://app.notion.com/43276ddcbf5981889982de461ca5ceee
- 2026-12-18 - Working rules: "answer" means reply only; say what an automation depends on before building it; name the computer when asking which browser (repeats of CLAUDE.md section 2). Section 9: Claude in Chrome row. Feedback: https://app.notion.com/42b76ddcbf5981d89f5fc4a6d0656973, https://app.notion.com/42f76ddcbf5981669c97e6999ead26d6, https://app.notion.com/42f76ddcbf5981159fb2ea2182148287
- 2026-12-11 - Working rules: generic roles (no person named as doer or approver in anything Claude creates). Feedback: https://app.notion.com/42876ddcbf5981bc800ec9663ce07b42
- 2026-12-04 - Working rules: research reads sources in full, not snippets (repeat of CLAUDE.md section 2). Feedback: https://app.notion.com/42576ddcbf5981ddad01eae2d07b50b9
- 2026-11-27 - Section 8: competitors have an Observ machine too; never claim they lack one; our edge is showing the skin check. Feedback: https://app.notion.com/41e76ddcbf5981f2a8d6c124d6c23110
- 2026-11-30 - Hub and spoke: working-rules bullet and new section 9a (spokes table). Gift voucher facts filled in (salon-bought vouchers: phone or in salon, any service, 3 years, shareable); head-office e-gift cards kept separate. Instagram row now names content-engine. Feedback: https://app.notion.com/42876ddcbf59819da2bcceeaff931ed8
- 2026-11-20 - Working rules and section 0A: the salon governs itself; head-office approval steps removed (before-and-after photos, product wording). Feedback: https://app.notion.com/41776ddcbf5981cf8548fe4635efd574
- 2026-11-20 - Booking row: direct online booking into Shortcuts coming; keep the current route until Rory says it is live. Feedback: https://app.notion.com/41776ddcbf5981b18871c9781274839c
- 2026-11-20 - Hydrafacial row removed (no machine); Hydrafacial note added (Help Me Hydrate is the hydrating facial; the search term is targeted, the brand name never used for our treatment); microdermabrasion named Reveal My Good Side. Replaces PR #2. Feedback: https://app.notion.com/41776ddcbf598114b830e6306a7dd71c
- 2026-11-04 - v1 created from the owner's statements (Sep to Nov 2026), the ella-bache-hobart-seo skill (business context, facials menu, guardrails), the ig-engine salon reference and the Hello Hobart listing, following the Icon Footwear business skill pattern.
