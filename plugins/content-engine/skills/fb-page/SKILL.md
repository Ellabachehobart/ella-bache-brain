---
name: fb-page
description: "Check and improve Ella Baché Hobart's Facebook Page setup: name, profile and cover photo sizes, action button, contact details and hours, recommendations, instant reply, moderation, Instagram connection and auto-sharing, pinned post, UTM links, and Facebook groups. Produces a checklist and draft changes for the approver; changes nothing itself. Use for \"Facebook Page setup\", \"fix our Facebook page\", \"cover photo size\", \"Facebook button\"."
allowed-tools:
- Read
- Write
- Skill
---

> Reference files named `references/*.md` live in the main content skill: `${CLAUDE_PLUGIN_ROOT}/skills/content/references/`.

## Before you start

1. Read `references/fb-page-and-conversion.md` (all), `references/fb-format-specs.md` Section 8, `references/fb-community-and-messaging.md` Sections 2 to 4.
2. Load the `ella-bache-business` skill for the salon's facts (address, phone, email, hours, website). Where that skill and `ella-bache-hobart.md` differ (for example Monday hours), ask the owner.
3. Every change to the live Page is a draft until the approver says yes.
4. Australian English, no em dashes, no emoji.
5. **Content method:** the profile is a booking page. Check it with `online-objection-handling` Audit mode (trust 7, fit 9, price 1, how to book 10) as well as this skill's own checks. See `${CLAUDE_PLUGIN_ROOT}/skills/content/references/content-method.md`.
6. **Brand voice:** load the `ella-bache-brand-voice` skill (Skill tool) whenever this skill writes, rewrites or judges any wording; it is the salon's only brand voice. Section 3 of `${CLAUDE_PLUGIN_ROOT}/skills/content/references/ella-bache-hobart.md` adds the social-media rules on top (no emoji, no exclamation marks).
7. **Design:** once the approver approves the words, the image, slides, cover or document is made with `canva-design` (Ella Bache brand kit, the salon's own photos, this channel's sizes and safe zones). This skill writes the on-image text; `canva-design` never changes it.

# FB Page: setup and conversion

## Phase 1: What's there now

Ask the owner for screenshots of the Page (top of the Page on a phone, the About section) and for: the current action button, whether recommendations are on, the instant reply, profanity filter and blocked words, and whether Instagram posts auto-share to Facebook.

## Phase 2: Checklist

Go through `fb-page-and-conversion.md` Section 2 item by item: pass, fix, or not checked. For images use the official sizes [S16]: profile 320 x 320 (circle); cover 851 x 315 sRGB JPG under 100 KB, minimum 400 x 150, nothing important bottom-left on phones.

## Phase 3: Drafts

For each "fix": the exact new text or image brief, why (with the source code), and where the owner changes it. Examples:
- Action button: Call or Book, the owner's choice [S25].
- Instant reply text (from `fb-community-and-messaging.md` Section 3).
- Website field with UTM: `https://ellabachehobart.com.au/?utm_source=facebook&utm_medium=about&utm_campaign=page`.
- Cover photo brief (Canva brand kit; real salon or team photo).
- Instagram auto-sharing: recommend off; Facebook gets its own text [S27].

## Phase 4: Groups (optional)

If the owner wants to use Hobart community groups: list groups they name, note each group's business-post rule (from the group's rules, read by the owner or pasted in), and suggest only allowed, useful shares [S29]. Never post into groups at once.

## Phase 5: Deliver

```
## Facebook Page check: [date]
| Item | Now | Should be | Source | Action for the owner |
Drafts: [texts and image briefs]
Not checked: [...]
Approval: nothing on the Page changes until you do it or say yes.
```
