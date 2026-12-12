# TikTok Video Quality Score (0 to 100)

## Gate TG0: the method check (checked first, blocks everything)

A draft is scored only with a piece record that passes `scripts/check_method.py` (`references/piece-record.md`, `content-method.md` Section 4). `score_tiktok.py --record <record>` runs the check itself and stops with TG0 BLOCKED if it fails or no record is given. Published posts reviewed in an audit are scored with `--audit`; those scores are labelled AUDIT ONLY and never used to deliver a draft.

The TikTok equivalent of `scoring-system.md` (Instagram) and `fb-scoring-system.md` (Facebook). Every TikTok deliverable (video, photo post) is scored before delivery. The categories follow what TikTok publishes about For You (`tt-ranking.md`): finishing, watch time, skips, shares, follows and comments, plus TikTok's own eligibility rules. Source codes refer to `tt-sources.md`.

The script `scripts/score_tiktok.py` checks what can be checked mechanically in the caption and on-screen text (engagement tricks, claims words, "laser", fast-result promises, music and watermark notes, hashtags, length, emoji, em dashes, Instagram leftovers, disclosure note). Everything else is judged against this rubric. Use both.

## 1. Categories

| Category | Points | Measures |
|---|---|---|
| Hook (first 2 seconds) | 25 | Does a stranger know what this is, and want the rest, before they can skip? |
| Watch-through and value | 25 | Will people finish it, or rewatch? Is there one useful, specific idea? |
| Originality and sound | 15 | Filmed by the salon for TikTok, no watermark, licensed sound |
| Caption, search and call to action | 15 | Searchable first line, one TikTok-safe CTA, booking details, hashtags |
| Compliance and format | 20 | Claims, disclosure setting, filming rules, consent, specs for the route |

### Hook (25)

| Sub-criterion | Points | Full marks when |
|---|---|---|
| Point in 2 seconds | 8 | Picture, on-screen text and first spoken words all make the point by 2 s |
| Something to see at once | 6 | The result, product or therapist is on screen in the first second; no logo intro, no "Hi guys" |
| Searchable on-screen text | 6 | First on-screen text uses words a Hobart viewer would search |
| No trick | 5 | No withheld point, no false "wait for it", no ALL CAPS, no "!!!" [T2] |

### Watch-through and value (25)

| Sub-criterion | Points | Full marks when |
|---|---|---|
| One useful idea | 7 | A viewer learns or decides something; facts checked with `skin-care-expert` |
| Tight edit | 6 | No dead air or slow intro; cuts every 2 to 4 seconds or continuous action |
| Length fits the idea | 6 | As short as the idea allows; 15 to 35 s for education unless our own data says otherwise [T9] |
| Reason to finish or rewatch | 6 | Payoff at the end (price, final result, last step) or a loop |

### Originality and sound (15)

| Sub-criterion | Points | Full marks when |
|---|---|---|
| Salon's own footage | 6 | Filmed in the salon; not head-office or third-party material as is [T2] |
| No watermark or reused clip | 4 | No Instagram, CapCut template or other watermark; not a re-upload [T2] |
| Licensed sound | 5 | Original audio, or a Commercial Music Library sound; no trending chart song [T18] |

### Caption, search and call to action (15)

| Sub-criterion | Points | Full marks when |
|---|---|---|
| Searchable first line | 5 | States the topic in words people search, matching the on-screen text |
| One TikTok-safe CTA | 5 | Book, call, ask a question, send to a friend it helps; no like or follow tricks [T2]; a comment keyword the approver chose is flagged, not marked down |
| Booking details | 2 | Phone number or online category when booking is the goal |
| Hashtags and style | 3 | 3 to 5 relevant hashtags; no emoji, no em dashes; caption 2,200 characters or less [T13] |

### Compliance and format (20)

