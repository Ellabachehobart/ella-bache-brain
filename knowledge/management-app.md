# Management app: what it is for and the decisions behind it

The management app (manage.ellabachehobart.com.au) is where the salon does things. Notion is the readable record; this repo is the master copy of methods and knowledge (CLAUDE.md). This file records the owner's decisions about the app so Claude, Notion and the app agree. It is written knowledge, not a build spec: check the app itself before describing what is live.

Last updated: 23/12/2026, from the owner's decisions in chat (24/11/2026 to 23/12/2026).

## Its place in the second brain
- The app is for doing: day sheets, online requests, texts to clients, social posts and campaigns, stock and deliveries.
- Where the app follows a method (the content workflow), it reads the same method Claude uses, from this repo (`plugins/content-engine`). The method is changed here first, never only in the app.
- Steps that need connected apps (research, Metricool and so on) are done by Claude, not by the app's paid AI calls. Keep as much as possible on the Claude subscription.

## Content workflow (decided 01/12/2026 to 07/12/2026)
- Campaigns and posts are run in the app step by step, with an approval and feedback at each stage. Notion holds the overview, the brief and the next task, not the process.
- Content clusters and pieces live in Notion as the one true copy (decided 07/12/2026). The app reads and writes them with its Notion key; Claude reads them directly. No copy and paste.
- The campaign Brief is not a separate step: its information sits in Campaign details. The four Rs (reach, reaction, response, results) are recorded as forward-looking expectations, each with how it will be measured, using drop-down bands and a separate "traced by" field (decided 03/12/2026). This matches `plugins/content-engine/skills/backward-design-content/references/four-r-brief.md`.
- The existing Social posts page is reused and expanded (piece details, including a design brief). Other platforms may be added, with separate pages for formats such as blog posts. Design need not be in Canva.
- The paid "Write with Claude" button is switched off once the cut-and-paste route is in place. A "send to Claude" button is parked for later.
- Team questions are not on the front-desk login yet.

