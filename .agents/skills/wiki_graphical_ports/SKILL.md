---
name: wiki_graphical_ports
description: "Required before editing Graphical NetHack Ports and Variants.md, any page under Graphical NetHack Ports/, or their scan instructions, Development/AI/Graphical NetHack Ports Scan.md. Covers the seven pages of the list (the hub and its six subpages) and their sections, the link forms between the pages, every icon and where it may appear, the entry format (first line, lead, labeled fact bullets, and the Get it line), the At a Glance tables, the input icons (⌨️, 🖱️, 👆, 🎮) that say which versions fully support keyboard, mouse, touch, and controller as a primary input method of their platforms, the art classes that say where a project's graphics come from, the code signing marks (🛡️, ⭕, ❓) on downloads and where they go, the Artwork and Credits page with its tile set table and reader notes, the Which One to Pick lists (membership, group order, which icons each list shows, the device-only icons, the version lists, the web browser lists, the lists by controls), servers and clients that host several games and the rule that only games shown with tiles count, keeping the pages' own sign explanations and the scan page in step, and check_ports_page.py, which verifies the seven pages against their own entries."
---

# Graphical NetHack Ports and Variants

The list of graphical NetHack ports is seven wiki pages: the hub,
`Graphical NetHack Ports and Variants.md`, and six subpages in `Graphical NetHack Ports/`.
Together they list every NetHack port and variant that can be played with graphics without
compiling anything. Most of the list is derived data: the At a Glance tables, the artwork
table, and the Which One to Pick lists restate, as icons, what the entries say. One fact
changed in an entry usually has to change in five or more places, on three or four of the
pages, and the icon rules differ from list to list. This skill is the full set of rules;
`check_ports_page.py` checks the derived parts against the entries.

## When to Use

Read this skill in full before any edit to:

- `Graphical NetHack Ports and Variants.md` or a page under `Graphical NetHack Ports/`,
  however small, including a single icon.
- `Development/AI/Graphical NetHack Ports Scan.md`, the scan instructions, whose Step 5
  restates the format rules below in shorter form.

A full scan for new and updated projects follows the scan page; this skill governs how the
results are written onto the pages.

## Files

| File | What It Holds |
| :-- | :-- |
| `Graphical NetHack Ports and Variants.md` | The hub: how to use the list, with a link to Which One to Pick and to each of the three entry pages, the At a Glance tables, the icon definitions, Most Developed Interfaces, a link to each of the other two subpages, and what the list holds. |
| `Graphical NetHack Ports/Online Stores.md` | The entries of the projects that have a listing in an online store. |
| `Graphical NetHack Ports/Install on Your Device.md` | The entries of the other projects that are installed. |
| `Graphical NetHack Ports/Play in a Web Browser.md` | The Safari warning and the entries of the browser versions. |
| `Graphical NetHack Ports/Which One to Pick.md` | The index of the lists, their explanation, and the pick lists. |
| `Graphical NetHack Ports/Artwork and Credits.md` | The artwork table and the tile set table. |
| `Graphical NetHack Ports/Unmaintained and Not Listed.md` | The Unmaintained and Not Listed table: projects that were checked and left out. |
| `Development/AI/Graphical NetHack Ports Scan.md` | The scan procedure: listing criteria, status rules, the save risk, mobile controls, and input support tests, where to search, and the report. Its Step 5 summarizes this skill. |
| `Development/AI Instructions.md` | The copiable prompt that starts a scan. |
| `.agents/skills/wiki_graphical_ports/check_ports_page.py` | The checker. |

