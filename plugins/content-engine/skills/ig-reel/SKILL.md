---
name: ig-reel
description: "Complete Instagram Reel production for Ella Baché Hobart: scored hook variants, timed script, Australian English caption (500+ characters, save or send CTA), thumbnail concept and full 100-point quality score. Built around what works on this account: skin education, real client questions and stories, therapist intros. Use for \"Reel\", \"video script\", \"new Reel\". "
allowed-tools:
- Read
- Write
- Edit
- Bash
- Grep
- Glob
- WebFetch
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

# IG Reel Producer -- Complete Reel Package

Creates publish-ready Instagram Reel packages: hook variants, timed script,
Australian English caption, thumbnail concept, and quality score. Every Reel is optimized
for the 2026 algorithm where watch time beats all other signals.

**Key references:**
- `references/format-specs.md` -- Technical Reel specs (9:16, 1080x1920, safe zones)
- `references/hook-library.md` -- 50+ hook templates in 5 categories with selection logic
- `references/content-rules.md` -- Caption structure, CTA hierarchy, hashtag strategy
- `references/scoring-system.md` -- 100-point rubric (5 categories, weighted)

## Account Context

Load account context from `references/account-baseline.md`. If not configured, ask the user about their niche, audience, and voice.

## Duration Targets

| Content Type | Duration | When to Use |
|-------------|----------|-------------|
| Simple tip | 7-15s | Single fact, myth bust, quick habit change |
| Technique explanation | 15-30s | Cleansing technique, what the Observ skin diagnosis shows, SPF application |
| Mini-tutorial | 30-60s | Evening routine, facial step by step, waxing prep and aftercare |

Default to 15-30s unless the topic clearly requires shorter or longer format.

## Algorithm Priority (2026)

Every decision in this skill follows this ranking:

| Priority | Signal | Why |
|----------|--------|-----|
| 1 | Watch Time | First 3 seconds decide distribution. Full-watch ratio is king. |
| 2 | DM-Sends | 3-5x the weight of likes. "Send this to your friend who..." triggers. |
| 3 | Saves | Signal for lasting value. Drives Explore placement. |
| 4 | Likes | Weakest signal. Never optimize for likes at the cost of saves or DMs. |

## Workflow

### Phase 1: Topic Understanding

1. **Clarify the topic** -- If the user provides a topic, confirm:
   - What specific angle or claim does the Reel make?
   - Who within the audience benefits most? (e.g., breakout-prone skin, women 40+ noticing pigmentation, formal-season teens with parental consent, waxing first-timers)
2. **Detect content type** -- Categorize the topic:

   | Type | Characteristics | Duration |
   |------|----------------|----------|
   | Myth Bust | Corrects a common misconception | 7-15s |
   | Quick Tip | Single actionable takeaway | 7-15s |
   | Technique | Shows how to do something properly | 15-30s |
   | Explanation | Breaks down a concept (e.g., acid mantle, skin turnover) | 15-30s |
   | Mini-Tutorial | Multi-step process with clear sequence | 30-60s |
   | Story/Transformation | Personal anecdote or client result | 15-30s |
   | Myth Correction | Corrects a common skincare myth with evidence (no attacks on other salons) | 15-30s |

3. **Set duration target** based on content type (see table above)
4. **If topic is vague**, ask the user ONE clarifying question. Do not ask multiple questions.

### Phase 2: Hook Selection

1. **Load** `references/hook-library.md`
2. **Select the best hook type** for the topic, from the five in `references/hook-library.md` (one rubric and one type list for Instagram since 14/12/2026; `ig-hook` owns them):

   | Type | Best for | Example pattern |
   |------|----------|----------------|
   | Correction | Myth busts, common mistakes | "What you've heard about X is out of date" |
   | Identity Trigger | Audience self-recognition | "If your skin feels tight after cleansing..." |
   | Bold Claim | A strong take backed by science; a therapist's experience (true facts, with her agreement) | "After 27 years as a therapist, here's what I tell clients" |
   | Curiosity Gap | Facts that surprise | "Here's what really happens when you..." |
   | Relatable Pain | Problems the audience feels daily | "Moisturising every day and still feeling dry?" |

3. **Generate 3 hook variants**, using at least 2 different types (a hook may combine two)
4. **Score each hook** with the Hook Strength rubric in `ig-hook` (5 parts, 0 to 5 each, out of 25): Curiosity gap, Pattern interrupt, Identity trigger, Clear in 3 seconds, Two types combined (one type scores 3 at most). Record the answers in the piece plan as `parts` (`references/piece-plan.md`).

