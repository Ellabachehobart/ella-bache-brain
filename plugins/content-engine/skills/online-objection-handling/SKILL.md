---
name: online-objection-handling
description: "Plan, write, audit and respond to Ella Baché Hobart's content so it answers the booking objections clients never say out loud (price, trust, \"is it for my skin\", \"will it hurt\", \"I'll think about it\"). Create, Audit and Respond modes. Use for treatment, landing and FAQ pages, Google profile, emails, ads, social posts, reviews, comments and enquiries, and for \"why isn't this booking\"."
---

# Online Objection Handling

## Where this card's inputs come from (5.0.0)

This card runs at the **campaign** layer (content-method.md Section 1), from the campaign record in Notion **Campaigns**: the brief, the lens full pass, the Card A sheet (Research Library, dated) and the ranked objections. It writes its output back to the campaign record so every piece record can cite it. It reads only the hub and the content spoke's own material, never the Growth System or another spoke's reports.

## What this skill is for

In a shop, a customer says "it's too expensive" and the salesperson answers. Online, the customer says nothing and leaves. A website can't hear, can't tell which objection a visitor has and can't follow up. It can only answer the objections it predicted, in the place they come up, with proof the shopper can check.

This skill is the process for doing that. It has three modes, which share one process:

- **Create:** write or rewrite content (product, collection, landing, home and FAQ pages, policy wording, emails, ads, social posts, blog and guide articles).
- **Audit:** check existing content as a silent shopper would, score it, and rank the fixes.
- **Respond:** reply to the few shoppers who do voice an objection (enquiries, chat, social comments, reviews), and log each one as a content gap.

If the user doesn't name a mode, choose from the request: "write" or "rewrite" means Create, "review" or "why isn't this selling" means Audit, and a pasted customer message means Respond.

Load `ella-bache-business` (facts, prices, policies), `ella-bache-brand-voice` (tone), `skin-care-expert` (claims), and `ella-bache-hobart-seo` or `ella-bache-local-seo` for pages and the Google profile. This skill decides what has to be answered and where. Those skills supply the facts, the tone and the system rules.

## Business settings (Ella Baché Hobart)
This skill was written for a shop that sells online. Read its words this way for the salon (full detail: `${CLAUDE_PLUGIN_ROOT}/skills/content/references/method-settings-ella-bache.md` Sections 3, 7, 8 and 9):

