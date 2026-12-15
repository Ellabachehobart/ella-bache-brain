---
name: topic-ideation
description: "Step 0 of the Ella Baché Hobart content method, before any campaign brief: overnight topic research and the Topic ideas list. Does the research runs, explores and bounces that people queue on the management app's Ideas page, writing evidence, sources, avatar, possible uses and a suggested audience job onto each idea in Notion. Research is a bouncing board for human ideas, not a replacement for them. Never writes content wording. Use for \"ideas\", \"topic ideas\", \"ideation\", \"research tonight\", \"explore this idea\", \"bounce this idea\", \"what should we talk about\", and for the overnight ideation run."
---

# Topic ideation (step 0, before the brief)

The content method starts with a campaign brief (`backward-design-content`), and the brief needs a subject. This step is where subjects come from. It was added on 14/12/2026 because the method had no step for choosing what to talk about: topics arrived from whoever had an idea that day.

**What this step believes.** Research rarely invents the best idea; people do. Research is a bouncing board: it checks a person's idea against what clients search, ask and react to, and it pushes the idea sideways toward the unexpected. Some research finds are good enough to use as they are. So there are three kinds of idea, kept side by side and judged on the same evidence:

| Origin | What it is | Can be picked as is? |
|---|---|---|
| **Human** | Someone's own idea, in their words | Yes. Exploring it first is optional |
| **Research found** | Something a research run turned up, with its evidence | Yes |
| **Bounced** | An idea taken sideways from another one, linked to it ("Bounced from") | Yes, but the page warns if it has no evidence yet, so a fun idea isn't mistaken for a supported one |

Content-method map: `${CLAUDE_PLUGIN_ROOT}/skills/content/references/content-method.md` (this is step 0 in Section 1).

## Where everything lives

- **The management app, Marketing > Ideas** (manage.ellabachehobart.com.au/marketing/ideas) is where people work: add an idea, ask for research tonight, explore or bounce an idea, tick its uses, write their own version, park or pick.
- **Notion** holds the one stored copy (and so the backup). Both are under **Content (spoke)**:
  - **Topic ideas** `collection://43576ddc-bf59-813d-a783-000bd9c7dc38`
  - **Idea research runs** `collection://43576ddc-bf59-813e-b2a1-000badfb7112`
- Claude reads and writes those rows directly. Nothing is copied or pasted.

### Topic ideas: the fields

| Field | Who fills it | What goes in it |
|---|---|---|
| Idea (title) | Person or Claude | A short name, plain words |
| Origin | Set when made | Human, Research found, Bounced |
| Status | Person or Claude | New, Explore requested, Bounce requested, Explored, Picked, Parked, Used, Not used, Error |
| Idea notes | Person (Human) or Claude | The idea in the words of whoever had it. Never rewrite a person's notes |
| Request note | Person | What they want looked for when exploring or bouncing |
| Evidence | Claude | One line per finding: what was found, the source, the date range. Labelled FOUND, ASSUMPTION or NOT FOUND, as on Card A |
| Source count | Claude | How many different **kinds** of source back the idea (the Sources ticked), not how many lines |
| Sources | Claude | Search Console, Google questions, AI answers, Metricool, Reviews and comments, Competitors, Seasonal and local, Skin science and rules, Forums, Client voice |
| Avatar | Claude | Which client avatar it suits, by name from the content foundations; "none clear" if none |
| Possible uses | Claude suggests, person ticks | The content frameworks (Section 5). The options live on the Notion property, so a new framework is added there |
| Uses notes | Claude suggests, person edits | One line per use: the angle. **No drafted wording** |
| Suggested job | Claude suggests, person ticks | Discovery, Branding, Conversion, Obsession |
| Bounce angle | Claude or person | Who else, The opposite, Joining two ideas, A different voice, The odd detail, Own version |
| Bounced from / Bounced into | Set when a bounced idea is made | The lineage |
| Research run | Claude | The run that found or last explored it |
| Campaign | Claude, when a brief starts from it | The campaign it became |
| Added by, Last researched, Error | As named | |

## Rules

