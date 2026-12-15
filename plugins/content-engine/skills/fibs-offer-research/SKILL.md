---
name: fibs-offer-research
description: "Run Card A of the F.I.B.S. system for Ella Baché Hobart: research a client's fears, dreams, own words, questions, reviews, competitors, the cast (hero, villain, guide) and source, then fill the Research Formula sheet. One sheet per topic, reused by every channel. Use for \"research our clients\", \"who buys this\", \"buyer research\", \"F.I.B.S. research\", or before any campaign, offer, website page or story."
---

# F.I.B.S. Card A: Offer Research Formula (v2.9)

**Brand voice:** load the `ella-bache-brand-voice` skill (Skill tool) whenever this skill writes, rewrites or judges any wording; it is the salon's only brand voice. Section 3 of `${CLAUDE_PLUGIN_ROOT}/skills/content/references/ella-bache-hobart.md` adds the social-media rules on top (no emoji, no exclamation marks).

This is the first of four F.I.B.S. cards: A Offer Research, B Headline, C Story Design, D The Offer. Card A comes before any copy is written. The card's rule is **"70% of a Great Offer is Created Before You Write a Word"**. Do not write headlines, stories or offers here. This card collects the raw material the other three cards use.

**Running this card (5.5.0):** run it from the printed card map, branch by branch, marking every line FOUND / ASSUMPTION / NOT FOUND / ASK TEAM, with questions for the team in the plan's "Notes and answers" box after reading every answer already given. It starts from the salon's written client avatars (step 7) and ends with profile pictures P1 to P3, all kept, with a lead profile marked. Rules: `${CLAUDE_PLUGIN_ROOT}/skills/content/references/content-method.md` Section 1a.

v2 (27 Nov 2026) was built at Icon Footwear from a test run on cork-footbed shoes; the source lessons carry over. The source map below was rewritten for Ella Baché Hobart on 27/11/2026; statuses are *as last checked*. Quickly re-test the sources you need at the start of every run, and update a status when it changes.

## Source order (what wins)
1. **The F.I.B.S. card and the owner's own instructions are the method.** Every step, word and field on the card is used. Nothing on the card is dropped or downgraded because an outside source disagrees.
2. **Constraints change *how* a step is done, never *whether* it is done:** the law (Australian Consumer Law), verified business facts, and the brand voice (tone).
3. **Added material builds a bigger picture.** Each article, example or instruction the owner adds (for example the Moz articles in `references/`) is a **new branch** on the method. It adds to and clarifies *how* a step is done, and it never overrides what was already there. Everything earlier stays important: the card, earlier instructions and earlier sources. Use each branch where it fits the content. Older sources aren't discounted for their age; only dated statistics or platform details are flagged.
If a branch seems to conflict with the card or an earlier instruction, keep both where possible. If one has to give way, follow the card and note the conflict for the owner.

## This is a process, not an answer: how it stays robust
These skills describe **how to do the work**, so the method still works when the facts underneath it change (prices, stock, search data, tools, platforms).
- **Real references stay.** Real products, prices, queries and situations found in research are kept as references, with their source and date. Remove something only if it was an illustrative example that is being replaced. If a real data point turns out to be wrong or out of date, **keep it and add the correction beside it** (what it said, what was found instead, and when). Never delete it silently.
- **Snapshot vs live.** Every figure in `references/` is a dated snapshot that shows how a step is done. On every run, re-check the live values (prices, stock, search data, policies) before using them, and record the date. If a value has changed, the process doesn't change; the new value goes in, with its date.
- **When sources disagree, keep both.** Record each value with its source and date, note the likely reason (different model, material, market, date, or a sale price), use the business's own system data as the working figure, and flag the difference for the owner.
- **Tools and sources change.** The source map shows each source's status *as last checked*. At the start of each run, quickly re-test the sources the run needs. If one fails, use the listed substitute, record that, and carry on. The card step still happens.
- **Labels make it reusable:** FOUND / ASSUMPTION / NOT FOUND on research; [CHECK] / [OWNER] / [UNVERIFIED] on facts to confirm; ⟦ILLUSTRATIVE⟧ on invented example detail. Real snapshot data is labelled with its source and date.

