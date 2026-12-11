---
name: fibs-headline-writing
description: "Run Card B of the F.I.B.S. system for Ella Baché Hobart: turn a Card A research sheet into a Callout, Grabber, Main Headline, Sub-Headline and Deck Copy (what the opening must say), then fill the Headline Template. Used for website pages, emails, offer pages and ads; the channel hook skills fit it to each platform. Use for \"headline\", \"email subject\", \"landing page top\", \"F.I.B.S. headline\"."
---

# F.I.B.S. Card B: Headline Writing Formula (v1.11)

This is the second of four F.I.B.S. cards: A Offer Research, B Headline, C Story Design, D The Offer. Card B turns the research from Card A into the opening of the sales message: the words that decide whether anyone reads the rest. The card's rule is **"You Have 7 Seconds To Grab Their Attention"**.

**Running this card (5.3.0):** run it from the printed card map, branch by branch, after reading every answer already given. Four U's as U1 to U4 with what was found; Callout from the lead profile; each option shows which profile and objections it answers. Rules: `${CLAUDE_PLUGIN_ROOT}/skills/content/references/content-method.md` Section 1a.

## Source order (what wins)
1. **The F.I.B.S. card and the owner's own instructions are the method.** Every step, word and field on the card is used. Nothing on the card is dropped or downgraded because an outside source disagrees.
2. **Constraints change *how* a step is done, never *whether* it is done:** the law (Australian Consumer Law), verified business facts, and the brand voice (tone).
3. **Added material builds a bigger picture.** Each article, example or instruction the owner adds (for example the Moz articles in `references/`) is a **new branch** on the method. It adds to and clarifies *how* a step is done, and it never overrides what was already there. Everything earlier stays important: the card, earlier instructions and earlier sources. Use each branch where it fits the content. Older sources aren't discounted for their age; only dated statistics or platform details are flagged.
If a branch seems to conflict with the card or an earlier instruction, keep both where possible. If one has to give way, follow the card and note the conflict for the owner.

## This is a process, not an answer
The method stays the same when the facts underneath change. Follow the robustness rules in Card A (fibs-offer-research, "This is a process, not an answer"):
- Real references stay, with their source and date. Wrong or outdated ones get a correction beside them; they are never silently removed.
- Figures in `references/` are dated snapshots. Re-check the live values on every run (prices, stock, policies, search data).
- When sources disagree, keep both, use the business's own data as the working figure, and flag the difference.
- If a tool or source fails, use its substitute and record that. The card step still happens.
- Labels: [CHECK] / [OWNER] / [UNVERIFIED] for facts to confirm; ⟦ILLUSTRATIVE⟧ for invented example detail; real snapshot data carries its source and date.

## Stage 1: keep every option (5.1.0)
This card runs in stage 1, research and brainstorm (`${CLAUDE_PLUGIN_ROOT}/skills/content/references/brainstorm-and-handover.md`). Every step and field below still runs, in order. What changes: nothing is narrowed to one answer. Keep every usable option the card produces, give each a code, and write any rule it breaks as a FLAG with a fix beside it instead of dropping it. Flags are cleared in production, before anything goes live.

## Where this card's inputs come from (5.0.0)

This card runs at the **campaign** layer (content-method.md Section 1), from the campaign record in Notion **Campaigns**: the brief, the lens full pass, the Card A sheet (Research Library, dated) and the ranked objections. It writes its output back to the campaign record so every piece record can cite it. It reads only the hub and the content spoke's own material, never the Growth System or another spoke's reports.

## When to use
- Someone wants a headline, sub-headline, ad opening, email subject and opener, landing-page top section, or a filled F.I.B.S. Headline Template.
- After Card A. **Do not start without a Card A sheet.** If there isn't one, run Card A first (fibs-offer-research). There is no shortcut: the method check (content-method.md Section 4) blocks any piece without a dated Card A sheet. If Card A can't be fully researched, run it anyway and mark the gaps NOT FOUND with the reason.

