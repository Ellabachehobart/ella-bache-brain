# The piece plan: what Claude writes for the management app

When a social piece in Notion **Pieces** is at "Planned", Claude writes its plan onto the piece page and sets Status "Plan ready". The plan goes in a JSON code block captioned `piece-plan` (a readable version can sit above it). The management app reads that block: **Approve the plan** on Social posts turns it into a draft post, and the plan section on the post shows it for people to change and score.

The app keeps only the fields below and drops anything else. Text is cut at a sensible length, so keep fields short.

## The codes the piece uses

```json
"codes": [{"code": "B-H4", "type": "Headline", "words": "the exact words from the code index", "flag": false}]
```

The stage 1 codes this piece uses (its piece record's `codes_used`), each with its exact words from the campaign's code index (`brainstorm-and-handover.md` Section 4) and `flag: true` where the cluster lists it under Flags to clear. If the plan has no `codes`, the app reads them from the cluster page when the plan is approved: one line per item, `code | type | exact words`, the same format as the code index, limited to the piece's Codes used. Either way the words are copied, never reworded.

The codes appear at the top of the post's plan, and each hook, slide and thumbnail can say which code it comes **from**. That is what the method-fit check uses.

## Parts of the plan

| Field | What it holds |
|---|---|
| `kind` | `single`, `carousel`, `reel` or `story` |
| `caption` | The suggested words (Approval 2 is on the post) |
| `summary` | One or two lines on why this plan |
| `score_platform` | The platform whose hook rubric applies: `instagram`, `tiktok`, `facebook`, `linkedin` or `youtube` (Instagram's rubric). Leave out to use the first platform ticked for the post |
| `hooks` | Up to 12: `label` (A, B, C...), `text`, `category` and optional `category2` (the platform's hook types, below), `from` (the Card B code it delivers), `parts` (the rubric answers), `chosen` (one only) |
| `first_frame` | What is on screen at 0 seconds |
| `slides` | Carousels: `slide` (number), `role` (Cover, Problem or setup, Value, Payoff, Call to action, from `ig-carousel` Phase 3), `from`, `text` (on the slide), `visual`, `why` (the reason to swipe), `parts` |
| `carousel` | `parts`: the six `ig-carousel` Phase 6 criteria, 1 to 10 each (`hook`, `flow`, `value`, `cta`, `visual`, `caption`) |
| `script` | Videos: `time`, `spoken`, `on_screen`, `visual` |
| `thumb` | `text` (3 to 5 words), `visual`, `emotion`, `layout` (from `ig-reel` Phase 5), `from`, `parts` (`contrast`, `safe`: yes or no) |
| `shots` | `session`, `for` (Hook, First frame, Thumbnail, Slide 1, Line 2 and so on, or Extra footage), `shot`, `angle`, `direction`, `notes` |
| `design_brief` | `layout`, `on_screen`, `sizes`, `safe_zones`, `library`, `to_shoot`, `notes` |
| `score_parts` | The whole post's score breakdown, if there is one: `category`, `score`, `note` |
| `confirm` | What must be confirmed before posting, or "nothing" |
| `fixes` | Fixes and ideas to try |

## Hook types and rubric answers, by platform

`parts` holds Claude's answer to each judgement question, by key. The app works out the rule-based parts itself (word counts, capitals, bait and clickbait wording, the 140-character fold), so leave those out or expect them to be overridden. Using the same keys means a person opening the post sees Claude's answers in the dropdowns and the same score.

| Platform | Types (`category`) | Parts (points) | Source |
|---|---|---|---|
| Instagram (and YouTube) | Correction, Identity trigger, Bold claim, Curiosity gap, Relatable pain | `curiosity` 5, `interrupt` 5, `identity` 5, `clarity` 5, `compound` 5 (one type: 3 at most) | `ig-hook` Phase 4 |
| TikTok | Real question, Show the result, Local problem, Mistake, Behind the scenes, Person | `clear2s` 8, `see` 6, `search` 6, `notrick` 5 | `tt-hook` |
| Facebook | Plain point, Who it's for, Real question, Local and seasonal, Real person | `point` 5, `reader` 5, `local` 4 (`short` 3 and `bait` 3 are worked out) | `fb-hook` |
| LinkedIn | The reader and their situation, The decision, The number, The lesson, The question a professional asks | `clear140` 8, `reader` 4, `nohype` 3 | `li-hook` |

Slides: `parts` holds `one_idea` and `swipe` (yes or no); the word limit (8 on the cover, 15 on other slides) and the visual are worked out.

Bands follow `scoring-system.md`: 80% and over Strong, 60% OK, 40% Below standard, under 40% Weak. The carousel passes at 7.0.

## Method fit

For a post with codes, each part's score adds checks: built from a Card B line (hooks and thumbnails), keeps that code's words, uses the clients' own words from Card A (hooks, when the piece has AV or AQ codes), the flag on a flagged code dealt with (a person ticks it), and a Call to action slide taking a Card D close when the piece has one. A post with no codes, for example one uploaded and posted as it is, gets the craft score only and is marked "not from a campaign". Nothing is blocked.

If a rubric here changes, change `src/booking_agent/plan_scoring.py` in the management app (GitHub Ellabachehobart/EBHExternalBooking) in the same piece of work, so Claude and the app score alike.