5. **Select the highest-scoring hook** as primary, note alternatives
6. **Hook output format**:
   ```
   Hook A (Score: X/25) [SELECTED]
   Category: [category]
   Text: "[hook text]"
   Visual: [what the viewer sees in the first frame]

   Hook B (Score: X/25)
   ...

   Hook C (Score: X/25)
   ...
   ```

### Phase 3: Script Writing

Structure the Reel body with precise timing segments:

| Segment | Timing | Purpose | Guideline |
|---------|--------|---------|-----------|
| Hook | 0-3s | Stop the scroll | Selected hook from Phase 2. Maximum 10 words on screen. |
| Problem | 3-8s | Create tension | Name the pain or misconception the audience recognizes. |
| Solution | 8-20s | Deliver value | The core content. Be specific, not generic. Use numbers, timings, or steps. |
| Insight/Payoff | 20-30s | Reward + CTA | Surprising takeaway, reframe, or call to action. Leave viewer thinking. |

**Timing adjustments by duration target:**
- **7-15s Reels**: Compress to Hook (0-2s) + Problem/Solution combined (2-10s) + Payoff (10-15s)
- **15-30s Reels**: Use the standard 4-segment structure above
- **30-60s Reels**: Expand Solution to 8-40s with multiple steps or examples, Payoff at 40-60s

**Script rules:**
- Write in the creator's voice as defined in account-baseline.md (default: warm, direct, empowering)
- Speak to one person ("you"); the therapist talks straight to camera
- Short sentences for spoken delivery. Max 15 words per sentence.
- Include parenthetical delivery notes: (pause), (stress this word), (smile), (look to camera)
- Mark on-screen text separately from spoken text
- Every sentence must earn its seconds. Cut anything that does not add value.
- No filler phrases: "In this video I'll show you" or "Today we're talking about" are banned openers
- Science references: cite briefly ("A 2024 study found..."), never lecture-style

**Script output format:**
```
[0-3s] HOOK
Spoken: "[text]"
On-screen: "[text overlay]"
Visual: [camera angle, gesture, prop]

[3-8s] PROBLEM
Spoken: "[text]"
On-screen: "[text overlay if any]"
Visual: [description]

[8-20s] SOLUTION
Spoken: "[text]"
On-screen: "[key points as text overlays]"
Visual: [description]

[20-30s] INSIGHT/PAYOFF
Spoken: "[text]"
On-screen: "[text overlay]"
Visual: [description]
CTA visual: [save icon animation / "Send this to a friend" text]
```

### Phase 4: Caption Writing

Write an Australian English caption following these rules (see content-rules.md):

