# content-engine (Ella Baché Hobart edition)

Content engine for Ella Baché Hobart across every channel (Instagram, Facebook, TikTok, YouTube, LinkedIn, email, SMS, the Skin Journal blog and Google Business Profile). Replaces the earlier `ig-engine` plugin. Adapted from [claude-ig](https://github.com/nicojunk/claude-ig) by NicoJunk (MIT licence).

## What changed from the original

- **Language and dates:** Australian English, Hobart posting times, DD/MM/YYYY, southern-hemisphere seasons, Australian retail calendar (back to school, Valentine's, Mother's Day, EOFY, Father's Day in September, formal season, Melbourne Cup, Black Friday, Christmas, Boxing Day).
- **Brand:** every command loads the Ella Baché Hobart brand profile (`skills/content/references/ella-bache-hobart.md`), the `skin-care-expert` skill and the `ella-bache-brand-voice` skill (the one brand voice). No invented prices, stock, features or reviews.
- **Examples:** hooks, caption templates, Story ideas and comment replies rewritten around the salon's services. The original author's engagement numbers are marked as a rough guide; the salon's own baseline (26/10/2026 audit) is in `account-baseline.md`.
- **Disclosure:** Australian rules (Ad Standards code, ACCC guidance, Australian Consumer Law, TGA limits on cosmetic claims). The original sponsor list is removed.
- **Live data:** Metricool (brand 7970288) for analysis, audits and calendars; Meta connector for media and boosts. Scheduling only after approval, sent to Metricool for review first.
- **Competitor research:** Metricool competitor data, Meta Ad Library and web search (replaces the missing `ig-research` skill).
- **Removed:** German ManyChat funnels, Make.com/Supabase comment automation, the `.env` token flow as the default.

- **Version 4.0.0 (27/11/2026):** renamed from ig-engine to content-engine; leftover German and fitness examples replaced with Australian English salon examples (including the scoring script, which was only recognising German hooks and CTAs); the repurpose skill now starts from any channel, covers Facebook, Google Business Profile and SMS, and handles single-channel posts.

- **Version 4.1.0 (27/11/2026):** full Facebook skill set (13 `fb-*` skills, 9 Facebook reference files, `scripts/score_facebook.py`), researched from Meta's Transparency Center, Facebook and Meta Business Help Centres, Meta for Creators and Meta for Developers, read in full on 27/11/2026 (sources and dates in `skills/content/references/fb-sources.md`), plus the Page's real Metricool data. Leftover German found in the Reel and caption skills removed; emoji rules aligned with Rory's no-emoji rule; Hallee's name corrected.
- **Version 4.2.0 (27/11/2026):** full TikTok skill set (12 `tt-*` skills, 10 TikTok reference files, `scripts/score_tiktok.py`) and full LinkedIn skill set (13 `li-*` skills, 10 LinkedIn reference files, `scripts/score_linkedin.py`). Researched from TikTok's recommendation-system page, Community Guidelines (25/08/2026 version), Branded Content Policy, Business Help Centre, Advertising Policies and developer docs, and from LinkedIn Help, the LinkedIn Pressroom, the Professional Community Policies and Advertising Policies, all read in full on 27/11/2026 (sources and dates in `tt-sources.md` and `li-sources.md`), plus both accounts' real Metricool data (both start from zero). The cross-channel playbook's old TikTok and LinkedIn advice was corrected: no trending songs on a business TikTok account, no "follow for part 2" tricks, no giveaways on LinkedIn, 0 to 3 LinkedIn hashtags.

- **Version 4.3.0 (27/11/2026):** one content method across every channel. Seven method skills from Icon Footwear's content system were brought in and adapted for the salon: `backward-design-content` (brief, four Rs, one scorecard), `content-storytelling-character-arc` (who tells it, arc, audience job, ship check), F.I.B.S. Cards A to D (`fibs-offer-research`, `fibs-headline-writing`, `fibs-story-telling`, `fibs-offer-crafting`) and `online-objection-handling`. New `content-method.md` is the one map (order, how much each piece needs, one owner per topic, which rules win); new `method-settings-ella-bache.md` holds the salon's settings and the places where the method gives way to claims rules, platform rules and Rory's rules. Every channel skill now points to the method. Icon's worked examples are kept only as a labelled standard; the salon and Icon versions now change separately.

- **Version 4.3.1 (28/11/2026):** the Brand Voice plugin is no longer used. Every skill now loads the salon's own `ella-bache-brand-voice` skill, and `ella-bache-hobart.md` Section 3 keeps only the social-media rules on top of it (no emoji, no exclamation marks). New `canva-design` skill (the Design step of the method): approved words into Canva designs with the Ella Bache brand kit, the salon's own photos, each channel's sizes and safe zones, checked and exported for Rory to pick; drafts only. Built from the Canva connector's tool descriptions and the Small Business plugin's Canva workflow. AI search visibility moved into the `ella-bache-hobart-seo` skill (a separate skill update).
- **Version 4.4.0 (28/11/2026):** first real salon run of the content method, on Our Signature Experience. Each method skill (backward design, the story lens, objection handling and F.I.B.S. Cards A to D) now has a `references/worked-example-ella-bache.md` built from live Search Console, GA4 and Metricool data and Hobart competitor and review research. These are now the standard to match (drafts until Rory's yes; Card C is a skeleton until a narrator is interviewed). The Icon Footwear examples stay beside them as older references only. Nik Goodner's lens examples are kept and credited, with the salon worked example added.

- **Version 5.1.0 (04/12/2026):** Plan first, words second, for every campaign including one-post ones; no combined tick. The plan page carries SKETCH words and a wireframe, a Notes and answers box and [TO CONFIRM] on unconfirmed facts; before final words, every comment, the notes box and edits are re-read, answered and resolved (new step 9a). `check_method.py` now blocks `with the words`; new test t11. New text uses "the approver", not a name. Feedback: https://app.notion.com/42876ddcbf5981c3a77bea88e1c65bd9
- **Version 5.0.0 (30/11/2026):** A campaign can be one post (one yes on the campaign and the words together). the method can no longer be skipped, and content is a spoke of the business, not a step after growth strategy. Content reads only the hub (`ella-bache-business`, the rules, Rory's Decisions) and its own material; never the Growth System or another spoke's reports (`content-method.md` Section 0). Every piece is routed by three questions (operational? which approved campaign? which audience job?), with the audience job, not the length, deciding the cards; every offer is Conversion; quick mode is gone; old drafts are Card A research, never the starting text. Campaign layer (brief, lens, Card A, objections, Cards B to D, content map) gets Rory's yes before any piece. New `piece-record.md` and `scripts/check_method.py`; every scoring script has gate 0 (G0, FG0, TG0, LG0) and refuses to score a draft without a passing record (`--audit` for published posts only). Every channel, calendar, strategy, comment and design skill has a Step 0; calendars place pieces from approved campaigns instead of generic pillar percentages. Notion home: page Content (spoke) with Research Library, Campaigns, Pieces and Channel versions (`method-settings-ella-bache.md` Section 11). Way back: version 4.4.0 is kept whole in the ella-bache-brain branch `backout/snapshot-2026-11-30` and as a zip.

## Commands

Method: `/content campaign`, `/content piece`, `/content brief`, `/content design` (Canva), `/content lens`, `/content research` (Card A), `/content headline` (Card B), `/content story-card` (Card C), `/content offer` (Card D), `/content objections`.


Instagram: `/content reel`, `/content hook`, `/content caption`, `/content story`, `/content carousel`, `/content analyze`, `/content audit`, `/content competitor`, `/content calendar`, `/content strategy`, `/content affiliate`, `/content comment`, `/content repurpose`.

Facebook: `fb-post`, `fb-reel`, `fb-hook`, `fb-story`, `fb-event`, `fb-analyze`, `fb-audit`, `fb-competitor`, `fb-calendar`, `fb-strategy`, `fb-partner`, `fb-comment`, `fb-page`.

TikTok: `tt-video`, `tt-hook`, `tt-photo`, `tt-search`, `tt-analyze`, `tt-audit`, `tt-competitor`, `tt-calendar`, `tt-strategy`, `tt-partner`, `tt-comment`, `tt-profile`.

LinkedIn: `li-post`, `li-hook`, `li-document`, `li-video`, `li-article`, `li-analyze`, `li-audit`, `li-competitor`, `li-calendar`, `li-strategy`, `li-partner`, `li-comment`, `li-page`.

Still to come, one channel at a time after review: YouTube, email, SMS.

## To keep current

- Monthly: refresh `account-baseline.md`, `fb-account-baseline.md`, `tt-account-baseline.md` and `li-account-baseline.md` from Metricool.
- Before relying on a platform rule for money, law or a published post: re-open its source in `fb-sources.md`, `tt-sources.md` or `li-sources.md` (the platforms change these pages often).
- After 8 TikTok videos and 8 LinkedIn posts: replace the labelled test windows with real best times, and calibrate both scores against real results.
- When the team changes: update the team line in `ella-bache-hobart.md`.
- Add White Sage's correct Instagram handle once confirmed.
- After the first real Card A to C run for the salon (with Rory's yes): save it as `worked-example-ella-bache.md` beside each Icon worked example, and use it as the standard.
- When Rory confirms a narrator's chord, a target, or one of the ten salon objections: record it in `method-settings-ella-bache.md` (Sections 5, 6, 9).