## Where this card's inputs come from (5.0.0)

This card runs at the **campaign** layer (content-method.md Section 1), from the campaign record in Notion **Campaigns**: the brief, the lens full pass, and the lens full pass. It saves the sheet, dated, in the Research Library and links it to the campaign. It treats any old draft, pasted caption or head-office post as listening or competitor material, never as the starting text. It writes its output back to the campaign record so every piece record can cite it. It reads only the hub and the content spoke's own material, never the Growth System or another spoke's reports.

## When to use
- Someone wants to sell, launch or promote a product, service or offer and needs to understand the buyer first.
- Someone asks for a F.I.B.S. research sheet, a buyer avatar, or "research my market/customer".
- Before running Card B, C or D, check whether a finished Card A sheet exists. If none does, run this card first.

## What to ask before starting
If the answers aren't already clear, ask for:
1. The product or offer, in one sentence.
2. Who they think the buyer is, even if it's only a rough guess.
3. Where the buyer will first see the message, if they know.
Then begin the research. Leave the Avatar questions until step 7.

## Source rules (learned the hard way)
1. **Own data first, web second.** The business's own data shows its actual buyers. Web data shows everyone's buyers.
2. **Product reviews and service reviews are different evidence.** Review sites (ProductReview.com.au, Trustpilot, reviews.io) mostly rate a company's service, delivery and refunds, not how a treatment or product feels. Use them only for the service angle. For product feel, use product-level reviews.
3. **Low numbers are signals, not statistics.** A search with 3 impressions shows the wording a real person used. It doesn't show demand. Report the counts alongside the findings.
4. **Can't open it? Say so.** If a source is blocked, record it as blocked and move on. Don't rebuild its contents from snippets or memory.
5. **Never invent.** Make up no quotes, reviews, prices or avatar details. Label every guess **ASSUMPTION**.
6. **Date the sources.** Prices and platforms change. Record the date each source was checked.

## Source map (checked 27 Nov 2026)

**Tier 1: own data (best)**
- **Google Search Console** (GenieSeo connector): the exact queries real people typed to find the site. Always filter by topic words, for example *contains* "facial", "hydrat", "ipl", "brow", "lash", "tan", "acne", "pigment", "good for", "vs", "how", "what". Search Console is read through Genie (the business's rule). Use 6 months of data. The unfiltered top-500 list is sorted and cut off, so it hides topic queries. Long, chat-style queries show up here too (Icon's example: "which affordable cork-footbed sandals would you recommend for a first-time buyer on a budget?"). Copy these word for word: they're the best source for Burning Questions and Vocabulary.
- **Shortcuts** (through the management app or the synced copy when available): which treatments clients book, how often they rebook, what home care they buy. Counts, not money, unless the owner asks at the time.
- **The online booking widget and website** (GA4): which treatment pages get visits and booking clicks. The salon has no online shop.
- **The salon's own reviews**: Google reviews (OpenSEO business reviews connection, or the owner pastes them) and My Local Salon (hundreds of reviews via Shortcuts, public page). Product and treatment feel live here, unlike general review sites.
- **Therapists and owner**: what clients say during the skin check and the treatment. For a salon, this is the richest source for the So Bad Forum Method. Ask (through the owner): "What do people say when they first sit down about their skin?"

**Tier 2: web sources that work from here**
- Web search for dermatology and skin-health pages from Australian sources (for fears and what experts recommend; facts always checked with `skin-care-expert`), competitor salon menus and prices in Hobart (Escape, White Sage and others, for AUD prices with dates), and ellabache.com.au for the brand's own product claims.
- ProductReview.com.au: useful for Australian voices, but brand listings mostly rate service. Apply rule 2.

**Blocked from here: the card step still happens, through a substitute that serves the same purpose, or by the owner by hand**

