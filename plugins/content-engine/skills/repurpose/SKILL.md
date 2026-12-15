---
name: repurpose
description: "Move one idea between Ella Baché Hobart's channels from any starting point (Instagram, Facebook, TikTok, YouTube, LinkedIn, email, the Skin Journal blog, an offer or an event), or write for a single channel outside Instagram. Builds a core message brief, checks claims once, picks the right channels and timing, and writes a native version for each, handing Instagram, Facebook, TikTok and LinkedIn versions to their own skill sets and writing YouTube Shorts, email, SMS, blog and Google Business Profile versions itself. Use for \"repurpose\", \"cross-post\", \"turn this into\", \"LinkedIn first\", \"TikTok only\", \"newsletter\", \"SMS\", \"text message\"."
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

1. Read `references/ella-bache-hobart.md` (brand voice, services, team, claims and disclosure rules, Australian calendar, approval rules).
2. Load the `skin-care-expert` skill (Skill tool) for every skin, ingredient, Ella Baché product or treatment fact.
3. Load the `ella-bache-brand-voice` skill (Skill tool) and apply it: it is the salon's brand voice. Section 3 of `ella-bache-hobart.md` adds the social-media rules that sit on top of it (no emoji, no exclamation marks).
4. Never invent prices, stock, product features, results or reviews: write `[TO CONFIRM]`.
5. Australian English, DD/MM/YYYY dates, Hobart times, southern-hemisphere seasons, no em dashes, no emoji in social posts or SMS.
6. **Content method:** Step 0 above (routing, piece record, method check). It runs before this list.
7. **Design:** once the approver approves the words, the image, slides, cover or document is made with `canva-design` (Ella Bache brand kit, the salon's own photos, this channel's sizes and safe zones). This skill writes the on-image text; `canva-design` never changes it.

# Repurpose: one idea, any starting point

**Main reference:** `references/repurpose-playbook.md` (core message brief, what can feed what, starting-point scenarios A to F, channel rules, checklist). Also `references/format-specs.md` for Instagram formats and `references/content-rules.md` for the voice baseline.

## Phase 1: Find the starting point

Work out what the user is starting from:
- An existing post (any channel): get the link, ID or text, and note format, length, hook, CTA, assets (video, photos, text only) and performance if available.
- A new idea: note the topic, audience and whether video exists or can be filmed.
- An offer or event: confirm price, dates, inclusions and terms first.

Then match it to a scenario in the playbook: A Instagram first, B LinkedIn first, C TikTok only, D blog first, E offer first, F single channel.

## Phase 2: Core message brief and claims check

Fill in the core message brief from the playbook. Run the claims check on it once with the `skin-care-expert` skill. If the starting post itself breaks a claims rule, say so and fix the brief before writing any versions.

## Phase 3: Choose the channels

Use the "what can feed what" table and the scenario steps. Key rules:
- No video means no TikTok or YouTube version. Offer a short filming brief instead.
- LinkedIn needs a business angle. A skin tip on its own isn't a LinkedIn post.
- SMS is only for offers, reminders and events, to opted-in clients.
- Trend content and time-sensitive notices stay single channel.
- Single channel is a valid answer. Say so plainly and mark the brief "single channel: X".

Show the user the channel plan (channels, timing from the first post, and anything skipped with the reason) before writing every version, unless they already named the channels.

## Phase 4: Write each version

Write each channel version natively from the brief, using that channel's rules in the playbook:
- **Instagram:** hand off to the right `ig-*` sub-skill (reel, caption, carousel, story) so it gets the full score out of 100.
- **Skin Journal blog:** use `ella-bache-hobart-seo` for keywords and structure and `content-marketing-writer` for the writing.
- **Google Business Profile:** this skill writes the post (content owns Google posts, owner's decision 30/11/2026); rules in `repurpose-playbook.md`, Google Business Profile. A post suggested by `ella-bache-local-seo` arrives here only after the approver's yes.
- **Facebook:** hand off to the Facebook skills (`fb-post`, `fb-reel`, `fb-story`, `fb-event`; `fb-partner` for anything paid, gifted or a giveaway) so it gets Facebook's own rules and the Facebook Post Quality Score.
- **TikTok:** hand off to the TikTok skills (`tt-video`, `tt-photo`, `tt-hook`; `tt-partner` for anything paid, gifted or a giveaway) so it gets TikTok's own rules and the TikTok Video Quality Score.
- **LinkedIn:** hand off to the LinkedIn skills (`li-post`, `li-document`, `li-video`, `li-article`; `li-partner` for partners and endorsements) so it gets LinkedIn's own rules and the LinkedIn Post Quality Score. Ask the owner for the real detail each LinkedIn version needs.
- **YouTube Shorts, email, SMS:** write here, using the playbook rules (their own skill sets are still to come).

## Phase 5: Check

Instagram, Facebook, TikTok and LinkedIn versions carry their own channel score and script check. Run the "Checklist for channels other than Instagram" from the playbook on every YouTube, email, SMS, blog and Google profile version. Fix anything that fails before delivery.

## Phase 6: Deliver as drafts

```
## Cross-Channel Plan

**Core message:** [one sentence]
**Starting channel:** [channel]   **Scenario:** [A to F]
**Claims checked:** [yes, date]

| Channel | Format | Post date | Status |
|---|---|---|---|
| [channel] | [format] | [DD/MM/YYYY] | Draft for approval |
| [skipped channel] | n/a | n/a | Skipped: [reason] |

---

### [Channel] version
**Format:** [specs]
**Hook / subject / title:** "[text]"
**Body:** "[full text]"
**CTA:** "[text]"
**Hashtags:** [list or none]
**Post date:** [DD/MM/YYYY, offset from the first post]
**Notes:** [crop, watermark, filming brief, link, opt-out line]

[Repeat for each channel]

### Production checklist
- [ ] Video re-cut per channel, no watermarks
- [ ] Every version approved by the user
- [ ] Scheduled in Metricool for review (social), or handed to the user to send (email, SMS from the management app)
```

Nothing is scheduled, sent or published until the user approves that exact version. Social posts go to Metricool for review first (`createScheduledPostForReview`). Email and SMS are drafts for the user to send.
