---
name: canva-design
description: "Turn approved Ella Baché Hobart posts into Canva designs: Instagram and Facebook feed images, carousels, Story and Reel covers, TikTok photo posts, LinkedIn images and documents, using the Ella Bache brand kit and the salon's own photos. One design per approved post, sized for its channel, text inside the safe zones, exported for review. Drafts only. Use for \"make the graphic\", \"design this in Canva\", \"Canva post\", \"make the slides for this carousel\", \"cover for this Reel\"."
---

# Canva Design: approved words into on-brand designs

This skill is the **Design** step of the content method. It runs after the words for a post are written, scored and approved by the owner, and before anything is scheduled. It never writes or changes the post's wording: the channel skill owns the words, this skill owns the picture.

Built from the Canva connector's own tool descriptions (read 28/11/2026) and the lessons in the Small Business plugin's Canva workflow, adapted for the salon. Sizes come from this plugin's channel spec files, not from this skill.

## Step 0: only approved words

Designs are made only for pieces whose record passes `scripts/check_method.py` and whose exact words the approver has approved (Approval 2 in `${CLAUDE_PLUGIN_ROOT}/skills/content/references/content-method.md` Section 1). No record or no approval: stop and say so.

## Before you start

1. Read `${CLAUDE_PLUGIN_ROOT}/skills/content/references/ella-bache-hobart.md` (Sections 3, 5 and 6: social rules, claims and disclosure, approval).
2. **Brand voice:** load the `ella-bache-brand-voice` skill (Skill tool) for any wording that appears on the design; it is the salon's only brand voice. No emoji, no exclamation marks.
3. **Content method:** Step 0 above. This skill is step 12 (Design): after the approver approves the words, before scheduling.
4. Have the **approved post** in hand: channel, format, the approved on-image text (word for word), the caption, and the date it is planned for. If the words aren't approved yet, stop and send the work back to the channel skill.
5. Load the Canva tools in one ToolSearch call: `create-design`, `get-create-design-async-job`, `list-brand-kits`, `search-brand-templates`, `autofill-design`, `read-design`, `edit-design`, `resize-design`, `get-export-formats`, `export-design`, `get-assets`, `upload-asset-from-url`.

## Fixed settings (salon)

| Setting | Value |
|---|---|
| Brand kit | **Ella Bache**, `kAGJ3DjM6sI` (logo, colours, fonts). Always pass it. Never use the "Cool Winter" or "Soft Summer" kits for salon posts. |
| Brand templates | None for the salon yet (28/11/2026). The only brand template in the account is **Icon Footwear Template** (`EAHZjJi3QZY`): never use it for the salon. When the owner makes salon brand templates with data fields, use `autofill-design` with them instead of `create-design`. |
| Photos | Only the salon's own photos and video: assets already in the owner's Canva uploads or OneDrive (connected inside Canva), the Google Drive "Advert - BLEO Facial" folder, or files the owner supplies. Ask the owner which photo to use; never pick one of a client or therapist without knowing consent is in place. |
| Fonts | The brand kit's fonts. (the owner's video captions use Didot Title; keep that for video, not as a rule here.) |

## Sizes and safe zones

Take the size from the channel spec file for the format, and name the format with its orientation in `create-design`, or the design comes out square.

| Post | Size | Source |
|---|---|---|
| Instagram feed image or carousel slide | 1080 x 1350 (4:5) | `format-specs.md` |
| Instagram Story, Reel cover | 1080 x 1920 (9:16); Story text inside X 70 to 1010, Y 250 to 1620; Reel text inside X 70 to 1010, Y 150 to 1570; keep the middle 1080 x 1080 strong for the grid crop | `format-specs.md` |
| Facebook feed photo | 4:5 or 1:1; PNG when it carries text or the logo | `fb-format-specs.md` |
| Facebook Story or Reel cover | 1080 x 1920, same safe area as Instagram | `fb-format-specs.md` |
| Facebook cover | 851 x 315 shown; keep the bottom left clear (profile picture) | `fb-format-specs.md` |
| TikTok photo post | 2 to 35 photos, 9:16 portrait, one line of text per photo, cover chosen from the set | `tt-format-specs.md` |
| LinkedIn single image | 1080 x 1350 (4:5), JPG or PNG under 5 MB | `li-format-specs.md` |
| LinkedIn document (PDF carousel) | 1080 x 1350 or 1080 x 1080 per page, exported as PDF | `li-format-specs.md` |
| LinkedIn cover | 1512 x 256 | `li-format-specs.md` |