| Card source | Status 27 Nov 2026 | Use instead |
|---|---|---|
| Reddit / forums (So Bad Forum Method) | Blocked to page fetch | Search snippets that quote forum posts; staff stories; Search Console queries |
| Quora | Blocked (robots) | Search Console questions; dermatology and skin-health FAQ pages |
| Amazon Questions | Q&A list taken off product pages; answers now come from an AI assistant | Search Console questions; brand FAQ pages |
| Answer the Public | Paid; free plan is about 3 searches a day, manual only | Owner runs it by hand and pastes the results, or use Search Console |
| Twinword | Free plan is about 2 searches a day, manual only | Owner runs it by hand, or use the Search Console vocabulary |
| Google Trends | Blocked (robots) | Owner checks by hand if seasonality matters |
| Semrush connector | Connected, but no API units left | Re-check after units are topped up |
| Yelp | Yelp has stopped investing in Australia | Google reviews and ProductReview.com.au |
| Magazine Covers / TV Shows | **Card step: always do it** | Find the magazines and shows the Avatar follows (ask the owner and staff, look for mentions in reviews), then search for their current covers and titles. Mark it NOT FOUND only after trying, and list it in Gaps |

## Character lens: job router and character evidence
This lens is a separate skill (content-storytelling-character-arc). It adds a branch here and overrides nothing in the card. Load it when the content is story-led or part of a series.
- **Before step 1, decide the audience job (lens Question 5):** Discovery, Branding, Conversion or Obsession. A full A–D sales message is a **Conversion** piece. Discovery and Branding pieces run Cards A–C and stop before Card D's offer, because the lens keeps hard selling out of short-form story content. Record the job at the top of the sheet.
- **In the Cast File's Guide card, add the narrator's character (lens Question 1):** score the twelve keys (Storyteller, Cowboy, Pirate, Comedian, Reporter, Guide, Teacher, Connector, Artist, Strategist, Builder, Philosopher) from evidence (past content that performed well and felt natural, how they really talk, what comments repeat back). Form the chord: core, balance and inverse. **Confirm it with the owner; never assign it.**
- **Universe and gravity (lens Question 2):** list the narrator's genuine interests (the planets) and what makes every piece recognisably theirs (the gravity). These feed topic choice and the fan-out check.
- **Roles stay as F.I.B.S. sets them:** the buyer is the hero. The lens character is the Guide or narrator ("Blacky"'s storyteller).
- **Content history** (Metricool, the site, email): used to check which keys recent content has leaned on (the lens's 60% rule).

## Objection lens: tag the evidence
This is a separate skill (online-objection-handling). It adds a branch here and overrides nothing in the card.
- **Tag findings with objection numbers.** As you fill Burning Questions, Dislikes, the fan-out table and the Empathy Map, tag each finding with the objection it points to (1 Too expensive … 10 No time to change) and its evidence strength: **strong** (clear and repeated), **indicative** (a pattern in small numbers) or **assumed** (a stage default with no data). These sit alongside FOUND / ASSUMPTION / NOT FOUND.
- **Capture what's said in person.** Use the ten objections as an interview script with the owner and staff: how do they answer each one in the salon? Record their words. This is the strongest material for Cards C and D.
- **Visibility first.** If the topic's pages get almost no search impressions, note it (objection 6 is mostly a visibility job) and hand it to the SEO skill.
- **Feedback loop.** Gaps logged by the objection skill's Respond mode (enquiries, comments, reviews) come back here as Listening evidence in the Empathy Map.

## Four Rs frame: plan and measure
This is a separate skill (backward-design-content). It adds a branch here and overrides nothing in the card.
- **For a campaign, season or launch, start with backward design** (outcome, all four Rs with bands and fixes, salon-level baselines, content map). Every piece belongs to a campaign; a single piece reuses its campaign's Card A sheet (Notion **Research Library**) if it is under 90 days old and for the same audience, otherwise re-check it first.
- **Pull once, use twice.** The reports pulled for the baselines (Search Console, GA4, Shortcuts, Metricool, reviews) are the same ones Card A mines for words, questions and fears. Reuse them and record the date range once.
- **Main R:** Card A doesn't move an R itself; it supplies the evidence every R depends on.
- **Loop back:** what people said during check-ins (comments, enquiries, staff questions) comes back into the Empathy Map (Listening).

## Stage 1: keep every option (5.1.0)
This card runs in stage 1, research and brainstorm (`${CLAUDE_PLUGIN_ROOT}/skills/content/references/brainstorm-and-handover.md`). Every step and field below still runs, in order. What changes: nothing is narrowed to one answer. Keep every usable finding and option, give each a code (profiles `P1` to `P3`, fears `AF1`, dreams `AD1`, burning questions `AQ1`, vocabulary `AV1`), and write any rule a finding or option breaks as a FLAG with a fix beside it instead of dropping it. The sheet's printed one-line boxes hold the strongest finding; the rest are listed under it.

## The flow, in card order
Follow the arrows from START HERE. For each step, record its sources.

### 1. Emotional: "Dream & Fears"
Find the buyer's **greatest fear** and **biggest dream** about the problem.
- So Bad Forum Method, using substitutes: review complaints about pain, staff stories, and quoted forum posts in search snippets.
- Forum Word Clouds: the emotional words that keep repeating across sources.
Output: the greatest fear and the biggest dream, each a single sentence in the buyer's wording, with at least two sources each, then every other distinct fear and dream found (coded `AF1` …, `AD1` …, with sources). Different profiles often carry different fears: note which profile each belongs to.

### 2. Vocabulary: "One Person One Language"
Collect the buyer's exact words: Search Console queries first, then review wording.
Output: 9 words or phrases. Include the buyer's money words ("affordable", "first-time buyer", "worth it") as well as the problem words.

### 3. Questions
Search Console questions first (filter on "are", "is", "how", "what", "vs", "difference"), then TikTok search suggestions (`tt-search`), comments and messages, then skin-health and brand FAQ pages.
Output: the 3 Burning Questions for the sheet, copied word for word where possible, then every other real question found (all coded `AQ1` …).

### 3b. Fan-out check (AI search questions)
AI search (Google AI Mode, AI Overviews and similar) doesn't answer one question. It splits the buyer's question into many related searches, called "query fan-out", and builds its answer from the results. To be found there, the research has to cover those related questions too.

Source: Tom Capper, "10 Fan-Outs for Prompt Research", Moz Whiteboard Friday (based on Dr. Pete Meyers' research into Google's AI responses). Read 27 Nov 2026.

Take the client's main question (for example "best facial for dry skin in Hobart") and expand it through all 10 fan-out types. The examples are ⟦ILLUSTRATIVE⟧ for the salon, not yet FOUND:

| # | Fan-out type | What it means | Salon example (hydrating facials) |
|---|---|---|---|
| 1 | Semantic | Synonyms and other ways of saying it | "hydrating facial", "Hydrafacial" (used by people for any hydrating facial), "facial for dehydrated skin" |
| 2 | Entity | A specific brand or product | "Ella Baché Help Me Hydrate facial", "Ella Baché vs Dermalogica" |
| 3 | Follow-up | What they ask next | "How often should I get a facial?" |
| 4 | Attribute | One feature, and how much it matters | "Is LED worth adding?", "60 vs 75 minutes" |
| 5 | Anticipate | What they'll need or buy next | The home-care range for their skin; a follow-up skin check |
| 6 | Factual | Plain facts a client (or gift buyer) doesn't know | "Can I wear makeup after a facial?", "Do gift vouchers expire?" |
| 7 | Tutorial | How to get the most out of it | "How to care for skin after a facial" |
| 8 | Perspective | What experts or other people recommend | "What do dermatologists say about facials for acne?" |
| 9 | Comparison | Option A vs option B | "Facial vs microdermabrasion", "IPL vs laser" (answer: the SHR/IPL is not a laser) |
| 10 | Transact | Where and when to buy | "Facial Hobart price", "facial gift voucher Hobart", "facial near me" |

How to use it:
1. **Write candidates**: for each type, write 2–3 questions in the buyer's Vocabulary (step 2).
2. **Check against evidence**: look for each one in Search Console (filter on its key word) and in the web research. Mark each **FOUND** (real people asked it; give the source and count) or **CANDIDATE** (our guess, not yet seen). Fan-out questions are a checklist for what to look for, not proof of what buyers ask. Never move a CANDIDATE into Burning Questions without evidence.
3. **Feed the sheet**: FOUND questions go to Burning Questions. Semantic and Entity give Vocabulary. Attribute and Comparison give Likes and Dislikes and the "Google vs." list. Entity and Transact give Competitors and Price. Anticipate gives premium and add-on ideas for Card D. Factual and Tutorial give FAQ and content ideas.
4. **Coverage gaps**: list the fan-out types where the business has no page or answer. These are the gaps AI search can't fill from its site. Pass them to the SEO and content work.
5. **Prompt list (optional)**: if the business tracks its visibility in AI answers, the FOUND and CANDIDATE questions become its prompt list.

### 4. Reviews: Red, Yellow, Green
Product-level reviews only, following rule 2. Use **Google vs.** in Search Console (queries with "vs") to see what buyers compare.
Sort every point into Green (loved), Yellow (mixed) and Red (hated).
Output: Likes (3), Dislikes (3), and Shows | Magazines | Celebrities if any came up.

### 5. Competitors: "Do What They Love Lose What They Hate"
For each competitor, record Pricing (in AUD, from AU sites, with the date), Positioning, and SWOT.
Also check where the business already ranks in Search Console for these topics. A high-impression query where it ranks poorly is an Opportunity.
Output: LOW / MED / HIGH prices (leave a blank and say so if a price wasn't found), plus what to keep and what to avoid.

### 5b. Cast research: build the characters
A sales message is a story, and every story needs its cast. Investigate the cast here, with evidence, so Cards B, C and D don't have to invent it. The core question: **who are we pitching against, how do we win, and how does the person reading win?**

The cast in a sales message:
- **Hero = the buyer** (the Avatar). They are the one who wins. The business is never the hero.
- **Villain = who or what we're pitching against.** Its face shapes the whole pitch. There must always be one.
- **Guide / Sidekick ("Blacky") = the business's authoritative, real person.** They hold the secret and help the hero win.
- **Lover / Love Interest = what the hero comes to love along the way** (the treatment, the product, the craft, the salon). Optional; must be true.

**Villain archetypes** (use the ones the evidence supports; where more than one fits, keep each as an option for the cards to try):
| Archetype | What it is | Known example |
|---|---|---|
| **Faceless giant** | a big, impersonal system that treats people as numbers | Apple's 1984 launch cast the giant of computing (widely read as IBM) as the faceless conformist power, with Apple as the rebel and the viewer as the one who breaks free |
| **The myth** | a belief everyone repeats that keeps the hero stuck | "softer is always better" |
| **The habit or shortcut** | the easy thing that doesn't work | ordering a size online and hoping |
| **The system or status quo** | "the way it's always done" | one width for everyone |
| **The inner villain** | the hero's own doubt or impatience | "just push through the pain" |
A strong pitch usually has one **outer** villain (giant, myth, habit or system) and one **inner** villain (the flaw).

**Fill in a Villain Dossier from evidence:**
| Field | Question | Where the evidence comes from |
|---|---|---|
| Face | What does the reader picture? | Card A Dislikes, Search Console "vs" and complaint queries |
| Mission | What does it want (from the buyer's point of view)? | competitor positioning (step 5) |
| Methods | How does it hurt the buyer? | Red reviews, So Bad stories |
| Why it seems unstoppable | Price, convenience, size, habit? | competitor Strengths |
| Weakness | What can't it do, or where can't it follow us? | competitor Weaknesses, our Unique |
| How we win | The method that beats it | our Opportunities, the Card B Method |
| How the hero wins | What the buyer gets and becomes | the Card A dream |
| Evidence | Sources and counts | as above |

**Rules for the villain:**
- **Never cast the business's own brand, suppliers or partners as the villain.** For Ella Baché Hobart: never Ella Baché head office or the brand, never doctors or dermatologists (the salon works alongside them). Villain examples and rules: `${CLAUDE_PLUGIN_ROOT}/skills/content/references/method-settings-ella-bache.md` Section 8.
- **Prefer a category or a force to a named competitor.** "The faceless online warehouse" works; naming a real retailer invites dispute. Any comparison must be true (Australian Consumer Law), and the brand voice decides tone (blame myths, habits and forces, never people; never name Escape, White Sage or any other salon).
- **Use evidence, not drama.** Every line of the dossier needs a source, or an ASSUMPTION label.

Also sketch the **Hero card** (the Avatar, their inner villain, and what winning looks like for them), the **Guide card** (who the real authoritative person is, what secret they hold, and why the hero should trust them), and the **Love Interest** if there's a true one.
Output: the **Cast File** (format in `references/side-2-field-guide.md`, Cast File). Cards B, C and D all read from it.

### 6. Source: "Source Dictates Style More Than Any Other Factor"
- **Passive**: the buyer gets interrupted (Facebook, display ads, blogs, podcasts, magazines, TV/radio).
- **Seeker**: the buyer is searching (Google, Bing, Yahoo). In 2026 this includes **AI assistants and AI search**. Chat-style queries in Search Console are the evidence for this. AI search answers through fan-out queries (step 3b), so Seeker copy must also answer the follow-up, attribute and comparison questions, not just the main one.
Output: Passive or Seeker, the channel, and what that means for Card B. Seeker copy must answer the question in its first line.

### 7. Avatar: "You HAVE To Know Your Buyers Biggest Dreams and Greatest Fears"
**Start from the salon's written client avatars (5.6.0).** Open the Notion Knowledge page "Client avatars" (https://app.notion.com/p/43276ddcbf59813ea82bfa8c875bad6e) and pick the avatar or avatars this campaign's subject speaks to (a picked idea usually names one). Use each as written: it is internal reference, kept whole, never softened for advertising rules (those apply only to what gets published). Name the avatar each profile is built on. Where no written avatar fits, say so and build the profile as below, and tell the owner a new avatar may be needed.
Then add to it from Tier 1 data and the owner's or staff's knowledge, not from the web. Ask the owner directly: "Who is the person who books this most often? Age, work, where from, what's going on with their skin?"
Any field not backed by data or the owner's answer is marked ASSUMPTION.
Where the evidence shows more than one kind of person booking this, build **1 to 3 profiles** (`P1` to `P3`), each a full Avatar built on a written client avatar where one fits. All of them carry forward to Cards B to D; one is marked as the lead, but none is dropped (different pieces can speak to different profiles).
Then **Write Looking at Your Avatars Photo**: describe the photo for each profile, or have the owner choose one.

### 7b. Empathy Map (supplement to the Avatar)
From `references/research-notes.md` (Nadya Khoja, "6 Ways to Bring Empathy Into Your Marketing Strategy", Moz 2021). It **adds to** step 7 and doesn't replace any Avatar field. The aim is to see the buyer's world from their side, genuinely, never to manufacture emotion.
1. **Two pain lists.** **Life pains** are what's hard in their life outside the product (work, family, getting older, travel plans). **Category pains** are what's hard about buying or using this kind of product, or this business. Card A's Fear usually covers category pain; life pain makes the Avatar real.
2. **Movers.** Compare the last 4 weeks with the 4 before in Search Console (Genie), GA4 and Shortcuts booking counts. Which topic queries and products moved up or down, and why might that be?
3. **Listening.** What do people say about the business and the category in reviews, comments and messages (owner-pasted Google reviews, Metricool comments)? Learn from it; don't argue with it.
4. **Ask clients directly.** A short survey, or questions during the skin check (therapists ask, with the approver's agreement): Are you happy with what you bought? What helped most? What would you improve? Make no promises; record their exact words.
5. **Everyday moments.** List the small, real moments where the problem shows up (the walk to work, Saturday at the market). These become Card C scenes.
6. **Words to explain or avoid.** List the jargon that confuses buyers (for example "SFB", "Birko-Flor", "Regular / Narrow") and decide: explain it, or replace it.
7. **What they want to understand.** Topics where the salon's know-how meets the client's curiosity (what the Observ skin diagnosis shows, why the acid mantle matters, how SHR/IPL differs from laser).
8. **Customer content.** Real customer photos, posts or stories that could become proof, with permission.
Label every line FOUND, ASSUMPTION or NOT FOUND, as everywhere else in Card A.

## Side 2: read the guide before filling it in
**Always read `references/side-2-field-guide.md` before filling in the sheet.** It explains what each line is looking for, where it comes from, and what good and bad answers look like. `references/worked-example-ella-bache.md` is the salon's own worked example (Our Signature Experience, first salon run 28/11/2026, draft until the approver's yes): it is the standard to match. `references/worked-example-icon-footwear.md` stays as an older reference from another business (Icon Footwear, cork footbeds); none of its facts apply to the salon. The finished sheet must match the salon example: every line labelled FOUND, ASSUMPTION or NOT FOUND, with sources and counts. When the approver approves a later run that is stronger, replace the salon example with it (with their yes).

Salon settings for this card (tools, paths, villain rules, the ten objections for a salon, where the card gives way): `${CLAUDE_PLUGIN_ROOT}/skills/content/references/method-settings-ella-bache.md`.

## Output: the F.I.B.S. Research Formula sheet
```
F.I.B.S. Research Formula

EMOTIONS
1. What is your prospects greatest fear? ____
2. What is your prospects biggest dream? ____

VOCABULARY
____ | ____ | ____
____ | ____ | ____
____ | ____ | ____

BURNING QUESTIONS
1. ____
2. ____
3. ____

SHOWS | MAGAZINES | CELEBRITIES
____ | ____ | ____

LIKES
____ | ____ | ____

DISLIKES
____ | ____ | ____

PRICE
LOW ____  MED ____  HIGH ____

AVATAR
SEX __ AGE __ RELIGIOUS __ INCOME __ ED __ HOBBY __
HOBBIES ____, ____  MARRIED __ KIDS __
URBAN / RURAL ____  LEFT/RIGHT BRAIN ____
CONSERVATIVE / LIBERAL ____  MISC. ____
AVATAR NAME ____  FROM ____
```
After the sheet, add:
- **Source**: Passive or Seeker, plus the channel.
- **Competitor notes**: the SWOT summary, and what to keep and what to avoid.
- **Evidence log**: each finding, its source, the date checked, and the count where there is one.
- **Fan-out table**: all 10 types, each question marked FOUND (with its source) or CANDIDATE, plus the coverage gaps.
- **Cast File** (step 5b): the Villain Dossier, Hero card, Guide card and Love Interest, each line with its evidence.
- **Empathy Map** (step 7b): life pains, category pains, movers, listening, customer answers, everyday moments, words to explain, what they want to understand, and customer content.
- **Gaps**: blocked sources, blank fields and ASSUMPTIONs, so the owner knows what to fill in.
- **Codes**: every profile, fear, dream, burning question and vocabulary line with its code and exact words, for the code index in the handover.
- **Handoff**: "Ready for Card B: Headline Writing." Card B uses the Avatar for the Callout, the Vocabulary for word choice, the fear and dream for the Main Promise, and the Source for the Grabber style.

## Lessons log
- 28 Nov 2026: first salon run (Our Signature Experience) saved as `references/worked-example-ella-bache.md`, now the standard (draft until the approver's yes). Lessons: a named treatment gets tiny search volume (5 impressions), so use the category queries; Red Balloon product pages give product-level reviews of network treatments (label them "other salons"); OpenSEO needs a project and credits before pulling Google reviews (ask first); My Local Salon's public page shows only 6 of its reviews.
- 27 Nov 2026: adapted for Ella Baché Hobart (content-engine 4.3.0): salon source map, salon fan-out example, villain rules from `method-settings-ella-bache.md`. Icon's worked example kept as the standard until the first salon run.
- 27 Nov 2026: added step 5b, Cast research. The owner's rule: the characters are investigated during research, there must always be a villain (who we pitch against, how we win, and how the reader wins), and the model is Apple vs the faceless giant.
- 27 Nov 2026: added step 3b, the fan-out check, from Moz's "10 Fan-Outs for Prompt Research". moz.com is blocked to WebFetch from here, but it opens in the user's Chrome.
- 27 Nov 2026 (at Icon Footwear), cork-footbed test: Search Console was the best single source. Reddit, Quora, Trends and Amazon Q&A couldn't be used. Semrush had no units. ProductReview's brand listing scored service, not comfort. The avatar couldn't be researched from the web.
