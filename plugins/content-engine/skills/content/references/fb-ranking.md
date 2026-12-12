# How Facebook Decides What People See (for Ella Baché Hobart)

The Facebook equivalent of `algorithm-2026.md`. Source codes refer to `fb-sources.md`. Lines marked **Meta** say what Meta itself publishes. Lines marked **Our reading** are this plugin's interpretation for the salon: useful, but not Meta's words. Never present an "Our reading" line to the owner as a Facebook rule.

Facebook is not Instagram. Instagram rewards saves and sends; Facebook's published systems talk about relationships (who you interact with), time spent, comments worth reading, shares (including private shares), and avoiding posts people scroll past or hide. Several Instagram habits (tag-a-friend, comment-a-keyword, long padded captions, reposting) are penalised on Facebook. A comment keyword can still be used if the approver chooses it (flag it: `conversion-pipeline.md Section 6`).

## 1. Four separate systems

| Surface | Who sees it | Meta's key points | Source |
|---|---|---|---|
| Feed (connected) | People who follow the Page | Gathers posts from friends, followed Pages and groups; a light model picks about 500; each gets a relevance score; Feed is mixed so people don't see "multiple video posts in a row" | S1 |
| Feed Recommendations (suggested) | People who don't follow the Page | Draws on "a portion of the public content"; content must meet Community Standards AND Recommendation Guidelines | S2, S8 |
| Reels | Followers and non-followers, plus reels recommended from Instagram | A light model picks "approximately 10-100" reels; predictions centre on watch time and completion | S3 |
| Stories | Followers, top of Feed | Only stories from the last 24 hours; ranked on how likely you are to interact; "balanced mix of stories from people and Pages" | S4 |

## 2. What Facebook's Feed predicts (connected content) [S1]

**Meta** lists these among the significant predictions, each with its signals:
- Whether you'll **scroll past** a post rather than engage (signals include how often you've seen that content type in the past hour and how often you quickly scroll past that author).
- Whether you'll open the list of people who reacted (signals include "Average length of comments on a post" and "how relevant the comments on a post are to the topic of the post").
- Whether you'll click a **link** to a website outside Facebook "and predicts how long the user will stay on that website".
- Whether you'll interact with a post based on your past **interactions with the author**, including in public.
- Whether you'll click "Interested" (Interested / Not interested changes the score "for a post and other posts like it").