The format exists in four places: this skill, the scan page's Step 5 (with examples quoted
from the pages), the "Order and Signs" section on Which One to Pick, with its two tables, and
the checker. A change to a rule changes all four in the same session; see
[Changing a Rule](#changing-a-rule).

## Page Structure

The pages and their sections, in order. Do not add, remove, rename, or reorder pages,
sections, lists, or list headings, and do not move a section from one page to another,
without the user's request.

Every subpage starts with its `H1` title on the first line, then a one-line
`> 👉 **...**` ingress, and ends with `## 📅 Validity`. The hub has no `H1`; its title comes
from its file name. The Validity section of each of the seven pages holds the same
`**Last web scan:** Month D, YYYY.` line. Change the date only when a full scan ran, never
for an ordinary edit, and then on all seven pages.

Online Stores, Install on Your Device, and Play in a Web Browser are the three entry pages.
On an entry page:

- Every `##` heading is an entry, named for its project and written without an icon, such
  as `## GnollHack`. There is no heading over the entries, and no heading is deeper than
  `##`.
- `## 📅 Validity` is the last section, and the only `##` heading that is not an entry.
- The entry headings are an exception to the wiki's rule that a `##` heading gets an icon,
  and `wiki_editing` section 9 lists it. These pages give icons fixed meanings, and the line
  under each entry heading starts with them, so an icon in the heading would read as one
  more sign.
- The checker reads every `##` heading of an entry page as an entry. Another section on an
  entry page, such as Learn More, needs the user's request, and its name in the checker's
  `NOT_ENTRIES` set; without that, the checker reports an entry with no first line.

### The Hub

`Graphical NetHack Ports and Variants.md`:

1. **Ingress.**
2. **One paragraph without a heading** that says what the list gathers.
3. **🧭 How to Use This List.** Four bullets, one per task, each starting with a bold label
   and then its link: pick a port (Which One to Pick), compare all projects (At a Glance and
   Icons Used in This List), read about a project and get it, and check controls and saves
   (the Input and Runs On columns). The third bullet holds three nested bullets, one per
   entry page, each a bold link to the page, a dash, and what the page holds. This is the
   hub's only link section for Which One to Pick, Online Stores, Install on Your Device, and
   Play in a Web Browser; keep each bullet to one or two sentences.
4. **📋 At a Glance.** Two tables, In Active Development and Maintained (🟢 🟡) and
   Experiments (🧪), with one row per project. Every column heading except Price links its
   group in Icons Used in This List; Price is the only unlinked heading.
5. **🔣 Icons Used in This List.** One group per linked At a Glance column: Port or Variant,
   Game, Get It, Status, Since, Audio, Art, Input, Runs On. Each group holds a table of its
   icons, except Since, which has no icons: it is one paragraph, without a table, that says
   what the year means (see [Since](#since)). This is where each icon is defined for
   readers of all seven pages. The Input part holds two tables: the icon meanings, and the
   primary input methods of each platform. Its last subsection is `### Platform Notes`: the
   meaning of the Mac and browser platform names, and the signing checks.
6. **🏆 Most Developed Interfaces.** An editorial judgment. Never add or remove a project
   without the user; suggest it instead.
7. **🔴 Unmaintained and Not Listed.** One bullet linking the Unmaintained and Not Listed
   page.
8. **🎨 Artwork and Credits Details.** One bullet linking Artwork and Credits.
9. **📖 About This List.** The listing criteria in short, under `### Listing Criteria`, and
   which page holds which entries and how they are ordered and placed, under
   `### Structure of the List`. The bullet list of `### Listing Criteria` holds "has been
   updated since [Month Year]", two years before the last scan. A `> ℹ️ **Note:**` callout
   at the end of `### Listing Criteria` says why Pathos: NetHack Codex is not listed, and
   that this is no judgment of its quality; keep it.
10. **📖 Learn More.**
11. **📅 Validity.**

Sections 7 and 8 are the hub's links to the other two subpages: a bold link to the page, a
dash, and what the page holds.

### Online Stores

`Graphical NetHack Ports/Online Stores.md`, with the title
`# Graphical NetHack Ports in Online Stores`:

1. **Ingress**, and a paragraph that links the icon definitions and At a Glance on the hub
   and the Install on Your Device and Play in a Web Browser pages.
2. **The entries** of the projects that have a listing in an online store, itch.io
   included, one `##` heading each.
3. **📅 Validity.**

### Install on Your Device

`Graphical NetHack Ports/Install on Your Device.md`, with the title
`# Graphical NetHack Ports to Install on Your Device`:

1. **Ingress**, and a paragraph that links the icon definitions and At a Glance on the hub
   and the Online Stores and Play in a Web Browser pages.
2. **The entries** of the other installable projects, one `##` heading each.
3. **📅 Validity.**

### Play in a Web Browser

`Graphical NetHack Ports/Play in a Web Browser.md`, with the title
`# Graphical NetHack Ports to Play in a Web Browser`:

1. **Ingress**, then the Safari warning callout, which names the browser versions that keep
   their games on a server, and a paragraph that links the icon definitions and At a Glance
   on the hub and the Online Stores and Install on Your Device pages.
2. **The entries** of the browser versions, one `##` heading each.
3. **📅 Validity.**

### Which One to Pick

`Graphical NetHack Ports/Which One to Pick.md`, with the title
`# Which Graphical NetHack Port to Pick?`:

1. **Ingress.**
2. **🧭 Jump to a List.** One `###` heading per group that holds lists, in page order, with
   no icon, whose text is a link to the group, such as `### [[By Device|#by-device-1]]`.
   Under it, one bullet per list of the group, in page order, each a link to the list and
   nothing else. The heading here comes first on the page and takes the plain anchor, so
   the anchor of the group's own `##` heading ends in `-1`. The section starts with a
   `> ℹ️ **Note:**` callout that links Order and Signs.
3. **🔣 Order and Signs**, with `### Signs`, which holds a sentence on the dot, the Signs
   table, the exceptions table, and the sentence after them.
4. **🔌 By Device**, **🕹️ By Controls** (a sentence that says what its lists hold, then Game
   controller, Mouse, and Touch screen), **🎲 By Game**, **💬 By Language** (which holds only
   "Non-English text"), **🖼️ By Look and Sound** (which holds "Original artwork"), and
   **🌐 Online Play.** The lists, each a `###` heading followed by numbered items. The
   "Competing on the NetHack Scoreboard or in Junethack" list is followed by a paragraph on
   the two sites, one `- **Name:**` bullet per listed project that says how its games count,
   and a paragraph on the other projects.
5. **✈️ Offline Play.**
6. **📅 Validity.**

### Artwork and Credits

`Graphical NetHack Ports/Artwork and Credits.md`, with the title
`# Artwork and Credits of Graphical NetHack Ports`:

1. **Ingress**, and a paragraph that links the icon definitions on the hub.
2. **🎨 Artwork by Project.** One row per project saying where its graphics come from and
   who made them.
3. **🧩 Tile Sets Shared by Several Projects**, with its table, the sentence under it, and
   the note callout. See [Artwork](#artwork).
4. **📅 Validity.**

### Unmaintained and Not Listed

`Graphical NetHack Ports/Unmaintained and Not Listed.md`, with the title
`# Unmaintained and Unlisted Graphical NetHack Ports`:

1. **Ingress**, and a paragraph that links About This List and At a Glance on the hub.
2. **🔴 Projects Left Out.** A sentence on unmaintained ports, then the Unmaintained and
   Not Listed table, `| Project | Why It Is Not Listed |`, with the project names in bold
   and no links. A reason that names a listed project, such as a successor, links its entry
   on the page that holds it. The table also holds the projects left out for their content
   (see [Content](#content)), whose rows have no 🔴 icon and no link.
3. **📅 Validity.**

## Links Between the Pages

A link to something on the same page is always `[[Name|#anchor]]`, and never names its own
page. A link to another of the seven pages has one of these forms:

- An entry of a project with a store listing:
  `[[Name|/Graphical NetHack Ports/Online Stores#anchor]]`
- Any other installable entry:
  `[[Name|/Graphical NetHack Ports/Install on Your Device#anchor]]`
- A browser entry: `[[Name|/Graphical NetHack Ports/Play in a Web Browser#anchor]]`
- The tile set table:
  `[[Tile Sets Shared by Several Projects|/Graphical NetHack Ports/Artwork and Credits#tile-sets-shared-by-several-projects]]`
- A hub section, such as Icons Used in This List, At a Glance, or Most Developed Interfaces:
  `[[Name|/Graphical NetHack Ports and Variants#anchor]]`
- A section of Which One to Pick: `[[Name|/Graphical NetHack Ports/Which One to Pick#anchor]]`.
  A list is linked the same way, by its heading's anchor, such as
  `[[Android phone or tablet|/Graphical NetHack Ports/Which One to Pick#android-phone-or-tablet]]`.
- A whole subpage: `[[/Graphical NetHack Ports/Online Stores]]`,
  `[[/Graphical NetHack Ports/Install on Your Device]]`,
  `[[/Graphical NetHack Ports/Play in a Web Browser]]`,
  `[[/Graphical NetHack Ports/Artwork and Credits]]`,
  `[[/Graphical NetHack Ports/Unmaintained and Not Listed]]`, and
  `[[Which One to Pick?|/Graphical NetHack Ports/Which One to Pick]]`

Rules:

- **A link to an entry names the page that holds the entry.** The At a Glance rows, the
  artwork rows, the list items, and an entry that mentions another entry all follow this,
  so the same project is linked the same way everywhere. Entries link each other across the
  three entry pages: a browser entry that says "The browser version of BlissHack" links
  Install on Your Device, and one that says "The browser version of NetHack Animated" links
  Online Stores.
- **An entry that moves takes its links with it.** When a project gains or loses a store
  listing, its entry moves between Online Stores and Install on Your Device, and the page
  part of every link to it changes: the At a Glance row, the artwork row, the list items,
  and the entries that mention it. The checker reports each link that still names the other
  page.
- **The six subpages are pages, not sections.** No anchor is named for a subpage: anchors
  such as `#play-in-a-web-browser`, `#which-one-to-pick`, and `#artwork-and-credits` do not
  exist, and `#unmaintained-and-not-listed` on the hub names only its link section. Link the
  page.
- **A subpage links a page in the wiki's root with a leading slash**, such as `[[/Credits]]`
  and `[[/Junethack]]`, because the subpages are in a folder. The hub, which is in the
  root, writes `[[Credits]]`.
- The hub links each subpage at least once: Which One to Pick and the three entry pages in
  How to Use This List, and the other two in its link sections (see [The Hub](#the-hub)).

## What Gets Listed

An entry must run on the NetHack code base, show the game with graphics, be installable or
playable without compiling, have been updated within two years, and not be superseded. The
scan page's Listing Criteria and Status Rules are the full definitions; apply them, do not
restate them differently here or on the pages.

A fork by someone other than the original developer is a new project. Its status is judged
from its own first public build, and it does not inherit the history of the project it was
forked from. Only a project that its original developer moved to a new repository or to a
new NetHack version keeps its whole history.

### Content

- The list holds only games that are legal and safe for work: no sexual content in the
  graphics, no sexual content involving children in any form, and nothing else illegal. Text
  sexual content like NetHack's own succubi and incubi does not exclude a project; ask the
  user about text that is much more explicit. Minor copyright or license questions are not
  content exclusions; they follow [Artwork](#artwork).
- The rule covers every port, launcher, tile set, web version, and client of an excluded game.
  A multi-game server stays listed, but never names an excluded game.
- Such a project appears only in the Unmaintained and Not Listed table, with the fixed reason
  that the scan page's Projects Left Out for Their Content section gives, and nowhere else on
  the seven pages. The pages never describe the content.
- SLASH'EM Extended and SLEX-Tiled are excluded. The rule is the user's editorial decision;
  never relist such a project, and ask the user when a case is unclear.

### Servers and Clients That Host Several Games

A public server, its web terminal, or a client for it, such as the Hardfought and NAO web
terminals and the NetHack Tiles Client, plays many games but draws only some of them with
tiles. The graphics criterion applies to each game separately:

- **Count only the games it shows with tiles.** A version or variant it shows as text only
  gets no ✅ or 🕰️ icon, is left out of the At a Glance Game cell, and is left out of every
  Which One to Pick list that is about that game.
- **Say so in the entry.** The entry names the games that have tiles and says that the others
  are shown as text only, naming the text-only versions without an icon.
- **Explain a gap in a list.** When a server hosts a game that a list is about but shows it
  as text only, add one sentence under that list saying so, as the older-version list does for
  the Hardfought web terminal.
- **Never infer tile support from hosting.** A server hosting a game says nothing about its
  tiles. Check the evidence each time:
  - Hardfought web terminal: the tileset menu at the top of `https://www.hardfought.org/hterm/`.
    Read the menu's options, not the page text; each option is one game.
  - NAO web terminal: the tile set choices of its web terminal.
  - NetHack Tiles Client: the tile sets its README lists. It paints tiles only for games it
    ships a tile sheet for, and only with `OPTIONS=vt_tiledata` and `OPTIONS=windowtype:tty`
    on the server.
  - Tile data in a terminal comes from NetHack's `vt_tiledata` escape codes, which NetHack
    3.4.3 does not have.
- **Confirm hosting, too.** To confirm that a server hosts a version at all, use the server's
  own pages, or the recent games on `https://nethackscoreboard.org/`, which show the server and
  the version of each game.

## Icons

Each icon has a fixed meaning and a fixed set of places. Never put an icon anywhere not
listed here.

| Icon | Meaning | Where It Goes |
| :-: | :-- | :-- |
| ⭐ | In "Most Developed Interfaces" | Entry first line (first token), At a Glance first cell, every list item. |
| ⚡ | Listed on Steam, Google Play, or the App Store; itch.io does not count | Store entry first line (after ⭐), At a Glance first cell, every list item. |
| ✅ | Plays the current vanilla release | After each current version in an entry description, the Game cell, list items (see below). |
| 🕰️ | Plays an older vanilla version | Same places as ✅. |
| 🏪 💾 🌍 | Store listing, download without a store, browser version | Get It cell. 🌍 also on list items that link to a browser entry. |
| 🟢 🟡 🧪 | In active development, Maintained, Experiment | Entry first line with the status name, Status cell. |
| 🔴 | Unmaintained | The Unmaintained and Not Listed table only. |
| 🎵 🔇 | Music and sound effects; anything less | Entry first line (fourth field), Audio cell. 🎵 also on list items. |
| 🎨 | Original artwork: made for the project | Entry first line (fifth field), Art cells of At a Glance and of the artwork table. As the first art icon, also on every list item. |
| 🤖 | AI-made artwork, as the project states | Entry first line (fifth field), the two Art cells. |
| 🧩 | Existing tile sets, stock or community | Entry first line (fifth field), the two Art cells, Art cell of the tile set table. |
| 📦 | Generic asset pack, not made for NetHack | Same places as 🧩. |
| ⚖️ | Borrowed art, by its maker's own account | Same places as 🧩, and in the reader notes that explain it; see [Notes for the Reader](#notes-for-the-reader). |
| ❔ | Origin of the graphics not stated | Entry first line (fifth field, first icon only), the two Art cells. |
| ⌨️ 🖱️ 👆 🎮 | Full support for keyboard, mouse, touch, controller on a platform where the method is primary; see [Input](#input) | Entry first line (sixth field), Input cell of At a Glance. Never on a list item, and never in Runs On. |
| 📱 | Runs on a Mac only as the iPhone and iPad app | Entry first line marks, Runs On after `macOS`, the Mac list only. |
| 🔠 | Not a full mobile port: on-screen keypad or keyboard; never with 👆 | Entry first line marks, Runs On after the platform, the phone, tablet, and mobile web browser lists only. |
| 🖥️ | Browser version with no touch controls | Browser entry first line marks, Runs On after the platform, every list item that links to that browser entry. |
| ☁️ | Browser saves can be lost, but a mode or setting keeps games on its server; replaces ⚠️ | Browser entry first line marks, Runs On after the platform, every list item that links to that entry, except in the offline list, where it becomes ⚠️. |
| ⚠️ | Saved games can be lost | Entry first line marks, Runs On after the platform, every list item that links to that entry. |
| 🛡️ | Signed: passes the platform's publisher check | Link lines after a signable platform, Runs On after the platform (first mark), items of the iPhone or iPad, Android, Mac, and Windows PC lists only. See [Code Signing](#code-signing). |
| ❓ | Signature not confirmed | Same places as 🛡️. Never for iPhone or iPad. |
| ⭕ | Not signed | Same places as 🛡️. Never for iPhone or iPad. |

- 🕰️, ⌨️, 🖱️, 🖥️, ☁️, ⚠️, ⚖️, and 🛡️ are always written with the emoji variation selector,
  U+FE0F, as they appear on the pages. Copy them from a page; the checker flags a bare one.
  👆, 🎮, and 🔠 have none.
- The definitions readers see are in the Icons Used in This List tables on the hub and in
  the Signs table on Which One to Pick. When the meaning of an icon changes, change both.
- The Unmaintained and Not Listed table and running text outside the entries' descriptions
  get no version icons.
- ✅ covers every release of the current version line, now NetHack 5.0.x: a port of NetHack
  5.0.0 keeps ✅ after 5.0.1 is out. An entry's description names the exact release, such as
  "NetHack 5.0.1 ✅", once the project's own pages or its public games confirm that it plays
  the final release; development code from before the release does not count. The Game cells
  and list titles name the version line only, such as `Vanilla 5.0 ✅`.
- When the DevTeam publishes a release of a new version line, such as one after 5.0.x: every
  older version moves to 🕰️ (entries, Game cells, list items), the Game table in Icons Used
  in This List names the new version, the title of the current-version list (now "Vanilla
  NetHack 5.0"), its link in Jump to a List, whose anchor changes with the title, and the ✅
  row of the Signs table name it, and the projects that do not play it move to the
  older-version list.

## Entries

```markdown
## iNethack2

⚡ 🟡 Maintained · Since 2015 · Free · 🔇 · 🧩 📦 ⚖️ · — · 📱 🔠

An iOS port of vanilla NetHack 3.6.7 🕰️ with several tile sets and an ASCII mode.

- **Art icons:** 📦 is for the NetHack Modern tile set and ⚖️ for Nevanda, two of its tile sets; see [[Tile Sets Shared by Several Projects|/Graphical NetHack Ports/Artwork and Credits#tile-sets-shared-by-several-projects]].
- **Controls:** You move by tapping the map, and commands come from a shortcut bar and from the iOS keyboard, which the bar opens; a direction keypad appears when the game asks for a direction.
- **Requirements:** It has no native macOS version; on a Mac with Apple silicon, it runs as the iPhone and iPad app.
- **Development:** Last updated in March 2025.

**Get it:**

- [App Store](https://apps.apple.com/app/inethack2/id962114968): iPhone 🛡️, iPad 🛡️, macOS (as the iPhone and iPad app) 🛡️
```

- **Name.** The heading is a `##` heading that holds the project's name and no icon. Forks
  that share a name are told apart by the developer's GitHub user name in parentheses after
  the name, such as `NetHack Android (JodiJodington)` and `NetHack Android (skwidge)`.
- **Placement.** A project with a listing in an online store, itch.io included, has its
  installable entry on Online Stores, with its other downloads listed there too. Every
  other installable project has its entry on Install on Your Device. A browser version gets
  its own entry on Play in a Web Browser, so one project can have two entries, on two
  pages. Entries are alphabetical on each page, case-insensitively.
  - When a project gains or loses a store listing, its entry moves to the other of the two
    pages, and every link to it changes; see
    [Links Between the Pages](#links-between-the-pages).
  - A listing that is only in open testing or early access on Google Play, or the like in
    another store, is not a store listing: no ⚡, no 🏪, and no store link until it is
    released. The entry may say that a test is running.
- **First line.**
  `[⭐ ][⚡ ]<status icon> <status name> · Since <year> · <price> · <audio icon> · <art icons> · <input icons>[ · <marks>]`,
  with ` · ` (U+00B7) between fields, such as
  `⭐ ⚡ 🟢 **In active development** · Since 2019 · Free · 🎵 · 🎨 · ⌨️ 🖱️ 👆 🎮`,
  `🟢 **In active development** · Since 2018 · Free · 🔇 · 🧩 · ⌨️`, or
  `🧪 **Experiment** · Since 2026 · Free · 🔇 · 🎨 · ⌨️ 🖱️ · 🔠 ☁️`:
  - The status names are `**In active development**`, `Maintained`, and `**Experiment**`,
    each with its own icon.
  - `Since <year>` is the entry's Since field: the word `Since`, in plain text and never
    bold, and the four-digit year work on the project began, as [Since](#since) defines it.
    The field is mandatory.
  - ⚡ appears only on Online Stores entries.
  - The art icons are the entry's Art field: one or more art icons separated by single
    spaces, as [The Art Field](#the-art-field) defines them. The field is mandatory.
  - The input icons are the entry's Input field: those of ⌨️ 🖱️ 👆 🎮 that this version
    fully supports as a primary input method of one of its platforms, in that order,
    separated by single spaces, or `—` (U+2014) alone when it has none of them, as
    [Input](#input) defines them. The field is mandatory.
  - The marks are 📱, 🔠, 🖥️, ☁️, and ⚠️, in that order, each once, for this entry's own
    version only: an installable entry does not get the ⚠️ of its browser version. 🖥️ and ☁️
    are only for browser entries, and an entry never has both ☁️ and ⚠️.
  - The first line never holds a signing mark.
- **Lead.** One paragraph of one or two sentences, at most 300 visible characters, directly
  after the first line. It says what the project is, which version or variant it plays, and
  the one or two things that set it apart from the other projects on the list: features the
  project's own pages state, never a ranking. No bold. A browser entry of a project that
  also has an installable entry starts "The browser version of [[Name|Page#anchor]]."
- **Version icons.** Each vanilla version the project shows with graphics is followed by its
  icon, such as "vanilla NetHack 5.0 ✅, NetHack 3.6.7 🕰️, and SLASH'EM", in the lead, or in
  the `Game` bullet when it is a second version or a companion app, as "Amphitere Classic, a
  separate app that plays NetHack 3.6.7 🕰️" is. A version shown as text only gets no icon.
- **Fact bullets.** Everything else goes in `- **Label:** text` bullets after the lead: one
  bullet per label, each label at most once, only the labels that apply, in the order of the
  label table under [The Fact Bullets](#the-fact-bullets). A bullet is one or two sentences,
  at most 400 visible characters. Every entry has at least the `Controls` bullet. An entry
  holds no table and no second plain paragraph.
- **Visible characters** are counted after replacing `[[Text|Target]]` with `Text`,
  `[[Target]]` with `Target`, and `[text](url)` with `text`, and without the `- **Label:** `
  prefix.
- **Warning callout.** A risk other than browser saves gets a `> ⚠️ **Warning:**` callout
  after the fact bullets and before the `**Get it:**` line.
- **`**Get it:**` line.** It stands on its own line before the link list of every entry,
  with or without fact bullets. Two bullet lists separated only by a blank line render as
  one list, so the line is what keeps the fact bullets and the links apart; its name matches
  the Get It column of At a Glance.
- **Art credit.** An entry whose first art icon is 🎨 or 🤖 names who made the art in one
  clause, when the project credits someone, such as "with a painted tile set by Kevin Tam in
  64- and 128-pixel sizes". The clause goes in the lead or under `Graphics`. The GnollHack
  entry says that its graphics are hand-drawn by the game's own team of artists and links
  [[/Credits]]; it never names an individual artist. An entry whose Art field has ⚖️ has the
  `Art icons` bullet described in [Notes for the Reader](#notes-for-the-reader).
- **Link list.** One line per place to get it: `- [Site](URL): Platforms`. Use the list's
  platform names exactly, because readers and the checker rely on them:
  - `macOS` is any Mac version and means Apple silicon only.
  - `macOS (Apple silicon and Intel)` is a native Mac app that also has a build for Intel
    Macs: a universal build, or a separate Intel download. Use it only on evidence from the
    project's own pages.
  - `macOS (as the iPhone and iPad app)` is the App Store app on a Mac; a project that also
    has a native Mac app names where it is, such as
    `macOS (as the iPhone and iPad app; the native macOS version is on Steam)`.
  - Never write `Apple silicon Mac`, `macOS (Apple silicon)`, or a version requirement as the
    platform; a requirement goes in the `Requirements` bullet, such as `**Requirements:** macOS 12 or later.`
  - `Desktop and mobile web browsers` means it can be played by touch on a phone.
  - `Desktop web browsers, tablets held sideways` means tablets but not phones.
  - `Desktop web browsers` means it needs a keyboard or mouse; such an entry is marked 🖥️.
  - **Signing marks.** On an installable entry, every signable platform (see
    [Code Signing](#code-signing)) is followed by exactly one mark, 🛡️, ❓, or ⭕, after the
    whole platform name, such as `- [Steam](...): Windows 🛡️, macOS 🛡️, Linux, Steam Deck` or
    `- [GitHub](...): Windows ⭕, macOS (Apple silicon and Intel) 🛡️, Linux`. iPhone and iPad
    are always 🛡️. No other platform gets a mark, and a browser entry gets none. Each link line
    is marked on its own evidence, because signing differs between a project's downloads.
- **No source code references, no invented facts.** Every statement comes from the project's
  own pages; see `wiki_editing`.

### The Fact Bullets

The labels, in the order they appear in an entry. No other label is used.

| # | Label | Holds |
| :-: | :-- | :-- |
| 1 | `Game` | Further versions and how they are chosen, a companion app, which games a server or client shows with tiles and which as text only, the rule changes of a fork. |
| 2 | `Graphics` | The look the game starts with, the tile sets that can be selected, views, animations, and who made the art, with its attribution ("by the project's own account", "its itch.io page discloses"). |
| 3 | `Art icons` | The sentence that says what a ⚖️, or a later 📦 or 🤖 from a reused tile set, is for, with its link to the tile set table; see [Notes for the Reader](#notes-for-the-reader). |
| 4 | `Features` | What the interface adds: helpers, status displays, action bars, paper dolls, bones codes, optional starts. |
| 5 | `Sound` | What the 🎵 or 🔇 of the first line stands for here. |
| 6 | `Languages` | Languages other than English, and how they are chosen. |
| 7 | `Controls` | How it is played with each input method the first line shows, a secondary input method the version supports, such as a physical keyboard on Android, what is missing where that helps the reader, the on-screen keypad or keyboard, and how a browser version plays on a phone. |
| 8 | `Saves` | Where saves are kept, export and import, automatic saving, cloud saves. |
| 9 | `Online play` | Accounts, and what the server offers: high scores, replays, spectating, shared bones. |
| 10 | `Offline play` | Browser entries only: that the version plays without a connection, and how. Used only when it does. |
| 11 | `Requirements` | System version, hardware, an account, homebrew or a flash cart, options that must be set on a server. |
| 12 | `Install` | The form of the download, how it is started, sideloading and signing facts of this download. |
| 13 | `Development` | Stage (alpha, beta, pre-release), last update, lineage, an untested build, an announced version. |
| 14 | `Name` | That it is not related to a project with a similar name. |

- **Wording.** Write full sentences, except where the label already is the subject: then a
  noun phrase or a predicate may follow, such as `**Requirements:** Android 13 or later.` or
  `**Saves:** Kept in the browser, with no export.` Start the text with a capital letter and
  end it with a period.
- **A fact that fits two labels** goes under the earlier one, except that anything about
  losing or keeping saves goes under `Saves`: that a version must be uninstalled before a
  newer one is installed, which deletes the saved games, is a `Saves` fact.
- **Attribution stays with the fact.** A phrase such as "by its author's account", "by the
  project's own tile set notes", or "the site says" moves with its sentence; see
  [Evidence](#evidence).
- **Mandatory bullets:**
  - Every entry has `Controls`. It covers each input icon of the first line, and may say what is
    missing, in neutral words: what works, not that a port is awkward. It may also name a
    secondary input method the version supports, such as a physical keyboard on Android;
    this is the only place where secondary support appears (see [Input](#input)). A browser
    entry also says how it is played on a phone, or that it needs a keyboard.
  - A browser entry marked ⚠️ or ☁️ has `Saves`: where its saves are kept and how to export
    them.
  - In an entry marked 🔠, `Controls` says what the keypad or keyboard is.
  - An entry whose Art field has a later ⚖️ has `Art icons`, with the tile set table link in
    it.
  - An installable entry marked ⚠️ that has no warning callout, as NetHack Animated is, has
    `Saves`.
- `Offline play` decides membership of the offline list; see
  [List Membership](#list-membership).
- A price is written once in an entry, as `US$5.99` is in the NetHack Browser Edition entry:
  two `$` in one paragraph or bullet render as a formula.

## At a Glance

```markdown
| [[Port or Variant|#port-or-variant]] | [[Game|#game]] | [[Get It|#get-it]] | [[Status|#status]] | [[Since|#since]] | [[Audio|#audio]] | [[Art|#art]] | [[Input|#input]] | Price | [[Runs On|#runs-on]] |
| [[NetHack 3D|/Graphical NetHack Ports/Install on Your Device#nethack-3d]] ⭐ | Vanilla 5.0 ✅, 3.6.7 🕰️, variant (SLASH'EM) | 💾 [[🌍|/Graphical NetHack Ports/Play in a Web Browser#nethack-3d-web-version]] | 🟢 | 2025 | 🔇 | 🧩 📦 ⚖️ | ⌨️ 🖱️ 👆 🎮 | Free | Windows ⭕, macOS (Apple silicon and Intel) ⭕, ..., desktop and mobile web browsers ⚠️ |
```

- **Two tables**, on the hub, under `## 📋 At a Glance`: `### In Active Development and
  Maintained`, then `### Experiments`, with no icons in the headings. Before the first
  heading, one paragraph says that the first table lists the projects that have had public
  builds for at least nine months and the second the experiments, whose first public build
  is less than nine months old.
- **One row per project**, across both tables, in the table of its status: 🟢 and 🟡 in the
  first, 🧪 in the second. Each table is alphabetical by name, case-insensitively. A project
  with two entries has one row.
- **When an experiment becomes In active development or Maintained**, its row moves to the
  first table, in its alphabetical place, with only its Status cell changed. A row never
  moves back, since a project's first public build only gets older.
- **Both tables have the same ten columns**, Status included, although every Status cell of
  the Experiments table is 🧪: the icon definitions are grouped by column, and a row that
  moves keeps its shape.
- **Header row.** Both tables have the same header row. Every column heading except `Price`
  links the column's group in Icons Used in This List, as `[[Game|#game]]` and
  `[[Since|#since]]`; the checker compares the row with `GLANCE_HEADER`.
- **Port or Variant.** A link to the installable entry on Online Stores or Install on Your
  Device, or to the browser entry on Play in a Web Browser when there is no other, then
  ` ⭐` and ` ⚡` when the project has them.
- **Game.**
  - A vanilla port: `Vanilla` and every version it shows with graphics, each with its icon,
    such as `Vanilla 5.0 ✅, 3.6.7 🕰️` or `Vanilla 5.0 ✅ (Japanese)`.
  - A variant: `Variant`. Its own name is not repeated; the first cell already holds it.
  - A port of another variant: `Variant` and the variant's name in parentheses, without an
    icon, such as `Variant (EvilHack)`. After vanilla versions it is lowercase, such as
    `Vanilla 5.0 ✅, 3.6.7 🕰️, variant (SLASH'EM)`.
  - A server or a client: the vanilla versions it shows with tiles, then `variants` when it
    shows any variant with tiles, such as `Vanilla 5.0 ✅, variants` or `Vanilla 5.0 ✅, 3.6 🕰️`.
- **Get It.** 🏪, 💾, 🌍, one for each way to get it. When the project has both an installable
  and a browser entry, the 🌍 links to the browser entry:
  `[[🌍|/Graphical NetHack Ports/Play in a Web Browser#name-web-version]]`.
- **Status** and **Audio.** The icon only, copied from the entry the row links to.
- **Since.** The bare year of the entry the row links to, such as `2019`, directly after the
  Status cell. The column is centered (`:-:`).
- **Art.** The Art field of the entry the row links to, with the same icons in the same
  order. The column is centered (`:-:`).
- **Input.** Every input icon that any of the project's entries has, in the order of the field,
  or `—` when they have none, so it shows primary input methods only. The column is centered
  (`:-:`).
- **Runs On.** The platforms of all the project's entries. Each platform whose version is
  marked gets its marks after it: the signing mark first, then 📱, 🔠 or 🖥️, then ☁️ or ⚠️ last,
  such as `Android 🛡️ 🔠 ⚠️` and `macOS 🛡️ 📱`. 📱 follows
  `macOS` only when the project has no native Mac app. Each signable platform carries the
  **best** signing mark among the project's link lines for that platform, in the order 🛡️, then
  ❓, then ⭕: GnollHack's Windows is 🛡️ because of Steam, although its GitHub MSIX is ⭕. No
  other platform carries one. `macOS` is written
  `macOS (Apple silicon and Intel)` when any of the project's entries names it, and never with
  the parenthesis `(as the iPhone and iPad app)`.

## Since

The Since year is the year work on the project began, taken from the project's own pages.
It stands in the second field of every entry's first line, as `Since 2019`, and in the
Since column of At a Glance, as the bare year. The `### Since` paragraph in Icons Used in
This List on the hub tells readers what it means.

- **Evidence**, in order of preference; the earliest year they show is used:
  1. The project's own statement of when work began: README, website, store page, release
     notes, developer blog.
  2. The first commit of its own in its repository. A GitHub repository's creation date is
     only a lead: NetHackDS's repository dates from 2018, while its developer's older
     repository and release notes start in 2007.
  3. The first public build, which the scan already establishes for the status rules. Every
     listed project has one, so every project has a year, and there is no "unknown" value.
- **A third party's claim** (NetHackWiki, a forum post, a review) never sets the year. It
  goes in the report to the user.
- **Dated only by its first public build.** A project whose pages suggest longer development
  without giving a year gets the year of its first public build. Name it in the report.
- **Forks and moves** follow the status rule under [What Gets Listed](#what-gets-listed). A
  fork by someone other than the original developer counts from the fork's own start:
  NetHack Android (skwidge) is 2026, not the year of gurrhack's port. A project that its
  original developer moved to a new repository or a new NetHack version keeps its first
  year.
- **One year per project.** A project's installable entry and its browser entry carry the
  same year, the project's, as they carry the same Art field.
- **Special cases:**
  - `NetHack 5.0 (official)` is 1987, the year of NetHack's first release, by the Guidebook
    on nethack.org, and not the year its tiled interface first shipped.
  - A web terminal of a public server (Hardfought, NAO, zwarfhack.org) takes the year the
    web terminal itself began, not the year the server was founded, because the entry is
    the terminal. When the server's pages do not date the terminal, its first public build
    applies.
  - A variant's own entry (EvilHack, NerfHack, xNetHack, GnollHack) takes the year the
    variant's development began. A port of a variant by someone else, such as EvilHack for
    Android, takes its own.
- **Written once in an entry.** The year is in the first line only. Neither the lead nor
  the `Development` bullet repeats it with a phrase such as "developed since 2007".
- **Most Developed Interfaces** on the hub says "developed since" and a year for each of
  its projects. Those clauses must agree with the Since year; the checker does not read
  them.

## Input

The Input field of an entry says which input methods its version fully supports as a
primary input method: an entry gets an input icon only when its version fully supports the
method on at least one of its own platforms where the method is primary, as
[Primary and Secondary Input Methods](#primary-and-secondary-input-methods) defines it. The
Input column of At a Glance and the By Controls lists on Which One to Pick restate the
field.

| Icon | Name | A Version Gets It When |
| :-: | :-- | :-- |
| ⌨️ | Keyboard | The whole game can be played with a physical keyboard alone. |
| 🖱️ | Mouse | The interface is designed for the mouse: moving, common commands, menus, and prompts all work with it, through things such as clickable commands, context menus, or toolbars. The other hand may use some keys. Click-to-travel, menu clicks, or wheel zoom alone do not count. |
| 👆 | Touch | The whole game can be played by touch alone, with controls made for touch: you move by tapping or swiping the map, and commands come from menus and buttons. An on-screen keyboard may be needed for text, such as names and wishes, but not for common commands. A version marked 🔠 never gets it. |
| 🎮 | Controller | The whole game can be played with a game controller, with controls designed for it. The built-in buttons of a handheld console count. A layout that only maps keys to buttons, such as a generic Steam Input profile, does not. |

- **Full support or close to it.** Partial support gets no icon, and the `Controls` bullet may
  mention it, as the We Are Hack entry does for its gamepad.
- **Evidence.** An icon rests on the project's own pages, its source code, or a test of the
  browser version. Without evidence there is no icon; name the case in the report, not on the
  pages.
- **This entry's version only.** An installable entry does not get an icon for its browser
  version, or the other way around.
- **👆 is primary on mobile platforms, desktop platforms, and the Steam Deck.** It never
  appears with 🖥️ or 🔠. On a desktop platform, it needs evidence that the desktop build itself is
  fully playable by touch. Nintendo DS and Nintendo 3DS do not qualify for 👆.
- **🔠 excludes 👆.** A version that shows an on-screen keypad or direction pad for moving,
  or whose commands need an on-screen keyboard, is marked 🔠 and gets no 👆, even when the
  whole game can be played by touch that way, as in DartHack and Mazes of Menace. Its
  `Controls` bullet says what the keypad or keyboard is. The rule is per entry.
- **NetHack's own Windows interface** gets ⌨️ only: its map takes clicks and its menus can be
  clicked, but its menu bar has no game commands and its prompts are answered with keys. A
  fork that uses it unchanged gets the same.

### Primary and Secondary Input Methods

An input method is primary on a platform that is made for it, and secondary on a platform
where it works but is not what the platform is made for. The classes, with the platform
names as the link lines write them:

| Platform Class | Platform Names | Primary | Secondary |
| :-- | :-- | :-- | :-- |
| Mobile | `Android`, `iPhone`, `iPad`, the mobile half of `Desktop and mobile web browsers`, `tablets held sideways` | 👆 | ⌨️ 🖱️ 🎮 |
| Desktop | `Windows`, `macOS` (every form), `Linux`, `MS-DOS`, `Desktop web browsers`, the desktop half of `Desktop and mobile web browsers` | ⌨️ 🖱️ 👆 🎮 | None |
| Steam Deck | `Steam Deck`, also inside `Linux (including the Steam Deck)` | 👆 🎮 | ⌨️ 🖱️ |
| Console | `Nintendo DS`, `Nintendo 3DS`, `Meta Quest` | 🎮 | ⌨️ 🖱️ 👆 |

- **An icon needs full support on a platform of this entry where the method is primary.**
  The tests of the icon table above do not change.
- **A method fully supported only where it is secondary** gets no icon, is left out of the
  At a Glance Input cell and the By Controls lists, and may be named in `Controls`.
- **An entry whose platforms span classes**, such as GnollHack or Pixel Nethack, takes each
  icon from the platform where it is primary: ⌨️ and 🖱️ from the desktop builds, 👆 from
  Android.
- **A platform new to the list** is added to this table and to `PRIMARY_INPUTS` in the
  checker before an entry uses it.
- **Wording.** The pages say "primary" and "secondary", and never that an input method is
  clunky or awkward on a platform.
- Examples: DartHack is `—` (Android only and marked 🔠; its keyboard and mouse support is
  in `Controls`), Amphitere is `👆`, and the two NetHack Android forks and EvilHack for
  Android are `—`.

## Artwork

The list says where each project's graphics come from: in the Art field of every entry, in
the Art column of At a Glance, and, with credits, on the Artwork and Credits page. These
are statements about other people's work on a site run by a listed project, so every one of
them rests on the project's or the maker's own pages, and the wording blames no one.

### The Classes

| Icon | Class | Applies When |
| :-: | :-- | :-- |
| 🎨 | Original artwork | The graphics were made for this project by its developer or its artists: drawn, painted, modeled, or drawn by the project's own code. Nothing on its pages says they were taken from another work or made with AI. |
| 🤖 | AI-made artwork | Made for this project with AI tools, as the project itself states for its graphics (a store AI disclosure that names graphics, a credits file, a README). Not original artwork. |
| 🧩 | Existing tile sets | The stock NetHack tiles, or community tile sets drawn for NetHack by others. Includes a project that adds some tiles or effects of its own on top; its row names the additions and who made them. |
| 📦 | Generic asset pack | Third-party art that was not made for NetHack, such as tiles from another roguelike, a sprite pack, or an icon library. Also a NetHack tile set that its maker put together mostly from such art, as the NetHack Modern tile set is from the icons of game-icons.net. |
| ⚖️ | Borrowed art | Graphics taken from another game or work that the maker does not own, by the maker's own account, with no permission or license stated. |
| ❔ | Not stated | The project's pages do not say where the default graphics come from or who made them, and its files do not settle it. Use it also when a project without public source names no maker for a look of its own, as WebHack does. |

- **Original project or direct successor.** 🎨 goes only to the project the art was made
  for, to its direct successor (the same project continued under a new version, a new
  repository, or a fork that has taken it over), and to another project by the art's own
  maker. A project by someone else that reuses the art is 🧩, and its row credits the maker.
  Kevin Tam's painted tiles are 🎨 in NetHack Cocoa and in nethack.app, which are both Kevin
  Tam's projects, and 🧩 in DartHack.
- **The stock tiles are 🎨 only in the official NetHack entry**, whose own artwork they are.
- **A reused tile set has its own class.** A tile set made by someone else adds 🧩 to a
  project that offers it, unless its maker's own account puts most of it in another class;
  then it adds that class instead: ⚖️ for Nevanda and ZeldHack, 📦 for the NetHack Modern
  tile set, which is mostly a generic asset pack, and likewise 🤖 for a set that is AI-made. The tile set table records each
  reused tile set's class once, and every project that offers the set takes it from there.
  **Change a tile set's class in the tile set table and in every entry, At a Glance row, and
  artwork row of the projects that offer it, together.** A tile set with no page
  by its maker, such as RZTiles, stays out of the table and adds 🧩 without a credit.

### The Art Field

The Art field of an entry is one or more art icons separated by single spaces:

1. **The first icon is the default look**: what the game is shown with when it is first
   started, with no setting changed. A default look that mixes origins gets the class that
   most of its map, monster, and item graphics belong to, and its artwork row describes the
   mix, as the neohack row does. When no origin clearly makes up most of it, do
   not choose: ask the user.
2. **Further icons are for the other tile sets a player can select**: those shipped with the
   project or offered on its own download page. Each is classed the same way, by what most
   of it is. Add each class that differs from the first icon, once, in the order
   🎨 🤖 🧩 📦 ⚖️.
3. **A project that starts in text**, such as NetHack Android (JodiJodington) and the
   Hardfought and NAO web terminals, has no default look. Its icons are the classes of its tile sets, each once, in
   the same order, and its Notes cell says that it starts in text.
4. **A project whose default differs from game to game**, such as NetHack 3D, takes its first
   icon from the tile set that the current vanilla version starts with, and its Notes cell
   names the game that starts with another class.
5. **A project whose default tile set cannot be established**, such as iNethack2, takes the
   class that most of its tile sets share as its first icon, and its row says that the
   default is not stated.
6. **These add no icon**: an ASCII or text mode, importing a tile sheet of the player's own,
   a splash screen or other art that the game is not played with, and an optional tile set
   whose origin is not stated. ❔ is only ever a first icon.
7. A project's installable entry and browser entry carry the same Art field.

Examples: `🎨`, `🧩`, `🎨 🧩` (own tiles by default, the stock tiles selectable), `🧩 ⚖️`
(existing tile sets, one selectable set of borrowed art), `⚖️ 🧩` (a borrowed-art tile set by
default, existing tile sets selectable), `🧩 📦 ⚖️` (existing tile sets, one selectable set
made from a generic asset pack, and one of borrowed art).

Only the first icon decides the highlight: 🎨 on list items and membership of the "Original
artwork" list need 🎨 as the first icon.

### Evidence

- Use only the project's own pages: README, credits and license files, the repository's
  asset folders and the settings that list its tile sets and name the default, the store
  page and its AI disclosure field, the in-app About text. For a tile set that a project
  reuses, the tile set's own pages by its maker count too.
- A third party's claim (a forum thread, NetHackWiki, a review, a comment by someone else
  under the maker's page) never sets a class. It goes in the report to the user.
- Never infer AI use or copying from how the art looks.
- Code written with an AI agent does not make the art 🤖; only a statement about the
  graphics does.
- For ⚖️, write what the maker says and attribute it ("by its author's account"). No legal
  verdicts and no blame: never "illegal", "infringing", "stolen", or "pirated". Give the
  matter no extra emphasis.
- A licensing question that concerns only a project's source repository, and not a player,
  stays off the pages.

### The Artwork and Credits Page

```markdown
| Port or Variant | Art | Graphics | Made By | Notes |
| [[NetHack Cocoa|/Graphical NetHack Ports/Install on Your Device#nethack-cocoa]] | 🎨 🧩 | A painted tile set made for the app, ... The classic tiles can be selected. | Kevin Tam for the painted tiles | 🧩 is for the classic tiles, which you can switch to. |
```

- **Artwork by Project has one row per At a Glance row of both tables, in alphabetical
  order** in one table, with the same link in the first cell and no ⭐ or ⚡.
- **Art.** The Art field of the linked entry.
- **Graphics.** The default tile set first, then the selectable ones; a mixed look is
  described.
- **Made By.** People as the project credits them, in the project's spelling, or
  `Not credited`. The GnollHack row says "The GnollHack art team; see [[/Credits]]" and names
  no individual artist.
- **Notes.** See [Notes for the Reader](#notes-for-the-reader).
- **`## 🧩 Tile Sets Shared by Several Projects`** has the table
  `| Tile Set | Art | Made By | Origin and License |`, with the stock tiles first and the
  other tile sets in alphabetical order. The Art cell is the class the set adds to a project
  that offers it: 🧩 for most, 📦 for the NetHack Modern tile set, ⚖️ for Nevanda and
  ZeldHack. "Origin and License" says in a few words how the set came about,
  attributed to its maker where it is ⚖️, and names the license or says "No license stated."
  A sentence under the table names the tile sets that are left out because no page by their
  makers was found, and the note callout follows it.

### Notes for the Reader

A reader who sees ⚖️ on a project must be able to tell which tile set it is for, from the
entry itself, and what is known about it, one link away. Four places carry that, and all
four change together with the icon they explain:

1. **The Notes column** of the artwork table says what each icon is for that is
   not self-explanatory: every ⚖️, 📦, 🤖, and ❔, and every later icon, such as "⚖️ is for
   Nevanda, one of the tile sets you can select." or "🧩 is for the classic tiles, which you
   can switch to." A row with a single 🎨 or 🧩 may leave the cell empty, name the project's
   own additions, or say that the project starts in text.
2. **The note under the tile set table**, one `> ℹ️ **Note:**` callout for all tile sets
   classed ⚖️. It says, without blame, that several projects carry ⚖️ only because they
   include Nevanda or ZeldHack, what each maker says about the set, that the projects
   offering the set did not take that art from anywhere themselves, and that another tile
   set can be selected in them. It names every tile set classed ⚖️.
3. **Each entry whose Art field has ⚖️** has an `Art icons` bullet, one short sentence that
   names the tile set and links the tile set table on Artwork and Credits, such as "⚖️ is
   for Nevanda, one of the tile sets you can select; see
   [[Tile Sets Shared by Several Projects|/Graphical NetHack Ports/Artwork and Credits#tile-sets-shared-by-several-projects]]."
   The ZeldHack entry's `Art icons` bullet instead states its own origin, attributed to its
   author.
4. **The ⚖️ meaning** in the `### Art` icon table on the hub says that, as a later icon, it is for a
   tile set the project lets you select and not for the project's own work.

A ⚖️, 📦, 🤖, or ❔, or a later icon, never appears without its explanation in the Notes
column, and a ⚖️ never without the `Art icons` bullet in its entry. The same pattern applies
to a later 📦 or 🤖 that comes from a reused tile set: the `Art icons` bullet names that tile
set too, such as "📦 is for the NetHack Modern tile set and ⚖️ for Nevanda, two of its tile
sets; see ...", and the 📦 meaning in the `### Art` icon table on the hub says what a later
📦 is for.

## Code Signing

Windows (Smart App Control), macOS (Gatekeeper), and Android (developer verification) check
who published a program before they run or install it. Each installable download says
whether it passes that check, with one of three marks after each signable platform:

| Mark | Name | Windows | macOS | Android | iPhone, iPad |
| :-: | :-- | :-- | :-- | :-- | :-- |
| 🛡️ | Signed | Every program file (`.exe`, `.dll`, `.msi`, `.ps1`) has a valid signature from a certificate Windows trusts, so Smart App Control lets it run. A Microsoft Store download always counts; a package signed with a certificate that the player must install first does not. | Signed with an Apple Developer ID and notarized, or from the App Store, so Gatekeeper opens it. | On Google Play from the project's developer, or registered by a Google-verified developer for its package name and signing key, so it installs without the advanced flow. | Always: every app comes from the App Store. |
| ⭕ | Not signed | Smart App Control, when it is on, blocks it, and it cannot be allowed for one program. | Gatekeeper blocks it until the player chooses Open Anyway in System Settings → Privacy & Security. | Not registered: once developer verification covers apps installed from outside stores, it installs only through the advanced flow or with ADB. | Never. |
| ❓ | Not confirmed | No evidence either way yet. | Same. | Same. | Never. |

- **Signable platforms**: Windows, macOS, Android, iPhone, and iPad, matched as the start of
  a platform name, so `Windows (x64 and ARM64)`, `macOS (Apple silicon and Intel)`, and
  `macOS (as the iPhone and iPad app)` count. Linux, Steam Deck, Nintendo DS, Nintendo 3DS,
  MS-DOS, Meta Quest, and the web browser platforms never get a mark.
- **Evidence for 🛡️**: a store listing (App Store, Google Play, Microsoft Store), on any
  platform. On Windows, `Get-AuthenticodeSignature` returning `Valid` on every program file
  of the download, run by a person. On macOS, the project's own statement that the build is
  notarized, backed by its release workflow, or `spctl -a -vvv` reporting
  `source=Notarized Developer ID` on a Mac. For a sideloaded APK, the Developer ID Status
  API answering `REGISTERED` for its package and certificate, or the developer's own
  statement.
- **Evidence for ⭕**: the project's own statement that the download is unsigned, ad-hoc
  signed, or not notarized; a release workflow or documented release script that builds the
  download with no signing step, when the download on the release page came from it; a
  binary check returning `NotSigned` on any program file; for Android, the Status API
  answering `NOT_REGISTERED` or `REGISTERED_WITH_ANOTHER_CERTIFICATE_FINGERPRINT`.
- **Everything else is ❓.** A project's silence is not evidence: it is ❓, never ⭕.
- **Wording.** Neutral, as for the art classes. The 🛡️ row of the Runs On icon table on the
  hub says that signing costs the developer money every year, so ⭕ reads as a fact about
  the download and not as a verdict on the project.
- **Where to look, and what not to do**: the scan page's Code Signing section. An agent
  never downloads or runs a project's binaries, and leaves binary checks and Status API
  queries to a person.

The marks go after each signable platform on the link lines (Entries, Link list), after
each signable platform in Runs On (At a Glance), and on the items of four device lists
(Which One to Pick, Order and Icons on an Item). Never anywhere else: not on the entry first
line, a browser entry, the artwork tables, or the Unmaintained and Not Listed table. ❓ is
distinct from ❔, which the Art field uses; the two never share a column.
## Which One to Pick

The lists are on `Graphical NetHack Ports/Which One to Pick.md`.

Each list is a `###` heading that holds the list's name and no icon, followed by a numbered
list, not a table. A numbered item wraps on a phone screen; a table with a column for each
kind of sign is wider than a phone screen, and one with a single column for the signs wraps
them over several lines.

The heading gives the list its anchor, so renaming a list changes its link in Jump to a List
and any link to it from another page. The names are written as they are, in sentence case,
because the checker and the scan page refer to them by name.

### List Membership

| List | Holds |
| :-- | :-- |
| iPhone or iPad, Android phone or tablet, Mac, Windows PC, Linux PC, Steam Deck | Every installable entry whose link list names that platform. Never a browser entry. |
| Desktop web browser | Every browser entry, the Hardfought and NAO web terminals included. |
| Mobile web browser | Every browser entry whose platforms are `Desktop and mobile web browsers` or `Desktop web browsers, tablets held sideways`; the second kind adds the note `(tablets held sideways, not phones)`. |
| Game controller | Every project with 🎮, once. |
| Mouse | Every project with 🖱️, once. |
| Touch screen | Every project with 👆, once. |
| The current-version list (now "Vanilla NetHack 5.0") | Every project that shows the current vanilla version with graphics. |
| An older version of vanilla NetHack | Every project that shows an older vanilla version with graphics, with that version in parentheses, such as `(NetHack 3.6.7)`. |
| A NetHack variant | Every variant, and every port or server that shows a variant with graphics, with the variant in parentheses when the project is not the variant itself. |
| Non-English text | Every project whose entry says it shows its game or interface in a language other than English, with the languages in parentheses, such as `(Japanese)`. |
| Both music and sound effects | Every entry with 🎵. |
| Original artwork | Every project whose first art icon is 🎨, once, linking its installable entry, or its browser entry when it has no other. The sentence under the list links the Artwork and Credits page. |
| Virtual reality or first-person 3D | Every project with such a view, with a note when only part of it qualifies. |
| Playing on a public server | The public servers whose games the NetHack Scoreboard reads (its Data Sources list on `https://nethackscoreboard.org/about.html`), and the clients for them. A project that keeps games on its own server that the Scoreboard does not read, such as WebHack, is left out and named in the sentence under the list. |
| Competing on the NetHack Scoreboard or in Junethack | The projects whose games the NetHack Scoreboard and Junethack count. The text under the list has one bullet per item; keep the two in step. |
| Playing without an internet connection | Every installable entry except the clients in "Playing on a public server", and every browser entry with an `Offline play` bullet, with a note naming how: `(after one visit online)`, `(offline mode)`. Check the site's service worker for what it stores, not only its own claims. The sentences under the list name the clients that are left out and say that a browser version must first be opened online. |

The input icons are primary input methods only (see [Input](#input)), so a gamepad on
Android does not put a project on the Game controller list. A version marked 🔠 has no 👆,
so it is never on the Touch screen list, and the sentence under that list, which says where
the ports marked 🔠 are listed, stays.

- A project appears at most once per list. In lists other than the two web browser lists, an
  item links to the project's installable entry when it has one; a project that exists only in
  the browser links to its browser entry.
- In the three By Controls lists, an item links to the installable entry when that entry has the
  list's input icon, and otherwise to the browser entry: BlissHack is on the Touch screen list
  as `BlissHack (web version)`, because only the browser version has 👆.
- A note in parentheses is added only when the list needs it: a version in the older-version
  list, a variant name, the languages in the non-English text list, `(web version)`,
  `(tablets held sideways, not phones)`, `(also Intel Macs)`, or how a browser version plays
  offline in the offline list.
- In the Mac list, an item whose entry names `macOS (Apple silicon and Intel)` gets the note
  `(also Intel Macs)`, such as
  `6. [[NetHack Cocoa|/Graphical NetHack Ports/Install on Your Device#nethack-cocoa]] (also Intel Macs) · ✅ 🎨 ⭕`. The
  note appears in no other list. The sentence under the Mac list, which says that every item
  runs on Macs with Apple silicon and that only the noted ones have a build for Intel Macs,
  stays.

### Order

Within every list, items are ordered by group, and alphabetically by name, case-insensitively,
within each group:

1. Projects marked ⭐.
2. Other projects that are In active development or Maintained.
3. Experiments.
4. Items marked 📱, **only in the Mac list**, in the same group order.
5. Items marked 🔠, **only in the phone, tablet, and mobile web browser lists**,
   in the same group order. An item with both 📱 and 🔠 goes here.
6. Items marked ⚠️, in every list, in the same group order, including items that also have
   📱 or 🔠. In the offline list, the items whose entries are marked ☁️ go here too.

In a list that does not show 📱 or 🔠, an item is placed as if it did not have that mark. ⚡,
✅, 🕰️, 🌍, 🖥️, 🎵, 🎨, and ☁️ never change an item's place.

**Signing order, in the iPhone or iPad, Android phone or tablet, Mac, and Windows PC lists
only.** Within each group above, items are sorted by their signing mark for that list's
platform, 🛡️, then ❓, then ⭕, and alphabetically within each mark. A project never leaves its
group because of its mark: a ⭐ project marked ⭕ stays with the ⭐ items, ahead of an
experiment marked 🛡️. No other list sorts by signing.

Example, the Android list: GnollHack (⭐, 🛡️) and NetHack 3D (⭐, ⭕), Amphitere and Pixel
Nethack (Experiments, ⭕), DartHack (🔠, 🛡️), ANetHack and Mazes of Menace (🔠, ⭕), NetHack
Android (skwidge) (🔠 and ⚠️, so with the ⚠️ items, 🛡️), EvilHack for Android and NetHack
Android (JodiJodington) (🔠 and ⚠️, ⭕).

### Icons on an Item

An item is `N. [[Name|Page#anchor]]`, where the page is the one that holds the entry (see
[Links Between the Pages](#links-between-the-pages)), then an optional note in parentheses,
then ` · ` (a middle dot, U+00B7, with one space on each side), then its icons in this order,
separated by single spaces: ⭐ ⚡ ✅ 🕰️ 🌍 🖥️ 🎵 🎨 🛡️/❓/⭕ 📱 🔠 ☁️ ⚠️. An item that carries
no icon, such as EvilHack in the variant list, ends after its name or its note, with no
dot. Which of them it carries:

- ⭐ and ⚡ when the linked entry has them.
- ✅ and 🕰️:
  - In the current-version list, ✅ only. In the older-version list, 🕰️ only, for the version
    in parentheses. In the variant list, neither.
  - In every other list, the versions the entry's description marks: ✅, 🕰️, or both, such
    as `NetHack 3D ⭐ ✅ 🕰️`. A project that plays only variants, such as GnollHack, gets
    neither.
  - Only versions shown with graphics count, so the Hardfought web terminal gets ✅ alone.
- 🌍 when the item links to a browser entry, and 🖥️ after it when that entry is marked 🖥️, in
  every list.
- 🎵 when the linked entry has 🎵.
- 🎨 when the **first** art icon of the linked entry is 🎨, in every list. A 🎨 that is a
  later icon does not count, and no other art icon ever appears on a list item.
- The signing mark only in the iPhone or iPad, Android phone or tablet, Mac, and Windows PC
  lists: the entry's Runs On mark for that list's platform, and in the iPhone or iPad list the
  better of the iPhone and iPad marks. Like 📱 and 🔠, it is a device-only sign.
- 📱 only in the Mac list. 🔠 only in the iPhone or iPad, Android phone or tablet, and Mobile
  web browser lists. These two matter only there.
- Never an input icon, ⌨️ 🖱️ 👆 🎮, in any list: the By Controls list titles say it.
- ☁️ when the linked entry is marked ☁️, in every list except the offline list.
- ⚠️ when the linked entry is marked ⚠️, in every list. In the offline list, also when the
  linked entry is marked ☁️, because its server cannot keep games played offline.

Mark an item only for the version it links to. Examples from Which One to Pick, each with its list:

- iPhone or iPad:
  `2. [[iNethack2|/Graphical NetHack Ports/Online Stores#inethack2]] · ⚡ 🕰️ 🛡️ 🔠`
- Mac:
  `9. [[iNethack2|/Graphical NetHack Ports/Online Stores#inethack2]] · ⚡ 🕰️ 🛡️ 📱`
- Android phone or tablet:
  `5. [[DartHack|/Graphical NetHack Ports/Online Stores#darthack]] · ⚡ ✅ 🎵 🛡️ 🔠`
- An older version of vanilla NetHack:
  `2. [[iNethack2|/Graphical NetHack Ports/Online Stores#inethack2]] (NetHack 3.6.7) · ⚡ 🕰️`
- Desktop web browser:
  `1. [[Hardfought web terminal|/Graphical NetHack Ports/Play in a Web Browser#hardfought-web-terminal]] · ✅ 🌍 🖥️`
- Mobile web browser:
  `2. [[neohack|/Graphical NetHack Ports/Play in a Web Browser#neohack]] · ✅ 🌍 🎨 🔠 ☁️`
- Touch screen:
  `5. [[BlissHack (web version)|/Graphical NetHack Ports/Play in a Web Browser#blisshack-web-version]] · ✅ 🌍 ⚠️`
- Vanilla NetHack 5.0:
  `12. [[neohack|/Graphical NetHack Ports/Play in a Web Browser#neohack]] · ✅ 🌍 🎨 ☁️`
- Desktop web browser:
  `10. [[BlissHack (web version)|/Graphical NetHack Ports/Play in a Web Browser#blisshack-web-version]] · ✅ 🌍 ⚠️`
- Playing without an internet connection:
  `28. [[neohack|/Graphical NetHack Ports/Play in a Web Browser#neohack]] (after one visit online) · ✅ 🌍 🎨 ⚠️`
- Original artwork:
  `1. [[GnollHack|/Graphical NetHack Ports/Online Stores#gnollhack]] · ⭐ ⚡ 🎵 🎨`
- Mac:
  `6. [[NetHack Cocoa|/Graphical NetHack Ports/Install on Your Device#nethack-cocoa]] (also Intel Macs) · ✅ 🎨 ⭕`

### The Page's Own Explanation

"Order and Signs", after Jump to a List on Which One to Pick, tells readers these rules, in
five parts:

- The numbered list of the groups, and the sentence after it on the signing order within
  each group in the four device lists.
- Under `### Signs`, the sentence that says a dot separates a project's name, and any note
  in parentheses, from its signs.
- The Signs table, `| Sign | Meaning |`: one row for each sign a list item can carry, in the
  order ⭐ ⚡ ✅ 🕰️ 🌍 🖥️ 🎵 🎨 🛡️ ⭕ ❓ 📱 🔠 ☁️ ⚠️. The 🎨 row links the Artwork and Credits
  page, and the 🛡️ row links the icon tables on the hub.
- The exceptions table, `| Signs | Exception |`, under the sentence "A project carries the
  same signs in every list it appears in, with these exceptions:". It says which signs
  appear only in some lists, that the version lists show only their own version's sign, and
  that ☁️ becomes ⚠️ in the offline list.
- The closing sentence, which says that projects are ordered by the device-only signs only
  in the lists that show them.

Both tables have two columns, so that they fit a phone screen. Whenever a rule changes,
rewrite this section of the page to match; it must never describe a rule the lists no longer
follow.

## Other Places That Name Projects

When a project is added, removed, renamed, or changes how its games are stored or counted,
update every one of these, not only the entry:

- On the hub:
  - The At a Glance row.
  - The ⚠️ row of the Runs On icon table, which names the Android ports whose saves can be
    cut short and the download that keeps its saves in the browser.
  - The "developed since" clauses under Most Developed Interfaces, which restate the Since
    year of each project named there.
- On Unmaintained and Not Listed: the table, when the project leaves or returns, in the form
  of its existing rows, and any row that links the project's entry.
- On Artwork and Credits:
  - The artwork row, in its alphabetical place.
  - The tile set table, when the project offers a tile set that is not in it yet, and the
    note under it, which names the tile sets classed ⚖️.
- On Which One to Pick:
  - Every list it fits, in its place in the order.
  - The bullets under the "Competing on the NetHack Scoreboard or in Junethack" list and the
    paragraph after them.
- On Play in a Web Browser: the Safari warning at its start, which names the browser versions
  that keep games on a server.
- On every one of the seven pages: any link to the entry, when its heading changes or the
  entry moves to another page, and the entry of the project's other version, which links it.
- The examples in this skill and in the scan page's Step 5 that quote the project.

## Changing a Rule

When the user changes how icons, order, or lists work:

1. Apply the rule to every list and table on the seven pages, not only where the user pointed.
2. Rewrite the "Order and Signs" section on Which One to Pick, with its two tables, and the
   Icons Used in This List tables on the hub if a meaning changed.
3. Update this skill.
4. Update the scan page's Step 5, including its examples: each example quotes a real item with
   its current number, so renumber the examples when the lists change.
5. Update `check_ports_page.py` (`expected_icons`, `order_key`, `DEVICE_LISTS`, `ART_ORDER`,
   `INPUT_ORDER`, `PRIMARY_INPUTS`, `INPUT_LISTS`, `TOUCH_LISTS`, `SIGN_MARKS`, `SIGNABLE`, `SIGN_LISTS`, `ITEM_SEPARATOR`, `ITEM_TAIL`, `PAGE_TABLE`,
   `SECTION_PAGES`, `ENTRY_PAGES`, `NOT_ENTRIES`, `ENTRY_LABELS`, `LEAD_MAX`, `BULLET_MAX`,
   `GET_IT`, `SINCE_FIELD`, `SINCE_MIN`, `GLANCE_HEADER`, `SECTION_ORDER`, `HOW_TO_USE`, `HOW_TO_USE_LINKS`, `PICK_INDEX`,
   `PICK_NOT_LISTS`, or the list names) so that it checks the new rule.
6. Run the checker, and confirm it still catches a deliberate mistake, as described under
   [Verification](#verification).

## Verification

Run the checker from the repository root after every edit to any of the seven pages:

```powershell
python -I .agents\skills\wiki_graphical_ports\check_ports_page.py
```

It reads the seven pages at their fixed paths under the repository root, or under the
directory given as its one argument. It prints one line per problem, as
`path:line: message`, and a summary with the numbers of pages, entries, table rows, lists,
and list items; it exits 1 when there is any problem. It checks:

- Each page: that the file exists, no BOM, CRLF only, a final CRLF, U+FE0F after 🕰️, ⌨️,
  🖱️, 🖥️, ☁️, ⚠️, ⚖️, and 🛡️, the `H1` title on the first line of each subpage and none on the hub,
  and the Last web scan line, which must be the same on all seven pages.
- That each section it reads is on its page: At a Glance on the hub, the tile set heading
  on Artwork and Credits, and no list item outside Which One to Pick.
- The headings of the three entry pages: that every heading is a `##` heading, so that an
  entry left as `###` is reported, and that an entry heading has no icon. Every `##`
  heading other than Validity is read as an entry.
- Each entry's first line: fields, status icon and name, the Since field (`Since` and a
  four-digit year, from 1987 to the current year), audio icon, the art icons (only art
  icons, none repeated, the later ones in the order 🎨 🤖 🧩 📦 ⚖️, ❔ only first), the input
  icons (in the order ⌨️ 🖱️ 👆 🎮, once each, or `—` alone; each icon only when a link line
  names a platform where it is primary, and 👆 never with 🖥️ or 🔠), marks and their order, 🖥️ and ☁️ only on browser entries, never ☁️ with ⚠️, ⚡ only on store entries,
  and a link list.
- Each entry's body: a lead as the first paragraph, of at most 300 visible characters; no
  second plain paragraph, no table, and no callout other than a warning; every other bullet a
  fact bullet or a link line; each label one of the fourteen, used once, in the order of the
  label table, with at most 400 visible characters; one `**Get it:**` line, with every link
  line after it and nothing but link lines after it; and the mandatory bullets: `Controls`
  on every entry, `Saves` on a browser entry marked ⚠️ or ☁️
  and on an installable entry marked ⚠️ that has no warning callout, and no `Offline play`
  bullet on an installable entry.
- That no two entries share an anchor, also across the three entry pages.
- That an entry with a later ⚖️ links the tile set table on Artwork and Credits from its
  `Art icons` bullet, and that a project's installable and browser entries have the same art
  icons and the same Since year.
- The Mac platform names: no `Apple silicon Mac` or `macOS (Apple silicon)` in a link list or a
  Runs On cell.
- The signing marks: exactly one after each signable platform of an installable entry's link
  lines, directly after the platform name; none after another platform, on a browser entry, or
  on an entry's first line; only 🛡️ after iPhone or iPad; in each Runs On cell, the best mark of
  the project's link lines after each signable platform, before every other mark; no ❓ in an Art
  cell and no ❔ in a Runs On cell.
- Alphabetical order of the entries on each entry page and of the rows of each At a Glance
  table.
- The order of the `##` sections of the hub and of Which One to Pick, and that How to Use
  This List on the hub links Which One to Pick and each of the three entry pages.
- The At a Glance tables: both headings, in their order, the header row of each table, each
  row under one of them, and each row in the table of its entry's status.
- Each At a Glance row against its entries: ⭐, ⚡, 🏪, 💾, 🌍 and its link, Status, Since (the
  bare year of the entry the row links to), Audio, Art,
  Input (the union of the project's entries, and no input icon in Runs On),
  the form of the Game cell, the ✅ and 🕰️ in it against the entries' descriptions, the Runs
  On marks and their order, 📱 only after `macOS`, and `macOS (Apple silicon and Intel)` in
  Runs On against the entries' link lists.
- That every list of Which One to Pick starts with a `###` heading, and that Jump to a List
  has one linked `###` heading per group and links every list once, under its group, in page
  order, each with the anchor of its heading.
- Every list item: its number, that it links to an existing entry, the dot between its name
  or note and its icons, and none on an item without icons, its icons against the
  rules above (the signing mark only in the four device lists of signable platforms), the
  older-version note, the tablet note, the `(also Intel Macs)` note against the entry's link
  list, and the order of the list, with the signing order within each group in the four
  device lists.
- The membership of the device lists and the two web browser lists, from the entries' link
  lists, that the offline list holds every installable entry except the clients in the
  public server list, and exactly the browser entries that have an `Offline play` bullet, and
  that the "Original artwork" list holds exactly the projects whose first art icon is 🎨.
- The Game controller, Mouse, and Touch screen lists: exactly one item per project that has the
  list's input icon, linking the right one of its entries.
- The artwork table: one row per At a Glance row of both tables, in alphabetical order and
  with the same links,
  each Art cell against its entry, and a Notes cell that is not empty when the Art cell has
  more than one icon or holds ⚖️, 📦, 🤖, or ❔.
- That a `> ℹ️ **Note:**` line follows the tile set table.
- The links between the seven pages: that each one names a heading of the page it points at,
  that a link to an entry points at the page that holds the entry, that a link to something
  on the same page has no page part, that a path starting with `Graphical NetHack Ports` is
  one of the seven wikilink paths, and that the hub links each subpage.

To confirm that the checker catches a deliberate mistake, copy the seven pages to the session
scratch directory in the same layout (the hub in the directory itself, the subpages in a
`Graphical NetHack Ports` folder in it), break one item, such as an icon of a list item, the
page of an entry link, the level of an entry heading, or the order of two fact bullets, and
run the checker with that
directory as its argument:

```powershell
python -I .agents\skills\wiki_graphical_ports\check_ports_page.py <scratch directory>
```

It cannot check facts about the projects, whether a version really has tiles, whether an input
icon, an art class, a credit, or a Since year is right, whether a method is supported on the primary
platform and not only on a secondary one, what a Notes cell, a lead, or a fact bullet says, whether a fact
is under the right label, membership of the version, variant, language, look, and online play
lists, Most Developed Interfaces, grammar, links to pages outside the seven, or whether
the pages' explanation matches the rules. After the checker passes:

1. Reread every section you changed, and the "Order and Signs" section with its two tables.
2. Check grammar and capitalization per `wiki_editing` section 6.
3. Run the `wiki_editing` section 18 closing step.

## Handoff

Never commit or push. Report the checker's summary line and the section 18 outputs, list what
changed and the evidence for every new fact (a URL), and print the `git` commands for the user.