1. **Content spoke only.** Read the hub (`ella-bache-business`, Decisions, Feedback, the content foundations) and the content spoke's own material. Never take a Growth System stage, an SEO report or an ad result as an input. Raw sources the content spoke already uses (Search Console through Genie, Metricool, reviews, the web) are fine; another spoke's report or recommendation is not.
2. **Nothing runs unless a person asked.** The overnight run only does what is queued: runs at Waiting, ideas at Explore requested or Bounce requested. An empty queue means the run does nothing and says so.
3. **No wording.** This step finds and shapes topics. It never writes a hook, caption, headline or script, not even as an example. Angles are one plain line. Wording comes later, after the full method (brief, lens, F.I.B.S. cards), never as an afterthought.
4. **Keep people's words.** A Human idea's name and notes are never rewritten. Claude adds evidence beside them. If Claude thinks the idea would be stronger another way, that is a **Bounced** idea of its own, linked to the original.
5. **No invented data.** Every evidence line names its source and date range. Search Console is read through Genie. A number Claude couldn't get is NOT FOUND, with the reason.
6. **Read in full.** Articles, studies and threads are read in full with WebFetch, not judged from a search snippet.
7. **Paid checks only when allowed.** OpenSEO checks that use credits run only on a run with "Paid checks allowed" ticked. Meta (the ads account and Ad Library through the Meta connection) is never used by this step; competitor ads, if wanted, are a question for the owner.
8. **No financial figures.** No revenue, takings or margins as evidence. Booking and service **counts** are fine.
9. **Claims are checked.** Any skin, treatment or product point in the evidence goes through `skin-care-expert` before it is written, and is marked as needing the claims check if it is unsure.
10. **Generic roles.** Write "the approver", "the owner", "the team". Never name a person as the doer or approver.
11. **Picking is the person's call.** Claude never sets an idea to Picked, Parked or Not used.

## 1. The overnight run (what the scheduled task does)

Runs once a night (scheduled task "Overnight topic ideation"). In order:

1. Query **Idea research runs** for Status Waiting, oldest first. Query **Topic ideas** for Status Explore requested and Bounce requested.
2. If all three are empty: stop. Nothing is written.
3. Set each waiting run to **Running** before starting it, so a second run can't pick it up.
4. Do each research run (Section 2), then each explore (Section 3), then each bounce (Section 4).
5. Finish each item as you go, so a failure part way loses nothing:
   - A run: Status **Done**, Done on (today), Ideas found (count of new ideas), Summary (one or two plain lines: what it looked at and the strongest finds). Or **Error** with the reason in Error.
   - An explore: Status **Explored**, Evidence, Sources, Source count, Avatar, Possible uses, Uses notes, Suggested job, Last researched, Research run left blank. Or **Error** with the reason.
   - A bounce: the new Bounced ideas made, and the original idea set back to **Explored** if it has evidence, otherwise **New**. Or **Error** with the reason.
6. If a connection is down (Genie, OpenSEO, Metricool, Notion), carry on with the others, write the gap as NOT FOUND in the evidence, and say which connection failed in the run's Summary.
7. Write nothing anywhere else: no posts, no messages, no tasks in another spoke.

## 2. A research run (looking for topics)

A run has an optional **Focus** (a theme, season or question). Blank means a general scan.

**Sources, in this order.** Take what each gives; skip and record NOT FOUND where a source can't be reached.

| Source | Tool | What to look for |
|---|---|---|
| Search Console | Genie (GenieSeo), last 3 months against the 3 before | Rising queries and questions; queries with impressions where the site ranks poorly; long chat-style questions. Filter by topic words, as Card A does: the unfiltered list hides them |
| Google questions | OpenSEO search results and keyword research (paid: only if allowed) | "People also ask", autocomplete and related questions for skin terms with Hobart or Tasmania |
| AI answers | OpenSEO AI visibility (paid: only if allowed) | What AI tools say when asked about facials, pigmentation, IPL or waxing in Hobart; wrong or missing answers are topics |
| Metricool | Metricool connection, last 90 days | Which posts got saves, shares, comments and watch time above the account's usual, and what they were about; questions in comments |
| Reviews and comments | Google reviews (OpenSEO, paid: only if allowed), My Local Salon's public page, comments in Metricool | The words clients use, what they praise, what surprised them, what they asked |
| Competitors | Public pages and profiles of Escape, White Sage and others the owner has named (web) | What they talk about, and above all what they don't |
| Seasonal and local | The calendar, Bureau of Meteorology and ARPANSA UV, Hobart events | What's coming in the next 6 to 10 weeks: UV, school formals, weddings, festivals, the weather |
| Skin science and rules | Web: dermatology and cosmetic-science sources, TGA and ACCC news | New findings or rule changes clients may hear about; checked with `skin-care-expert` |
| Forums | Web: Australian skincare discussions (read threads in full) | Problems described in clients' own words; misunderstandings |
| Client voice | The Research Library (Card A sheets under 90 days old), the client avatars, and any notes the team has added | What's already known, so it isn't researched twice |

