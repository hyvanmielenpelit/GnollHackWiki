# Graphical NetHack Ports to Install on Your Device

> 👉 **The graphical NetHack ports and variants that you download and install yourself, without an online store.**

The icons in each entry's first line are explained in [[Icons Used in This List|/Graphical NetHack Ports and Variants#icons-used-in-this-list]], and [[At a Glance|/Graphical NetHack Ports and Variants#at-a-glance]] compares all projects in one table. The projects with a listing in an online store are on [[/Graphical NetHack Ports/Online Stores]], and the versions that run in a web browser are on [[/Graphical NetHack Ports/Play in a Web Browser]].

## Amphitere

🧪 **Experiment** · Free · 🔇 · 🧩 ⚖️

An Android port of vanilla NetHack 5.0 ✅, built for touch screens, gamepads, and dual-screen devices, with several tile sets and an ASCII mode. You move by tapping the map and give commands from a palette of buttons, and an overlay editor lets you move nearly every on-screen element, with separate layouts for portrait and landscape. Each release also includes Amphitere Classic, which plays NetHack 3.6.7 🕰️. Requires Android 13 or later. In alpha. ⚖️ is for Nevanda, one of the tile sets you can select; see [[Tile Sets Shared by Several Projects|/Graphical NetHack Ports/Artwork and Credits#tile-sets-shared-by-several-projects]].

- [GitHub](https://github.com/fancypantalons/Amphitere/releases): Android

## BlissHack

🧪 **Experiment** · Free · 🔇 · 🧩

A newcomer-friendly version of vanilla NetHack 5.0 ✅, with the official tiles by default, an ASCII mode, a graphical status display, and a customizable action bar. In alpha.

- [GitHub](https://github.com/lightmain/BlissHack/releases): Windows, macOS

## EvilHack

🟢 **In active development** · Free · 🔇 · 🧩

A challenging NetHack 3.6 variant. The Windows download includes a graphical version with tiles, and a custom tile set is offered alongside it.

- [GitHub](https://github.com/k21971/EvilHack/releases): Windows

## NetHack 3D

⭐ 🟢 **In active development** · Free · 🔇 · 🧩 📦 ⚖️

A 3D interface for vanilla NetHack 5.0 ✅, NetHack 3.6.7 🕰️, and SLASH'EM, with overhead, first-person, and virtual reality views, several built-in tile sets, and sound effects but no music. 📦 is for the NetHack Modern tile set, which can be selected for NetHack 3.6.7, and ⚖️ is for Nevanda, the tile set that NetHack 3.6.7 starts with, while NetHack 5.0 starts with PixelHack; see [[Tile Sets Shared by Several Projects|/Graphical NetHack Ports/Artwork and Credits#tile-sets-shared-by-several-projects]].

- [GitHub](https://github.com/JamesIV4/nethack-3d/releases): Windows, macOS (Apple silicon and Intel), Linux (including the Steam Deck), Android, Meta Quest

## NetHack 5.0 (official)

🟢 **In active development** · Free · 🔇 · 🎨

The NetHack DevTeam's current release ✅, published in May 2026. The Windows download includes both a text version and a graphical version with tiles, which plays a few sound cues but no music. The tiles are NetHack's own artwork; the original ones were provided by Warwick Allison. An MS-DOS build with an optional tiled display is also available.

- [nethack.org](https://www.nethack.org/v500/ports/download-win.html): Windows (x64 and ARM64)
- [nethack.org](https://www.nethack.org/v500/ports/download-msdos.html): MS-DOS

## NetHack Android (JodiJodington)

🧪 **Experiment** · Free · 🔇 · 🧩 ⚖️ · ⌨️ ⚠️

A NetHack 5.0 ✅ update of the long-standing Android port of vanilla NetHack by gurrhack, with tile graphics. You move by tapping the map, and commands come from a row of buttons and from an on-screen keyboard that the row opens; a direction keypad appears when the game asks for a direction. It starts in ASCII until you choose a tile set in its settings. Distributed as APK files. ⚖️ is for Nevanda, one of the tile sets you can select; see [[Tile Sets Shared by Several Projects|/Graphical NetHack Ports/Artwork and Credits#tile-sets-shared-by-several-projects]].

> ⚠️ **Warning:** Android can close an app in the background at any time, and this port writes its save file in place. If Android closes it in the middle of saving, the save file is cut short and cannot be loaded; players have lost games this way, and the original port by gurrhack has the same problem. The developer recommends setting the app's battery usage to Unrestricted in Android's app settings. The update also keeps a copy of the save, made when the game was last loaded, with the `.bak` extension.

- [GitHub](https://github.com/JodiJodington/NetHack-Android/releases): Android

## NetHack Android (skwidge)

🧪 **Experiment** · Free · 🔇 · 🧩 ⚖️ · ⌨️ ⚠️

A 64-bit rebuild of the long-standing Android port of vanilla NetHack by gurrhack, which plays NetHack 3.6.7 🕰️ on current Android devices, with tile graphics. You move by tapping the map, and commands come from a row of buttons and from an on-screen keyboard that the row opens; a direction keypad appears when the game asks for a direction. It starts in ASCII until you choose a tile set in its settings. It has no ads. The download is a test build, distributed as an APK file for 64-bit devices; newer versions are in open testing on Google Play and have not been released there. Requires Android 5.0 or later. ⚖️ is for Nevanda, one of the tile sets you can select; see [[Tile Sets Shared by Several Projects|/Graphical NetHack Ports/Artwork and Credits#tile-sets-shared-by-several-projects]].

> ⚠️ **Warning:** This port saves games the same way as the original port by gurrhack, so a save can be lost as in [[NetHack Android (JodiJodington)|#nethack-android-jodijodington]]: If Android closes the app in the middle of saving, the save file is cut short and cannot be loaded. It keeps no backup copy of the save.

- [GitHub](https://github.com/skwidge/NetHack-Android/releases): Android

## NetHack Cocoa

🟢 **In active development** · Free · 🔇 · 🎨 🧩

A native Mac app for vanilla NetHack 5.0 ✅, with a painted tile set by Kevin Tam in 64- and 128-pixel sizes and the classic tiles. Requires macOS 12 or later.

- [GitHub](https://github.com/glorat/nethack-cocoa/releases): macOS (Apple silicon and Intel)

## NetHack Modern

🧪 **Experiment** · Free · 🎵 · 🧩

A fork of vanilla NetHack 5.0 ✅ that keeps the rules and saves unchanged and adds a dark interface, floating damage numbers, health bars, animations, particle effects, lighting, sound effects, level ambience, and music on the menu screens. It comes with a new GPU-drawn SDL window on Windows and Linux and a restyled version of NetHack's own Windows tiles interface.

- [GitHub](https://github.com/TheMetabee/NethackModern/releases): Windows, Linux (AppImage)

## NetHack Modern Rebalance

🧪 **Experiment** · Free · 🎵 · 🧩

[[NetHack Modern|#nethack-modern]] with the rules of NetHack 5.0 Rebalance, the unofficial fork played on the [[zwarfhack.org web terminal|/Graphical NetHack Ports/Play in a Web Browser#zwarfhack-org-web-terminal]], which takes some of NetHack 5.0's changes back toward NetHack 3.6.7. It has the same dark interface, animations, effects, sound effects, level ambience, and menu music, in the GPU-drawn SDL window on Windows and Linux and in the restyled Windows tiles interface. Its saved games are kept apart from those of other NetHack builds. The Linux build is untested.

- [GitHub](https://github.com/TheMetabee/NethackModernRebalance/releases): Windows, Linux (AppImage)

## NetHack Tiles Client

🧪 **Experiment** · Free · 🔇 · 🧩

A desktop client that connects to the NAO and Hardfought public servers and draws the game with tiles instead of text. It comes with tile sets only for vanilla NetHack 5.0 ✅ and 3.6.7 🕰️, so NetHack 3.4.3 and the variants on those servers are shown as text. Tiles need `OPTIONS=vt_tiledata` and `OPTIONS=windowtype:tty` in the options file on the server.

- [GitHub](https://github.com/statico/nethack-tiles-client/releases): Windows, macOS (Apple silicon and Intel), Linux

## NetHackJP

🧪 **Experiment** · Free · 🔇 · 🧩

An unofficial Japanese translation of NetHack 5.0 ✅, with a graphical interface on Windows and Qt and X11 interfaces on Linux.

- [GitHub](https://github.com/satokiyon/NetHackJP/releases): Windows, Linux

## xNetHack

🟢 **In active development** · Free · 🔇 · 🧩

A NetHack variant that refines and expands the vanilla game. The Windows download includes a graphical version with tiles.

- [GitHub](https://github.com/copperwater/xNetHack/releases): Windows

## 📅 Validity

**Last web scan:** November 7, 2026.