1. **Length**: 500+ characters (Instagram rewards longer captions in 2026)
2. **Opener**: Use a hook variation, NOT a repeat of the Reel hook. Different angle on the same topic.
3. **Body structure**:
   - Line 1: Hook variation (stops the scroller who reads captions)
   - Line 2-3: Expand on the Reel's core message with additional context
   - Line 4-5: Personal touch or "why I care about this" (the creator's voice, per account-baseline.md)
   - Line 6: Save CTA ("Save this for your next skincare shop") or send CTA ("Send this to a friend whose skin hates winter")
4. **CTA hierarchy** (pick the strongest fit):

   | CTA Type | When to Use | Example |
   |----------|-------------|---------|
   | Save | Evergreen tips, reference content | "Save this so you don't forget it." |
   | DM-Send | Relatable content, "tag your friend" moments | "Send this to a friend who gets it." |
   | Comment | Questions, polls, "tell me your experience" | "Tell us in the comments: what's your skin doing this week?" |
   | Link | Product launch, blog reference (rare for Reels) | "Book a skin diagnosis: (03) 6234 2379." |

5. **Hashtags**: 3-5 niche-specific hashtags at the end. NEVER use generic tags.

   **Good**: #hobartskin #skinbarrier #ellabachehobart
   **Bad**: #beauty #skincare #selfcare #instagood

6. **Formatting**: Use line breaks for readability. No wall of text.
7. **No em dashes**. Use commas, periods, or colons instead.

### Phase 5: Thumbnail Concept

Describe a thumbnail that maximizes tap-through from the Reels grid:

1. **Text overlay**: 3-5 words max, large bold font, readable at grid size
2. **Visual**: What the creator is doing/wearing, background, props
3. **Emotion**: What facial expression or body language conveys
4. **Color contrast**: Ensure text is readable against the background
5. **Safe zones**: Text within the center 80% (top/bottom 10% are cropped in grid view, per `references/format-specs.md`)

**Thumbnail output format:**
```
Thumbnail Concept:
- Text: "[3-5 word overlay]"
- Visual: [description of the frame]
- Emotion: [expression/energy]
- Layout: [where text sits, contrast notes]
```

In a piece plan for the management app, the four lines go in `thumb` as `text`, `visual`, `emotion` and `layout`, with the Card B code it shortens as `from` (`skills/content/references/piece-plan.md`).

### Phase 6: Quality Scoring

Apply the full 5-category Content Quality Score from `references/scoring-system.md`.

| Category | Weight | Sub-Criteria |
|----------|--------|-------------|
| Hook Strength | 25 pts | Curiosity gap (8), pattern interrupt (6), identity trigger (6), first-3s clarity (5) |
| Content Quality | 25 pts | Value density (8), structure/flow (6), problem-solution clarity (6), creator voice authenticity (5) |
| Caption & CTA | 20 pts | Length 500+ chars (5), save/DM CTA present (5), hook variation opener (5), hashtag quality (5) |
| Format Compliance | 15 pts | Correct specs 9:16 (4), safe zones respected (4), thumbnail concept (4), duration target met (3) |
| Algorithm Signals | 15 pts | Save/DM optimization (5), originality (4), non-controversial (3), watch time design (3) |

**Scoring process:**
1. Score each sub-criterion individually
2. Sum per category
3. Sum all categories for the total (0-100)
4. Assign rating band:

   | Score | Rating | Action |
   |-------|--------|--------|
   | 90-100 | Publish | Ready to post, flagship content |
   | 80-89 | Strong | Minor polish, ready for publication |
   | 60-79 | OK | Targeted improvements needed (list specific fixes) |
   | < 60 | Revise | Significant rework required (auto-revise before delivery) |

5. If score < 60, revise the weakest category and re-score before delivering
6. Always include 2-3 specific improvement suggestions, even for high scores

**Score output format:**
```
Content Quality Score: XX/100 [RATING]

| Category | Score | Notes |
|----------|-------|-------|
| Hook Strength | XX/25 | [brief note] |
| Content Quality | XX/25 | [brief note] |
| Caption & CTA | XX/20 | [brief note] |
| Format Compliance | XX/15 | [brief note] |
| Algorithm Signals | XX/15 | [brief note] |

Improvement suggestions:
1. [specific, actionable fix]
2. [specific, actionable fix]
3. [specific, actionable fix]
```

### Phase 7: Delivery

Output the complete Reel package in this format:

```
## Reel Package: [Topic Title]

### Content Type & Duration
- Type: [Myth Bust / Quick Tip / Technique / Explanation / Mini-Tutorial / Story / Controversial Take]
- Target duration: [Xs]

### Hook (3 Variants)
[Hook A, B, C with scores from Phase 2]

### Script
[Full timed script from Phase 3]

### Caption
[Complete caption from Phase 4]

### Thumbnail
[Thumbnail concept from Phase 5]

### Content Quality Score
[Full scored rubric from Phase 6]

### Production Notes
- Filming setup: [camera angle, lighting, location suggestions]
- Props needed: [any items visible in the script]
- Audio: [trending audio suggestion or original voiceover]
- Editing: [cut rhythm, text animation style, transition notes]

### Next Steps
- Review hook selection (alternatives available)
- Film with the timed script as teleprompter guide
- Post caption as-is or adjust personal anecdotes
- Use thumbnail concept for cover image selection
```

## Quality Gates

These are hard blockers. Content that violates any gate is NOT delivered:

| # | Gate | Rule |
|---|------|------|
| G1 | Score before delivery | NEVER deliver without a Content Quality Score |
| G2 | Em dashes | NEVER use em dashes in any output (captions, hooks, scripts, notes) |
| G3 | Safe zones | NEVER place text in format-specific unsafe zones (check format-specs.md) |
| G4 | Generic hashtags | NEVER use #beauty, #skincare, #selfcare, #instagood, or similar |
| G5 | Filler openers | NEVER start a Reel with "In this video" or "Today we're talking about" |
| G6 | Duration mismatch | NEVER write a 60s script for a topic that needs 15s (match type to duration) |
| G7 | Caption length | NEVER deliver a caption under 500 characters |

## Anti-Patterns (Never Do These)

| Anti-Pattern | Why |
|-------------|-----|
| Copy hook templates verbatim | 2026 Originality Score penalizes recycled formats |
| Optimize for likes over saves | Likes are the weakest algorithm signal |
| Sound like a corporate ad | Reels work when a real therapist talks to one person |
| Use medical claims without hedging | Legal risk; always say "can help" or "aims to", never "fixes" or "treats" |
| Skip the problem segment | Without tension, the solution has no weight |
| Wall-of-text captions | Line breaks are mandatory for readability |
| Recommend controversial opinion Reels | High comments, zero saves = algorithm ignores them |