**From findings to ideas.**
1. Group findings that point at the same client need or question. A topic is a need or question, not a treatment name ("why sun spots come back every summer", not "IPL").
2. Keep a topic only if at least one finding is FOUND. Note how many **kinds** of source back it: that is the Source count.
3. Before adding, look for an existing idea on the same topic (any status). If there is one, add the new evidence to it (dated) and count it again instead of making a duplicate. A topic that keeps coming back rises on its own.
4. Each new idea: Origin **Research found**, Status **New**, Idea notes (one or two plain lines on the need), Evidence, Sources, Source count, Avatar, Possible uses and Uses notes (Section 5), Suggested job, Research run (this run), Last researched.
5. Aim for quality, not volume: usually 3 to 8 ideas from a run. Say in the Summary if the sources were thin.

## 3. Exploring an idea (going deeper on one topic)

Explore answers: is there real evidence around this idea, who is it for, and how could it be used?

1. Read the idea's notes and the Request note. Keep to the person's idea; don't swap it for a different one.
2. Look through the same sources as a run (Section 2), aimed at this one topic. Put the most weight on the sources that can say whether real people care: Search Console questions, comments and reviews, forums.
3. Write the Evidence: one line per finding, FOUND / ASSUMPTION / NOT FOUND, source and dates. Include what would argue **against** the idea, if found (no search interest, a rule it would break, a competitor who owns it).
4. Fill Sources, Source count, Avatar, Possible uses and Uses notes, Suggested job, Last researched. Status **Explored**.
5. If the explore surfaced a different, stronger angle, don't change the idea: add it as a **Bounced** idea linked to this one (Section 4 rules), with angle "The odd detail" or whichever fits.

This is lighter than Card A. Card A (`fibs-offer-research`) is the full research for a campaign and still runs after the idea is picked; exploring only decides whether the topic is worth a campaign.

## 4. Bouncing an idea (looking sideways for the unexpected)

Bounce answers: what is near this idea that nobody would expect? It deliberately avoids the central point, which explore already covers.

The five angles come from two long-standing creativity methods: Alex Osborn's checklist questions, later arranged as SCAMPER by Bob Eberle (substitute, combine, adapt, modify, put to another use, eliminate, reverse), and Edward de Bono's lateral thinking (provocation and movement, random entry, judging an idea by where it can lead before judging whether it's right). They are applied here to topics, not products:

| Angle | The question | Roots |
|---|---|---|
| **Who else** | Who else has this same problem but would never think it applies to them? (Hobart sailors, gardeners or anglers and pigmentation; shift workers and dull skin) | SCAMPER: put to another use (new user groups) |
| **The opposite** | What if the usual advice is wrong for some people, or the problem runs the other way? | SCAMPER: reverse; de Bono: reversal provocation |
| **Joining two ideas** | What happens if this idea meets another idea on the list, or an unrelated event or season? | SCAMPER: combine; de Bono: random entry |
| **A different voice** | Who else could tell it: a therapist, a client, the skin analysis results, a parent, a sceptic? | SCAMPER: substitute |
| **The odd detail** | What surprising detail sat in the evidence that wasn't the main finding? | de Bono: movement (taking the interesting part of an idea forward) |

**How to bounce.**
1. Read the idea, its evidence and the Request note.
2. Generate first, judge second: write down every angle that comes, including odd ones, before deciding which to keep. Judging too early is the main way creative work fails.
3. Keep the 3 to 5 most surprising angles that still connect to a real client need and the salon's own services. Drop anything that would need a claim the salon can't make, a service it doesn't offer, or a person named without their agreement (flag it rather than drop it if it's only a wording problem).
4. For each kept angle, make a new idea: Origin **Bounced**, Bounced from (the original), Bounce angle, Status **New**, Idea notes (the angle in one or two plain lines), Avatar if clear, Possible uses and Suggested job. Evidence is left for an explore unless the bounce itself found some (then fill Evidence, Sources and Source count as usual).
5. Set the original back to **Explored** if it has evidence, otherwise **New**.