| Shop word in this skill | For the salon |
|---|---|
| Shopper, customer | Client, or someone thinking of booking |
| Product page | The treatment page on ellabachehobart.com.au, and the Google profile service list |
| Collection page | A treatment category page (facials, SHR/IPL, waxing) |
| Cart and checkout | The booking path: phone, Tally form, or the head-office widget (it can't open on a service, so the page must say which category to look under) |
| Add to cart rate, purchases | Booking clicks, calls, form sends (GA4 key events, Google profile calls), then bookings in Shortcuts |
| Delivery, returns | Not used. The salon's versions: cancellation and late policy, what to expect, aftercare, the patch test |
| Fit (objection 9) | "Is this right for my skin?": the free 15-minute skin diagnosis is the answer |
| Wishlist, stock alerts, cart emails | Not available. Use a gift voucher, a booking request form, or a follow-up text only with consent |
| Sales by channel (online vs in store) | Booking path vs in-salon path (walk-in, counter, phone) |

- The ten objections for a salon, with what usually answers each: Section 9 of the settings file (illustrative until checked with the owner and the therapists).
- **Respond mode** for social comments and messages runs through the channel comment skill (`ig-comment`, `fb-comment`, `tt-comment`, `li-comment`), which sets the platform's tone, length and limits; this skill decides which objection is being raised and logs it to Card A. Replies are drafts until the approver says yes.
- Head office controls ellabache.com.au and the booking widget: a fix there is a request to head office, listed under Business levers.

Worked salon example (Create mode, the Signature Facial row on /facials-hobart, 28/11/2026): `references/worked-example-ella-bache.md`.

## The ten objections, online

Treat each objection as a question the content must answer without being asked.

| # | Objection | What the silent shopper is thinking | What answers it online |
|---|---|---|---|
| 1 | Too expensive | "Is it worth it? Is it cheaper elsewhere? What will it cost me delivered?" | Value told as outcomes (how long it lasts, cost per use), the problem it solves, the total cost including delivery shown early |
| 2 | No budget right now | "Not this month." | Cheaper alternatives shown up front, payment options that genuinely exist, an easy-to-find sale section, gift cards |
| 3 | Need to think about it | "Maybe later." Then they never come back | A real reason to act now (season, a genuine end date), ways to save or come back (wishlist, stock alerts, sign-up with a real benefit), cart and browse emails |
| 4 | Bad experience with something similar | "The last one I bought online was wrong or no good." | Plain-English returns and exchanges, reviews that mention the worry, what makes this one different |
| 5 | Happy with a competitor | "I always buy from X." | What only this business offers: expertise, service, location, range, aftercare |
| 6 | Doing fine without it | Not thinking about it at all, and often not on the site | Content upstream (guides, problem-led articles, social posts) that names the problem and shows life without it |
| 7 | Never heard of you | "Is this site real? Will it arrive? Is my card safe?" | Address, phone, business number, years trading, real photos, independent reviews, recognised payment and security marks |
| 8 | Have to check with someone first | "I'll show my partner." "It's a gift." | Easy sharing and wishlists, gift cards, gift-friendly exchanges, convenience |
| 9 | Unsure it fits their set-up | "Will it fit, suit or work for me?" | Specifics: measurements, fit notes, who it suits and who it doesn't, photos from every angle, how it compares with similar products, complementary products |
| 10 | No time to change | "Working this out, returning it, setting it up: too much effort." | Visual step-by-steps, help close to hand, and a process that is genuinely short |

What changes online compared with in person:
- You can't tell which objection a visitor has, so each key page answers several of them, layered.
- Trust (7) is the entry ticket. Fit (9) is the product page's main job. Price (1) and competitor (5) are compared in another tab.
- "I'll think about it" (3) usually means gone for good, unless the page gives a reason and a way to come back.
- Urgency on a page is a public claim that can be checked. It must be true.

## Placement map

Each stage has objections it must answer. Use these as defaults, then adjust using the evidence.

| Stage | Must answer |
|---|---|
| Ads, social, search snippets | 6, 5, 7 |
| Blog, guides, how-to | 6, 9, 10 |
| Home and landing pages | 7, 5 |
| Collection pages | 1, 2, 9 |
| Product page, top half | 1, 9, 7 |
| Next to the buy button | 4, 7, 3, 2 |
| Product page, lower half | 9, 4, 10, 2 |
| Cart and checkout | 1, 7, 10 |
| FAQ and policy pages | all ten |
| Emails (cart, browse, post-purchase) | 3, 8, 4 |

## The process

Follow these steps in order for every mode. Mode-specific steps are noted where they apply.

### Step 1. Set the goal and the scope

Before anything else, answer three questions. Ask the user if the answers aren't clear. If no one can answer, take the most likely answer and say so.

1. **What counts as success?** An online sale, a shop visit, a phone call or an enquiry. Many businesses with a physical shop win when an online visitor walks in or calls. The goal changes the answers: for a shop visit, fit (9) and competitor (5) can point to the in-person service rather than trying to settle everything on the page.
2. **What stage is this?** Use the placement map to name the default must-answer objections.
3. **Is it per item or site-wide?** Sort each answer into one of two layers before writing anything:
   - **Site-wide blocks:** delivery, returns, trust, payment, contact. These are written once, shown on every relevant page and kept in one place. Never rewrite them per product.
   - **Per-item content:** fit, use, materials, comparisons, care, and the value case for this item.

   When several items share the same answers (one product in many colours), write the answers once at family level and reuse them.

### Step 2. Check the content can be found

Page content only helps people who arrive. Before investing in copy, check whether shoppers reach the page at all: search impressions, clicks and positions, and traffic sources. If almost nobody arrives, say so. Treat discoverability as the first fix and hand it to the SEO skill if one exists. Objection 6 is mostly a visibility job.

### Step 3. Gather evidence and say how strong it is

Silent objections leave traces. Use whatever is available, and say what you used and the date range:

| Source | Shows | Points to |
|---|---|---|
| Sales by channel (online vs in store) | Whether online is underperforming | All, especially 7, 9, 4 |
| Page analytics: engagement, add to cart, purchases, exits | Where interest turns into silence | 1 (exit at price or delivery), 7 (exit at payment), 10 (form drop-off) |
| Search queries | The shopper's own words before arriving | 9 (size, fit, which model), 1 (sale), 7 (legit, country), 5 (X vs Y) |
| Site search terms | What the page didn't answer | 9, 1, 10 |
| Return and exchange reasons | Where expectation and reality differed | 9, 4 |
| Reviews, emails, chat, social comments | Doubts in plain words | Any. The best source of FAQ wording |
| Cart and checkout abandonment | The step where shoppers gave up | 1, 7, 10, 3 |

Label each finding **strong** (clear and repeated), **indicative** (a pattern in small numbers) or **assumed** (the placement-map default with no data). Never present small samples as proof. With no data, say that the work is based on the default objections for the stage.

### Step 4. Capture what's said in person

The best online answers already exist: they're what staff say when a customer raises the same objection face to face. Before writing, ask the user, or the staff through the user, how they answer each must-answer objection in person, especially:
- **Fit and suitability (9):** how it fits, who it suits and doesn't, how it compares with similar items.
- **Value (1):** what they say when the price comes up.
- **Competitor (5):** why customers choose them over somewhere else.
- **Bad experience (4):** what reassures someone who has been let down before.

Treat the ten objections as the interview script. Those answers become the content. Anything still unknown is marked [TO CONFIRM], never filled in with a guess.

### Step 5. Rank the objections for this piece

Combine the stage defaults, the goal and the evidence. Rank by how often the objection appears × what it costs in lost sales. Give the top three or four real space and the rest a line or a link. Don't give all ten equal weight.

### Step 6. Sort each objection by who can fix it

For each ranked objection, decide which of these it is:

- **Copy:** words and images can answer it. Write it.
- **Site-wide block:** answered once for the whole site. Write or check the block, not the page.
- **Business lever:** the objection comes from a policy or setting, and copy can't remove it. Examples are a delivery threshold just above a common price point, strict return terms or paid return postage, no payment options, or a slow dispatch time. Don't write around it. State the policy honestly in the content, and list the lever for the owner with the trade-off.
- **Visibility:** the people with this objection never reach the page. Hand it to SEO or upstream content.

This step is what separates fixing a page from fixing a business problem. Say clearly which is which.

### Step 7. Map each answer to where it lives

Each answer needs a real home, and each home has limits and an owner. For every answer, note:
- **The location:** a description field, title, SEO description, image alt text, structured product fields (fit, material, care), a theme block near the price or buy button, a size or care guide, an FAQ page, a policy page, or an email template.
- **Its limits:** word or character caps, one-paragraph rules, allowed values for structured fields, and brand rules such as no size ranges or no exclamation marks.
- **Who can change it:** product copy may go through a catalogue or approval tool. Theme blocks usually need the owner in the theme editor. Policies need an owner decision.

If an answer doesn't fit its field, move it to a better home rather than cramming it in. A capped description should carry the value case and one fit or service line. Delivery, returns and trust belong in site-wide blocks.

### Step 8. Write, audit or respond

**Create mode**
- Write the answers into the content naturally, not as a bolted-on list of reassurances.
- Use a layered pattern: a short answer where the doubt arises, then a link to the full answer. The short version must work on its own.
- Put trust and total cost highest and closest to the action.
- Prove rather than promise: give things a shopper can check, such as numbers, named policies, real reviews and real photos.
- Give anyone not ready to buy a way to save, share or come back.
- Write headings and FAQ questions in the shopper's own words from step 3.
- Apply the brand voice and the field limits from step 7.

**Audit mode**: read the content once as each of ten silent shoppers.

| # | Shopper | Their question |
|---|---|---|
| 1 | Price-checker | Is it worth it, and what will it really cost delivered? |
| 2 | Tight budget | Is there a cheaper way in? |
| 3 | "Maybe later" | Why now, and how do I find this again? |
| 4 | Burned before | What if it's wrong, and how easy is a return? |
| 5 | Loyal elsewhere | Why here rather than my usual place? |
| 6 | Not looking | Why should I care? |
| 7 | First-timer | Is this business real and safe? |
| 8 | Second opinion | Can I share it or buy it as a gift? |
| 9 | Unsure of fit | Will it fit or work for me? |
| 10 | Time-poor | How much effort is this? |

Score each shopper **2** (answered where the doubt arises, with proof), **1** (answered elsewhere, buried, vague or without proof) or **0** (missing, or made worse). Weight the scores by stage. Rank the fixes by weight × gap × evidence strength, and tag each fix as copy, site-wide block, business lever or visibility (step 6). When auditing several pages, report problems that repeat across pages once, as site-wide fixes, before the page-level fixes.

**Respond mode**
- Classify the message: quote the customer's words, name the objection, and give one line on what's behind it. If it's unclear, the reply asks one question that brings out the real concern.
- Match the channel:
  - **Enquiry or chat:** personal, ending with one easy next step.
  - **Social comment:** one or two lines in public, with details moved to DMs.
  - **Review reply:** written for future shoppers. Thank them, address the concern factually, never argue, and take complaints offline.
  - **Cart or browse email:** a reminder plus an answer to the most likely objection, a save or share option, and one call to action.
- When the goal is a visit or a call, offer that as the next step.
- Log the gap: every voiced objection stands for many silent ones. Note where the website should have answered it, and draft the missing line. If the same objection repeats, recommend an audit of that page.

### Step 9. Check guardrails and the checklist

**Australian consumer law** (a guide to the risk, not legal advice. Flag anything borderline to the user):
- **Urgency and scarcity:** no countdown timers that reset or outlast the real end, no low-stock claims without live stock data, no fake visitor counts or testimonials.
- **Price:** show known delivery costs before checkout, with no fees added late. Only use a "was" price the item was really sold at.
- **Returns:** never use wording that takes away consumer guarantee rights (for example "no refunds on sale items", "no refunds after 7 days", "unworn items only" applied to faulty goods). Keep two parts: guarantee rights for faulty or not-as-described goods, which always apply, and change-of-mind or wrong-size terms, which are the business's choice and must be stated clearly before purchase.
- **Endorsements:** disclose paid or gifted endorsements, and never invent or edit reviews.

**Checklist**
- The goal, stage and layer (site-wide or per item) are stated
- Visibility is checked, or noted as unknown
- Evidence is listed with date ranges and strength labels
- In-person answers are captured, or marked [TO CONFIRM]
- Each must-answer objection is answered, assigned to a site-wide block, raised as a business lever, or handed to SEO
- Each answer has a home that fits its limits, with the owner named
- The short answers work on their own and link to the full answers
- Every claim can be checked. Nothing is invented. Gaps are marked [TO CONFIRM]
- Urgency and stock claims are true. Delivery cost is shown early. Returns wording keeps guarantee rights separate
- The metric that will show whether it worked is named

### Step 10. Hand over

Nothing goes live, is sent or is submitted without the user's explicit approval of the exact change. Give, in this order:

1. **Goal, stage and evidence:** one short block, with evidence strength
2. **The work:** the content (Create), the scored audit and ranked fixes (Audit), or the replies (Respond)
3. **Where it lives:** each answer, its home, its limits and who changes it
4. **Site-wide blocks:** any that need writing or fixing, written once
5. **Business levers:** objections only the owner can fix, with the trade-off in one line each
6. **Visibility:** whether shoppers can find the page, and the handover to SEO if needed
7. **[TO CONFIRM]:** the facts and in-person answers still needed
8. **What to watch:** the metric for each change (for the salon: booking clicks on the page, calls from the Google profile, form sends, exits before the booking button, search clicks) and when to check it again

Offer to rerun the audit after changes go live and compare the scores with the named metrics.

## How this skill works with the F.I.B.S. cards and the character lens
When used with the F.I.B.S. cards (fibs-offer-research, fibs-headline-writing, fibs-story-telling, fibs-offer-crafting) and content-storytelling-character-arc, this skill **adds a branch and overrides nothing**.
- **At a campaign's stage 1 (research and brainstorm, 5.1.0):** keep all ten objections in their ranked order (codes `O1` to `O10`, the objection's own number), each with every answer worth trying (`O3-a`, `O3-b` …). An answer that depends on a business lever or an unconfirmed fact stays, with a FLAG and the fix. Rules: `${CLAUDE_PLUGIN_ROOT}/skills/content/references/brainstorm-and-handover.md`.
- **Evidence (Step 3)** reuses Card A: Search Console questions, reviews, the fan-out table and the Empathy Map. Card A tags each finding with an objection number and evidence strength.
- **In-person answers (Step 4)** are captured once in Card A and reused by Cards C and D.
- **Ranking (Step 5)** feeds Card B's "3 Objections" and Card D's "All obstacles are gone", 3 Choices Close and FAQ P.S.
- **Who can fix it (Step 6)** runs before Card D's offer, so business levers aren't written around.
- **Placement map** lines up with the lens's audience jobs: Discovery (ads, social, snippets: 6, 5, 7), Conversion (product pages and checkout: 1, 9, 7, 4, 3, 2, 10), Obsession (post-purchase emails: 3, 8, 4).
- **Character and story** come from the lens and Card C. The **emotion behind an objection** comes from Card A's Cast File (for example, a bad past experience often comes from the villain).
- **Respond mode** logs each voiced objection back into Card A's Empathy Map (Listening).
- **Measurement:** the "what to watch" metrics report into backward-design-content's four-R scorecard (Reach, Reaction, Response, Results, by path). Its Step 2 visibility check is the Reach R.
- **Labels:** [TO CONFIRM] here means the same as [CHECK] / [OWNER] in the cards.
- **Robustness:** figures used as examples are dated snapshots. Re-check prices, thresholds, policies and stock on every run.
