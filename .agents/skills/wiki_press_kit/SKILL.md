---
name: wiki_press_kit
description: "Required before editing Press Kit.md or any file under uploads/Press Kit/. Covers the page's audience exception and section order, the list of facts to re-check at each update and where each comes from, the two link forms to the hyvanmielenpelit/GnollHackPressKit repository, and the previews, which that repository's build script generates and which are never edited by hand."
---

# Press Kit Page

`Press Kit.md` is the page that journalists, store editors, and video makers arrive at. Its text
is copied verbatim into articles, so an error on it spreads. Read `wiki_editing` first; this
skill adds only what is particular to this page.

## Where Things Live

| Thing | Place |
|-------|-------|
| The page | `Press Kit.md` in this repository |
| The previews on the page | `uploads/Press Kit/` in this repository, WebP |
| The full-size logos, key art, and screenshots | The public repository `hyvanmielenpelit/GnollHackPressKit`, in `logos/`, `key-art/`, and `screenshots/` |
| The usage terms | `LICENSE.md` of that repository |
| The build script | `tools/build_press_kit.py` of that repository; its `tools/README.md` explains the build and the release |
| The ZIP | A release asset of that repository, never a file in a repository's history |

The wiki holds previews only. Never put a full-size logo, key art image, or screenshot of the
kit under `uploads/`.

## The Audience Exception

`wiki_editing` section 19 forbids addressing anyone but players and contributors. This page is
the one approved exception: it addresses the press and content creators, as "you". Every other
rule of section 19 binds it, and three matter most here:

- No superlative that cannot be checked, and no word from the section's avoid list.
- No comparison that puts another project in a bad light.
- No invented fact, number, or quote. Leave out what cannot be verified.

The page has no "Awards" or "Press" section until there is something real to list. It shows no
wiki illustration: those are AI-generated and do not show the game. It lists Discord, GitHub,
and IMDb, and no other social account unless the user names one.

## Section Order

The page starts with a `description:` front matter line (at most 160 characters) and has no
H1. Every H2 keeps the icon it has on the page. The order is fixed:

1. The banner image, the ingress, and one paragraph with the ZIP link and the press contact
2. Fact Sheet
3. Description, with the tagline and the H3 texts One Sentence, Short (about 50 words), and
   Long (about 150 words). The texts lead with what a newcomer needs (free, phone and
   computer, turn-based, a choice of difficulty, death that need not be permanent) and name
   NetHack second
4. Key Features, six to eight bullets, each resting on a number or a named feature
5. GnollHack in Numbers
6. History, with the bold milestones of `Development Timeline.md`
7. Videos
8. Screenshots, under the H3 headings Windows, macOS, and Linux; Steam Deck; Android; and
   Phone and Tablet Store Images
9. Logos and Key Art, with the naming rule and the key art's artist
10. What Players Say, with the store ratings and their date
11. About Sound Mind Games
12. Team
13. Videos, Streams, and Use of Materials, with the AI disclosure
14. Press Contact
15. External Links
16. Validity

The link text of the ZIP link is "Download the press kit (ZIP)". Keep it: the manual check of
the page looks for it.

## Facts to Re-Check at Each Update

Re-derive every figure on the day the page is edited, and change the Validity line and the
date of the store ratings to that day. Nothing is carried over unchecked.

| Fact | Source and check |
|------|------------------|
| Latest version and its date | `gh release list --repo hyvanmielenpelit/GnollHack --exclude-drafts --exclude-pre-releases --limit 1`; "4.3.0 Build N" is written "version 3.N". A store may already show a newer version; the page follows GitHub |
| Release dates per platform | `Development Timeline.md`. Where a store's own date differs by a day, the page follows the timeline |
| Tiles, sound effects, voice actors, roles, lines | `Overview.md`, `Voiceovers.md`, and `Home.md`, which must agree; the voice actors and roles can be counted in the game repository's `dat/credits` |
| Music tracks | `Music.md` and `Overview.md`; a disagreement is resolved by counting the music files of the game's sound set |
| Classes, races, spells, schools, difficulty levels, modes, equipment slots | `Overview.md` and the pages it links |
| Lines of code, project layers | `GnollHack's Scale Compared.md` |
| Commits | `git rev-list --count HEAD` in the game repository, rounded down to a thousand |
| Store ratings | Steam: the sum of positive and negative reviews over `store.steampowered.com/appreviewhistogram/3558190`. Google Play: the listing's `ld+json` block. App Store: the iTunes lookup API for the United States. Leave out a rating that cannot be read |
| Age ratings | `Age Ratings.md` |
| Developer name, legal form, home town | `Developer.md` and the association's website |
| Team | The game repository's `dat/credits`: the leads only, and counts for the rest |
| Licenses | `Overview.md` for the game; the kit repository's `LICENSE.md` for the kit |
| Video titles and lengths | The video pages themselves. Say who published each video: one of the videos linked on gnollhack.com is a play session by a YouTube channel, not a trailer |
| Player quotes | `User Reviews.md`, quoted exactly, with the store and the date, and checked against the store where the store can be read |
| File names, pixel sizes, captions | The manifest that the build script prints |

## Link Forms

- A full-size file:
  `https://github.com/hyvanmielenpelit/GnollHackPressKit/raw/main/<folder>/<file>`
- The ZIP:
  `https://github.com/hyvanmielenpelit/GnollHackPressKit/releases/latest/download/GnollHack-Press-Kit.zip`,
  which always serves the newest release, so the page does not change when the kit does.

A preview is an `<img>` inside an `<a>` that points at its full-size file, in a table cell
with its caption. The `width` attribute is half the preview's pixel width or less, so that
the preview stays sharp on dense screens.

## The Previews Are Generated

Every file in `uploads/Press Kit/` is written by the kit repository's build script, at WebP
quality 85 and at most 100 KB: 640 pixels wide, or 360 for an image that is taller than wide,
never upscaled, and named `<original name>-w<width>.webp`. The banner is
`press-kit-banner-w960.webp`. Never edit, rename, add, or replace a preview by hand: change
the script's tables and run it, as its `tools/README.md` describes. The script takes the
folders of the source files as arguments; ask the user for them.

The Home page's device lineup, `uploads/Home/gnollhack-devices.webp`, shows four screenshots of the
kit: when one of them is replaced, rebuild it with the `wiki_controller_images` skill.

A change to the kit's files is one round in both repositories:

1. Run the script and look at every image it wrote.
2. Update the page from the script's manifest: file names, sizes, and captions.
3. Check that every preview on the page exists, that every file in `uploads/Press Kit/` is
   used, and that every full-size link names a file in the kit repository.
4. Run the closing step of `wiki_editing` section 18.

The page's full-size links work only after the kit repository is pushed, and the ZIP link
only after a release exists. An agent pushes nothing and creates no release: it prints the
commands, kit repository first, then this one.

## What Never Goes on the Page or in the Kit

- A portrait of the key art without the GnollHack logo on it. The artwork is licensed for use
  in connection with GnollHack only.
- A screenshot with an account name or other personal data. Look at each one.
- A path of a shared drive or of a developer's machine.
- A full-size trailer file. The page links the videos.
