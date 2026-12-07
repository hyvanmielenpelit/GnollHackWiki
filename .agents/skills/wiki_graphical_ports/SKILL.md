---
name: wiki_graphical_ports
description: "Required before editing Graphical NetHack Ports and Variants.md or its scan instructions, Development/AI/Graphical NetHack Ports Scan.md. Covers the page's sections, every icon and where it may appear, the entry first-line format, the At a Glance table, the art classes that say where a project's graphics come from, the Artwork and Credits table with its tile set table and reader notes, the Which One to Pick? lists (membership, group order, which icons each list shows, the device-only icons, the version lists, the web browser lists), servers and clients that host several games and the rule that only games shown with tiles count, keeping the page's own sign explanations and the scan page in step, and check_ports_page.py, which verifies the page against its own entries."
---

# Graphical NetHack Ports and Variants

`Graphical NetHack Ports and Variants.md` lists every NetHack port and variant that can be
played with graphics without compiling anything. Most of the page is derived data: the At a
Glance table and the "Which One to Pick?" lists restate, as icons, what the entries say. One
fact changed in an entry usually has to change in five or more places, and the icon rules
differ from list to list. This skill is the full set of rules; `check_ports_page.py` checks the
derived parts against the entries.

## When to Use

Read this skill in full before any edit to:

- `Graphical NetHack Ports and Variants.md`, however small, including a single icon.
- `Development/AI/Graphical NetHack Ports Scan.md`, the scan instructions, whose Step 5
  restates the format rules below in shorter form.

A full scan for new and updated projects follows the scan page; this skill governs how the
results are written onto the page.

## Files

| File | What It Holds |
| :-- | :-- |
| `Graphical NetHack Ports and Variants.md` | The page. |
| `Development/AI/Graphical NetHack Ports Scan.md` | The scan procedure: listing criteria, status rules, the save risk and mobile controls tests, where to search, and the report. Its Step 5 summarizes this skill. |
| `Development/AI Instructions.md` | The copiable prompt that starts a scan. |
| `.agents/skills/wiki_graphical_ports/check_ports_page.py` | The checker. |

