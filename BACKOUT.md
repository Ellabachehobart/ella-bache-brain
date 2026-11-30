# Backout: hub and spoke restructure (30/11/2026)

This branch is a restore point. It is never merged. It holds everything as it was on 30/11/2026, before the hub and spoke restructure, so any part can be put back.

Notion record (with the Notion change log and undo steps): "Backout record: hub and spoke restructure (30/11/2026)" in the Ella Baché Brain, https://app.notion.com/p/42876ddcbf5981859d54f63bd29cf783

## What is saved

| What | Where | Notes |
|---|---|---|
| Rules and salon skills as on main | Branch `backout/main-2026-11-30` (main as it was, commit 3259f72) | The repo before any restructure pull request |
| content-engine plugin 4.4.0, whole | `snapshot/content-engine-4.4.0/` (also sent as a zip in chat) | The plugin is not kept in this repo anywhere else |
| Skills as installed on the Claude account | `snapshot/account-skills/` | These are what actually loads in chat. They differ from the repo: see below |

## The account copies differ from the repo (found 30/11/2026)

- ella-bache-business, ella-bache-brand-voice, ella-bache-local-seo, content-marketing-writer: the account still has the versions from before the 20/11 pull requests (for example "Franchise rules come first", Hydrafacial listed as a service, no Ad image row). The 20/11 changes were merged but never re-uploaded.
- skin-care-expert: the account has a 28/11 edit (content-engine replaced ig-engine) that is not in the repo.

So "putting back" means two different things: the repo (branch backout/main-2026-11-30) and the account (snapshot/account-skills). Restore both for a full backout.

## How to back out

1. **Skills in the repo:** revert the restructure pull requests in GitHub (each one has a Revert button), or ask Claude to open one pull request that restores the files from branch `backout/main-2026-11-30`.
2. **Skills on the account:** re-upload the SKILL.md files from `snapshot/account-skills/` for the skills concerned.
3. **content-engine:** upload `content-engine-4.4.0-backout.zip` as the plugin, replacing the new version.
4. **Notion:** follow the change log on the Notion backout page from the bottom up. Nothing in Notion is deleted or rewritten in the restructure; databases are only moved and new ones added, so every step is a move back.

A partial backout is fine: each part above stands alone.
