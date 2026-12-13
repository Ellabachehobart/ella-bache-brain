# Piece record

Every piece of content (post, Reel, story, email, SMS, page, ad copy, Google post) has one. It is filled **before** any channel wording is written, saved with the draft (as `<piece>-record.md` in the working folder), and copied onto the piece's page in the Notion **Pieces** database. `scripts/check_method.py` reads it. A channel skill writes nothing until the check says PASS.

Rules for filling it:
- One `key: value` per line, keys exactly as below (lower case, as written).
- Never leave a value blank. If something can't be found, write `NOT FOUND: <why>` or `[TO CONFIRM]: <what is needed>`. The check accepts these on the fields marked "may be NOT FOUND" and blocks them everywhere else.
- Dates as DD/MM/YYYY.
- Every value comes from the campaign, the cards or the hub. Nothing is made up here.

## The form

```
piece: <short name of the piece>
campaign: <campaign name, as in the Campaigns database> | OPERATIONAL
campaign_pieces: <how many pieces in the campaign's approved cluster list (its content map), e.g. 1>
campaign_approved_on: <DD/MM/YYYY the approver approved the campaign> | with the words (one-post campaign) | n/a (operational)
campaign_link: <Notion URL of the campaign page> | n/a (operational)
audience: <the audience from the campaign brief, from the content foundations>
audience_job: Discovery | Branding | Conversion | Obsession | Operational
narrator: <the salon | Katie | The owner | a therapist who has agreed>
channels: <e.g. Instagram, Facebook, Google Business>
card_a: <Notion URL or file of the Card A sheet> | n/a (operational)
card_a_researched_on: <DD/MM/YYYY> | n/a (operational)
objections_answered: <numbers, e.g. 8, 9, 3>
cluster: <the approved cluster this piece comes from, e.g. Cluster 2: Gift for her> | n/a (operational)
codes_used: <the stage 1 codes this piece uses, e.g. P1, O9, B-H4, B-SH1, C-S2, D-O1> | n/a (operational)
flags_cleared: <yes: how each flag on the codes used was cleared> | none (no flags on these codes) | n/a (operational)
card_b: <the Card B option used (its code), and its promise line> | n/a (operational)
card_c: <the true story used, and its narrator> | no story (<why>)
card_d: <the close: offer, proof, call to action, real terms> | n/a (not Conversion)
lens_who: <lens Q1: who tells it, which side of them>
lens_world: <lens Q2: which interest, and the gravity>
lens_arc: <lens Q3: where it sits in the season>
lens_shape: <lens Q4: the format and spine>
lens_job: <lens Q5: the audience job, matching audience_job>
lens_ship: <lens Q6: ship check and burnout flags found>
map_job: <the audience job given to this piece in the approved cluster list (the campaign's content map)> | n/a (operational)
map_objections: <the objections given to this piece in the approved cluster list> | n/a (operational)
starting_text: none
measure: <the four-R measure for this piece>
baseline: <the baseline, with source, dates and its rung: same thing before / nearest match or format usual / salon or channel usual> | no baseline: first run
```

## Clusters and flags (5.1.0)

`cluster`, `codes_used` and `flags_cleared` link the piece to the approved cluster list and the stage 1 codes. They are checked when present: `flags_cleared` must say `yes` (with how) or `none` before the piece can pass. Fill them for every piece from a campaign planned with 5.1.0 or later.

## One-post campaigns

A campaign can be one post. Then `campaign_pieces: 1` and `campaign_approved_on: with the words (one-post campaign)`: the check passes, and the approver approves the campaign and the words together. Everything else (Card A, objections, cards, lens) still runs.

## Fields that may say NOT FOUND or [TO CONFIRM]

`card_c` (when no true story is available yet), `baseline`, `narrator` only while a narrator's agreement is being asked for (then the piece can't go to the owner until it's confirmed). Every other field must hold a real value.

## Worked check

`python3 scripts/check_method.py voucher-post-record.md` prints PASS, or BLOCKED with one line per problem. Run it again after fixing. The scoring scripts run it themselves when given `--record`.

## The piece plan for the management app

Once the record passes, the plan Claude writes onto the Notion piece page for the app (hooks, slides, thumbnail, shots, the codes the piece uses and the rubric answers) follows `piece-plan.md`.