The format exists in four places: this skill, the scan page's Step 5 (with examples quoted
from the page), the page's own "Order and Signs" and "Additional Signs" text, and the checker.
A change to a rule changes all four in the same session; see [Changing a Rule](#changing-a-rule).

## Page Structure

The sections, in order. Do not add, remove, rename, or reorder sections, lists, or list
headings without the user's request.

1. **Ingress.** One `> 👉 **...**` line.
2. **📖 About This List.** The listing criteria in short, how entries are ordered and placed,
   and the meaning of the Mac and browser platform names. Its first paragraph holds "has been
   updated since [Month Year]", two years before the last scan.
3. **🔣 Icons Used on This Page.** One table per At a Glance column that uses icons: Port or
   Variant, Game, Get It, Status, Audio, Art, Runs On. This is where each icon is defined for
   readers.
4. **📋 At a Glance.** One row per project.
5. **🏪 Online Stores**, **💾 Install on Your Device**, **🌍 Play in a Web Browser.** The
   entries, one `###` heading each. The web section starts with the Safari warning callout,
   which names the browser versions that keep their games on a server.
6. **🎖️ Scoreboards and Tournaments.** Which projects' games the NetHack Scoreboard and
   Junethack count, and a paragraph on the others.
7. **🎨 Artwork and Credits.** One row per project saying where its graphics come from and
   who made them, then `### Tile Sets Shared by Several Projects` with its table and the
   note under it. See [Artwork](#artwork).
8. **🏆 Most Developed Interfaces.** An editorial judgment. Never add or remove a project
   without the user; suggest it instead.
9. **💡 Which One to Pick?** "Order and Signs", "Additional Signs", the paragraph after them,
   and the lists under By Device, By Game and Language, By Look and Sound (which holds
   "Original artwork"), Online Play, and Offline Play.
10. **🔴 Unmaintained and Not Listed.** The closing table of projects that were checked and
    left out.
11. **📖 Learn More.**
12. **📅 Validity.** The `**Last web scan:** Month D, YYYY.` line. Change the date only when
    a full scan ran, never for an ordinary edit.

## What Gets Listed

An entry must run on the NetHack code base, show the game with graphics, be installable or
playable without compiling, have been updated within two years, and not be superseded. The
scan page's Listing Criteria and Status Rules are the full definitions; apply them, do not
restate them differently here or on the page.

A fork by someone other than the original developer is a new project. Its status is judged
from its own first public build, and it does not inherit the history of the project it was
forked from. Only a project that its original developer moved to a new repository or to a
new NetHack version keeps its whole history.

### Servers and Clients That Host Several Games

A public server, its web terminal, or a client for it, such as the Hardfought and NAO web
terminals and the NetHack Tiles Client, plays many games but draws only some of them with
tiles. The graphics criterion applies to each game separately:

- **Count only the games it shows with tiles.** A version or variant it shows as text only
  gets no ✅ or 🕰️ icon, is left out of the At a Glance Game cell, and is left out of every
  "Which One to Pick?" list that is about that game.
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
| 🔴 | Unmaintained | Closing table only. |
| 🎵 🔇 | Music and sound effects; anything less | Entry first line (third field), Audio cell. 🎵 also on list items. |
| 🎨 | Original artwork: made for the project | Entry first line (fourth field), Art cells of At a Glance and of Artwork and Credits. As the first art icon, also on every list item. |
| 🤖 | AI-made artwork, as the project states | Entry first line (fourth field), the two Art cells. |
| 🧩 | Existing tile sets, stock or community | Entry first line (fourth field), the two Art cells, Art cell of the tile set table. |
| 📦 | Generic asset pack, not made for NetHack | Same places as 🧩. |
| ⚖️ | Borrowed art, by its maker's own account | Same places as 🧩, and in the reader notes that explain it; see [Notes for the Reader](#notes-for-the-reader). |
| ❔ | Origin of the graphics not stated | Entry first line (fourth field, first icon only), the two Art cells. |
| 📱 | Runs on a Mac only as the iPhone and iPad app | Entry first line marks, Runs On after `macOS`, the Mac list only. |
| ⌨️ | Not a full mobile port: on-screen keypad or keyboard | Entry first line marks, Runs On after the platform, the phone, tablet, and mobile web browser lists only. |
| 🖥️ | Browser version with no touch controls | Browser entry first line marks, Runs On after the platform, every list item that links to that browser entry. |
| ☁️ | Browser saves can be lost, but a mode or setting keeps games on its server; replaces ⚠️ | Browser entry first line marks, Runs On after the platform, every list item that links to that entry, except in the offline list, where it becomes ⚠️. |
| ⚠️ | Saved games can be lost | Entry first line marks, Runs On after the platform, every list item that links to that entry. |

- 🕰️, ⌨️, 🖥️, ☁️, ⚠️, and ⚖️ are always written with the emoji variation selector, U+FE0F, as
  they appear on the page. Copy them from the page; the checker flags a bare one.
- The definitions readers see are in the Icons Used on This Page tables and in "Additional
  Signs". When the meaning of an icon changes, change both.
- The closing table and running text outside the entries' descriptions get no version icons.
- When the DevTeam publishes a new release: every older version moves to 🕰️ (entries, Game
  cells, list items), the Game table in Icons Used on This Page names the new version, the
  title of the current-version list (now "Vanilla NetHack 5.0") and "Additional Signs" name it,
  and the projects that do not play it move to the older-version list.

## Entries

```markdown
### iNethack2

⚡ 🟡 Maintained · Free · 🔇 · 🧩 📦 ⚖️ · 📱 ⌨️

An iOS port of vanilla NetHack 3.6.7 🕰️ with several tile sets and an ASCII mode. ... 📦 is for the NetHack Modern tile set and ⚖️ for Nevanda, two of its tile sets; see [[Tile Sets Shared by Several Projects|#tile-sets-shared-by-several-projects]].

- [App Store](https://apps.apple.com/app/inethack2/id962114968): iPhone, iPad, macOS (as the iPhone and iPad app)
```

- **Name.** The heading is the project's name. Forks that share a name are told apart by the
  developer's GitHub user name in parentheses after the name, such as
  `NetHack Android (JodiJodington)` and `NetHack Android (skwidge)`.
- **Placement.** A project with a store listing goes in Online Stores, with its other
  downloads listed there too; otherwise in Install on Your Device. A browser version gets its
  own entry in Play in a Web Browser, so one project can have two entries. Entries are
  alphabetical within each section, case-insensitively.
  - A listing that is only in open testing or early access on Google Play, or the like in
    another store, is not a store listing: no ⚡, no 🏪, and no store link until it is
    released. The entry may say that a test is running.
- **First line.**
  `[⭐ ][⚡ ]<status icon> <status name> · <price> · <audio icon> · <art icons>[ · <marks>]`,
  with ` · ` (U+00B7) between fields, such as `⭐ ⚡ 🟢 **In active development** · Free · 🎵 · 🎨`,
  `🟢 **In active development** · Free · 🔇 · 🎨 🧩`, or `🧪 **Experiment** · Free · 🔇 · 🎨 · ⌨️ ☁️`:
  - The status names are `**In active development**`, `Maintained`, and `**Experiment**`,
    each with its own icon.
  - ⚡ appears only on Online Stores entries.
  - The art icons are the entry's Art field: one or more art icons separated by single
    spaces, as [The Art Field](#the-art-field) defines them. The field is mandatory.
  - The marks are 📱, ⌨️, 🖥️, ☁️, and ⚠️, in that order, each once, for this entry's own
    version only: an installable entry does not get the ⚠️ of its browser version. 🖥️ and ☁️
    are only for browser entries, and an entry never has both ☁️ and ⚠️.
- **Description.** One or two sentences on what the project is, which version or variant it
  plays, and what is special about its graphics. Each vanilla version it shows with graphics is
  followed by its icon, such as "vanilla NetHack 5.0 ✅, NetHack 3.6.7 🕰️, and SLASH'EM". A
  browser entry also says how it is played on a phone, or that it needs a keyboard, and where
  its saves are kept and how to export them. A risk other than browser saves gets a
  `> ⚠️ **Warning:**` callout after the description.
- **Art credit.** An entry whose first art icon is 🎨 or 🤖 names who made the art in one
  clause, when the project credits someone, such as "with a painted tile set by Kevin Tam in
  64- and 128-pixel sizes". The GnollHack entry says that its graphics are hand-drawn by the
  game's own team of artists and links [[Credits]]; it never names an individual artist. An
  entry whose Art field has ⚖️ ends its description with the closing sentence described in
  [Notes for the Reader](#notes-for-the-reader).
- **Link list.** One line per place to get it: `- [Site](URL): Platforms`. Use the page's
  platform names exactly, because readers and the checker rely on them:
  - `macOS` is any Mac version and means Apple silicon only.
  - `macOS (Apple silicon and Intel)` is a native Mac app that also has a build for Intel
    Macs: a universal build, or a separate Intel download. Use it only on evidence from the
    project's own pages.
  - `macOS (as the iPhone and iPad app)` is the App Store app on a Mac; a project that also
    has a native Mac app names where it is, as the GnollHack entry does.
  - Never write `Apple silicon Mac`, `macOS (Apple silicon)`, or a version requirement as the
    platform; a requirement such as "Requires macOS 12 or later." goes in the description.
  - `Desktop and mobile web browsers` means it can be played by touch on a phone.
  - `Desktop web browsers, tablets held sideways` means tablets but not phones.
  - `Desktop web browsers` means it needs a keyboard or mouse; such an entry is marked 🖥️.
- **No source code references, no invented facts.** Every statement comes from the project's
  own pages; see `wiki_editing`.

## At a Glance

```markdown
| Port or Variant | Game | Get It | Status | Audio | Art | Price | Runs On |
| [[NetHack 3D|#nethack-3d]] ⭐ | Vanilla 5.0 ✅, 3.6.7 🕰️, SLASH'EM | 💾 [[🌍|#nethack-3d-web-version]] | 🟢 | 🔇 | 🧩 📦 ⚖️ | Free | Windows, ..., desktop and mobile web browsers ⚠️ |
```

- **One row per project**, alphabetical by name, case-insensitively. A project with two
  entries has one row.
- **Port or Variant.** A link to the installable entry, or to the browser entry when there is
  no other, then ` ⭐` and ` ⚡` when the project has them.
- **Game.**
  - A vanilla port: `Vanilla` and every version it shows with graphics, each with its icon,
    such as `Vanilla 5.0 ✅, 3.6.7 🕰️` or `Vanilla 5.0 ✅ (Japanese)`.
  - A variant: `Variant`.
  - A port of another variant: the variant's name, without an icon, such as `SLASH'EM`.
  - A server or a client: the vanilla versions it shows with tiles, then `variants` when it
    shows any variant with tiles, such as `Vanilla 5.0 ✅, variants` or `Vanilla 5.0 ✅, 3.6 🕰️`.
- **Get It.** 🏪, 💾, 🌍, one for each way to get it. When the project has both an installable
  and a browser entry, the 🌍 links to the browser entry: `[[🌍|#name-web-version]]`.
- **Status** and **Audio.** The icon only, copied from the entry the row links to.
- **Art.** The Art field of the entry the row links to, with the same icons in the same
  order. The column is centered (`:-:`).
- **Runs On.** The platforms of all the project's entries. Each platform whose version is
  marked gets its mark after it: ⌨️ or 🖥️, then ☁️ or ⚠️ last, such as `Android ⌨️ ⚠️`. 📱 follows
  `macOS` only when the project has no native Mac app. `macOS` is written
  `macOS (Apple silicon and Intel)` when any of the project's entries names it, and never with
  the parenthesis `(as the iPhone and iPad app)`.

## Artwork

The page says where each project's graphics come from: in the Art field of every entry, in
the Art column of At a Glance, and, with credits, in the Artwork and Credits section. These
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
  tile set, which is mostly a generic asset pack, and likewise 🤖 for a set that is AI-made. The page's tile set table records each
  reused tile set's class once, and every project that offers the set takes it from there.
  **Change a tile set's class in the tile set table and in every entry, At a Glance row, and
  Artwork and Credits row of the projects that offer it, together.** A tile set with no page
  by its maker, such as RZTiles, stays out of the table and adds 🧩 without a credit.

### The Art Field

The Art field of an entry is one or more art icons separated by single spaces:

1. **The first icon is the default look**: what the game is shown with when it is first
   started, with no setting changed. A default look that mixes origins gets the class that
   most of its map, monster, and item graphics belong to, and its Artwork and Credits row
   describes the mix, as the neohack row does. When no origin clearly makes up most of it, do
   not choose: ask the user.
2. **Further icons are for the other tile sets a player can select**: those shipped with the
   project or offered on its own download page. Each is classed the same way, by what most
   of it is. Add each class that differs from the first icon, once, in the order
   🎨 🤖 🧩 📦 ⚖️.
3. **A project that starts in text**, such as the two NetHack Android forks and the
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
  stays off the page.

### The Artwork and Credits Section

```markdown
| Port or Variant | Art | Graphics | Made By | Notes |
| [[NetHack Cocoa|#nethack-cocoa]] | 🎨 🧩 | A painted tile set made for the app, ... The classic tiles can be selected. | Kevin Tam for the painted tiles | 🧩 is for the classic tiles, which you can switch to. |
```

- **One row per At a Glance row, in the same order**, with the same link in the first cell
  and no ⭐ or ⚡.
- **Art.** The Art field of the linked entry.
- **Graphics.** The default tile set first, then the selectable ones; a mixed look is
  described.
- **Made By.** People as the project credits them, in the project's spelling, or
  `Not credited`. The GnollHack row says "The GnollHack art team; see [[Credits]]" and names
  no individual artist.
- **Notes.** See [Notes for the Reader](#notes-for-the-reader).
- **`### Tile Sets Shared by Several Projects`** has the table
  `| Tile Set | Art | Made By | Origin and License |`, with the stock tiles first and the
  other tile sets in alphabetical order. The Art cell is the class the set adds to a project
  that offers it: 🧩 for most, 📦 for the NetHack Modern tile set, ⚖️ for Nevanda and
  ZeldHack. "Origin and License" says in a few words how the set came about,
  attributed to its maker where it is ⚖️, and names the license or says "No license stated."
  A sentence under the table names the tile sets that are left out because no page by their
  makers was found, and the note callout follows it.

### Notes for the Reader

A reader who sees ⚖️ on a project must be able to tell, without leaving the page, which tile
set it is for and what is known about it. Four places carry that, and all four change
together with the icon they explain:

1. **The Notes column** of the Artwork and Credits table says what each icon is for that is
   not self-explanatory: every ⚖️, 📦, 🤖, and ❔, and every later icon, such as "⚖️ is for
   Nevanda, one of the tile sets you can select." or "🧩 is for the classic tiles, which you
   can switch to." A row with a single 🎨 or 🧩 may leave the cell empty, name the project's
   own additions, or say that the project starts in text.
2. **The note under the tile set table**, one `> ℹ️ **Note:**` callout for all tile sets
   classed ⚖️. It says, without blame, that several projects carry ⚖️ only because they
   include Nevanda or ZeldHack, what each maker says about the set, that the projects
   offering the set did not take that art from anywhere themselves, and that another tile
   set can be selected in them. It names every tile set classed ⚖️.
3. **Each entry whose Art field has ⚖️** ends its description with one short sentence that
   names the tile set and links the tile set table, such as "⚖️ is for Nevanda, one of the
   tile sets you can select; see
   [[Tile Sets Shared by Several Projects|#tile-sets-shared-by-several-projects]]." The
   ZeldHack entry instead states its own origin, attributed to its author.
4. **The ⚖️ meaning** in the `### Art` icon table says that, as a later icon, it is for a
   tile set the project lets you select and not for the project's own work.

A ⚖️, 📦, 🤖, or ❔, or a later icon, never appears without its explanation in the Notes
column, and a ⚖️ never without the closing sentence in its entry. The same pattern applies
to a later 📦 or 🤖 that comes from a reused tile set: the closing sentence names that tile
set too, such as "📦 is for the NetHack Modern tile set and ⚖️ for Nevanda, two of its tile
sets; see ...", and the 📦 meaning in the `### Art` icon table says what a later 📦 is for.

## Which One to Pick?

### List Membership

| List | Holds |
| :-- | :-- |
| iPhone or iPad, Android phone or tablet, Mac, Windows PC, Linux PC, Steam Deck | Every installable entry whose link list names that platform. Never a browser entry. |
| Desktop web browser | Every browser entry, the Hardfought and NAO web terminals included. |
| Mobile web browser | Every browser entry whose platforms are `Desktop and mobile web browsers` or `Desktop web browsers, tablets held sideways`; the second kind adds the note `(tablets held sideways, not phones)`. |
| The current-version list (now "Vanilla NetHack 5.0") | Every project that shows the current vanilla version with graphics. |
| An older version of vanilla NetHack | Every project that shows an older vanilla version with graphics, with that version in parentheses, such as `(NetHack 3.6.7)`. |
| A NetHack variant | Every variant, and every port or server that shows a variant with graphics, with the variant in parentheses when the project is not the variant itself. |
| Japanese text | Every project with Japanese text. |
| Both music and sound effects | Every entry with 🎵. |
| Original artwork | Every project whose first art icon is 🎨, once, linking its installable entry, or its browser entry when it has no other. The sentence under the list links Artwork and Credits. |
| Virtual reality or first-person 3D | Every project with such a view, with a note when only part of it qualifies. |
| Playing on a public server | The public servers whose games the NetHack Scoreboard reads (its Data Sources list on `https://nethackscoreboard.org/about.html`), and the clients for them. A project that keeps games on its own server that the Scoreboard does not read, such as WebHack, is left out and named in the sentence under the list. |
| Competing on the NetHack Scoreboard or in Junethack | The projects in the Scoreboards and Tournaments list. |
| Playing without an internet connection | Every installable entry except the clients in "Playing on a public server", and every browser entry whose description says it works without a connection, with a note naming how: `(after one visit online)`, `(offline mode)`. Check the site's service worker for what it stores, not only its own claims. The sentences under the list name the clients that are left out and say that a browser version must first be opened online. |

- A project appears at most once per list. In lists other than the two web browser lists, an
  item links to the project's installable entry when it has one; a project that exists only in
  the browser links to its browser entry.
- A note in parentheses is added only when the list needs it: a version in the older-version
  list, a variant name, `(web version)`, `(tablets held sideways, not phones)`,
  `(also Intel Macs)`, or how a browser version plays offline in the offline list.
- In the Mac list, an item whose entry names `macOS (Apple silicon and Intel)` gets the note
  `(also Intel Macs)`, such as `3. [[NetHack Cocoa|#nethack-cocoa]] (also Intel Macs) ✅ 🎨`. The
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
5. Items marked ⌨️, **only in the phone, tablet, and mobile web browser lists**, in the same
   group order. An item with both 📱 and ⌨️ goes here.
6. Items marked ⚠️, in every list, in the same group order, including items that also have
   📱 or ⌨️. In the offline list, the items whose entries are marked ☁️ go here too.

In a list that does not show 📱 or ⌨️, an item is placed as if it did not have that mark. ⚡,
✅, 🕰️, 🌍, 🖥️, 🎵, 🎨, and ☁️ never change an item's place.

Example, the Android list: GnollHack and NetHack 3D (⭐), Amphitere (Experiment), DartHack (⌨️),
NetHack Android (JodiJodington) and NetHack Android (skwidge) (⌨️ and ⚠️, so with the ⚠️
items).

### Icons on an Item

An item is `N. [[Name|#anchor]]`, then an optional note in parentheses, then its icons in this
order, each preceded by one space: ⭐ ⚡ ✅ 🕰️ 🌍 🖥️ 🎵 🎨 📱 ⌨️ ☁️ ⚠️. Which of them it carries:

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
- 📱 only in the Mac list. ⌨️ only in the iPhone or iPad, Android phone or tablet, and Mobile
  web browser lists. These two matter only on those devices.
- ☁️ when the linked entry is marked ☁️, in every list except the offline list.
- ⚠️ when the linked entry is marked ⚠️, in every list. In the offline list, also when the
  linked entry is marked ☁️, because its server cannot keep games played offline.

Mark an item only for the version it links to. Examples from the page:

```markdown
2. [[iNethack2|#inethack2]] ⚡ 🕰️ ⌨️                                  (iPhone or iPad)
6. [[iNethack2|#inethack2]] ⚡ 🕰️ 📱                                  (Mac)
2. [[iNethack2|#inethack2]] (NetHack 3.6.7) ⚡ 🕰️                     (older version)
1. [[Hardfought web terminal|#hardfought-web-terminal]] ✅ 🌍 🖥️     (Desktop web browser)
2. [[neohack|#neohack]] ✅ 🌍 🎨 ⌨️ ☁️                                (Mobile web browser)
10. [[neohack|#neohack]] ✅ 🌍 🎨 ☁️                                  (current version)
9. [[BlissHack (web version)|#blisshack-web-version]] ✅ 🌍 ⚠️       (Desktop web browser)
17. [[neohack|#neohack]] (after one visit online) ✅ 🌍 🎨 ⚠️         (Offline)
1. [[GnollHack|#gnollhack]] ⭐ ⚡ 🎵 🎨                                (Original artwork)
3. [[NetHack Cocoa|#nethack-cocoa]] (also Intel Macs) ✅ 🎨          (Mac)
```

### The Page's Own Explanation

"Order and Signs", "Additional Signs", and the paragraph after them tell readers these rules:
the group order, what each sign means (🎨 included, with its link to Artwork and Credits),
which signs appear only in some lists, that the version lists show only their own version's
sign, and that ☁️ becomes ⚠️ in the offline list. Whenever a rule changes, rewrite that text
to match; it must never describe a rule the lists no longer follow.

## Other Places That Name Projects

When a project is added, removed, renamed, or changes how its games are stored or counted,
update every one of these, not only the entry:

- The At a Glance row.
- The Artwork and Credits row, in the same place as the At a Glance row.
- The tile set table, when the project offers a tile set that is not in it yet, and the
  note under it, which names the tile sets classed ⚖️.
- Every "Which One to Pick?" list it fits, in its place in the order.
- The Scoreboards and Tournaments list and the paragraph under it.
- The Safari warning at the start of Play in a Web Browser, which names the browser versions
  that keep games on a server.
- The closing table, when the project leaves or returns, in the form of its existing rows.
- Any `[[Name|#anchor]]` link to the entry, when its heading changes.

## Changing a Rule

When the user changes how icons, order, or lists work:

1. Apply the rule to every list and table on the page, not only where the user pointed.
2. Rewrite the page's "Order and Signs" and "Additional Signs" text, and the Icons Used on This
   Page tables if a meaning changed.
3. Update this skill.
4. Update the scan page's Step 5, including its examples: each example quotes a real item with
   its current number, so renumber the examples when the lists change.
5. Update `check_ports_page.py` (`expected_icons`, `order_key`, `DEVICE_LISTS`, `ART_ORDER`,
   or the list names) so that it checks the new rule.
6. Run the checker, and confirm it still catches a deliberate mistake: copy the page to the
   session scratch directory, break one item, and run the checker on the copy.

## Verification

Run the checker from the repository root after every edit to the page:

```powershell
python -I .agents\skills\wiki_graphical_ports\check_ports_page.py
```

It prints one line per problem, with the line number, and a summary; it exits 1 when there is
any problem. It checks:

- Encoding: no BOM, CRLF only, a final CRLF, and U+FE0F after 🕰️, ⌨️, 🖥️, ☁️, ⚠️, and ⚖️.
- Each entry's first line: fields, status icon and name, audio icon, the art icons (only art
  icons, none repeated, the later ones in the order 🎨 🤖 🧩 📦 ⚖️, ❔ only first), marks and
  their order, 🖥️ and ☁️ only on browser entries, never ☁️ with ⚠️, ⚡ only on store entries,
  and a link list.
- That an entry with a later ⚖️ links the tile set table from its description, and that a
  project's installable and browser entries have the same art icons.
- The Mac platform names: no `Apple silicon Mac` or `macOS (Apple silicon)` in a link list or a
  Runs On cell.
- Alphabetical order of the entries in each section and of the At a Glance rows.
- Each At a Glance row against its entries: ⭐, ⚡, 🏪, 💾, 🌍 and its link, Status, Audio, Art,
  the ✅ and 🕰️ in the Game cell against the entries' descriptions, the Runs On marks and their
  order, 📱 only after `macOS`, and `macOS (Apple silicon and Intel)` in Runs On against the
  entries' link lists.
- Every list item: its number, that it links to an existing entry, its icons against the
  rules above, the older-version note, the tablet note, the `(also Intel Macs)` note against
  the entry's link list, and the order of the list.
- The membership of the device lists and the two web browser lists, from the entries' link
  lists, that the offline list holds every installable entry except the clients in the
  public server list, and that the "Original artwork" list holds exactly the projects whose
  first art icon is 🎨.
- The Artwork and Credits table: one row per At a Glance row, in the same order and with
  the same links, each Art cell against its entry, and a Notes cell that is not empty when
  the Art cell has more than one icon or holds ⚖️, 📦, 🤖, or ❔.
- That the `Tile Sets Shared by Several Projects` heading exists and that a
  `> ℹ️ **Note:**` line follows its table.
- That every `[[...|#anchor]]` link on the page matches a heading, and that the Last web scan
  line exists.

It cannot check facts about the projects, whether a version really has tiles, whether an art
class or a credit is right, what a Notes cell or a closing sentence says, membership of the
other lists, Most Developed Interfaces, grammar, or whether the page's explanation matches
the rules. After the checker passes:

1. Reread every section you changed, and the "Order and Signs" and "Additional Signs" text.
2. Check grammar and capitalization per `wiki_editing` section 6.
3. Run the `wiki_editing` section 18 closing step.

## Handoff

Never commit or push. Report the checker's summary line and the section 18 outputs, list what
changed and the evidence for every new fact (a URL), and print the `git` commands for the user.
