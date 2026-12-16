---
name: wiki_stream_kit
description: "Required before editing Stream Kit.md, any file under uploads/Stream Kit/, or the Eric Matyas rows of Music.md. Covers where the music credit images and their previews live, the link form to the hyvanmielenpelit/GnollHackPressKit repository, the images and previews, which that repository's build script generates from Music.md and which are never edited by hand, the rebuild that a change to the Eric Matyas rows triggers, the -vN naming of a changed preview, and the rule for the credit in a live stream."
---

# Stream Kit Page

`Stream Kit.md` offers streamers and video makers ready-made images that credit Eric Matyas
for his music in GnollHack. Read `wiki_editing` first; this skill adds only what is
particular to this page.

## Where Things Live

| Thing | Place |
|-------|-------|
| The page | `Stream Kit.md` in this repository |
| The previews on the page | `uploads/Stream Kit/` in this repository, WebP |
| The full-size PNG files | The public repository `hyvanmielenpelit/GnollHackPressKit`, in `stream-kit/` |
| The usage terms | `LICENSE.md` of that repository |
| The build script | `tools/build_stream_kit.py` of that repository; its `tools/README.md` explains the build |
| The track titles | The Eric Matyas rows of "Where Each Track Plays" in `Music.md` of this repository, which the script reads |

The wiki holds previews only. Never put a full-size credit image under `uploads/`.

A full-size file is linked as
`https://github.com/hyvanmielenpelit/GnollHackPressKit/raw/main/stream-kit/<file>`. A preview
is an `<img>` inside an `<a>` that points at its full-size file, in a table cell with its
caption and one link per pixel size, as on `Press Kit.md`. The `width` attribute is half the
preview's pixel width.

## The Images and the Previews Are Generated

Every file in `stream-kit/` of the kit repository and every file in `uploads/Stream Kit/` is
written by the build script. Never edit, rename, add, or replace one by hand: change
`Music.md` or the tables at the top of the script, and run it. The script needs Chrome,
Python with Pillow, and the two repositories, and nothing else, so an agent can run it
without asking for source folders:

```powershell
python C:\hmp\GnollHackPressKit\tools\build_stream_kit.py --force
```

It fails if the count of Eric Matyas's tracks in the two tables of `Music.md` disagrees, if
the content leaves its safe area, if a preview is over 100 KB, or if a file in either
folder is not one it writes. A rebuild from unchanged sources is byte-identical on the same
machine; if it is not, find out what changed in the toolchain before keeping the new files.

## When to Rebuild

A change to the Eric Matyas rows of `Music.md` (a track added, removed, renamed, or no
longer played) changes the card. Do all of this in the same round:

1. Run the script and look at every PNG file and every preview it wrote.
2. Give each preview whose content changed its new name (next section).
3. Update `Stream Kit.md` from `build/stream-kit/` of the kit repository: the preview names,
   the text under "Credit as Text" from `credit.txt`, and every count of his tracks on the
   page.
4. Check the other pages that count or list his tracks: `Live Streaming Instructions.md`
   and Schedule B of `Streaming and Video License.md`. The license is a legal page with a
   version number; tell the user what differs instead of editing it unasked.
5. Re-determine the Validity line of `Stream Kit.md` as `wiki_editing` section 20 says.
6. Check that every preview on the page exists, that every file in `uploads/Stream Kit/` is
   used, and that every full-size link names a file in `stream-kit/`.
7. Run the closing step of `wiki_editing` section 18.

## File Names and Caching

Every file under `/uploads/` is cached under its name, as `wiki_controller_images` explains.
A preview whose content changes therefore takes the next `-v<N>` suffix, set by `version`
in the `PREVIEWS` table of the script: `gnollhack-music-credits-1920x1080-w640.webp` becomes
`gnollhack-music-credits-1920x1080-w640-v2.webp`. Delete the old preview, because the script
stops on a file it does not write, and change the name on the page. The full-size PNG
files keep their names.

## The Credit in a Live Stream

Eric Matyas's attribution page asks for the credit in the video itself, with his tracks
named, and asks live streamers for a spoken credit. The user decided on December 16, 2026,
that the card shown on screen is a sufficient credit in a live stream, because it puts
every track name in the stream itself. The pages therefore offer the card as a full
alternative to the spoken credit, and two limits bind every page of the wiki:

- No page states or suggests that Eric Matyas has approved, confirmed, or accepted the
  card for live streams, unless he has and the user says so.
- A page may give his own stated reason: The credit must be in the stream or video itself,
  because people often do not read the description.

The spoken credit stays on the pages as the way to credit him without a card, and section
6.1 of `Streaming and Video License.md` keeps reporting his own wording.

## Writing the Page

- The page addresses streamers and video makers as "you", as `Live Streaming Instructions.md`
  does.
- Check every menu and button name of OBS Studio and Streamlabs Desktop against the program
  or its documentation before writing it.
- Name a mobile app only after verifying that it accepts an image overlay.
- The card's text is set in the script and approved by the user: the track titles, "by Eric
  Matyas", "www.soundimage.org", one line for Avalkis, and one line saying where the game
  is free. Do not add a short badge without the track names: it would not meet his rule for
  a game with several composers.

## Committing

The page's full-size links work only after the kit repository is pushed. An agent pushes
nothing: it prints the commands, kit repository first, then this one.