If the spec files and this table ever differ, the spec file wins; update this table.

## Steps

1. **List what's needed.** One line per design: date, channel, format, size, the approved on-image text, the photo to use, and how many options (default 2 per post; 1 for a batch of more than 6 posts). Show the owner the list and the total number of designs before any Canva call. Wait for their yes.
2. **Check every slot has real content.** Every photo slot needs a confirmed salon asset; every text slot needs the approved wording. If a layout needs more photos than the owner has given, ask: reuse one photo, send more, or use a simpler layout. Never generate with an empty slot: Canva fills it with stock pictures that look finished but aren't the salon.
3. **Bring photos into Canva if needed.** A photo already in Canva is used by its asset ID. A photo at a public web address can be imported with `upload-asset-from-url`. A file in Google Drive or on the T7 drive isn't public: ask the owner to upload it to Canva (or drop it in OneDrive) and give you its name.
4. **Make the design.** `create-design` with: `brand_kit_id` `kAGJ3DjM6sI`; the format with orientation (for example "Instagram Post (Portrait)"); the photo asset IDs in `references`; and a brief that states the approved on-image text word for word, the size, the safe area, and "no emoji, no exclamation marks, no extra text, no stock photos of people". When the connector shows its own design widget, let it poll; otherwise poll `get-create-design-async-job` at the wait time it gives. Work one post at a time.
5. **Check the result before showing anyone.** Open it with `read-design` (thumbnails and text). Reject and fix if any of these appear:
   - wording that differs from the approved text, or extra wording Canva added (taglines, prices, "Book now!")
   - emoji, exclamation marks, em dashes, or "Ella Bache" without the accent
   - a stock photo, a generic placeholder, or a person who isn't from the salon's own photos
   - text or the logo outside the safe zone for that format
   - a price, offer or claim that isn't in the approved post (and nothing from the claims rules: no "clear", "fix", "cure", "guaranteed", no result timelines)
   - a before-and-after picture without written client consent and head-office approval
   Fix small wording or position problems with `edit-design` (keep the transaction open, show the owner the preview, commit only after their yes). Remake the design if the layout is wrong. Never retry the same failing call more than twice; ask the owner instead.
6. **Other sizes.** For the same post on another channel, use `resize-design` from the approved design (it makes a new copy), then check it again with step 5: resizing moves text, and the safe zones differ.
7. **Export.** `get-export-formats`, then `export-design`: PNG for designs with text or the logo, JPG for photo-led images, PDF for LinkedIn documents. Each export is a permanent download link; never paste Canva's short-lived preview links.
8. **Show the owner.** All options for a post together, with the Canva edit link for each, the approved caption under it, and the planned date. Ask which one to use, or what to change.
9. **Hand on.** After the owner picks, the design and caption go back to the channel skill for scheduling: Metricool `createScheduledPostForReview` only after the approver approves that exact post (media, caption, date and time).

## What this skill never does

- Publishes, schedules or boosts anything. Approval rules: `ella-bache-hobart.md` Section 6.
- Writes or changes the post's wording. If the words need changing, the channel skill rewrites and rescores them.
- Uses AI-generated pictures of skin, faces, clients or results. Plain backgrounds, textures and shapes from the brand kit are fine.
- Uses another business's template, brand kit or photos.
- Designs emails. Emails are written by `repurpose` as text; the email tool handles their look.

## Measures

Which design was picked, and the post's results by format (`ig-analyze`, `fb-analyze`, `tt-analyze`, `li-analyze`), feed the four-R scorecard in `backward-design-content`. After 8 designed posts, note which layouts did best in `account-baseline.md` so the next brief can reuse them.
