---
name: content
description: "Content engine for Ella Baché Hobart across every channel: Instagram, Facebook, TikTok, YouTube, LinkedIn, email, SMS, the Skin Journal blog and Google Business Profile. Instagram, Facebook, TikTok and LinkedIn each have their own skill set, rules from that platform's published sources, and score out of 100. Writes posts, Reels, TikToks, hooks, captions, Stories, calendars, audits, competitor research, comment replies and partner posts, and moves one idea between channels from any starting point. One content method sits across all channels: backward design, the story lens, F.I.B.S. Cards A to D and objection handling. Loads the salon's brand voice, the skin-care-expert skill and Australian rules, and pulls live data from Metricool. Use for \"content\", \"post\", \"Instagram\", \"IG\", \"Facebook\", \"TikTok\", \"YouTube\", \"LinkedIn\", \"Reel\", \"caption\", \"story\", \"newsletter\", \"repurpose\", \"cross-post\", \"content calendar\", \"content audit\", \"campaign\", \"content brief\", \"F.I.B.S.\", \"offer\", \"objections\"."
license: MIT
compatibility: Requires Claude Code. Python 3.12+ optional for analysis scripts.
metadata:
  author: NicoJunk
  version: "4.3.1"
allowed-tools:
- Read
- Write
- Edit
- Bash
- Grep
- Glob
- WebFetch
- WebSearch
- Agent
- Skill
---

# Content Engine: every channel, one idea

The front door for all of the salon's content. The Instagram sub-skills (`ig-*`)
handle Instagram formats: hooks, Reels, Stories, carousels, captions, partner
posts, analysis, audits, competitor research and calendars, optimised for the
2026 Instagram algorithm (watch time, sends and saves). The `repurpose` sub-skill
handles every other channel and moves one idea between channels, starting from
whichever channel the user starts on (see `references/repurpose-playbook.md`).

