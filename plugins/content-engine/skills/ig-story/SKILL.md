---
name: ig-story
description: "Plan Instagram Story sequences for Ella Baché Hobart: story type, up to 5 slides with on-screen text, stickers (polls, questions, quizzes) and a CTA, in Australian English within claims rules. The account had no recorded Stories before 26/10/2026, so start simple. "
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
5. Australian English, DD/MM/YYYY dates, Hobart times, southern-hemisphere seasons, no em dashes.
6. **Content method:** Step 0 above (routing, piece record, method check). It runs before this list.
7. **Design:** once the approver approves the words, the image, slides, cover or document is made with `canva-design` (Ella Bache brand kit, the salon's own photos, this channel's sizes and safe zones). This skill writes the on-image text; `canva-design` never changes it.

# IG Story -- Plan engaging Instagram Story sequences

**Key references:**
- `references/format-specs.md` -- dimensions, duration limits, safe zones
- `references/content-rules.md` -- brand voice, banned topics, caption rules
- `references/story-strategy.md` -- story arc patterns, frequency targets, sticker usage

---

## Phase 1: Context

1. Ask the user for the story goal (one of: educate, engage, sell, entertain, build trust).
2. Confirm the topic or product to feature.
3. If a specific date or campaign is mentioned, note any calendar constraints.
4. Load all key reference files listed above before proceeding.

## Phase 2: Story Type Selection

Select **one** primary story type based on the goal:

| Goal | Story Type | Characteristics |
|------|-----------|-----------------|
| Educate | Educational | Tip sequence, "Did you know...?" opener, text-heavy slides |
| Engage | Poll / Quiz | Interactive stickers, opinion-based, low friction |
| Sell | Product Spotlight | Demo or testimonial, swipe-up / link sticker, clear CTA |
| Entertain | Behind-the-Scenes | Raw footage feel, casual voice, day-in-the-life |
| Build Trust | Social Proof | Screenshots, results, user messages (anonymized) |

Document the selected type and reasoning.

## Phase 3: Slide Sequence

Build the sequence with a **maximum of 5 slides**. Each slide must specify:

1. **Slide number** (1-5)
2. **Visual description** -- what the viewer sees (photo, video clip, graphic)
3. **Text overlay** -- large text, high contrast, max 2 lines per slide
4. **Duration** -- 5s for static, up to 15s for video
5. **Transition note** -- how it connects to the next slide

### Slide Sequence Rules
- Slide 1 is the hook. It must stop the tap-through. Use a bold statement or question.
- Middle slides deliver the payload (info, proof, entertainment).
- Final slide contains the CTA or interactive element.
- Text overlays: minimum 24pt equivalent, always within safe zone (see format-specs.md).
- High contrast required: white text on dark overlay, or dark text on light overlay.

### Example Hook Slides
- "Does your skin feel tight after you wash it?"
- "3 things our therapists never do to their own skin"
- "Watch this before you give up on your skin"

## Phase 4: Interactive Element

Every story sequence MUST include at least one interactive element. Select from:

| Element | Best For | Placement |
|---------|----------|-----------|
| Poll sticker | Quick engagement, binary opinion | Slide 2-4 |
| Question sticker | DM generation, audience research | Final slide |
| Quiz sticker | Educational content, gamification | Slide 3-4 |
| Slider sticker | Emotional reaction, rating | Any middle slide |
| Countdown sticker | Launch, event, offer deadline | Final slide |

Document:
- Which sticker type and why
- Exact text for the sticker
- Expected response pattern

## Phase 5: Quality Check

Validate the sequence against these criteria:

- [ ] Max 5 slides
- [ ] Slide 1 is a clear hook (no logo-only slides)
- [ ] Text overlays are large and high-contrast
- [ ] At least one interactive element included
- [ ] All text overlays are within safe zone dimensions
- [ ] CTA is specific and actionable (not generic "Link in Bio")
- [ ] Brand voice matches content-rules.md
- [ ] No banned topics or claims (check content-rules.md)

If any check fails, revise the affected slide before delivery.

## Phase 6: Delivery

Output format: structured brief with the following sections.

```
## Story Brief

**Type:** [story type]
**Goal:** [goal]
**Slides:** [count]
**Interactive:** [sticker type]

### Slide-by-Slide

#### Slide 1 (Hook)
- Visual: [description]
- Text Overlay: "[text]"
- Duration: [Xs]

#### Slide 2
...

### Production Notes
- [any filming tips, asset needs, or timing notes]
```

Deliver the brief as a single Markdown block. Do not create image files or design mockups.