## Campaign and piece levels (decided 15/12/2026)
- Two levels. The **campaign** page does the big thinking and stops before final words: it keeps every profile, headline, story and close (the lead profile and a preferred headline are marked, none dropped), adds an Idea map step after Lens revisited, and Gate 1 approves the whole plan. At Gate 1 the app writes the campaign and its code index to Notion Campaigns.
- Offer Research starts from the salon's written client avatars (Notion Knowledge page "Client avatars").
- A campaign can start from one or several picked ideas ("Start campaign" on the Ideas page). Several ideas share a campaign when they speak to the same avatar and lead to the same outcome; otherwise each is its own campaign.
- **Clustering** is a step in the app (Clusters page), as text, not on a Whiteboard: Claude suggests clusters as Notion Cluster records; the team moves, copies, adds and changes items, with an Outside edge cluster for brainstorming; Approve cluster list is Approval 1b and leaves Outside edge out (an idea there is approved by setting that cluster's Status). A spider diagram may come later.
- From the end-to-end test (15/12/2026): ideas are linked in Notion again when the campaign reaches Notion; a new campaign has no type until a person chooses one; a line marked ASK TEAM becomes a question for the team; cluster saves append where they can and never remove lines before the new ones are written.
- The **piece** is where words are written, one at a time, each with its own date, linked to its campaign and cluster. Adding a piece ticks which of the cluster's codes it uses. Each piece copies the campaign's four Rs and can change them. Final words and Gate 2 live on the piece (Social posts page), not on the campaign page; campaigns that already have final words keep them, shown as older format.
- **Standalone posts** stay: a post made on Social posts with no campaign is the person's choice, still approved before it goes out.

## Post plans: dropdowns and scores (decided 14/12/2026)
- The plan section on Social posts works for a person, not only when Claude fills it: hook Option and Type, slide Role, the thumbnail's four parts and what each shot films for are dropdowns.
- Each hook, slide, the whole carousel and the thumbnail can be scored on request: the rubric's parts are shown, rule-based ones are worked out, the rest are answered from a dropdown. The rubrics are the content-engine channel skills'; the format Claude writes is `plugins/content-engine/skills/content/references/piece-plan.md`.
- The F.I.B.S. method is built in: a post made from a campaign piece shows the codes it comes from, each part names its code, and the score adds a method-fit check.
- Uploading and posting as is, skipping all planning, stays available as the person's choice. Such posts get the craft score only, marked "not from a campaign".

## Getting approved posts to Metricool (decided 07/12/2026)
- Metricool stays on the Starter plan (no API). Approved social posts go to Metricool through Claude's Metricool connection, not the app's own send.
- Approved posts go into a queue in Notion, picked up by a cloud-run task twice a day (1 pm and 5 am). Nothing depends on anyone's computer being on.
- The app shows a note: posts approved after 1 pm need Claude asked if they must go sooner.

## Library and post media (decided 05/12/2026)
- The Head office page is renamed Library, with a Head office uploads section and a Salon uploads section.
- Posts take their media from the Library; there is no box to type a link.
- Media uploaded together are not a carousel. From the Library, pick one image for a single post or several for a carousel.
- Tags (each with a tag type) link related images and videos. Canva designs are added to the Library by hand for now.
- The Social media page splits video and image posts.

## Texting clients
- A client is texted no more than once in 3 months across all of the app's texting routes (Reconnect, Google review requests, batch texts) without the owner's express approval. Anyone texted recently is flagged with the earlier text and held back from batches until approved. Appointment reminders are outside this rule, and so are members' login codes and order updates (decided 23/12/2026).
- Google review requests go to every rated client (not only happy ones, to avoid review gating), at most one per client every 6 months, each waiting for the owner's OK. Clients rated Needs Improvement or Issue also go on Clients needing attention, to be followed up.

## Front desk and day sheets
- Therapists rate each client's services daily on the day sheet, plus an end-of-day focus self-rating. Five ratings (decided 19/12/2026, replacing Happy, Good Enough and Problem), with this guide shown on My day:
  - Perfect = Client was completely happy, so were you.
  - Good = Client was happy but you knew could improve.
  - Satisfactory = Good enough client and you would be of this opinion.
  - Needs Improvement = There are concerns.
  - Issue = Things went wrong.
- Needs Improvement and Issue ask "What happened?" and put the visit on Clients needing attention. Ratings saved before the change show as "Happy (old)" or under their new names (Good enough is now Satisfactory, Problem is now Issue). Built in app PR Ellabachehobart/EBHExternalBooking#131.
- A cut-down Front desk page, on one shared login, shows online requests, other online bookings, flags, deliveries and stock take, but not today's or tomorrow's bookings (those are in Shortcuts). Its link sits low-key at the bottom of My day.
- Online requests and Front desk cards have an "Add as new client" button (live 19/12/2026, app PR Ellabachehobart/EBHExternalBooking#111). It checks Shortcuts for her mobile and email first and adds nothing if either is already there (use Find instead). Otherwise it creates the client from the booking details: appointment reminders on, marketing off (the online page doesn't ask for consent), and no credit card settings (owner, 19/12/2026). She is then ticked so Approve and book works.

## Gift certificates sold in the salon (decided 17/12/2026 and 19/12/2026)
- The payment and the sale go through on the Shortcuts PC as usual. The app's Gift certificates page fills in the salon's Canva certificate, keeps a record, and emails or prints it. It takes no payment and writes nothing to Shortcuts.
- Every certificate gets the app's own number (GC-1001, GC-1002 ...). The Shortcuts voucher number can be typed in when it's made or added later. Once it's added, the certificate and the app show both numbers (for example 29384/GC-1001), so a client whose copy has only the GC number can still be found.
- Redeeming happens in Shortcuts at the counter. The certificate is then marked redeemed on the app's page (anyone on the page; an admin can undo it). A redeemed certificate leaves the "Still to use" list, appears under "Redeemed", and is still found by searching its GC or Shortcuts number or a name.
- Certificates are never deleted. One made by mistake is cancelled (admins only) and stays listed. A redeemed one can't be cancelled until the redeemed mark is undone.
- Redeemed and both numbers added in app PR Ellabachehobart/EBHExternalBooking#132.

## Member pages (decided 23/12/2026; in Testing, not open to clients)
- A private page for clients (book.ellabachehobart.com.au/members). In Testing, only admin logins see it in the app, and invitations only go to listed test mobiles. Switching it On, and adding a Member login link to the website, each need the owner's yes.
- By a therapist's invitation, on top of online booking, which stays as it is. The invitation goes by email. Login codes and order updates go by text, each in a single text.
- She sees her visits, buys again what she's had before, and sees therapists' suggestions and offers.
- The app manages stock for online sales: not available in the app means it can't be bought, and the last one isn't sold online.
- Collect in store, or post within Tasmania with tiered postage. The card is held, then charged when the item is ticked as Picked.
- Member sales are not entered in Shortcuts, which stays as it is until further notice. Their figures come from the app. For BAS they're recorded outside the app, as Stripe deposits.
- Credit goes to the therapist who recommended the product, top-ups for 6 months, otherwise to the business.
- A therapist can suggest something once the client's visit has started. An admin can add one earlier.
- Built in app PRs Ellabachehobart/EBHExternalBooking#143, #144 and #146. Decisions: https://app.notion.com/p/43e76ddcbf59817c887bc8f525c64896

## Stamp card (decided 23/12/2026; the online card is in Testing with member pages)
- Headline: "Collect 10 stamps and receive 50% off your next service or product".
- Small print: "Maximum $75 off, one item only. One stamp per transaction, minimum $50 spend. Not for gift vouchers, online orders or with other offers. No stamp when reward is used. Expires 4 years from first stamp."
- $50 exactly earns a stamp. The $75 maximum replaces "not redeemable on facials over $150". Cards already printed are honoured as printed.
- A client uses the physical card or the online one, never both. The therapist adds online stamps by hand, on My day or Clients > Stamp cards. Nothing is automatic.
- Stamps and rewards are done on the day of the visit, or up to 2 weeks after. A future booking can't be stamped (owner confirmed, 23/12/2026).
- The reward is taken off in Shortcuts by hand, then marked as used in the app.
- App settings, which can be changed: one stamp per client per day (an admin can add a second when there were two transactions); stamps moved from a physical card count their 4 years from the day they're moved; the team can undo on the same day, an admin any time.
- Built in app PRs Ellabachehobart/EBHExternalBooking#145 and #146.

## Topic ideation (decided 14/12/2026)
- The content method starts with topic ideation, before any campaign brief (content-engine `topic-ideation`).
- People work on ideas in the app (Marketing > Ideas); Notion holds the one stored copy and backup (Content (spoke) > Topic ideas, Idea research runs). The app reads and writes them with its Notion key; Claude reads and writes them directly. No copy and paste.
- Three origins kept side by side: Human (someone's own idea), Research found, Bounced (taken sideways from another idea, linked to it). A person's own version of an idea is a Bounced idea too.
- Research is a bouncing board for people's ideas, not a replacement for them. It runs overnight, and only when someone queues it on the Ideas page: a research run (optional focus; paid checks off unless ticked; at most three waiting), or an explore or bounce of one idea. A cloud scheduled task does the work, so nothing depends on a computer being on.
- Each idea gets a light uses check: content frameworks (AIDA, Education, Entertainment; the owner will add more as options on the Notion property, which the page reads) and a suggested audience job. Angles only, never wording.
- Picking is a person's call. A picked idea is what a campaign brief starts from; the page warns before picking a bounced idea with no evidence.