A person's **Own version** (written on the Ideas page) is also a Bounced idea, angle "Own version", linked to the idea it came from. It is the person's words and is never rewritten.

## 5. Possible uses: frameworks and audience job

Each idea gets a short check: in which ways could it be used? This shows early whether a topic can carry several pieces or only one. It is a tag and a one-line angle per use, **not** a draft.

**Frameworks** (the live list is the Notion "Possible uses" options; the owner is adding more):

| Framework | What it means for a topic | Usually leads to |
|---|---|---|
| **AIDA** (Attention, Interest, Desire, Action) | The topic can carry someone from noticing a problem to booking | Conversion |
| **Education** | The topic teaches something clients want to understand | Discovery (or Obsession, for aftercare) |
| **Entertainment** | The topic can be told in a way people enjoy for its own sake: a story, a surprise, humour | Discovery or Branding |

When the owner adds a framework in Notion, add a row here in the same pull request (what it means for a topic, and which job it usually leads to).

**Audience job** uses the method's four jobs (`content-method.md` Section 2): Discovery, Branding, Conversion, Obsession. Every offer is Conversion. The job is a suggestion; the brief decides.

**Uses notes**: one line per ticked use, saying the angle, e.g. "Education: why pigmentation comes back after each summer, and what helps between visits". No hooks, no captions.

## 6. After an idea is picked

A Picked idea is what a campaign brief starts from. One campaign can start from **one or several** picked ideas (5.6.0; the app's "Start campaign" takes the ideas ticked together). Several ideas share a campaign when they speak to the same avatar and lead to the same outcome (three research-found angles on crepe skin, say); ideas for different avatars or different offers each become their own campaign. Which way to go is the person's call. When a campaign is started (`backward-design-content` Step 0):
1. The brief's subject is the picked idea or ideas; each one's evidence, sources and avatar are carried into the brief and into Card A as research (labelled with the idea's code, e.g. IDEA-12).
2. Link every idea to the campaign (Campaign field) and set each to **Used**.
3. Card A still runs in full. Exploring an idea is never a substitute for Card A.

## 7. Checklist before finishing a run

- [ ] Only queued work was done; nothing else was changed.
- [ ] Every evidence line has its source, date range and FOUND / ASSUMPTION / NOT FOUND.
- [ ] No content wording anywhere (no hooks, captions, headlines).
- [ ] People's own words untouched; Claude's alternatives are separate Bounced ideas.
- [ ] No duplicate ideas: new evidence went onto existing ideas where the topic matched.
- [ ] Paid checks only on runs that allowed them; no Meta checks.
- [ ] Every run and request ended at Done, Explored or Error, with a reason for any error.

## Sources for this skill

- Shopify, "Content ideation" (read in full 14/12/2026): ideation sits after strategy and before creation; ideas come from keyword research, traffic, customers' questions, social listening, what's current, competitor gaps, existing content and team input.
- IMD, "SCAMPER design thinking technique" (read in full 14/12/2026): the seven SCAMPER lenses and the advice to think broadly before judging, then evaluate against clear criteria.
- Mind Tools and UBC d.studio on SCAMPER: Osborn's original questions, arranged by Eberle.
- "Lateral thinking" (Wikipedia, read 14/12/2026): de Bono's random entry, provocation, movement and challenge; lateral thinking values where an idea can lead before whether it is right.

## Changelog
- 1.0.0 (14/12/2026): first version. Step 0 of the method; Ideas page in the management app; Topic ideas and Idea research runs in Notion; overnight run. Owner request in chat.
