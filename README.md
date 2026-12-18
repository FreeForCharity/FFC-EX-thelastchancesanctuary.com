# FFC-EX-thelastchancesanctuary.com

The Last Chance Sanctuary — Brevard County, Florida no-kill cat shelter. FFC-supported static site (GitHub Pages).

Static, fully localized single-page capture of the former WordPress site (`thelastchancesanctuary.com`), migrated as part of the FFC Wave-1 WordPress-to-Pages program ([FFC-Cloudflare-Automation#702](https://github.com/FreeForCharity/FFC-Cloudflare-Automation/issues/702)).

## Manage this site

The "Manage this site" link in the website footer points here. Anyone on the charity's team who
wants to change the website starts with this section.

### Site owners: the charity's staff and board

You decide what the site says. You do not need to know any code. You describe a change in plain
English to an AI assistant, check the preview, and approve it.

1. **Get access.** Create a free GitHub account with two-factor sign-in turned on, then ask FFC
   to add you to this repository. Then
   [accept the repository invitation](https://ffcadmin.org/site-owner/accept-invitation/).
2. **Set up your AI assistant once.** Follow
   [Edit your charity's website](https://ffcadmin.org/site-owner/). It covers the one-time AI assistant and GitHub
   setup. When it asks which repository to use, give it `FreeForCharity/FFC-EX-thelastchancesanctuary.com`.
3. **Take the training.** [Site owner training](https://ffcadmin.org/site-owner/training/) covers making a first edit,
   previewing it and publishing it safely.
4. **Look up common changes.** The [common edits cookbook](https://ffcadmin.org/site-owner/common-edits/) shows how to update
   contact details, add an event, or swap a photo.

The optional FFC helper skills give your assistant FFC's rules and steps:

- Claude: <https://github.com/FreeForCharity/FFC-IN-Claude-Plugins>
- Gemini: <https://github.com/FreeForCharity/FFC-IN-Gemini-Gems/releases/download/latest/free-for-charity-helper.zip>

### Site managers: volunteers who make larger changes

You work in this repository directly, with an AI coding assistant or by hand.

- [Web developer training](https://ffcadmin.org/training/web-developer/)
- [Developer environment setup](https://ffcadmin.org/developer-environment-setup/), with separate guides for each AI coding
  tool
- [All FFC guides](https://ffcadmin.org/guides/)

### Getting help

The help section of [Edit your charity's website](https://ffcadmin.org/site-owner/) explains how to reach FFC,
including by text message. Please don't post personal details in GitHub issues; this repository
is public.

## Hosting

- GitHub Pages, default URL: <https://freeforcharity.github.io/FFC-EX-thelastchancesanctuary.com/>
- Deploys from `.github/workflows/static.yml` on push to `main`. No custom domain / DNS at this stage.

## Migration notes

- The live site was a near-dormant WordPress (Twenty Seventeen theme). Only the landing page (`/`) was functional and rendered real content (shelter description; latest post from 2013). The secondary WordPress install under `/blog/` returned HTTP 500 and the `/about/` page held only unedited default WordPress placeholder text, so both were dropped (dormant-content precedent).
- The landing page's Twenty Seventeen theme assets (CSS/JS/fonts/images) are referenced from the apex host and were localized into this repo; zero external asset hosts remain.
- Broken navigation links to the defunct `/blog/` install (HTTP 500) were neutralized.
- The 4 files in the WordPress media library (2010 Wine and Whiskers poster, 2011 volunteer photo, and the 2010 and 2011 Chili's flyer PDFs) were copied to `wp-content/uploads/` at their original paths and linked from a "From our archive" section on the home page. The one 2014 visitor comment was left off because it is a personal request with private details.
- Cloudflare Insights beacon and WordPress oEmbed/feed/XML-RPC artifacts were stripped.

## CI

- `static.yml` — deploys to Pages on push to `main`.
- `check-assets.yml` — fails if any asset loads from an external host.
- `linkcheck.yml` — lychee link check.

---

Supported by [Free For Charity](https://freeforcharity.org).
