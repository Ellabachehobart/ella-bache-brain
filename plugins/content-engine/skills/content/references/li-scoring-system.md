# LinkedIn Post Quality Score (0 to 100)

## Gate LG0: the method check (checked first, blocks everything)

A draft is scored only with a piece record that passes `scripts/check_method.py` (`references/piece-record.md`, `content-method.md` Section 4). `score_linkedin.py --record <record>` runs the check itself and stops with LG0 BLOCKED if it fails or no record is given. Published posts reviewed in an audit are scored with `--audit`; those scores are labelled AUDIT ONLY and never used to deliver a draft.

The LinkedIn equivalent of the Instagram, Facebook and TikTok scores. Every LinkedIn deliverable (post, document, video, article, comment reply set) is scored before delivery. The categories follow what LinkedIn publishes (`li-ranking.md`): knowledge or advice, a real perspective, professional conversation, time spent reading, and no bait. Source codes refer to `li-sources.md`.

The script `scripts/score_linkedin.py` checks what can be checked mechanically (bait wording, giveaways, buzzwords, generic AI phrasing, claims words, hashtags, length and the first 140 characters, emoji, em dashes, financial figures, Instagram leftovers). The rest is judged against this rubric. Use both.

## 1. Categories

| Category | Points | Measures |
|---|---|---|
| First line | 15 | Does the first 140 characters say the point or the situation, for a named reader? |
| Real perspective | 30 | Something only the salon could say, confirmed by the owner or the person posting [L5] |
| Usefulness | 20 | Knowledge or advice a professional can use [L1] |
| Conversation and call to action | 15 | A genuine question or a plain next step; no bait [L2, L7] |
| Compliance and format | 20 | Claims, disclosure, no giveaways, tags with agreement, format specs, style |

### First line (15)

| Sub-criterion | Points | Full marks when |
|---|---|---|
| Point or situation up front | 8 | The first 140 characters make sense alone |
| Reader named or obvious | 4 | "For Hobart office managers...", "If you run a small business..." |
| No hype | 3 | No "excited to announce", no withheld point, no ALL CAPS |

### Real perspective (30)

| Sub-criterion | Points | Full marks when |
|---|---|---|
| Salon-specific detail | 12 | A real event, decision, number or quote that no other business could post |
| Confirmed | 8 | The owner (or the named person) has confirmed the detail; anything unconfirmed is `[TO CONFIRM]` |
| In the person's voice | 6 | Sounds like the owner, Katie or the salon, not a generic AI post [L5] |
| Own visuals | 4 | The salon's own photo, document or video (or text only); no stock image as the only visual |

### Usefulness (20)

| Sub-criterion | Points | Full marks when |
|---|---|---|
| One clear takeaway | 8 | A reader can act on or remember one thing |
| Specific | 6 | Concrete steps, numbers, examples |
| Right reader | 6 | Matches one reader in `li-content-rules.md` Section 1 |

### Conversation and call to action (15)

| Sub-criterion | Points | Full marks when |
|---|---|---|
| Genuine question or plain next step | 7 | A real question people can answer from experience, or how to buy, book or apply |
| No bait | 6 | No "comment to agree", like or repost requests, reaction polls, tag requests [L2, L7] |
| One CTA | 2 | Only one |

### Compliance and format (20)

| Sub-criterion | Points | Full marks when |
|---|---|---|
| Claims | 5 | No cure, treat, heal, clear, fix, guaranteed, laser; nothing against health guidance [L6, S32] |
| No giveaways and disclosure | 4 | No contest, draw or giveaway [L6, L8]; paid or gifted endorsements disclosed [L6] |
| Tags and consent | 3 | People and businesses tagged with agreement; staff and clients named with consent |
| Format | 4 | Within specs (`li-format-specs.md`); link or image, not both; captions on video |
| Style | 4 | 0 to 3 topic hashtags, no emoji, no em dashes, no buzzwords, Australian English |

## 2. Quality gates (any failure blocks delivery)

| ID | Gate | Check |
|---|---|---|
| LG1 | Score present | Every deliverable has a score |
| LG2 | No em dashes | Zero U+2014 characters |
| LG3 | No engagement bait | No comment-to-agree, like or repost requests, reaction polls, tag requests [L2, L7] |
| LG4 | No claims breaches | No cure, treat (a condition), clear, heal, fix, guaranteed, "safe and effective", "laser"; no invented numbers, results or quotes [L6, S32] |
| LG5 | No giveaways | No contest, competition, raffle, draw, sweepstakes or giveaway [L6, L8] |
| LG6 | Real perspective | At least one salon-specific detail, confirmed or marked `[TO CONFIRM]` [L5] |
| LG7 | Consent | Staff and clients named or shown only with consent; tags with agreement |
| LG8 | No emoji | The business's standing rule |
| LG9 | No financial figures | No revenue, profit, wages, cash or debt figures unless the owner asked for them at the time (the business's standing rule) |
| LG10 | No metric guessing | Numbers come from Metricool or LinkedIn analytics, never estimated |
| LG11 | Approval | Nothing posted, scheduled or boosted without the approver's yes on the exact post; posts as the owners are theirs to send |

## 3. Bands

| Score | Band | Action |
|---|---|---|
| 90 to 100 | A | Ready |
| 80 to 89 | B | Minor polish |
| 60 to 79 | C | Fix weak categories; give exact fixes |
| 40 to 59 | D | Rewrite |
| Under 40 | F | Start again from the real detail |

Deliver only at 80 or above, unless the owner asks to see a draft as it stands.

## 4. Output format

```
LinkedIn Post Quality Score: __/100  [Band _]
First line                         __/15
Real perspective                   __/30
Usefulness                         __/20
Conversation and CTA               __/15
Compliance and format              __/20
Gates: LG1 _ LG2 _ LG3 _ LG4 _ LG5 _ LG6 _ LG7 _ LG8 _ LG9 _ LG10 _ LG11 _
Script check (score_linkedin.py): [pass / issues]
Fixes: 1. ... 2. ... 3. ...
```

## 5. Calibration

The Page has no posts yet (D3). After the first 8 posts, add each post, its score and its impressions, reactions, comments and reposts from Metricool, and adjust the weights if high scores don't line up with results.

Worked examples (illustrations, not real posts):

| Example | Likely score | Why |
|---|---|---|
| The owner: "We started giving every new client a free 15-minute skin check. Here's what changed in our bookings [figures the approver confirms]." with a genuine question | About 85 | Real decision, real detail, useful to other small businesses |
| "5 tips for glowing skin this summer!" with a stock photo and 8 hashtags | Under 40 | Generic, no perspective, hype, hashtag block [L5, L19] |
| "Comment GLOW to win a facial!" | Blocked by LG5; the comment keyword alone is flagged, not blocked | A giveaway (LinkedIn bans them); the keyword is the approver's choice |
