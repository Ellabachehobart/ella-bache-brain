---
name: ig-affiliate
description: "Create paid, gifted or partner Instagram content for Ella Baché Hobart under Australian disclosure rules (Ad Standards code, ACCC guidance, Australian Consumer Law). Decides whether a post needs \"Ad\" or \"Gifted\", writes the script and caption, and checks claims, consent and scheduling. Use for sponsored posts, collabs, influencer or gifted treatments, cross-promotions and giveaways.\n"
allowed-tools:
- Read
- Write
- Grep
- Glob
- Skill
---

> Reference files named `references/*.md` live in the main content skill: `${CLAUDE_PLUGIN_ROOT}/skills/content/references/`.

## Step 0: the method gate (before anything else, every time)

This skill writes channel wording, so it is step 10 of the content method (`${CLAUDE_PLUGIN_ROOT}/skills/content/references/content-method.md`). It never starts from a blank page or an old draft.

1. **Routing.** Answer the three questions in content-method.md Section 2: is it operational; which approved campaign is it part of; what audience job does it do. No approved campaign: stop, say so, and ask whether the person wants a campaign or a standalone post. A campaign runs stage 1 (brief, lens, Card A, objections, Cards B to D, idea map, handover) and stage 2 (clusters), each with the approver's yes (content-method.md Section 1). Any offer is Conversion.
2. **Piece record.** Fill `${CLAUDE_PLUGIN_ROOT}/skills/content/references/piece-record.md` from the campaign, its approved cluster list (the content map) and the stage 1 codes the piece uses. An existing draft, pasted caption or head-office post goes into Card A as research; `starting_text` is `none`. A standalone post (the person's choice, no campaign) uses `campaign: STANDALONE` and may name the existing text it starts from (`piece-record.md`).
3. **Method check.** Run `python3 ${CLAUDE_PLUGIN_ROOT}/skills/content/scripts/check_method.py <record>`. BLOCKED means stop and fix the record or the campaign. Write nothing until it says PASS.
4. **Write from the cards** (a standalone post has no cards: write from the hub and what the person asked for). Card B says what the opening must say (this skill makes it work on the platform); Card A gives the clients' own words and questions; Card C gives the story, only from a real narrator who agreed; Card D gives the close for Conversion pieces. Answer every objection in `objections_answered`.
5. **Score with the record.** The scoring script takes `--record <record>`; it refuses without a passing check (gate 0). Deliver the record with the draft, and tick Method ready on the piece in Notion **Pieces**.

## Before you start

1. Read `references/ella-bache-hobart.md` (brand voice, services, claims and disclosure rules, calendar).
2. Load the `skin-care-expert` skill for every skin, ingredient, product or treatment fact.
3. Load the `ella-bache-brand-voice` skill (Skill tool) and apply it: it is the salon's brand voice. Section 3 of `ella-bache-hobart.md` adds the social-media rules that sit on top of it (no emoji, no exclamation marks).
4. Never invent prices, stock, product features, results or reviews: write `[TO CONFIRM]`.
5. Australian English, DD/MM/YYYY, Hobart times, no em dashes.
6. **Content method:** Step 0 above (routing, piece record, method check). It runs before this list.


# IG Affiliate: paid, gifted and partner content (Australia)

**Key references:**
- `references/affiliate-compliance.md`: decision table, wording, partners, scheduling
- `references/ella-bache-hobart.md`: Section 5, claims and disclosure
- `references/hook-library.md`, `references/format-specs.md`, `references/scoring-system.md`

**Active paid partners:** none confirmed. The original author's sponsor list has been removed.

---

## Phase 1: Is disclosure needed?

Ask the user, in one message if anything is unknown:
1. Who is the partner, and what was given (money, product, a free or discounted treatment, a swap, prizes)?
2. Is there a written agreement or brief, and does it have approved wording?
3. Whose account will it post on (the salon's, the partner's, an influencer's, or a Collab)?

Then apply the decision table in `affiliate-compliance.md`:
- The salon's own services, Ella Baché products and head-office promotions: **no "Ad" needed**. Hand over to `ig-caption` or `ig-reel` as normal content.
- Paid, gifted, swapped or partner-funded content: **disclosure required**. Continue.

## Phase 2: Content pattern

| Pattern | Format | Best for |
|---|---|---|
| Honest experience | Reel 30 to 60 s | A partner's product or service the team genuinely uses |
| Client or influencer treatment story | Reel 30 to 60 s | Gifted treatments (written consent, disclosure) |
| Problem then solution | Carousel 5 to 8 slides | Educational angle, highest save potential |
| Local cross-promotion | Photo or Reel | Icon Footwear, local gyms, events |
| Giveaway | Photo plus Stories | Only with terms; flag Tasmanian trade promotion rules for the user |

Pick one; say why. Avoid two partner patterns in a row.

## Phase 3: Script and caption

### Reel script
```
DISCLOSURE: "Ad" or "Gifted" on screen in the first 3 seconds
HOOK (0 to 3 s): about the viewer's skin or problem, not the brand
PROBLEM (3 to 10 s): a real, relatable concern
BRIDGE (10 to 15 s): what the therapist or client tried
PARTNER (15 to 40 s): honest, specific experience; no superlatives
PROOF (40 to 50 s): what they noticed, in their words; "results vary"
CTA (50 to 60 s): save, send, or book; code or link only if the partner provided it
```

### Caption
```
Ad | In partnership with [Partner]      (or: Gifted: [Name] received a complimentary [treatment])

[Hook line, about the viewer]

[Context: why this matters, honestly]

[What it is and what was experienced; facts from the skin-care-expert skill]

[Any limitation or "not for everyone" note]

[Code or link if provided]

[One CTA]

[3 to 5 hashtags]
```

**Mandatory:** the disclosure is in the first line, before "...more". Remind the user to switch on Instagram's Paid Partnership label.

## Phase 4: Compliance check

- [ ] Disclosure in the first line of the caption, and on screen (Reel) or on every relevant Story slide
- [ ] Paid Partnership label noted
- [ ] No therapeutic claims (cure, treat a condition, clear, heal, fix, guaranteed); cosmetic wording only
- [ ] SPF claims match the label; SHR/IPL described accurately with consultation and patch test
- [ ] No invented prices, results or reviews
- [ ] Written consent for any client, influencer or staff member shown or named; before/after photos also need head office approval
- [ ] Testimonials say if anything was given in return
- [ ] Partner-approved wording followed; no competitor named
- [ ] Giveaway terms linked and flagged for the user to check

Any failure: revise before going on.

## Phase 5: Scheduling check

1. Never two paid or partner posts on consecutive days (G5).
2. At most one paid or partner post in every five feed posts.
3. Same partner at most once a fortnight.
4. Post at the account's best times (8 pm Mon, Wed or Sat), unless the agreement sets a date.

Suggest another date if any rule is broken. Scheduling itself needs the user's approval (see `ig-calendar`).

## Phase 6: Scoring

| Criterion | Weight | Score (1 to 10) |
|---|---|---|
| Hook strength (not salesy) | 20% | |
| Natural partner integration | 25% | |
| Value for people who won't buy | 15% | |
| Legal compliance | 20% | |
| CTA | 10% | |
| Authenticity and brand voice | 10% | |

Minimum to deliver: 7.5. Below that, fix the weakest criteria first.

## Phase 7: Delivery

```
## Partner Content Brief

**Partner:** [name]   **What was given:** [money / product / treatment / swap]
**Format:** [Reel / Carousel / Story / Photo]   **Pattern:** [pattern]
**Score:** [X.X / 10]
**Disclosure:** [exact first line]   **Paid Partnership label:** [yes]

### Compliance
- Disclosure: OK
- Claims: OK
- Consent: [confirmed / needed from ...]
- Scheduling: OK, suggested [DD/MM/YYYY, time]

### Script / slides
[...]

### Caption
[full caption, disclosure first]

### Production notes
- On-screen disclosure in the first 3 seconds
- [filming and consent notes]
```
