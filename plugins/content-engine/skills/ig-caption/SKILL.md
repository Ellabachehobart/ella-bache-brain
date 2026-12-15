---
name: ig-caption
description: "Write Instagram captions for Ella Baché Hobart in Australian English: hook-variation opener, skin-education value body, one save, send or book CTA, local hashtags, 500+ characters, within TGA and consumer-law claims rules. Scores each caption (Caption and CTA, 20 points). Use for \"caption\", \"write a post\", \"post text\". "
allowed-tools:
- Read
- Write
- Edit
- Bash
- Grep
- Glob
- WebSearch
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

# IG Caption: Optimized Instagram Captions

Writes complete, paste-ready Instagram captions. Every caption follows a proven
structure optimized for saves and DM-sends (the two highest-value algorithm
signals in 2026). Captions sound like the creator wrote them. Never robotic,
never filler.

Load account context (niche, audience, voice, language) from `references/account-baseline.md`.
If not configured, ask the user about their niche, audience, and voice.

**Key references:**
- `references/content-rules.md`: Caption structure, CTA hierarchy, hashtag strategy
- `references/scoring-system.md`: Caption & CTA sub-criteria (20pts max)
- `references/account-baseline.md`: Proven caption patterns from top-performing posts

## Workflow

### Phase 1: Context

Gather the inputs needed to write a targeted caption.

1. **Identify post type**: Reel, Carousel, Feed image, or Story highlight
2. **Identify topic**: The specific content theme (e.g., "cleanser pH", "winter dehydration", "formal season countdown")
3. **Identify visual hook**: The text overlay or visual hook used on the post itself (needed to create a thematically linked but different caption opener)
4. **If any of these are missing**, ask the user once. Do not proceed without all three.

### Phase 2: Caption Structure

Load `references/content-rules.md` and apply the proven caption structure.

1. **Read content-rules.md** for current caption structure rules, CTA hierarchy, and hashtag strategy
2. **Read account-baseline.md** to identify which caption patterns performed best on recent top posts
3. **Map the structure** for this specific post:
   - Hook variation opener (thematically linked to visual hook, never identical)
   - Value body (problem statement, insight, or actionable tip)
   - Line break separator
   - CTA (selected from hierarchy based on post type and goal)
   - Hashtag set (3-5 niche-specific)

### Phase 3: Writing

Write the complete caption in Australian English following these rules.

#### 3a. Hook Variation Opener

The first line is the most important. It determines whether the user taps "more."

- MUST be thematically linked to the visual hook on the post
- MUST NOT repeat the visual hook text verbatim
- Opens a curiosity gap, challenges a belief, or makes a bold claim
- Keep it to 1-2 sentences max
- No filler openings ("Hey lovelies", "Hi everyone" are for Stories, not Reel/Feed captions)

#### 3b. Value Body (300-400 characters)

The core of the caption. Choose ONE of these structures based on the topic:

| Structure | When to use |
|-----------|------------|
| Problem-Solution | Topic addresses a common mistake or frustration |
| Myth-Truth | Topic debunks a widespread belief |
| Insight-Action | Topic shares a lesser-known fact with a practical takeaway |
| Story-Lesson | Topic benefits from a personal anecdote or client story |

Rules:
- 300-400 characters of substance (not padding)
- Short sentences. Vary length (8-word punchy, 20-word explanatory)
- Write in the creator's voice (per account-baseline.md). No lecture tone.
- Speak to one person ("you"), warm and direct; Australian English
- CAPITALS for emphasis on single words only (NOT, NEVER, NOW), never full sentences
- No em dashes. Use comma, period, colon, or sentence restructuring instead.

#### 3c. Line Break

Insert a clear visual break (empty line) between the value body and the CTA section.

#### 3d. CTA (Call to Action)

Select the CTA based on this hierarchy. Optimize for the highest-priority action that fits the post:

| Priority | CTA Type | Template | When to use |
|----------|----------|----------|-------------|
| 1 | Save | "Save this for your next skincare shop" | Default for educational/tip content |
| 2 | DM-Send | "Send this to a friend whose skin hates winter" | Relatable/emotional content |
| 3 | Comment | "Comment [KEYWORD] and we'll send you [the tip]" | Interactive/opinion content (approver's choice; flag it: `conversion-pipeline.md Section 6`) |
| 4 | Follow | "Follow us for a skin tip every week" | Only when demonstrating ongoing value |

Rules:
- Primary CTA first (save or DM-send for most posts)
- Secondary CTA optional (combine save + DM-send if both fit naturally)
- Never stack more than 2 CTAs
- CTA must feel like a natural closing, not a demand

#### 3e. Hashtags (3-5 niche-specific)

- Place after the CTA with one empty line above
- 3-5 hashtags maximum
- NEVER use generic hashtags: #beauty, #skincare, #selfcare, #pamper, #motivation
- Use local and skin-topic hashtags relevant to Hobart clients

Good examples: #hobartskin #hobartbeauty #skinbarrier #acneproneskin #ellabachehobart
Bad examples: #beauty #skincare #selfcare #instagood #pamper

#### 3f. Length Check

- Total caption: 500+ characters minimum (including hashtags)
- If under 500 characters, expand the value body with additional detail or a second insight. Never pad with filler.

### Phase 4: Scoring

Score the caption against the Caption & CTA sub-criteria from `references/scoring-system.md`.

1. **Load scoring-system.md** and extract the Caption & CTA category (20pts max)
2. **Score each sub-criterion** individually
3. **Calculate the total** out of 20 points
4. **If score < 16/20**, revise the weakest sub-criterion before delivery
5. **Present the score breakdown** with the caption

Score presentation format:

```
Caption Score: [X]/20

- [Sub-criterion 1]: [X]/[max]: [1-line justification]
- [Sub-criterion 2]: [X]/[max]: [1-line justification]
- [Sub-criterion 3]: [X]/[max]: [1-line justification]
- [Sub-criterion 4]: [X]/[max]: [1-line justification]
```

### Phase 5: Delivery

Deliver the complete caption ready to paste into Instagram.

#### Quality Gate Checklist (verify before delivery)

| # | Check | Pass? |
|---|-------|-------|
| 1 | Hook variation opener differs from visual hook | |
| 2 | Value body is 300-400 characters | |
| 3 | Total caption is 500+ characters | |
| 4 | CTA follows the priority hierarchy | |
| 5 | 3-5 niche hashtags (no generic ones) | |
| 6 | No em dashes anywhere in the caption | |
| 7 | Correct language, address form, and creator voice (per account-baseline.md) | |
| 8 | Score is 16+/20 | |

#### Delivery Format

```
## Caption for: [Post Topic]

### Post Type: [Reel / Carousel / Feed / Story Highlight]
### Visual Hook: "[hook text from the post]"

---

[Complete caption: ready to paste]

---

### Score: [X]/20
[Score breakdown per sub-criterion]

### Hashtags included: [N]
### Character count: [N]
```

## Anti-Patterns (Never Do These)

| Anti-Pattern | Why |
|-------------|-----|
| Copy visual hook as caption opener | Redundancy kills engagement; algorithm sees duplicate text |
| Generic hashtags (#beauty, #skincare) | Zero discovery value, signals low-effort content |
| Em dashes in caption | Quality Gate G2 violation; #1 signal of AI-generated text |
| "Hey lovelies" or "Hi everyone" as Reel/Feed opener | Stories-only greeting; captions need hooks, not greetings |
| Stacking 3+ CTAs | Overwhelms the reader; max 2 (primary + secondary) |
| Caption under 500 characters | Underperforms on saves; Instagram rewards substantive captions |
| Overly formal or corporate tone | The salon sounds like a therapist who knows you, not a head-office ad |
| Delivering without score | Quality Gate G1 violation; score is mandatory for every deliverable |
