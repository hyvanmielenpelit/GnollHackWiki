> 👉 **GnollHack is a free, open-source game that ships from one C and .NET codebase on six platforms, with an AI advisor that looks its answers up in the game's source code.**

## ℹ️ Introduction

By audience, GnollHack is small. It is a free, non-commercial traditional roguelike with 64 user reviews on Steam, over 10,000 installs on Google Play, and about 4,000 monthly players.

What it offers software engineers is complete, shipped software whose source is public: About 1.2 million lines of code, six platforms, and ten public repositories. It has something for engineers and something for players, and in several areas other games are ahead of it.

## 📊 The Project in Numbers

| Part | Figure |
| :--- | :--- |
| **Game engine** | About 500,000 lines of C, forked from NetHack 3.6.2 in July 2019 |
| **Client** | About 180,000 lines of C# and XAML in one codebase |
| **Server software** | About 550,000 lines of code, not counting its tests |
| **Platforms** | Android, iOS, Windows, macOS, Linux, and the Steam Deck |
| **UI frameworks** | .NET MAUI on Android, iOS, and Windows. The same app runs on Avalonia UI on Linux, the Steam Deck, and macOS |
| **Runtime** | .NET 11 on CoreCLR across all six platforms, including Android and iOS, with ReadyToRun release builds |
| **Drawing and sound** | SkiaSharp with GPU acceleration, and FMOD |
| **Content** | Over 23,000 tiles, over 1,100 sound effects, 38 music tracks, and over 5,000 voiced lines by 96 actors in 111 roles |
| **Source** | Ten public repositories. The game code is under the NetHack General Public License, the server software is under the MIT License, and the art, audio, and wiki are under CC BY-NC 4.0 |
| **Price** | Free, with no ads and no purchases |

## 🏗️ What Engineers Can Use It For

For an engineer, GnollHack is a worked example of the following:

