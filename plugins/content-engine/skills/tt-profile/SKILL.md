---
name: tt-profile
description: "TikTok account setup for Ella Baché Hobart (@ellabachehobart6): Business Account, business verification (needed to show the website link and phone), display name, username, bio, profile photo, auto messages, comment filters, linked Instagram and the path from TikTok to a booking with UTM tags. Recommendations only; the owner makes every change. Use for \"set up TikTok\", \"TikTok bio\", \"TikTok profile\", \"link in TikTok bio\"."
allowed-tools:
- Read
- Write
- Skill
---

> Reference files named `references/*.md` live in the main content skill: `${CLAUDE_PLUGIN_ROOT}/skills/content/references/`. Scripts live in `${CLAUDE_PLUGIN_ROOT}/skills/content/scripts/`.

## Before you start

1. Read `references/tt-profile-and-conversion.md` (all), `references/tt-format-specs.md` Section 5, `references/tt-account-baseline.md` Section 2.
2. Nothing on the account is changed by Claude. Every item is a recommendation for the owner, one decision at a time.
3. Australian English, no em dashes, no emoji.
4. **Content method:** the profile is a booking page. Check it with `online-objection-handling` Audit mode (trust 7, fit 9, price 1, how to book 10) as well as this skill's own checks. See `${CLAUDE_PLUGIN_ROOT}/skills/content/references/content-method.md`.
5. **Brand voice:** load the `ella-bache-brand-voice` skill (Skill tool) whenever this skill writes, rewrites or judges any wording; it is the salon's only brand voice. Section 3 of `${CLAUDE_PLUGIN_ROOT}/skills/content/references/ella-bache-hobart.md` adds the social-media rules on top (no emoji, no exclamation marks).

# TT Profile

## Phase 1: Current state

Start from `tt-account-baseline.md` Section 2 (27/11/2026: display name `ellabachehobart6`, no bio, no videos). Ask the owner for anything newer: a screenshot of the profile and of Settings > Account (account type).

## Phase 2: Checklist

Go through `tt-profile-and-conversion.md` Section 2 item by item: done, not done, unknown. Put the biggest unlock first:
1. Business Account (if not already) [T14, T18].
2. Business verification: what the owner needs (business registration document, identity document) and why (website link, phone, address on the profile) [T14, T15].
3. Display name and bio.

## Phase 3: Draft the text

- Display name: "Ella Baché Hobart".
- Bio: 2 or 3 options that say what, where and how to book; check length in the app. No emoji.
- Auto message (welcome and after-hours): hours from `ella-bache-hobart.md`, phone, no medical advice.
- Website link with UTM (`tt-profile-and-conversion.md` Section 4), for when verification is done.

## Phase 4: Deliver

```
## TikTok profile setup: [date]
| # | Item | Now | Recommended | Why | The owner's decision |
Bio options: 1. ... 2. ... 3. ...
Auto message: [...]
Profile link (after verification): https://ellabachehobart.com.au/?utm_source=tiktok&utm_medium=bio&utm_campaign=profile
First decision for the owner: [one]
```
