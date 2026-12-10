---
name: li-page
description: "LinkedIn Page setup for Ella Baché Hobart: logo 400 x 400, cover 1512 x 256 (LinkedIn's current size), tagline, Overview with searchable words, website with UTM, button, admins, inviting connections toward the 150-follower milestone, and the path from LinkedIn to voucher orders, hires and partnerships. Recommendations only; the owner makes every change. Use for \"set up LinkedIn\", \"LinkedIn Page\", \"LinkedIn cover\", \"LinkedIn about\"."
allowed-tools:
- Read
- Write
- Skill
---

> Reference files named `references/*.md` live in the main content skill: `${CLAUDE_PLUGIN_ROOT}/skills/content/references/`. Scripts live in `${CLAUDE_PLUGIN_ROOT}/skills/content/scripts/`.

## Before you start

1. Read `references/li-page-and-conversion.md` (all), `references/li-format-specs.md` Section 5, `references/li-account-baseline.md` Sections 2 and 3.
2. Every item is a recommendation; nothing is changed by Claude.
3. Australian English, no em dashes, no emoji.
4. **Content method:** the profile is a booking page. Check it with `online-objection-handling` Audit mode (trust 7, fit 9, price 1, how to book 10) as well as this skill's own checks. See `${CLAUDE_PLUGIN_ROOT}/skills/content/references/content-method.md`.
5. **Brand voice:** load the `ella-bache-brand-voice` skill (Skill tool) whenever this skill writes, rewrites or judges any wording; it is the salon's only brand voice. Section 3 of `${CLAUDE_PLUGIN_ROOT}/skills/content/references/ella-bache-hobart.md` adds the social-media rules on top (no emoji, no exclamation marks).
6. **Design:** once the approver approves the words, the image, slides, cover or document is made with `canva-design` (Ella Bache brand kit, the salon's own photos, this channel's sizes and safe zones). This skill writes the on-image text; `canva-design` never changes it.

# LI Page

## Phase 1: Current state

Ask the owner for a screenshot of the Page and its admin view (logo, cover, Overview, button, admins).

## Phase 2: Checklist

Go through `li-page-and-conversion.md` Section 1: done, not done, unknown.

## Phase 3: Draft

- Tagline (2 options) and Overview (one version, 3 short paragraphs: what, for whom, where and how to contact). Searchable words: Hobart, skin care, facials, gift vouchers, beauty therapist.
- Cover brief: 1512 x 256 [L10], a real salon photo, key details in the centre.
- Website link: `https://ellabachehobart.com.au/?utm_source=linkedin&utm_medium=about&utm_campaign=page`.
- Invitation plan: which of the owners' 1st-degree connections are relevant (Hobart business contacts, the beauty industry); credits are shared and limited [L15].

## Phase 4: Deliver

```
## LinkedIn Page setup: [date]
| # | Item | Now | Recommended | Why | The owner's decision |
Tagline options / Overview / Cover brief / Invitation plan
First decision for the owner: [one]
```