| Use | What GnollHack provides |
| :--- | :--- |
| **A full-size .NET MAUI and Avalonia UI app** | A C engine built as a native library and called through P/Invoke, about 60 callbacks from C to C#, an engine thread and a UI thread joined by two queues, SkiaSharp drawing on the GPU, FMOD audio, and an embedded web view with a two-way JavaScript bridge |
| **One codebase released on six platforms** | Releases on Google Play, the App Store, and Steam, an MSIX package, an AppImage, and a signed and notarized macOS app for Apple Silicon |
| **Source that can be built and profiled** | Public repositories for the game, the tiles, the sounds, and the server software, with build instructions for every client |
| **New .NET releases under a real workload** | Releases built on .NET 11 release candidates and .NET 11; see [[.NET Versions in Releases|#net-versions-in-releases]] |
| **Coding agents on a mixed C and C# codebase** | A documented division of work between people and agents, and a workflow in which a person approves a written plan; see [[Coding Agents|#coding-agents]] |
| **An AI advisor grounded in source code, and its benchmark** | An embedded web chat with 31 server and device tools, and a multi-judge benchmark using the production prompt and tools; see [[The AI Advisor and Its Benchmark|#the-ai-advisor-and-its-benchmark]] |

### .NET Versions in Releases

The .NET version of the client at its main releases:

| Date | .NET version | Release |
| :--- | :--- | :--- |
| **July 30, 2024** | .NET 8 | Windows beta |
| **February to April 2025** | .NET 9 | Android and iOS moved from Xamarin.Forms to .NET MAUI. The Windows version was released on Steam on April 30 |
| **July 17, 2026** | .NET 10 | First macOS release, as the iOS app on Apple Silicon Macs |
| **October 22, 2026** | .NET 11 release candidate 2 | Linux version, on Avalonia UI |
| **November 5, 2026** | .NET 11 release candidate 3 | Native macOS version, on Avalonia UI |
| **November 2026** | .NET 11 | All six platforms |

The Linux and macOS versions were built on release candidates because Avalonia.Controls.Maui, the library that runs .NET MAUI's controls on Avalonia UI, exists only for .NET MAUI 11.

### Coding Agents

People write the C game engine. Agents now write most new code in the C# client, the server software, and the websites under human review, and the Gnoll Overseer and GnollBench are written entirely by agents. A person approves a written plan before any larger change is made.

The Gnoll Overseer and GnollBench are about 890,000 lines of code with their tests, and agents wrote them between late July and late November 2026. This is production code that was revised many times along the way, not the first output of a model.

Two yardsticks show the pace. One is the game's own client, which one developer wrote by hand before coding agents were in use, alongside work on the game engine. The other is the range that Steve McConnell's *Code Complete* (2nd edition) gives for a project of a million lines: 700 to 10,000 lines per developer per year.

| Work | Written by | Lines | Period | Lines per month |
| :--- | :--- | ---: | :--- | ---: |
| **Client as of June 2026, C# and XAML** | One developer, by hand | About 89,000 | May 2021 to June 2026 | About 1,460 |
| **Gnoll Overseer and GnollBench, without tests** | Agents, supervised by one developer | About 525,000 | Late July to late November 2026 | About 131,000 |
| **Gnoll Overseer and GnollBench, with tests** | Agents, supervised by one developer | About 890,000 | Late July to late November 2026 | About 223,000 |
| ***Code Complete* range** | One developer | | | About 60 to 830 |

Without tests, the Overseer work produced code about 90 times faster than the hand-written client, and over 150 times faster than the top of the published range. Both sides of the first comparison count program code and markup in the same way, without generated code and third-party libraries. The client is counted as it stood at the start of June 2026, before agents began to add to it. A line count measures how much code was produced, not how much it does.

Agents also trace crash reports from Sentry into the source code of the underlying frameworks (such as .NET MAUI, the .NET runtime, Avalonia UI, and SkiaSharp) and draft upstream issues with a minimal reproduction, as described in [[How We Use Coding Agents, and Where We Don't|/Guides/GnollHack, Gnoll Overseer, and GnollBench for Software Engineers#how-we-use-coding-agents-and-where-we-don-t]].

### The AI Advisor and Its Benchmark

The [[Gnoll Overseer]] has 31 tools, 20 on the server and 11 on the player's device. It reads a text snapshot of the game in progress, the game data, nearly 5,000 pages of the GnollHack and NetHack wikis, and the C source code of both games. A survey of AI gaming assistants in [[/Guides/What Makes Gnoll Overseer Special]] found no other in-game advisor that reads the whole game state and checks its answers against the game's source code.

[[GnollBench]] tests a candidate model with the production prompt and the 17 read-only server tools of the live advisor. A blind panel of two judges from two providers grades the answers. A confident falsehood that would harm a player caps an answer's score at 25 out of 100, and an honest "not found" keeps a floor of 50.

## 🕹️ What Players Get

| Area | What the game has |
| :--- | :--- |
| **Rules** | NetHack 3.6.2's rules, extended: 13 character classes, 5 races, over 200 spells in 12 schools, and 22 equipment slots |
| **Platforms and controls** | Six platforms, played by touch, with keyboard and mouse, or with a controller and radial menus. [[Save File Transfer]] moves a game between any two platforms |
| **Offline play** | The game needs no account and no internet connection. Top scores, bones sharing, save transfer, and the Gnoll Overseer need a free account |
| **Easier start** | Seven difficulty levels and four gameplay modes, with no permanent death in the default Modern Mode. Examine shows an item's exact statistics, many of NetHack's instant deaths are delayed by several turns, and the optional Gnoll Overseer has spoiler protection |
| **Art and audio** | Made by people, not generated with AI |
| **Price** | Free, with no ads and no purchases, funded by a nonprofit |

[[What Makes GnollHack Unique]] sets these features against those of other games.

## ⚖️ Where Other Games Are Ahead

The figures are what stores and developers publish. They do not judge how good a game is.

### Audience

| Area | GnollHack | Ahead of it |
| :--- | :--- | :--- |
| **Audience** | 63 user reviews on Steam and over 10,000 installs on Google Play | Every game named on [[What Makes GnollHack Unique]] has more user reviews on Steam, from about 5 times to over 14,000 times as many |

GnollHack is a non-commercial project funded by [[Sound Mind Games|Developer]], a Finnish nonprofit, whereas ten of the eleven games compared on [[What Makes GnollHack Unique]] are commercial titles sold on Steam. Among free traditional roguelikes on Steam, its review count is typical.

### Presentation and Content

| Area | GnollHack | Ahead of it |
| :--- | :--- | :--- |
| **Graphics** | 2D tiles of 64×96 pixels that put clarity ahead of artistic style | Among the paid games on [[GnollHack's Production Value Compared]], The Binding of Isaac: Rebirth has dynamic lighting, Hades has hand-painted environments, and Jupiter Hell is in 3D |
| **Sound effects** | Taken from a sound library | At least four of the games compared there credit a sound designer or an audio studio |
| **Music** | 38 tracks, 14 of them composed for the game | Stardew Valley lists 100 tracks |
| **Voice acting** | Over 5,000 lines, in English, for part of the text | Hades has 21,020 voiced lines. Alien: Isolation has full audio in seven languages |

### Features and Platforms

| Area | GnollHack | Ahead of it |
| :--- | :--- | :--- |
| **Multiplayer** | Single-player. Other players appear through shared bones files, top scores, and tournaments | Pathos has split-screen co-op and co-op over a network |
| **Consoles and web** | No console versions or graphical web build; no plans to support gaming consoles | Pathos runs on Xbox and in a web browser |
| **Languages** | English only | Pathos is translated into 16 languages on Steam |

### Engineering Coverage

As an engineering example, GnollHack leaves these areas out:

| Area | GnollHack | Not covered |
| :--- | :--- | :--- |
| **Rendering** | 2D drawing through SkiaSharp | 3D pipelines and shaders |
| **Desktop trimming and Native AOT** | The Windows, Linux, Steam Deck, and macOS builds run self-contained on CoreCLR with ReadyToRun and the JIT, without trimming | IL trimming on desktop, and Native AOT |
| **CPU architectures** | x64 on Windows and Linux, Apple Silicon on macOS, Arm64 and x64 on Android, and Arm64 on iOS | Arm64 on Windows and Linux, and Intel Macs |

## 💡 Summary

GnollHack is a non-commercial game, and by audience it is small. For players, it is a free traditional roguelike on six platforms that extends NetHack's rules and can be played without permanent death. For engineers, it is a public codebase that runs a C engine inside .NET MAUI and Avalonia UI and is released on new .NET versions. Much of its code is written by coding agents, and its AI advisor checks its answers against source code.

## 📖 Learn More

- [[Articles for Software Developers]]
- [[How GnollHack is Engineered]]
- [[Shipping a Cross-Platform Roguelike and Its AI Advisor with .NET MAUI, Avalonia UI, and Frontier AI Models|/Guides/GnollHack, Gnoll Overseer, and GnollBench for Software Engineers]]
- [[What Makes GnollHack Unique]]

## 📅 Validity

As of version 3.51, with store data read from November 28 to November 30, 2026.
