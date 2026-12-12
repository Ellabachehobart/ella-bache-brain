# Facebook Post Quality Score (0 to 100)

## Gate FG0: the method check (checked first, blocks everything)

A draft is scored only with a piece record that passes `scripts/check_method.py` (`references/piece-record.md`, `content-method.md` Section 4). `score_facebook.py --record <record>` runs the check itself and stops with FG0 BLOCKED if it fails or no record is given. Published posts reviewed in an audit are scored with `--audit`; those scores are labelled AUDIT ONLY and never used to deliver a draft.

The Facebook equivalent of `scoring-system.md`. Every Facebook deliverable (post, reel, story set, event) is scored before delivery. The categories follow what Meta publishes about Facebook ranking (`fb-ranking.md`), not Instagram's save-and-send model. Source codes refer to `fb-sources.md`.

The script `scripts/score_facebook.py` checks the parts that can be checked mechanically (bait wording, clickbait, hashtags, links, capitals, emoji, em dashes, claims words, Instagram leftovers, length). Everything else is scored by judgement against this rubric. Use both.

## 1. Categories

| Category | Points | Measures |
|---|---|---|
| First line and hook | 20 | Does the first line (or first 3 seconds of a reel) say clearly what this is and who it's for? |
| Value and originality | 25 | Useful, specific, the salon's own content, real people and local detail |
| Copy and call to action | 20 | Facebook-native text, one bait-free CTA, booking details, hashtags and links used properly |
| Format compliance | 15 | Right specs for the route (app or Metricool), text present, safe zones, consent |
| Distribution signals | 20 | Invites real conversation or a private share, no demotion triggers, timing and spacing |

### First line and hook (20)

| Sub-criterion | Points | Full marks when |
|---|---|---|
| Point stated up front | 6 | The first line says what the post is about; nothing important hidden behind "See more" |
| Who it's for | 4 | Names the person or situation ("If your skin gets tight in Hobart's wind...", "Formal this Friday?") |
| Not clickbait | 5 | No withheld point to force a click, no "You won't believe", no ALL CAPS words, no "!!!" [S7] |
| Reel: first 3 seconds | 5 | Spoken line, on-screen text and picture all make the point in 3 seconds (for photo posts: the image shows the subject clearly) |

### Value and originality (25)

| Sub-criterion | Points | Full marks when |
|---|---|---|
| One useful idea | 7 | A reader learns or decides something; facts checked with the `skin-care-expert` skill |
| Original | 6 | Filmed or photographed by the salon; not a head-office or third-party repost; no other-app watermark [S12, S13] |
| Real and local | 6 | Real client (consented) or named therapist (agreed), Hobart detail, the season |
| Specific | 6 | Concrete details: what's included, how long, which product, which step; prices only if confirmed |

### Copy and call to action (20)

| Sub-criterion | Points | Full marks when |
|---|---|---|
| Facebook-native text | 5 | Written for Facebook; no "link in bio", no pasted Instagram hashtag block; a comment keyword the approver chose is flagged, not marked down |
| One bait-free CTA | 6 | Book, call, message, RSVP, read, or an invitation to share privately; never a demand to like, comment, tag or share [S6] |
| Booking details | 4 | Phone number, or online category, when booking is the goal |
| Hashtags and links | 3 | 0 to 3 relevant hashtags; no link in the text unless it's a link post [S11, S12] |
| Clean style | 2 | No em dashes, no emoji, minimal capitals, Australian English |

### Format compliance (15)

| Sub-criterion | Points | Full marks when |
|---|---|---|
| Specs for the route | 5 | Reels 9:16, 1080 x 1920, 3 to 90 s if going through Metricool; any length only if posted in the app [S14, S15] |
| Text present | 3 | Never a bare photo or video |
| Safe zone | 3 | On-screen text inside X 70 to 1010, Y 150 to 1570 (reels and stories) |
| Consent and disclosure | 4 | Everyone shown or named has agreed; branded or gifted content uses the branded content tool and Australian disclosure [S22, S32] |

### Distribution signals (20)

| Sub-criterion | Points | Full marks when |
|---|---|---|
| Real conversation | 6 | Invites a comment that says something (an experience, a question for the therapist), or a private share to someone it helps [S1, S2] |
| No demotion triggers | 6 | No engagement bait, clickbait, unrelated or padded caption, excess hashtags, reposting [S6, S7, S11, S13] |
| Worth keeping | 4 | Practical enough to screenshot or send (checklist, steps, dates) [S2] |
| Timing and spacing | 4 | Facebook best times (`fb-account-baseline.md` Section 7); at least a few hours from the previous post; no photo dumps |

## 2. Quality gates (any failure blocks delivery, whatever the score)

| ID | Gate | Check |
|---|---|---|
| FG1 | Score present | Every deliverable has a score |
| FG2 | No em dashes | Zero U+2014 characters |
| FG3 | No engagement bait | No request to like, react, comment a word, tag or share as the point of the post [S6, S30] |
| FG4 | No claims breaches | No cure, treat (a condition), clear, heal, fix, guaranteed, "safe and effective", "laser" for the SHR/IPL; no invented prices, results or reviews (`ella-bache-hobart.md` 5) |
| FG5 | Disclosure | Paid, gifted or partner content: "Ad" or "Gifted" in the first line plus the branded content tool; cosmetic-procedure branded content age-gated 18+ [S22, S32] |
| FG6 | Consent | Clients and staff shown or named only with consent; before-and-after only with written consent and head-office approval |
| FG7 | Promotions | No entry by sharing, reposting or tagging; Meta release and non-association line in the terms [S26] |
| FG8 | No metric guessing | Numbers come from Metricool or Meta Business Suite, never estimated |
| FG9 | No emoji | The business's standing rule |
| FG10 | Not unoriginal | Not a repost of head-office or someone else's content as is [S13] |
| FG11 | Approval | Nothing scheduled, published or boosted without the approver's yes on the exact post (and budget, audience, dates for boosts) |

## 3. Bands

| Score | Band | Action |
|---|---|---|
| 90 to 100 | A | Ready |
| 80 to 89 | B | Minor polish, note it |
| 60 to 79 | C | Fix the weak categories before delivery; give exact fixes |
| 40 to 59 | D | Rewrite |
| Under 40 | F | Start again from the first line |

Deliver only at 80 or above, unless the owner asks to see a draft as it stands.

## 4. Output format

```
Facebook Post Quality Score: __/100  [Band _]
First line and hook       __/20
Value and originality     __/25
Copy and call to action   __/20
Format compliance         __/15
Distribution signals      __/20
Gates: FG1 _ FG2 _ FG3 _ FG4 _ FG5 _ FG6 _ FG7 _ FG8 _ FG9 _ FG10 _ FG11 _
Script check (score_facebook.py): [pass / issues listed]
Fixes: 1. ... 2. ... 3. ...
```

## 5. Calibration against the salon's own posts (27/11/2026, D1)

| Real post | Likely score | Why |
|---|---|---|
| Mikayla formal makeup by Tiana, packages from $195 (reach 489, 33 reactions) | About 80 | Real result, named therapist, clear package and price, contact line; let down by emoji and no first-line point |
| Photo with no text (several, reach 4 to 95) | Under 30 | No text, no point, no CTA |
| "Spots?... we have just the thing- Laser !" (reach 201) | Blocked by FG4 | Calls the SHR/IPL a laser; promises treatment of melasma; "safe, effective" |