## What Card B takes from Card A
| Card B needs | Taken from Card A |
|---|---|
| Who to call out | Avatar (age, sex, place, condition, work) |
| The words to use | Vocabulary (use the buyer's words, not marketing words) |
| The dream to sell | Biggest dream |
| The fear to compound | Greatest fear, Dislikes |
| 3 objections | Dislikes, Burning Questions, competitor weaknesses |
| Grabber style | Source: Passive buyers need a stronger interrupt; Seekers need the answer up front |
| Proof and authority | Competitor notes, expert sources, the business's own credentials |

## Rules that apply to every line
- **Four U's Rule**: every headline must be **Useful, Urgent, Unique, Ultra Specific**. Score each draft 1–4 on each U. Keep every draft with its scores shown; a draft scoring under 3 on two or more U's gets a FLAG with how to lift it, and stays in.
- **"Use Small Words 4th Grade Level"**: short, everyday words and short sentences. If a plain word works, use it ("help", not "alleviate"). Check each draft with `scripts/readability.py`. The card's target is **grade 4**. The script's estimate is ±1 grade, so accept up to grade 5, and rework anything above 5.
- **One Person One Language**: write to the single Avatar from Card A, in their words.
- **Supplementary headline techniques** (from `references/headline-research-notes.md`; four Moz articles, 2013–2017, read 27 Nov 2026). They **add to** the card's Four U's, Callout, Grabber and Main Headline parts and never replace them. Use them where they fit:
  - **Be explicit about what the reader gets.** Ambiguity loses clicks.
  - Where they fit, include a **Number** headline and a **"you"** headline among the drafts. Use a **question** headline only when it copies a FOUND search query, and answer it in the first line.
  - **0–1 superlatives** (0 for Ella Baché: the brand voice avoids them). **Sentence case**, never ALL CAPS.
  - **Promise check:** the page, story or offer must deliver *everything* the headline promises.
  - **Trigger words** ("secret", "little-known", "free") only when literally true.
  - **Channel versions** follow the 5-step merge (step 7 under How to work).
  - **Attention over time:** in email and social series, vary the angle across options A, B and C, keep each message valuable, and measure clicks *and* engagement to avoid brand fatigue.
- **True and provable**: copy must be honest. This is also the law (in Australia, the Australian Consumer Law bans misleading or deceptive claims). In particular:
  - "Guaranteed" and any risk reversal must describe a guarantee or policy that really exists. Check the business's actual returns policy first.
  - No claim that a product treats, cures or fixes a medical condition. Describe what it does ("a deep heel cup and arch support"). Quote an expert only when they actually said it, and name the source.
  - Numbers ("Big Numbers", timelines) must come from a real source.
  - Authority claims (years trading, therapists' years of experience, "Tasmanian-born team") must be verified facts (`ella-bache-business`).
- **Brand voice**: load `ella-bache-brand-voice` and apply it. When the card and the brand voice disagree, the brand voice wins on tone and the card wins on structure.

## Character lens: format, coherence and the ship check
This lens is a separate skill (content-storytelling-character-arc). It adds a branch here and overrides nothing in the card. Load it when the content is story-led or part of a series.
- **Match the format to the lead key and the audience job** (lens Question 4): breakdown, culture reaction, stance carousel, numbered problems, framework reveal, sustained metaphor, origin story or personal frame. The headline options (A, B, C) can each suit a different format.
- **Coherence test** (lens Question 2): cover the name. Would the audience still know who made it? If not, fix the voice or look before changing the topic.
- **Audience job** (from Card A): a Discovery headline earns attention and shows taste; a Conversion headline leads to the offer. Don't put a hard sell in a short-form story headline.
- **Ship check** (lens Question 6): before handing over, run the burnout flags, especially "everything becomes an ad", "repeating yourself" and "overexposure". This adds to the brand-fatigue rule.

## Objection lens: the 3 objections
This is a separate skill (online-objection-handling). It adds a branch here and overrides nothing in the card.
- **Choose the Main Promise's "3 Objections" from the ranked list** in Card A (ranked by how often each appears × what it costs in lost sales), not ad hoc. Name each by number in the scorecard.
- **Match the stage:** for ads, social and search snippets, the headline should answer objections 6, 5 and 7 (why care, why here, is this business real). For product and collection pages, answer 1, 9 and 7 (price, fit, trust).

## Four Rs frame: the R this card moves
This is a separate skill (backward-design-content). It adds a branch here and overrides nothing in the card.
- **Main R: Reach and Reaction.** The headline decides whether the right people see the piece and engage with it.
- **Tracking:** every channel version's link carries a tracking tag (UTM) naming the campaign, the home and the path.
- **Measurement:** the measure plan (How to work, step 8) reports into backward design's four-R scorecard. If Reach is weak, revisit the channel versions and SEO; if Reaction is weak, revisit the hook and Grabber.

## The flow, in card order
Follow the arrows from START HERE.

### 1. Four U's Rule: "Use Small Words 4th Grade Level"
Set the standard before writing. For each U, write one line saying how this offer can meet it:
- **Useful**: what the buyer gets.
- **Urgent**: why now (season, a deadline, pain getting worse, limited stock that's real).
- **Unique**: what only this offer or business has.
- **Ultra Specific**: numbers, names, places, timeframes.

### 2. Callout: "You Have 7 Seconds To Grab Their Attention"
Name the reader so they know the message is for them. Choose one or two callout types from the card:
- **Age**: Under 50 / Over 50
- **Sex**: Male / Female / Gay/Lesbian
- **Restriction**: a group they belong to (card examples: Veterans, Golfers, Seniors, Licensed Realtors). Others for this kind of business: nurses, teachers, chefs, people with plantar fasciitis.
- **Geographic**: Rural / Urban / State (or a town or city: "Hobart", "Tasmanians")
- **Psychographic**: what they watch and read (Movies, TV, Magazines, Blogs), taken from Card A's Shows | Magazines | Celebrities line.
Template line: **ATTENTION: [callout] who want [dream] Discover…**

### 3. Grabber
Pick the interrupt that fits the Source.
- **Shock & Awe**: a surprising truth that runs against what they believe. It must be true.
- **Intrigue**: open a loop they need closed ("The 15-minute skin check most people skip before buying skin care") ⟦ILLUSTRATIVE⟧.
- **Big Numbers**: a specific, sourced figure (years, reviews, skin checks done; only from the owner or Shortcuts).
- **Secret Codes**: insider terms or names only the group knows. My reading of this label: using their own jargon signals "this is for you" (for example "acid mantle", "SHR/IPL": explain them in plain words the first time).
Passive buyers usually need Shock & Awe or Intrigue. Seekers usually need Big Numbers or Secret Codes, matched to the question they searched.

### 4. Main Headline: "Sell The Dream"
Built from five parts on the card:
- **Finally, Suddenly, Now**: start with one of these words.
- **Big Promise**: the dream from Card A, specific and true.
- **Timeline**: how fast, kept honest (for the salon, describe the visit only: "in a 60-minute facial", "a 15-minute skin diagnosis"; never how fast results come, `method-settings-ella-bache.md` Section 8).
- **3 Objections**: name the three biggest reasons they'd say no, and remove them ("without…, …, or…").
- **Risk reversal**: what takes the risk off them. It must be a real policy.
Template lines:
**Finally, [big promise]**
**in [timeline] or less**
**without [objection 1], [objection 2]**
**or [objection 3] Guaranteed or [risk reversal]**

### 5. Sub-Headline
Supports the main headline with a reason to believe. The card lists:
- **B.U.D.A.**: the method behind the whole sub-headline, as the owner explained it on 27 Nov 2026. The letters themselves are still unknown, but the method is clear. It has three parts, written in this order:
  1. **The Hook (reveal little-known info):** open with a hidden insight, secret or overlooked fact that **challenges what the reader currently believes**. It must be true, and it must contradict a real belief found in Card A, so state that belief before writing.
  2. **The Method (the mechanism):** a specific method or system tied to that discovery. It gives the reader a clear path forward, not just trivia, and it's easier than what they do now.
  3. **The Action:** prompt the reader to take an **immediate next step** using that method. It must be a step the business really offers (for the salon: book the free 15-minute skin diagnosis, call (03) 6234 2379, or book online and say which category to look under).
  On the template, the Hook fills "Discovers or Reveals New or Little Known ___". The Method fills "(Method) ___ Easier Than ___". The Action fills "That (Action) ___". The printed template puts the Action line before the Method line, but the finished copy should read Hook → Method → Action.
- **Recent Discovery**: something new, or new to them.
- **Hidden Secret**: something little known.
- **Mechanic**: how it works (the mechanism: what the Observ skin diagnosis shows, what LED does, in `skin-care-expert`'s cosmetic wording).
- **Speed Ease of Use**: faster or easier than what they do now.
Template lines:
**(B.U.D.A.) Discovers or Reveals New or Little Known [the Hook: a true fact that challenges their belief]**
**That (Action) [the immediate next step for the reader]**
**(Method) [the mechanism: how it works] Easier Than [what they do now]**

### 6. Deck Copy: "People Love Others Who They Feel Understand Them"
The short block under the headlines that makes the reader feel understood, then leads into the story (Card C). Use the five tools on the card:
- **Imagine or Identify**: **3 Questions or Imagines** and **Peel the Onion**. Three "Imagine…" or "Do you…" lines, each going one layer deeper into their real feeling.
- **Compound Desire or Fear**: **So Bad Method** (how bad it has become), **Lost Opportunity** (what they're missing), **F.O.M.O.** (fear of missing out). Use these honestly: no fake scarcity.
- **Show Authority**: **Hard Knocks** (what was learned the hard way), **Accomplishment**, **Celebrity**, **3rd Party** (experts, media, associations). Verified facts only.
- **Blame the Enemy**: the card's examples (Liberal Media, Trump, IRS, Boss) show the idea: name an outside cause so the reader knows it's not their fault. **Use the villain from Card A's Cast File** (the Villain Dossier). Don't invent a new one here: the headline, story and offer must all fight the same villain. Write the copy so the **reader is the hero who wins**, and the business is the guide that helps. Point to the villain's Weakness, then How we win, then How the hero wins. Avoid political or personal attacks, and never cast the business's own brand, suppliers or partners as the villain. Salon villain rules and examples (a myth, a habit, Hobart's weather; never head office, doctors or a named salon): `${CLAUDE_PLUGIN_ROOT}/skills/content/references/method-settings-ella-bache.md` Section 8.
- **Reach Agreement**: **Not Your Fault**, **Good News**, **Time Agreement** (ask for a little of their time), **Desired End Result**.
Template lines:
**Imagine or Do You [line 1]**
**Imagine or Do You [line 2]**
**Finally Imagine or Do You [line 3]**
**The I have great news for you and if you'll agree to give me the next [time]**
**I'll share how a [person like them] from [place]**
**with [problem] so bad that [so-bad detail]**
**got (desired end result) [result]**
**in just [timeline]**
**without ever [objection]**
**Hi, My name is [name]**: an **authoritative, real person** signs it: someone with real experience in the subject (for the salon, Katie Mackay or a therapist who agrees). Name them only with their permission. Never use an invented name, and don't name specific staff unless the owner chooses who it is. Until then, write [REAL PERSON: authoritative, named with permission].
("The I have great news" is printed that way on the card. In finished copy it reads "Then I have great news" or "I have great news".)
The "person like them" must be a real customer story told with permission, or clearly labelled as an example. It hands over to Card C, Story Telling.

## Side 2: read the guide before filling it in
**Always read `references/side-2-field-guide.md` before filling in the template.** It explains each blank: what it needs, which Card A line feeds it, good and bad answers, and how to translate the card into the brand voice. `references/worked-example-ella-bache.md` is the salon's own worked example (Our Signature Experience, first salon run 28/11/2026, draft until the approver's yes): it is the standard to match. `references/worked-example-icon-footwear.md` stays as an older reference from another business (Icon Footwear, cork footbeds); none of its facts apply to the salon.

Salon settings for this card, including how the Main Promise, timeline and "Guaranteed" lines are written under the salon's claims rules: `${CLAUDE_PLUGIN_ROOT}/skills/content/references/method-settings-ella-bache.md` Section 8.

**Channel fit:** this card decides what the opening says. For a social post or video, the channel hook skill (`ig-hook`, `fb-hook`, `tt-hook`, `li-hook`) then fits it to the platform (2 seconds on TikTok, 140 characters on LinkedIn, the first line on Facebook) and its score applies.

To check reading grade, run `python3 scripts/readability.py "draft one" "draft two"`. It prints a Flesch-Kincaid grade for each draft. Syllables are estimated, so treat the score as a guide (±1 grade).

## How to work
1. Read the Card A sheet. List the inputs from the table above, and mark any that are missing.
2. Write the Four U's lines.
3. Write **at least 6 Main Headline drafts** (more where the research supports more angles), using at least 3 different Grabber types, and including a Number headline and a "you" headline where they fit. Score each on the Four U's and check the reading grade. Keep them all, each with its code (`B-H1`, `B-H2` …).
4. Write **every Callout that fits a profile** from Card A (`B-CO1` …), **at least 3 Sub-Headlines** (`B-SH1` …) and **at least 2 Deck Copy sets** (`B-DC1` …). Build full option sets (Callout + Main Headline + Sub-Headline) for at least 3 different angles, and more where the headlines support them. A headline, callout or sub-headline can belong to more than one set. Note which profile and objections each option speaks to. Sub-headlines are also candidate blog sections or carousel slides: say so where they fit.
5. Fact-check every claim against Card A's sources and the business facts. Anything that can't be backed up stays, with a FLAG naming the problem and a fix (a softer wording, or the fact to confirm).
6. Run the **promise check** on every option. A promise the content can't fully deliver gets a FLAG with the fix; it isn't removed.
7. **Channel versions (5-step merge):**
   1. Primary audience, goal and channel, from Card A's Source.
   2. Decide which elements can differ by channel: the SEO title, on-page headline, social card (Open Graph) and email subject.
   3. Write the **straightforward** version (plain, with keywords).
   4. Write the **click-likely** version (social or curiosity), with no other limits.
   5. **Merge** them toward the primary audience, with the critical keywords near the front.
   Output the SEO title (about 60 characters or fewer), on-page headline, social card headline, email subject (under 50 characters) and ad headline (30 characters), for each option set where it fits (`B-SV1` …).
8. **Measure plan:** for each option, name the channel it will run in and what to track (clicks, plus engagement or conversions). If it can be split-tested (email subjects, ads, social), say how.

## Output
1. **The filled F.I.B.S. Headline Template**, using the exact section labels:
```
F.I.B.S. Headline Template

CALL OUT
ATTENTION: ____ who want ____ Discover…

MAIN PROMISE
Finally, ____
in ____ or less
without ____, ____
or ____ Guaranteed or ____

SUB-HEADLINE
(B.U.D.A.) Discovers or Reveals New or Little Known ____
____ That (Action) ____
(Method) ____ Easier Than ____

DECK COPY
Imagine or Do You ____
Imagine or Do You ____
Finally Imagine or Do You ____
The I have great news for you and if you'll agree to give me the next ____
I'll share how a ____ from ____
with ____ so bad that ____
got (desired end result) ____
in just ____
without ever ____

Hi, My name is ____
```
2. **Every option set (at least three)**: each a complete headline set: Callout + Main Headline + Sub-Headline (Hook → Method → Action), listed by its codes. Each uses a different Grabber or angle. For each, add one line on where it could work best (channel or format, Passive or Seeker), the profile and objections it speaks to, and its Four U's score. No single option is recommended: all go forward.
3. **Suggested copy (to help picture it)**: each option set as it might read, smoothed into natural sentences, with a Deck Copy set. These are options, not final words.
4. **Headline scorecard**: every draft with its code, Four U's scores, reading grade, Grabber type and any FLAG.
4. **Short versions** for the channel: an ad headline (30 characters), an email subject (under 50 characters), a social post opener.
5. **Claim check**: each factual claim and its source, and every FLAG (claims that couldn't yet be proved, with the fix).
6. **Questions for the owner**: for each open question, say which blank it fills and why the copy can't be finished without it, for example the guarantee or risk reversal, the customer story for the deck copy, the narrator's name, a stock fact or a timeline.
7. **Codes**: every callout, headline, sub-headline, deck copy set and short version with its code and exact words, for the code index in the handover.
8. **Handoff**: "Ready for Card C: Story Telling." Card C uses the deck copy's "how a [person] from [place]" lines as story starting points.

## Open questions about the card
- **B.U.D.A.**: the method (Hook → Method → Action) was confirmed by the owner on 27 Nov 2026. What the letters stand for is still unknown; fill it in if it's found.
- **Secret Codes**: read here as the buyer's insider jargon. Confirm with the owner.