**The content method** sits above the channels. It starts with **topic ideation** (`topic-ideation`: human, research-found and bounced ideas on the app's Ideas page and the Notion Topic ideas list; a picked idea is what a brief starts from), then runs in three stages: (1) research and brainstorm with `backward-design-content`, `content-storytelling-character-arc`, `fibs-offer-research` (Card A), `online-objection-handling` and Cards B to D, keeping every option with codes and flags and ending in a full handover (`references/brainstorm-and-handover.md`); (2) cluster the approved options as text on the management app's Clusters page with `content-cluster-board`; (3) produce pieces from the approved clusters with the channel skill, check, approve, and measure on one four-R scorecard. `references/content-method.md` is the map (order, how much each piece needs, who owns what); `references/method-settings-ella-bache.md` holds the salon's settings for the method skills.

Set up for Ella Baché Hobart (@ellabachehobart). Every task loads the salon's brand voice,
the `skin-care-expert` skill and Australian rules first.

## Before you start (every command)

1. Read `references/ella-bache-hobart.md` (brand voice, services, team, Australian claims and disclosure rules, calendar, approval rules).
2. Load the `skin-care-expert` skill (Skill tool) for every skin, ingredient, Ella Baché product or treatment fact.
3. Load the `ella-bache-brand-voice` skill (Skill tool) and apply it: it is the salon's brand voice. Section 3 of `ella-bache-hobart.md` adds the social-media rules that sit on top of it (no emoji, no exclamation marks).
4. Never invent prices, stock, product features, results or reviews: write `[TO CONFIRM]`.
5. Australian English, DD/MM/YYYY, Hobart times, southern-hemisphere seasons, no em dashes.
6. Live numbers come from Metricool; nothing is scheduled, published or boosted without the user's approval.
7. Read `references/content-method.md` for **every** piece and follow its order. Content is a spoke: it reads only the hub (`ella-bache-business`, the rules, Notion Decisions) and its own material, never the Growth System or another spoke's reports (Section 0).
8. **Route before any channel skill opens** (content-method.md Section 2): is it operational; which approved campaign is it part of; what audience job does it do. No approved campaign means build it first: stage 1 (brief, lens, Card A, objections, Cards B to D, idea map, handover, the approver's yes), then stage 2 (clusters, the approver's yes). Campaign pieces are made only from approved clusters, and an old draft or pasted idea is research for Card A, never the starting text. The one other road is a **standalone post**, the person's choice: no campaign, `campaign: STANDALONE` in the record, may start from existing text, still the hub and the approver's yes (content-method.md Section 1). Ask which the person wants; never pick standalone to save steps.
9. Every piece gets a piece record (`references/piece-record.md`) and must pass `scripts/check_method.py` before any wording; every scoring script refuses to score without it (gate 0).

## Quick Reference

| Command | What it does |
|---------|-------------|
| `/content ideas` | Topic ideation: do the queued research runs, explores and bounces, or review the Topic ideas list (`topic-ideation`) |
| `/content campaign <offer, season, series, launch, brand building, client trust or information>` | Build or open the campaign, stage 1: brief, lens, Card A, objections, Cards B to D and idea map, every option kept with codes and flags, then the full handover and the approver's yes (Approval 1) |
| `/content clusters <campaign>` | Stage 2: suggest clusters from the approved handover as Cluster records in Notion, shown on the app's Clusters page where the team changes them (`content-cluster-board`) |
| `/content piece <campaign> <piece>` | Fill the piece record from an approved campaign and run the method check, then hand to the channel skill |
| `/content brief <campaign or topic>` | Content brief and four-R targets (`backward-design-content`, full brief) |
| `/content lens <piece or series>` | Who tells it, which side, arc, shape, audience job, ship check (`content-storytelling-character-arc`) |
| `/content research <topic>` | Card A: client fears, dreams, words, questions, reviews, competitors, cast (`fibs-offer-research`) |
| `/content headline <topic>` | Card B: callout, promise, sub-headline, deck copy (`fibs-headline-writing`) |
| `/content story-card <topic>` | Card C: a true story from a real narrator (`fibs-story-telling`) |
| `/content offer <topic>` | Card D: the close, for sales pieces only (`fibs-offer-crafting`) |
| `/content objections <page or message>` | Create, Audit or Respond for booking objections (`online-objection-handling`) |
| `/content design <approved post>` | Turn approved posts into Canva designs with the Ella Bache brand kit (`canva-design`) |
| `/content reel <topic>` | Write a complete Reel (hook, script, caption, thumbnail) |
| `/content hook <topic>` | Generate and score hooks for any format |
| `/content caption <topic>` | Write an optimized caption (500+ chars, save CTA) |
| `/content story <topic>` | Plan a Story sequence (slides, stickers, polls) |
| `/content carousel <topic>` | Plan a Carousel (cover hook, slides, CTA) |
| `/content analyze [post-url]` | Analyze post performance via Instagram API |
| `/content audit` | Full content audit with parallel subagent delegation |
| `/content competitor <accounts>` | Research competitor content |
| `/content calendar [weekly\|monthly]` | Generate an editorial content calendar |
| `/content strategy` | Content strategy and positioning analysis |
| `/content affiliate <partner>` | Create compliant affiliate content |
| `/content comment` | Comment response strategy and automation |
| `/content repurpose <post or idea>` | Move one idea between channels, starting from any channel |
| `/content <channel> <topic>` | Write for one channel (youtube, email, sms, blog, google), on its own or as the start of a chain |
| `/content fb-post <topic>` | Facebook post (photo, album, text or link) with Facebook-native text |
| `/content fb-reel <topic>` | Facebook reel package (route check for Metricool's 3 to 90 s limit) |
| `/content fb-hook` / `fb-story` / `fb-event` | Facebook openers, Page stories, Facebook events |
| `/content fb-analyze` / `fb-audit` | Facebook results from Metricool; full Facebook Health Score audit |
| `/content fb-calendar` / `fb-strategy` / `fb-competitor` | Facebook planning at Facebook times; strategy; competitor research |
| `/content fb-partner` / `fb-comment` / `fb-page` | Branded content, giveaways and boosts; comments, Messenger and reviews; Page setup |
| `/content tt-video <topic>` | TikTok video: hook, timed script, commercial sound, searchable caption, disclosure setting |
| `/content tt-hook` / `tt-photo` / `tt-search` | TikTok first 2 seconds; photo posts; TikTok search phrases |
| `/content tt-analyze` / `tt-audit` | TikTok results from Metricool; TikTok Health Score (setup audit while there are under 6 videos) |
| `/content tt-calendar` / `tt-strategy` / `tt-competitor` | TikTok planning, strategy from zero, competitor and franchise-peer research |
| `/content tt-partner` / `tt-comment` / `tt-profile` | Creators, giveaways and ads under TikTok's rules; comments and DMs; account setup |
| `/content li-post <topic>` | LinkedIn post for the Page, or for the owners as themselves, with a real salon detail |
| `/content li-hook` / `li-document` / `li-video` / `li-article` | LinkedIn first lines; document (PDF) posts; video; articles and newsletters |
| `/content li-analyze` / `li-audit` | LinkedIn results from Metricool; LinkedIn Health Score (setup audit while there are under 4 posts) |
| `/content li-calendar` / `li-strategy` / `li-competitor` | LinkedIn planning, strategy, research |
| `/content li-partner` / `li-comment` / `li-page` | Partners and endorsements (no giveaways); comments and messages; Page setup |

## Orchestration Logic

### Command Routing

0. **The method gate comes first, for every command that produces wording** (posts, Reels, hooks, captions, stories, carousels, emails, SMS, pages, partner posts, repurposing): ask the three routing questions in `references/content-method.md` Section 2 before routing below. If there's no approved campaign, ask whether the person wants a campaign or a standalone post (content-method.md Section 1). A standalone post routes straight to the channel skill. For a campaign, route to `backward-design-content` to build it, then the lens, Card A, the objection skill and Cards B to D (stage 1, every option kept), and stop for the approver's yes on the handover. Then `content-cluster-board` (stage 2) and the approver's yes on the clusters. Only then route to the channel skill, which runs its own Step 0 (piece record, method check). Analysis, audits, competitor research and profile setup don't write wording and route straight through.
1. Parse the user's command to determine the sub-skill
2. If no sub-command given, ask which action they need
3. Route to the appropriate sub-skill:
   - Method: ideas / topic ideas / ideation / research tonight / explore or bounce an idea / "what should we talk about" -> `topic-ideation`; campaign / brief / season / launch / "what should we make" / "is our content working" -> `backward-design-content`; who buys / client research / buyer research -> `fibs-offer-research`; sales headline / email subject / landing page top -> `fibs-headline-writing`; client story / founder story / "our story" -> `fibs-story-telling`; offer / sales page / close -> `fibs-offer-crafting`; objections / "why isn't it booking" / FAQ / a pasted enquiry about price or trust -> `online-objection-handling`; narrator / character / series / "who should be in our content" -> `content-storytelling-character-arc`; clusters / cluster board / "group the ideas" / "suggest clusters" -> `content-cluster-board`. After a method step, carry on to the channel skill for each version.
   - Design / graphic / Canva / "make the image" / carousel slides / Reel cover, for words already approved -> `canva-design`
   - `reel` / `video` -> `ig-reel` (full Reel production)
   - `hook` / `opening` -> `ig-hook` (hook generation and scoring)
   - `caption` / `text` -> `ig-caption` (caption writing)
   - `story` / `stories` -> `ig-story` (Story sequence planning)
   - `carousel` / `slides` -> `ig-carousel` (Carousel planning)
   - `analyze` / `performance` / `insights` -> `ig-analyze` (API-driven analysis)
   - `audit` / `check` / `health` -> `ig-audit` (full content audit with subagents)
   - `competitor` / `research` / `spy` -> `ig-competitor` (competitor research)
   - `calendar` / `plan` / `schedule` -> `ig-calendar` (editorial calendar)
   - `strategy` / `positioning` -> `ig-strategy` (positioning and content mix)
   - `affiliate` / `sponsored` -> `ig-affiliate` (compliant partner content)
   - `comment` / `replies` -> `ig-comment` (comment response)
   - `repurpose` / `redistribute` / `cross-post` -> `repurpose` (move one idea between channels)
   - Facebook -> the `fb-*` skills: post / photo / album / link / text -> `fb-post`; video / reel -> `fb-reel`; first line / opener -> `fb-hook`; story -> `fb-story`; event / open day -> `fb-event`; results / insights -> `fb-analyze`; audit / health -> `fb-audit`; calendar / schedule -> `fb-calendar`; strategy -> `fb-strategy`; competitors -> `fb-competitor`; collab / gifted / giveaway / competition / boost -> `fb-partner`; comments / Messenger / reviews / recommendations -> `fb-comment`; Page setup / cover / button -> `fb-page`
   - TikTok -> the `tt-*` skills: video / script / TikTok -> `tt-video`; first 2 seconds / opener -> `tt-hook`; photo post / carousel / slideshow -> `tt-photo`; search / keywords / TikTok SEO -> `tt-search`; results -> `tt-analyze`; audit -> `tt-audit`; calendar -> `tt-calendar`; strategy / getting started -> `tt-strategy`; competitors -> `tt-competitor`; creator / gifted / giveaway / ads / Promote -> `tt-partner`; comments / DMs -> `tt-comment`; bio / profile / link / setup -> `tt-profile`
   - LinkedIn -> the `li-*` skills: post -> `li-post`; first line -> `li-hook`; document / PDF / carousel -> `li-document`; video -> `li-video`; article / newsletter -> `li-article`; results -> `li-analyze`; audit -> `li-audit`; calendar -> `li-calendar`; strategy -> `li-strategy`; competitors -> `li-competitor`; partner / endorsement / giveaway / boost / ads -> `li-partner`; comments / messages -> `li-comment`; Page setup / cover / about -> `li-page`
   - `youtube` / `email` / `newsletter` / `sms` / `text` / `blog` / `google` -> `repurpose` with that channel as the starting point (or the only channel), until each has its own skill set
   - A request that names "post" or "Reel" without a channel means Instagram (the `ig-*` skills); ask if unclear
   - Google Business Profile posts are content: `repurpose` writes them (rules in `repurpose-playbook.md`, Google Business Profile). The profile itself, reviews and review replies belong to `ella-bache-local-seo`, which may suggest a post to the owner; once they say yes, the post comes here. Website pages and SEO -> `ella-bache-hobart-seo`.

### Account Context (fixed, no detection needed)

This plugin is set up for one business across all its channels: **Ella Baché Hobart** (Instagram @ellabachehobart, plus Facebook, TikTok, YouTube, LinkedIn, email, SMS, the Skin Journal and Google Business Profile), a skin-first Ella Baché franchise salon in Hobart, Tasmania. Niche: beauty and skin care, local service business.

- Brand voice, services, team, claims and disclosure rules, Australian calendar: `references/ella-bache-hobart.md`
- Real performance numbers and targets: `references/account-baseline.md`
- Skin facts: the `skin-care-expert` skill
- Content that works here: skin education Reels, real client questions and stories, therapist intros. Content that doesn't: product-sale and gift-with-purchase posts, carousels led by an offer.

### Instagram Algorithm Priority (2026)

For Facebook, use `references/fb-ranking.md`; for TikTok, `references/tt-ranking.md`; for LinkedIn, `references/li-ranking.md`. Each platform's published systems work differently.

Every piece of content is optimized in this priority order:

| Priority | Signal | Weight | Why |
|----------|--------|--------|-----|
| 1 | Watch Time | Highest | First 3 seconds determine distribution. Completion rate is king. |
| 2 | DM-Sends per Reach | 3-5x likes | Primary signal for reaching new audiences via Explore |
| 3 | Saves | ~3x likes | Signal for lasting value, drives Explore and Suggested placement |
| 4 | Likes/Comments | Lowest | Weakest signals; comments without saves = algorithm ignores |
| 5 | Originality Score | Gate | Recycled formats tank reach; always adapt through creator's unique lens |

## Quality Gates (Instagram)

Facebook has its own gates (FG1 to FG11, `references/fb-scoring-system.md`), TikTok its own (TG1 to TG12, `references/tt-scoring-system.md`) and LinkedIn its own (LG1 to LG11, `references/li-scoring-system.md`).

Hard rules. Content that violates any gate is blocked from delivery:

| # | Gate | Threshold |
|---|------|-----------|
| G0 | Method check | NEVER score or deliver a draft without a piece record that passes `scripts/check_method.py` (`score_content.py --record`) |
| G1 | Score before delivery | NEVER deliver content without a Content Quality Score |
| G2 | Em dashes | NEVER use em dashes (U+2014) in any output |
| G3 | Paid/gifted disclosure | "Ad" or "Gifted" in the first line for paid, gifted or partner content (Australian rules); not needed for the salon's own services and Ella Baché products |
| G4 | Controversial opinions | NEVER recommend controversial opinion posts (high comments, zero saves) |
| G5 | Affiliate spacing | NEVER place 2 affiliate posts on consecutive days |
| G6 | Metrics guessing | NEVER guess account metrics; use Metricool data or state data is unavailable |
| G7 | Safe zones | NEVER place text in format-specific unsafe zones (check format-specs.md) |
| G8 | Claims and facts | NEVER promise results (cure, treat a condition, clear, heal, fix, guaranteed) or invent prices, stock, features or reviews; check skin facts with the skin-care-expert skill |
| G9 | Consent and approval | NEVER show or name clients or staff without consent; NEVER schedule, publish or boost without the user approving that exact post |

## Scoring Methodology (Instagram)

Facebook content uses the Facebook Post Quality Score (`references/fb-scoring-system.md`), TikTok the TikTok Video Quality Score (`references/tt-scoring-system.md`), LinkedIn the LinkedIn Post Quality Score (`references/li-scoring-system.md`).

### Content Quality Score (0-100)

5-category weighted scoring from `references/scoring-system.md`:

| Category | Weight | What it measures |
|----------|--------|-----------------|
| Hook Strength | 25 pts | Curiosity gap, pattern interrupt, identity trigger, first 3s clarity |
| Content Quality | 25 pts | Value density, structure, problem-solution flow, voice authenticity |
| Caption & CTA | 20 pts | Length (500+ chars), save/DM CTA, hook variation opener, hashtag quality |
| Format Compliance | 15 pts | Correct specs, safe zones, thumbnail, duration targets |
| Algorithm Signals | 15 pts | Save/DM optimization, originality, non-controversial, watch time design |

### Scoring Bands

| Score | Grade | Rating | Action |
|-------|-------|--------|--------|
| 90-100 | A | Publish | Ready to post, flagship content |
| 80-89 | B | Strong | Minor polish, ready for publication |
| 60-79 | C | OK | Targeted improvements needed (must include fix instructions) |
| 40-59 | D | Below Standard | Significant rework required |
| < 40 | F | Reject | Fundamental issues, start over |

Content scoring below 80 MUST include specific revision instructions per
deficient category. Do not just deliver the score.

### Priority Levels (for audit findings)

- **Critical**: Content violates a Quality Gate (fix immediately)
- **High**: Score < 60, significant performance drag (fix before posting)
- **Medium**: Score 60-79, optimization opportunity (improve within week)
- **Low**: Minor polish, best practice (backlog)

## Reference Files

Load `references/ella-bache-hobart.md` first for every task; load the others on demand. NEVER load all references at startup.

**Path resolution:** All references at `${CLAUDE_PLUGIN_ROOT}/skills/content/references/`.
Sub-skills referencing `references/*.md` resolve to this path.

| Reference | Content | Used by |
|-----------|---------|---------|
| `references/ella-bache-hobart.md` | Brand voice, services, team, Australian claims and disclosure rules, calendar, approval rules | ALL sub-skills (load first) |
| `references/content-method.md` | The one map of the content method: where content sits (a spoke), the order, routing, who owns each topic, the gates, which rules win |
| `references/piece-record.md` | The piece record every piece fills before wording; read by `scripts/check_method.py` and gate 0 of every score | All content, strategy, calendar, comment and analyze skills; the method skills |
| `references/brainstorm-and-handover.md` | Stage 1: keep every option, codes, rules as flags, the full handover | backward-design-content, content-storytelling-character-arc, fibs-*, online-objection-handling, content-cluster-board |
| `references/method-settings-ella-bache.md` | Salon settings for the seven method skills: tools, path translation, targets, characters, levers, where the method gives way, the ten salon objections | backward-design-content, content-storytelling-character-arc, fibs-*, online-objection-handling |
| `references/algorithm-2026.md` | Algorithm signals, ranking factors, distribution mechanics | All sub-skills |
| `references/format-specs.md` | Technical specs per format (Reel, Story, Carousel, Feed) with safe zones | ig-reel, ig-story, ig-carousel |
| `references/scoring-system.md` | Full 5-category scoring rubric with sub-criteria and severity multipliers | All content sub-skills, ig-audit |
| `references/hook-library.md` | 50+ hook templates in 5 categories with scoring and adaptation rules | ig-hook, ig-reel, ig-carousel |
| `references/content-rules.md` | Caption structure, CTA hierarchy, hashtag strategy, voice guidelines | ig-caption, ig-reel, ig-story |
| `references/account-baseline.md` | Account metrics template, API integration, KPI tracking methodology | ig-analyze, ig-strategy, ig-calendar |
| `references/affiliate-compliance.md` | Disclosure requirements, partner management, scheduling rules | ig-affiliate |
| `references/conversion-pipeline.md` | DM automation, link tracking, funnel architecture | ig-caption, ig-strategy |
| `references/competitor-framework.md` | Competitor monitoring methodology, benchmarks, trend detection | ig-competitor |
| `references/story-strategy.md` | Story types, slide sequences, interactive elements, retention rules | ig-story |
| `references/comment-responder.md` | Comment strategy, response categories, automation patterns | ig-comment |
| `references/repurpose-playbook.md` | Core message brief, rules per channel, starting-point scenarios, timing, single-channel content | repurpose, ig-calendar, fb-calendar, tt-calendar, li-calendar |
| `references/fb-sources.md` | Every Facebook source with URL and date read, source codes [S1] to [S32], known gaps | All fb-* skills |
| `references/fb-ranking.md` | How Facebook decides what people see (Feed, recommendations, Reels, Stories), demotions, boosts | All fb-* skills |
| `references/fb-format-specs.md` | Facebook sizes and specs: reels (app vs Metricool), stories, photos, links, events, Page images | fb-reel, fb-post, fb-story, fb-event, fb-page |
| `references/fb-content-rules.md` | Facebook post text, safe vs bait CTAs, links, originality, claims found on the Page, templates | fb-post, fb-reel, fb-hook, fb-story |
| `references/fb-scoring-system.md` | Facebook Post Quality Score (100) and Facebook quality gates FG1 to FG11 | All content fb-* skills |
| `references/fb-account-baseline.md` | The Page's real numbers (Metricool, 27/11/2026), field IDs, best times, targets | fb-analyze, fb-audit, fb-strategy, fb-calendar |
| `references/fb-community-and-messaging.md` | Comments, moderation, Messenger, reviews and recommendations | fb-comment, fb-page |
| `references/fb-partners-promotions-boosts.md` | Branded content, giveaways (Meta and Tasmania), boosts | fb-partner, fb-event, fb-calendar |
| `references/fb-page-and-conversion.md` | Page checklist, paths to a booking, UTMs, groups | fb-page, fb-audit |
| `references/fb-audit-briefs.md` | Six audit dimensions and Facebook Health Score weights | fb-audit |
| `references/tt-sources.md` | Every TikTok source with URL and date, codes [T1] to [T20], known gaps | All tt-* skills |
| `references/tt-ranking.md` | How For You works, what isn't recommended, account-level risk, search, the business-account music rule | All tt-* skills |
| `references/tt-format-specs.md` | TikTok sizes and limits: app vs Metricool route, video, safe zone, photo posts, profile | tt-video, tt-photo, tt-profile |
| `references/tt-content-rules.md` | Video structure, on-screen text, caption, safe CTAs, originality, filming rules, claims, disclosure, templates | tt-video, tt-hook, tt-photo, tt-comment |
| `references/tt-scoring-system.md` | TikTok Video Quality Score (100) and gates TG1 to TG12 | All content tt-* skills |
| `references/tt-account-baseline.md` | The account's real starting point (27/11/2026), Metricool field IDs, measures, test windows, 90-day targets | tt-analyze, tt-audit, tt-strategy, tt-calendar |
| `references/tt-partners-and-promotions.md` | Branded content (prohibited categories), giveaways, Promote and Australian ad limits | tt-partner, tt-calendar |
| `references/tt-profile-and-conversion.md` | Setup checklist (Business Account, verification), booking paths, UTMs | tt-profile, tt-audit |
| `references/tt-community.md` | Comments, video replies, DMs, filters | tt-comment |
| `references/tt-audit-briefs.md` | Six audit dimensions and TikTok Health Score weights | tt-audit |
| `references/li-sources.md` | Every LinkedIn source with URL and date, codes [L1] to [L19], known gaps | All li-* skills |
| `references/li-ranking.md` | How the LinkedIn feed ranks, the 2026 changes (bait, AI slop), Page vs people, what's limited | All li-* skills |
| `references/li-format-specs.md` | LinkedIn text, image, document, video, Page image (cover 1512 x 256) and newsletter specs | li-post, li-document, li-video, li-article, li-page |
| `references/li-content-rules.md` | Readers, post structure, voice, safe CTAs, originality, claims, disclosure, never-on-LinkedIn list, templates | All content li-* skills |
| `references/li-scoring-system.md` | LinkedIn Post Quality Score (100) and gates LG1 to LG11 | All content li-* skills |
| `references/li-account-baseline.md` | The Page's starting point (27/11/2026), Metricool field IDs, 150-follower milestone, test windows, targets | li-analyze, li-audit, li-strategy, li-calendar |
| `references/li-partners-and-rules.md` | No giveaways, endorsements, employees, paid promotion | li-partner |
| `references/li-page-and-conversion.md` | Page checklist, outcome paths, UTMs | li-page, li-audit |
| `references/li-community.md` | Replies, commenting as the Page, messages, staff | li-comment |
| `references/li-audit-briefs.md` | Six audit dimensions and LinkedIn Health Score weights | li-audit |

## Sub-Skills

This skill orchestrates 9 method skills, 13 Instagram sub-skills, 13 Facebook sub-skills, 12 TikTok sub-skills, 13 LinkedIn sub-skills and the cross-channel `repurpose` skill.

**Method skills** (adapted from Icon Footwear's content system; the salon's versions now stand alone):

| # | Skill | Purpose |
|---|-------|---------|
| M1 | `backward-design-content` | Content brief, four-R baselines and targets, idea map, the one scorecard |
| M2 | `content-storytelling-character-arc` | Who tells it, which side, arc, story shape, audience job, ship check |
| M3 | `fibs-offer-research` | Card A: client research sheet, cast file, empathy map |
| M4 | `fibs-headline-writing` | Card B: callout, promise, sub-headline, deck copy |
| M5 | `fibs-story-telling` | Card C: a true story, and the 7-beat spine for short video |
| M6 | `fibs-offer-crafting` | Card D: the close, for sales pieces only |
| M7 | `online-objection-handling` | The ten booking objections: Create, Audit, Respond |
| M8 | `canva-design` | The Design step: approved words into Canva designs (brand kit, sizes, safe zones, checks), drafts only |
| M9 | `content-cluster-board` | Stage 2: suggested clusters written as Notion Cluster records, worked on by the team on the app's Clusters page, approved as the cluster list for production |

Channel sub-skills:

| # | Sub-Skill | Purpose |
|---|-----------|---------|
| 1 | `ig-reel` | Full Reel production (hook, script, caption, thumbnail) |
| 2 | `ig-hook` | Hook generation, scoring, and A/B variants |
| 3 | `ig-caption` | Caption writing with save CTA, hashtags, 500+ chars |
| 4 | `ig-story` | Story sequence planning (slides, stickers, polls) |
| 5 | `ig-carousel` | Carousel planning (cover, slides, CTA structure) |
| 6 | `ig-analyze` | Post/account performance analysis via Instagram API |
| 7 | `ig-audit` | Full content audit with parallel subagent delegation |
| 8 | `ig-competitor` | Competitor research and benchmarking |
| 9 | `ig-calendar` | Editorial calendar with content mix validation |
| 10 | `ig-strategy` | Content positioning, niche analysis, growth strategy |
| 11 | `ig-affiliate` | Compliant affiliate/sponsored content |
| 12 | `ig-comment` | Comment response strategy and automation |
| 13 | `repurpose` | Cross-channel content from any starting point, and single-channel posts for channels without their own skill set yet |

**Facebook sub-skills** (each built from Meta's own published sources, `references/fb-sources.md`):

| # | Sub-Skill | Purpose |
|---|-----------|---------|
| F1 | `fb-post` | Photo, album, text and link posts with Facebook-native text |
| F2 | `fb-reel` | Facebook reel package; Metricool route 3 to 90 s, 9:16 |
| F3 | `fb-hook` | First lines and reel openers that pass Meta's bait and clickbait rules |
| F4 | `fb-story` | Page stories (public, 24 hours) |
| F5 | `fb-event` | Facebook Page events (Facebook-only) |
| F6 | `fb-analyze` | Facebook results from Metricool |
| F7 | `fb-audit` | Facebook Health Score with six parallel reviewers |
| F8 | `fb-competitor` | Facebook competitor research |
| F9 | `fb-calendar` | Facebook calendar at Facebook best times |
| F10 | `fb-strategy` | Facebook strategy and 30/60/90-day plan |
| F11 | `fb-partner` | Branded content, giveaways (Meta and Tasmanian rules), boosts |
| F12 | `fb-comment` | Comments, Messenger, reviews and recommendations |
| F13 | `fb-page` | Page setup and the path to a booking |

Facebook content is scored with `references/fb-scoring-system.md` and checked with `scripts/score_facebook.py`, not the Instagram score.

**TikTok sub-skills** (built from TikTok's own published sources, `references/tt-sources.md`):

| # | Sub-Skill | Purpose |
|---|-----------|---------|
| T1 | `tt-video` | TikTok video: hook, timed script, commercial sound, caption, disclosure |
| T2 | `tt-hook` | First 2 seconds (picture, on-screen text, spoken line) |
| T3 | `tt-photo` | Photo mode posts (up to 35 photos, 90-character title) |
| T4 | `tt-search` | TikTok search phrases and how to use them |
| T5 | `tt-analyze` | TikTok results from Metricool (watch share, For You share) |
| T6 | `tt-audit` | TikTok Health Score; setup audit under 6 videos |
| T7 | `tt-competitor` | Hobart competitors and Ella Baché franchise peers on TikTok |
| T8 | `tt-calendar` | Filming batches and posting at test windows |
| T9 | `tt-strategy` | Strategy from zero and 30/60/90 days |
| T10 | `tt-partner` | Creators (prohibited categories), giveaways, Promote and ad limits |
| T11 | `tt-comment` | Comments, video replies, DMs |
| T12 | `tt-profile` | Business Account, verification, bio, link and booking path |

TikTok content is scored with `references/tt-scoring-system.md` and checked with `scripts/score_tiktok.py`.

**LinkedIn sub-skills** (built from LinkedIn's own published sources, `references/li-sources.md`):

| # | Sub-Skill | Purpose |
|---|-----------|---------|
| L1 | `li-post` | Text and image posts for the Page, the owners |
| L2 | `li-hook` | First 140 characters |
| L3 | `li-document` | Document (PDF) posts |
| L4 | `li-video` | LinkedIn video |
| L5 | `li-article` | Articles and newsletters |
| L6 | `li-analyze` | LinkedIn results from Metricool |
| L7 | `li-audit` | LinkedIn Health Score; setup audit under 4 posts |
| L8 | `li-competitor` | LinkedIn research |
| L9 | `li-calendar` | Weekly rhythm, who posts, real details to collect |
| L10 | `li-strategy` | Strategy and 30/60/90 days |
| L11 | `li-partner` | Partners, endorsements, no giveaways, paid |
| L12 | `li-comment` | Replies, commenting as the Page, messages |
| L13 | `li-page` | Page setup and the path to an outcome |

LinkedIn content is scored with `references/li-scoring-system.md` and checked with `scripts/score_linkedin.py`.

## Agents (Instagram audit)

`fb-audit`, `tt-audit` and `li-audit` use general-purpose agents with the briefs in `references/fb-audit-briefs.md`, `references/tt-audit-briefs.md` and `references/li-audit-briefs.md`.

For parallel analysis during `/content audit`:

| Agent | Role | Tools |
|-------|------|-------|
| `ig-content` | Content quality assessment across recent posts | Read, Grep, Glob |
| `ig-engagement` | Engagement pattern analysis (saves, shares, DMs) | Read, Bash |
| `ig-creative` | Visual and format compliance check | Read, Grep |
| `ig-growth` | Follower growth, reach trends, posting frequency | Read, Bash |
| `ig-competitor` | Competitor benchmarking and gap analysis | Read, WebSearch, WebFetch |
| `ig-compliance` | Affiliate disclosure, safe zones, Quality Gate checks | Read, Grep, Glob |

### Agent Details

**ig-content**: Spawned as subagent during `/content audit`. Reads recent posts,
scores each against the 5-category rubric, identifies patterns in top/bottom
performers. Outputs: per-post scores, category averages, content mix analysis.

**ig-engagement**: Analyzes engagement metrics from API data. Calculates save
rates, DM-send rates, completion rates. Identifies which hook categories and
content types drive the highest engagement. Outputs: engagement heatmap,
best/worst performers by signal type.

**ig-creative**: Checks format compliance across recent posts. Validates safe
zones, duration targets, thumbnail quality. Flags posts violating format-specs.md.
Outputs: compliance checklist, violation list, format distribution.

**ig-growth**: Tracks follower growth rate, reach trends, posting frequency
impact. Correlates posting schedule with performance. Outputs: growth metrics,
optimal posting frequency and timing.

**ig-competitor**: Compares account metrics against niche benchmarks. Identifies
content gaps (topics competitors cover that account doesn't). Spots trending
formats and hook patterns. Outputs: competitive positioning, actionable gaps.

**ig-compliance**: Checks affiliate posts for proper disclosure, validates
Quality Gate adherence across all recent content. Outputs: compliance report,
violation flags with post references.

## Execution Flow

Standard execution order for `/content reel`:

1. **Parse**: Identify topic, detect content type and niche context
2. **Load References**: format-specs.md + hook-library.md + content-rules.md
3. **Hook**: Generate 3 hook variants from different categories, score each, select best
4. **Script**: Structure body (problem -> solution -> insight) with segment timing
5. **Caption**: Write 500+ char caption with save CTA and niche hashtags
6. **Thumbnail**: Describe thumbnail concept with text overlay
7. **Score**: Apply full 5-category Content Quality Score
8. **Deliver**: Output complete package with score and revision notes

For `/content analyze`, steps 1-2 run, then API calls replace steps 3-7 with data analysis.
For `/content audit`, all 6 agents spawn in parallel, results aggregate into unified report.

## Live Data: Metricool (and the Meta connector)

All metrics come from Metricool, brand ID 7970288, Instagram `ellabachehobart`, timezone Australia/Hobart. Field IDs are listed in Section 1 of `references/account-baseline.md`.

| Need | Tool |
|---|---|
| Posts, Reels, Stories, followers, reach, audience, competitors | `getAnalyticsDataByMetrics` (`getAnalyticsAvailableMetrics` lists fields) |
| Best time to post | `getBestTimeToPostByNetwork` (instagram, Australia/Hobart, max one week) |
| Scheduled posts | `getScheduledPosts` |
| Send a post for review in Metricool | `createScheduledPostForReview` (preferred) |
| Schedule a post directly | `createScheduledPost` (only when the user says so) |
| Edit a scheduled post | `updateScheduledPost` |
| Instagram account and media list; boosting | Meta connector `ads_get_ig_accounts`, `ads_get_ig_media`, `ads_boost_ig_post` |

**Approval rules:**
- Nothing is scheduled or published until the user approves that exact post (media, caption, date, time).
- Boosting a post spends money: only on explicit approval of budget, audience and dates.

**Graceful degradation:** if Metricool or a field returns nothing, say live data is unavailable for that item, fall back to `references/account-baseline.md` clearly marked "baseline as of 26/10/2026, not live", and never fabricate metrics. Metricool follower history starts 09/10/2026; Stories are only recorded from when Metricool connected.

The original author's raw Graph API token flow (`.env` file, `analyze_post.py`) is not used here. The script remains in `scripts/` for anyone who later sets up their own Meta app tokens.

## Keeping This Plugin Current

1. **Monthly:** refresh `references/account-baseline.md` from Metricool (Section 9 of that file).
2. **When the team changes:** update the team line in `references/ella-bache-hobart.md`.
3. **When competitors are confirmed:** add White Sage's correct handle to `ella-bache-hobart.md` and to Metricool.
4. **Quarterly:** re-run `/content audit` and compare with the 26/10/2026 score of 37.

## Anti-Patterns (Never Do These)

| Anti-Pattern | Why |
|-------------|-----|
| Deliver without score | Incomplete deliverable; score is mandatory |
| Use em dashes | #1 signal of AI-generated text |
| Generic hashtags (#beauty, #skincare) | Zero distribution value, signals low effort |
| Controversial opinion posts | High comments, zero saves = algorithm ignores |
| Promise results (cure, treat, clear, fix, guaranteed) | Breaks TGA and Australian Consumer Law rules for cosmetics |
| Invent prices, stock, features or reviews | Misleading; use [TO CONFIRM] |
| Copy competitor hooks verbatim | Originality Score (2026) penalizes recycled formats |
| Guess metrics | Stale data leads to wrong decisions; use API or state uncertainty |
| Skip format-specs.md | Wrong specs = reduced reach (safe zones, duration, ratio) |
| Affiliate without disclosure | Legal violation in most jurisdictions |
| Optimize for likes over saves | Likes are the weakest algorithm signal |
| Wall-of-text captions | Line breaks mandatory for readability and retention |
| Post at the same time every day | Algorithm rewards variation within optimal windows |
