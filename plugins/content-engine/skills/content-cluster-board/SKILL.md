---
name: content-cluster-board
description: "Stage 2 of the Ella Baché Hobart content method: take an approved campaign's code index (every profile, objection, headline, story, close and idea, each with its code) and suggest clusters as Cluster records in Notion, shown on the management app's Clusters page, where the team moves, copies, adds and changes items, brainstorms in an Outside edge cluster, and approves the cluster list. Words are copied, never rewritten. Use for \"clusters\", \"suggest clusters\", \"group the ideas\", \"cluster the campaign\", \"the team has finished the clusters\"."
---

# Clustering (stage 2)

The campaign method has three stages (`${CLAUDE_PLUGIN_ROOT}/skills/content/references/content-method.md` Section 1):
1. **Research and brainstorm**: every card keeps every option, each with a code; rules are flags; it ends in the full handover and the approver's yes (`${CLAUDE_PLUGIN_ROOT}/skills/content/references/brainstorm-and-handover.md`).
2. **Clustering (this skill)**: Claude suggests clusters; people work on them on the app's Clusters page; the approver says yes.
3. **Production**: pieces are made from the approved clusters, one piece at a time, each picking the codes it uses.

A cluster is a group of stage 1 items that work well together: for example a profile, the objections it raises, the headlines and sub-headlines that answer them, a story and a close. A cluster can become one post, several posts across channels and dates, a blog post (its sub-headlines as sections), an article, an email, images or a video. Not every piece uses every item: a cluster with three headlines can make two pieces, each with a different headline. This stage doesn't decide the pieces; it groups.

**Where it happens (5.6.0, owner's decision 15/12/2026).** Clustering lives in the management app, as text, on the Clusters page, reading and writing Notion **Clusters** (one true copy, no copy and paste). The one-page Whiteboard used up to 5.5.0 is retired: it was text on a canvas rather than the spider diagram it was meant to be, and it sat outside the app's steps. A spider diagram can come back later as a view of the same records if the text version proves the idea.

## Rules
- **Copy, never rewrite.** Every item line holds a code and the exact words from the campaign's code index. Take the words from the index itself; never retype them from memory.
- **Everything is kept.** Every code in the index appears in at least one cluster. Anything no cluster uses goes into a cluster named **Not clustered** (Status Not used), so nothing is lost.
- **An item can be in more than one cluster.** Copy its line into each, with the same code.
- **Flags travel with the item.** List the codes whose words carry a FLAG in the cluster's **Flags to clear**. Flags are not cleared here; production clears them.
- **Claude suggests, people decide.** Clusters Claude makes start at Status **Suggested**. The team changes them on the app's Clusters page; Claude does not change a cluster after the team has started on it unless asked.
- **Outside edge.** Every campaign gets one cluster named **Outside edge**: up to five further possibilities that stretch past the obvious angle (lateral moves: reverse it, combine it, change the audience or the moment, exaggerate it), each coded `X1` … with a one-line idea, marked "suggested by Claude". People add their own there too (coded `N1` …). These are ideas to brainstorm, not wording to publish: anything taken further is checked by the cards in production.
- **Ask before acting** on anything outside this skill's job (pages, settings, publishing).
- Don't name a particular person as the doer or approver in anything written: "the approver", "the team", "the owner".

## Step 1. Check the campaign is approved
Open the campaign in Notion **Campaigns** (written there by the app at Gate 1, or by the stage 1 skills). Clustering starts only when the plan has the approver's yes (Status Approved, Approved on). Read **every comment** and the Notes and answers box first and apply what they say to the code index (record each change with its code). If it isn't approved, say so and stop.

Read the page's **Code index**: one line per item, `code | type | exact words` (a long story may run over several lines). If the page has no code index, the handover isn't finished: say so and stop. Don't build one from memory.

## Step 2. Suggest the clusters
Read the whole plan, not just the index, so the clusters follow the thinking (profiles, objections, lens, idea map). Then decide the clusters:
- Start from what joins things: a profile and its objections; the headlines and sub-headlines that answer those objections; a story with the same villain or narrator; a close that fits the same promise; an idea from the idea map that uses them.
- Usually 3 to 8 clusters; as many as the material really supports. Each cluster should hold enough to make something (an opening, a reason to believe, and a story or close).
- Give each a short name (a few words), a **Why** (one line: what joins these items) and a **Could suit** note (formats and channels it might work for; a note, not a decision).
- Don't leave things out to make clusters neat: unused items go to **Not clustered**.

## Step 3. Write them to Notion
For each cluster, create one page in Notion **Clusters** (`method-settings-ella-bache.md` Section 11):
- Properties: **Cluster** (the name), **Campaign** (relation to the campaign), **Status** Suggested, **Why**, **Could suit**, **Codes** (the codes, comma separated), **Flags to clear** (flagged codes, comma separated), **Read back on** (today).
- Page body: one paragraph per item, exactly `code | type | exact words`, in the order the cluster reads best. This is the format the app reads and edits; nothing else goes in the body.

Then the **Outside edge** cluster (Status Suggested, Why "Further possibilities to brainstorm") and the **Not clustered** cluster (Status Not used) the same way.

Say in the chat, in one line, how many clusters and items were written, and that the team can now work on them on the app's Clusters page.

## Step 4. The team works on the clusters (in the app)
On the Clusters page, for each campaign, people can: move an item to another cluster, copy it into a second cluster, take it out (it goes to Not clustered), add their own item (coded `N1` …, with its type and words), add or rename a cluster, change its Why or Could suit, and add ideas to Outside edge. Each change is saved to the cluster's Notion page straight away. Nothing is done by Claude while they work.

If asked to look at the team's changes, read each cluster page and list per cluster: items by code, items moved or added by the team (codes `N…`, or codes now in a different cluster from the suggestion), flags still to clear, and anything from the code index missing from every cluster.

## Step 5. The approver's yes (Approval 1b)
The approver presses **Approve cluster list** on the Clusters page: every cluster of the campaign that has items, other than Not clustered and Outside edge, goes to Status Approved (a cluster the approver doesn't want is set to Not used first). Outside edge holds ideas to brainstorm, so it is left out: if the approver wants something made from it, they set that cluster to Approved by its Status (5.6.1, from the end-to-end test 15/12/2026). The approved cluster list is the campaign's content map. Production then makes pieces from it: on the Clusters page someone adds a piece to a cluster and ticks which of its codes that piece uses; the piece record names its cluster and those codes (`${CLAUDE_PLUGIN_ROOT}/skills/content/references/piece-record.md`). Then: "Ready for production."

## Changelog
- 5.6.1 (15/12/2026): Approve cluster list leaves Outside edge out; the app saves cluster changes by appending where it can, and writes new lines before removing old ones.
- 5.6.0 (15/12/2026): the Whiteboard board and its scripts (`build_board.py`, `read_board.py`) retired; clusters are written as Notion Cluster records and worked on in the app's Clusters page; Outside edge and Not clustered clusters added; pieces pick the codes they use. The 5.5.0 version is in git history.
- 5.1.0 (03/12/2026): first version, on a one-page Whiteboard (minimum viable test).
