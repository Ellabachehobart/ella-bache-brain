---
name: ig-carousel
description: "Plan Instagram carousels for Ella Baché Hobart: cover hook, slide-by-slide skin education, save-driven CTA, Australian English and claims rules. Scores the carousel before delivery. Note: carousels have been the account's weakest format (77 average reach), so lead with a strong problem-first cover. "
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

# IG Carousel -- Plan high-performing Instagram carousels

**Key references:**
- `references/format-specs.md` -- dimensions, slide count limits, text sizing
- `references/hook-library.md` -- proven hook patterns with performance data
- `references/content-rules.md` -- brand voice, banned topics, caption rules
- `references/scoring-system.md` -- engagement scoring criteria and thresholds

---

## Phase 1: Context

1. Confirm the topic and goal (educate, convert, build authority, entertain).
2. Identify the target audience segment if not obvious.
3. Load all key reference files before proceeding.
4. Check hook-library.md for the highest-performing hook category matching this topic.

## Phase 2: Cover Slide Hook

The cover slide follows the **same rules as Reel hooks**: it must stop the scroll within 1 second.

### Cover Hook Rules
- Maximum 8 words on the cover image
- Must create a curiosity gap or emotional trigger
- Use one of these proven patterns from hook-library.md:
  - **Contrarian:** "Stop [common skin habit]"
  - **Numbered list:** "5 signs your cleanser is too harsh"
  - **Before/After:** Visual transformation tease
  - **Question:** "Why does my skin feel tight after washing?"
  - **Bold claim:** "This one step changes how your moisturiser works"
- Font must be large, bold, and readable at thumbnail size
- No logo or branding on the cover (it kills curiosity)

Document the chosen hook pattern and exact cover text.

## Phase 3: Slide Structure

Follow the **Hook > Content > Reveal > CTA** arc:

| Slide | Role | Rules |
|-------|------|-------|
| 1 | Hook / Cover | Max 8 words, curiosity gap, see Phase 2 |
| 2-3 | Problem / Setup | Establish the pain point or question |
| 4-7 | Content / Value | One idea per slide, max 15 words on-slide |
| 8-9 | Reveal / Payoff | Deliver the insight or transformation |
| 10 | CTA | Save-focused or "Part 2" tease |

### Slide Content Rules
- **One idea per slide.** If you need a comma, you need a new slide.
- **Max 15 words per slide** (text overlay). Fewer is better.
- **Visual consistency:** same background style, font, and color palette across all slides.
- **Reading direction:** top-to-bottom, left-to-right. No scattered text.
- **Swipe motivation:** each slide must create a reason to see the next one.

Build out each slide with:
1. Slide number
2. Headline text (on-slide, max 15 words)
3. Supporting visual description
4. Swipe motivation note (why they will swipe to the next slide)

## Phase 4: Last Slide CTA

The final slide determines whether the post gets saved or shared. Choose one:

| CTA Type | When to Use | Example |
|----------|-------------|-------------------|
| Save CTA | Educational content | "Save this for your next skincare shop" |
| Share CTA | Relatable content | "Send this to someone who needs it" |
| Part 2 Tease | Series content | "Part 2 tomorrow. Follow so you don't miss it" |
| Comment CTA | Opinion content | "Which one sounds like your skin? Comment 1, 2 or 3" |
| DM CTA | Lead generation | "Comment ROUTINE and we'll send you our three-step routine" (approver's choice; flag it: `conversion-pipeline.md Section 6`) |

The CTA must be specific. Never use generic "Link in Bio" as the primary CTA.

## Phase 5: Caption

Write a caption that complements (not repeats) the carousel content:

- First line: hook that works even without seeing the carousel
- Body: expand on one point from the carousel, add personal perspective
- End: CTA matching the last slide
- Hashtags: 3-5 niche hashtags, no generic ones (#beauty, #skincare are banned)
- Max 300 words

## Phase 6: Scoring

Score the carousel using scoring-system.md criteria:

| Criterion | Weight | Score (1-10) |
|-----------|--------|--------------|
| Hook strength | 25% | |
| Slide flow / swipe motivation | 20% | |
| Value density | 20% | |
| CTA effectiveness | 15% | |
| Visual consistency | 10% | |
| Caption quality | 10% | |

**Minimum passing score: 7.0 weighted average.**

In a piece plan for the management app, give each slide its `role` (the Role column of Phase 3: Cover, Problem or setup, Value, Payoff, Call to action), the code it comes `from`, and its `parts` (`one_idea`, `swipe`); put the six criteria above in `carousel.parts` (`hook`, `flow`, `value`, `cta`, `visual`, `caption`). See `skills/content/references/piece-plan.md`.

If below 7.0, identify the weakest criterion and revise before delivery.

## Phase 7: Delivery

Output format:

```
## Carousel Brief

**Topic:** [topic]
**Goal:** [goal]
**Slides:** [count]
**Hook Pattern:** [pattern from hook-library.md]
**Score:** [X.X / 10]

### Slide Breakdown

#### Slide 1 (Cover)
- Text: "[cover text]"
- Visual: [description]

#### Slide 2
- Text: "[text]"
- Visual: [description]
- Swipe motivation: [why they swipe]

...

### Caption
[full caption text]

### Production Notes
- [design notes, asset needs, font/color suggestions]
```
