---
name: content-cluster-board
description: "Stage 2 of the Ella Baché Hobart content method: take an approved stage 1 handover (every headline, sub-headline, story, close, profile and objection, each with its code) and lay suggested clusters out on a one-page Whiteboard, where the team moves items, links them and adds ideas; then read the board back into the cluster list that production works from. Words are copied, never rewritten. Use for \"clusters\", \"cluster board\", \"group the ideas\", \"put the campaign on a board\", \"read the board back\", \"the team has finished the board\"."
---

# Cluster board (stage 2)

The campaign method has three stages (`${CLAUDE_PLUGIN_ROOT}/skills/content/references/content-method.md` Section 1):
1. **Research and brainstorm**: every card keeps every option, each with a code; rules are flags; it ends in the full handover and the approver's yes (`${CLAUDE_PLUGIN_ROOT}/skills/content/references/brainstorm-and-handover.md`).
2. **Clustering (this skill)**: Claude suggests clusters on a board; people dig in, move, link and add; Claude reads the board back into the cluster list; the approver says yes.
3. **Production**: pieces are made from the approved clusters.

A cluster is a group of stage 1 items that work well together: for example a profile, the objections it raises, the headlines and sub-headlines that answer them, a story and a close. A cluster can become one post, several posts across channels, a blog post (its sub-headlines as sections), an article, an email, images or a video. This stage doesn't decide that; it groups.

This is the simple first version (the minimum to test the idea): one board, one page, plain boxes. No hover, no Notion links on the board, no extra pages, no colour coding, no ratings.

## Rules
- **Copy, never rewrite.** Every box holds a code and the exact words from the handover's code index. `scripts/build_board.py` takes the words from the index itself; don't retype them into the plan.
- **Everything is kept.** Every code in the index appears on the board at least once. Anything no cluster uses goes into "Not clustered" (the script does this).
- **An item can be in more than one cluster.** It appears as a copy in each, with the same code.
- **Flags travel with the item.** A box whose words carry a FLAG gets a terracotta outline. Flags are not cleared here; production clears them.
- **Claude suggests, people decide.** The read-back marks each item as "suggested" (where Claude put it) or "moved or added by the team", and anything new as NEW.
- **Ask before acting** on anything outside this skill's job (pages, settings, publishing). The board is private until someone shares it.
- Don't name a particular person as the doer or approver in anything written: "the approver", "the team", "the owner".

## Step 1. Check the handover is approved
Open the campaign page in Notion **Campaigns**. Stage 2 starts only when the handover has the approver's yes (Status Approved, Approved on). Read **every comment** on the page first and apply what they say to the code index (record each change with its code). If it isn't approved, say so and stop.

Copy the page's **Code index** into a text file, one line per item, exactly as written: `code | type | exact words` (a long story may run over several lines). If the page has no code index, the handover isn't finished: say so and stop. Don't build one from memory.

## Step 2. Suggest the clusters
Read the whole handover, not just the index, so the clusters follow the thinking (profiles, objections, lens, idea map). Then write `plan.json`:

```json
{
  "title": "<campaign name>: clusters",
  "takeaway": "Suggested groups. Move, link or add anything.",
  "clusters": [
    {"name": "<short name, a few words>",
     "why": "<one line: what joins these items>",
     "fits": "<formats and channels it could suit, e.g. Instagram carousel, blog post, email>",
     "codes": ["P1", "O9", "O3", "B-CO1", "B-H2", "B-H5", "B-SH1", "B-SH3", "C-S1", "D-O1"]}
  ]
}
```

How to group:
- Start from what joins things: a profile and its objections; the headlines and sub-headlines that answer those objections; a story with the same villain or narrator; a close that fits the same promise; an idea from the idea map that uses them.
- Usually 3 to 8 clusters; as many as the material really supports. Each cluster should hold enough to make something (an opening, a reason to believe, and a story or close).
- Say in "fits" where a cluster might work best. It is a note, not a decision.
- Don't leave things out to make clusters neat: unused items go to "Not clustered" automatically.

## Step 3. Build the board
1. List the artifact types (`list_types`) and create one board from the **Whiteboard** type (`create_from_type`), titled "<campaign name>: clusters". Follow the instructions that come back with it for how writes are made.
2. Run `python3 ${CLAUDE_PLUGIN_ROOT}/skills/content-cluster-board/scripts/build_board.py code-index.txt plan.json --out batches.json` (add `--claim <id>` if the board's context gives a claim id). It prints the number of clusters, boxes and batches, and stops if a code in the plan isn't in the index or the board would pass 800 items (then split the campaign across two boards).
3. Send each batch in `batches.json`, in order, as one database write to the board (one `db_write` per batch, `ops` as given). Don't preview or re-read the board after writing unless a write fails.
4. Give the board's link in the chat with one line: how many clusters and items, and that people can move boxes between clusters, draw arrows between items and add their own boxes or notes.

Layout the script uses: clusters as labelled sections, three across; inside each, a small "Why" and "Could suit" note, then plain white boxes, each starting with its code in bold. Long items (stories) get a full-width box. Zoom out to see the clusters; zoom in to read the words.

## Step 4. The team reviews
People open the board and dig in: drag boxes into other clusters, copy a box into a second cluster, draw arrows to join items Claude didn't, add boxes or notes with new ideas, rename or add clusters, add a face sticker to vote. Nothing is done by Claude while they work.

## Step 5. Read the board back
When the team says the board is done:
1. Read the board's comments, and list all of its elements (`db_list` on `elements`, limit 1000). Save the documents exactly as listed (one JSON object per line, without the tags around them) to `elements.json`. If there is a `nextCursor`, list the next page too and add it.
2. Run `python3 ${CLAUDE_PLUGIN_ROOT}/skills/content-cluster-board/scripts/read_board.py elements.json --index code-index.txt --plan plan.json --out cluster-list.md`.
3. The cluster list shows, for each cluster: its items by code with their words as they now stand, whether each was suggested or moved or added by the team, words changed on the board, flags still to clear, votes; new boxes and notes as NEW; arrows drawn between items; items outside any cluster; and anything from the handover missing from the board.
4. Add the cluster list to the campaign page in Notion as its own section ("Cluster list"), word for word, with the board's comments that matter under the cluster they're about. Don't summarise it.

## Step 6. The approver's yes
Put the cluster list in front of the approver. Their yes (Approval 1b) makes the cluster list the campaign's content map: production makes pieces from it, each piece record naming its cluster and the codes it uses (`${CLAUDE_PLUGIN_ROOT}/skills/content/references/piece-record.md`). Then: "Ready for production."

## What this first version leaves out
Hover to show text, ratings or scoring of clusters, extra pages, a spider-diagram overview, colour coding and links into Notion from the board. If one page gets too crowded on a big campaign, more pages are the first thing to add back.