| Sub-criterion | Points | Full marks when |
|---|---|---|
| Claims | 6 | No cure, treat, heal, clear, fix, guaranteed, fast or dramatic result, "laser" [T4, S32] |
| Disclosure setting | 4 | "Your brand" on for salon promotions; "Branded content" for paid or gifted creators [T3, T6] |
| Filming rules | 5 | No intimate waxing or underwear shots, no minors in revealing clothes, no extraction gore, no microneedling promotion [T3, T5] |
| Specs for the route | 3 | 9:16, 1080 x 1920, sound on; 3 minutes or less if scheduled through Metricool [T11] |
| Consent | 2 | Everyone shown or named has agreed |

## 2. Quality gates (any failure blocks delivery, whatever the score)

| ID | Gate | Check |
|---|---|---|
| TG1 | Score present | Every deliverable has a score |
| TG2 | No em dashes | Zero U+2014 characters |
| TG3 | No engagement tricks | No like-for-like, false follow incentive, comment-a-word, or "this will go viral" [T2] |
| TG4 | No claims breaches | No cure, treat (a condition), clear, heal, fix, guaranteed, "safe and effective", "laser", fast or dramatic result promises; no invented prices, results or reviews [T4, S32] |
| TG5 | Disclosure | Salon promotion: "Your brand" setting noted; paid or gifted creator: "Branded content" plus "Ad" or "Gifted" in the caption, and the category is allowed (`tt-partners-and-promotions.md` Section 1) [T3, T6, T7] |
| TG6 | Consent | Clients and staff shown or named only with consent; before-and-after only with written consent and head-office approval |
| TG7 | Filming rules | No intimate waxing, underwear, or minors in revealing clothes; no microneedling promotion [T3, T5] |
| TG8 | Licensed sound | No General Music Library or chart song [T18] |
| TG9 | Original | No watermark from another app; not a head-office or third-party video as is [T2] |
| TG10 | No emoji | The business's standing rule |
| TG11 | No metric guessing | Numbers come from Metricool or TikTok Studio, never estimated |
| TG12 | Approval | Nothing posted, scheduled or promoted without the approver's yes on the exact video and caption |

## 3. Bands

| Score | Band | Action |
|---|---|---|
| 90 to 100 | A | Ready |
| 80 to 89 | B | Minor polish, note it |
| 60 to 79 | C | Fix the weak categories before delivery; give exact fixes |
| 40 to 59 | D | Rewrite |
| Under 40 | F | Start again from the hook |

Deliver only at 80 or above, unless the owner asks to see a draft as it stands.

## 4. Output format

```
TikTok Video Quality Score: __/100  [Band _]
Hook (first 2 seconds)              __/25
Watch-through and value             __/25
Originality and sound               __/15
Caption, search and CTA             __/15
Compliance and format               __/20
Gates: TG1 _ TG2 _ TG3 _ TG4 _ TG5 _ TG6 _ TG7 _ TG8 _ TG9 _ TG10 _ TG11 _ TG12 _
Script check (score_tiktok.py): [pass / issues listed]
Fixes: 1. ... 2. ... 3. ...
```

## 5. Calibration

The account has no videos yet (D2), so there is nothing of the salon's own to calibrate against. After the first 10 videos, add a table here: each video, its score, and its average watch time, full-video rate and For You share from Metricool. If high scores don't line up with better watch time, adjust the weights (Hook and Watch-through first) and note the change with the date.

Worked examples (illustrations, not real posts):

| Example | Likely score | Why |
|---|---|---|
| Therapist on camera: "Hobart wind and tight skin: the 3 things I'd change", 24 s, original audio, caption with phone number, "Your brand" on | About 85 | Clear hook, real person, local, one idea, safe CTA |
| Instagram Reel re-uploaded with the Instagram watermark and a chart song, caption "Glow up! Link in bio" | Blocked by TG8 and TG9 | Unlicensed music, watermark, no point, dead link |
| Brazilian wax "satisfying" clip | Blocked by TG7 | Body exposure rules [T5] |