**Our reading for the salon:**
1. Relationship drives reach. People who have reacted to, commented on or messaged the Page are more likely to see the next post. Replying to every comment and message builds this.
2. Comments that say something beat one-word replies. Ask real questions people can answer from their own experience ("What does your skin do in Hobart's wind?"), not "Like if...". A comment keyword is the approver's call (flag it: `conversion-pipeline.md Section 6`).
3. A link post is judged partly on what happens after the click. Only link to fast pages with the answer on them (the salon site's treatment page, not a thin or slow page).
4. Facebook mixes formats in each person's Feed. A steady mix of photo, reel, text and link posts suits it.

## 3. What reaches people who don't follow the Page [S2, S8]

**Meta** predictions for suggested content include: time spent looking at a post; whether you'll share; whether you'll "privately share a post on other platforms" (Messenger and WhatsApp shares are named signals); whether you'll take a screenshot (saves and views of the post are signals); and whether you'll RSVP to an event, using "An approximate distance between your location and event venue".

**Meta** won't recommend (but will still show to followers): "Unoriginal content that is largely repurposed from another source without adding material value"; "Long captions unrelated to the underlying content"; content from Pages that "Repeatedly engaged in misleading practices to build followings, such as purchasing 'likes'". For under-18s, Facebook also holds back content that "promotes or favorably depicts the use of weight loss products or services and cosmetic surgeries" [S8].

**Our reading for the salon:**
1. Content worth sending to a friend or keeping (a checklist, a "what to do before your first wax" list, a formal-week timeline) suits Facebook's share and screenshot predictions. Ask for the send in plain words ("Send this to someone with a formal coming up"), never as a condition or a tag.
2. Facebook events reach nearby people who don't follow the Page. Every real event (open day, skin diagnosis day, formal-week pop-up) should be a Facebook event with the street address.
3. Never buy likes or followers. Keep the Page name and cover photo free of anything Meta wouldn't recommend.

## 4. Reels [S3, S10]

**Meta** predictions include: how long you'll watch ("How many times the reel has been watched to completion by others", "How many times the reel has been viewed by others"); keep watching after opening full screen; watch rather than skip; watch to completion; ask to see less; hide; start a viewing session; move on to the next reel ("How long others have typically watched the reel", "The length of the reel").

**Meta** length guidance [S10]: "Shorter reels (10 to 30 seconds) drive reach and lightweight ways to engage with and grow your audience, while longer reels (30 seconds to 3 minutes; 3+ minutes) drive engagement and help build community". All Facebook videos are now reels, any length and orientation in the app [S15]; reels posted through Metricool or any scheduler must be 3 to 90 seconds, 9:16 [S14].

**Our reading:** the first seconds and a tight edit matter as much as on Instagram. Use 15 to 30 seconds for reach (education, myth-busts), 30 to 90 seconds for followers (client stories, a treatment walk-through). On the salon's own Page, its seven reels with data had a median of 787 views against a median reach of 118 for feed posts (see `fb-account-baseline.md`; views and reach are different measures, so treat this as a strong hint, not a like-for-like ratio).

## 5. Stories [S4, S17]

**Meta** predictions include: how many stories you'll watch in the Page's set; whether you'll exit ("X") or skip; whether you'll react; whether you'll "reply with text via Messenger" ("Where data privacy laws permit, how many times you've exchanged messages... with the story's author"). Page stories are public and last 24 hours [S17].

**Our reading:** short sets (3 to 5 cards) that people finish; one clear reason to reply ("Reply with your skin question and we'll answer it"); people who have messaged the Page before are the most likely to reply again.

## 6. What Facebook demotes or limits

| Pattern | Meta's words | What it means here | Source |
|---|---|---|---|
| Engagement bait | "Posts that explicitly request engagement (such as votes, shares, comments, tags, likes, or other reactions) for purposes other than a specific call to action" | Never: "Tag a friend who...", "Like if...", "Share this to...", "React with a heart if...". Approver's choice, flagged: "Comment SKIN and we'll send..." (`conversion-pipeline.md Section 6`). Fine: real questions asking for advice or experiences; "Book online", "Call us", "RSVP" | S6, S30 |
| Repeat engagement bait | "stricter demotions for Pages that systematically and repeatedly use engagement bait"; also demoted in comments and in video audio | One bad habit can lower the whole Page's reach. Spoken lines in reels count too | S30 |
| Clickbait links | "withholding information or using sensationalist phrasing (such as 'You won't believe...' or 'You'll never guess...') and the use of punctuation (such as all capital letters and excessive exclamation marks)" | Link posts say plainly what's on the page. No ALL CAPS words, no "!!!" | S7 |
| Unoriginal content | Accounts that "improperly reuse someone else's videos, photos or text posts repeatedly" get "reduced distribution on everything they share"; "re-uploading posts you weren't involved in creating... adding borders, changing the reel's speed, and inserting captions" is unoriginal | Don't repost Ella Baché head-office videos or images as they are. Re-film or re-photograph in the salon, or put a therapist on screen adding something new. The salon's own Instagram content is fine: "You can share the same content across any of your Pages or profiles" | S12, S13 |
| Watermarks | "Avoid using visible third party watermarks and content that is visibly recycled from other apps" | Export clean files; never post a TikTok-watermarked video | S12 |
| Long or unrelated captions, too many hashtags | "long, distracting captions, often with an inordinate amount of hashtags" are shown only to followers; "no more than 5 hashtags performs best" | No 500-character minimum on Facebook. Every line must be about the post. 0 to 3 hashtags | S11, S12 |
| Captions with links | Meta found "captions with no links, minimal use of capital letters, and no more than five hashtags perform best" | Default: no link in the post text. Use the Page's action button, the phone number, or a link post only when the link is the point | S12 |
| Fact-checked misinformation | Listed demotion category | Skin claims follow the `skin-care-expert` skill; never repeat a skin myth as fact | S5 |

## 7. Boosting (paid) is a different rulebook [S9]

A boosted post is an ad and must meet Meta's Advertising Standards as well as Australian rules. For this salon that means:
- Cosmetic procedures, "skin rejuvenation treatments", "chemical peels", "micro-needling", "laser or light treatments" (which includes SHR/IPL) and before-and-after images: the boost must target 18+.
- No "statements of inferiority about physical appearance" ("Embarrassed by your pigmentation?", "Hate your skin?").
- No health clickbait ("promises of specific outcomes within a set timeframe without disclaimers").
- Boosting spends money: only with the approver's approval of the exact post, budget, audience and dates. Before looking anything up in the Meta ads account, say what will be checked and why, and wait for the approver's yes.

## 8. Things that are NOT Facebook ranking factors in Meta's own documents

Do not tell the owner any of these as fact. They are common internet claims that Meta's published systems do not state:
- "Facebook punishes all links" (Meta's documents describe link clicks and time on the website as predictions [S1], and a finding that captions without links perform best [S12]; that is not a ban).
- "Posting at exactly X time is required" (use Metricool's best times for this Page as a guide, `fb-account-baseline.md`).
- "Reels always beat photos" (true for this Page's history so far, not a Meta rule).
- Any figure for "reach drop per link" or "reach boost per reel": none is published.

## 9. Monthly check (Facebook)

1. Pull the Facebook fields in `fb-account-baseline.md` Section 1.
2. Compare reach for posts with and without a written caption, reels vs photos, offers vs education.
3. Look for posts with very low reach in the first 48 hours: check them against Section 6 (bait wording, reposted head-office material, unrelated caption).
4. Ask the owner to look in Business Dashboard > Support home for any recommendation or distribution warnings (Meta shows these to the Page; Metricool doesn't [S12]).
