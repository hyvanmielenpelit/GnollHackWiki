> 👉 **Around the DevTeam's core game, NetHack relies on third-party store ports and community-run servers, scoreboards, bones tools, and bots, whereas GnollHack ships signed store apps of its own and operates its own account, save, scoreboard, bones, and AI services.**

## ℹ️ Introduction

NetHack began in 1987 as a local single-player game. The NetHack DevTeam develops the C game itself and releases source code and official binaries for Windows, MS-DOS, and Amiga. Almost everything around the game grew over decades as independent community projects: store ports by third-party developers, public Linux servers where players connect over SSH so games are logged and cannot be tampered with, a global scoreboard that aggregates server log files, a utility for exchanging bones files, and IRC bots that announce milestones and answer spoiler questions.

GnollHack, forked from NetHack 3.6.2 in 2019, ships both the game and the services around it. [[Sound Mind Games|Developer]] (Hyvän mielen pelit ry) distributes signed graphical apps on Google Play, the App Store, Steam, and GitHub, and runs web services for [[GnollHack Account]] logins, scoreboards, [[Bones Sharing]], cross-platform [[Save File Transfer]], cloud replays, and the [[Gnoll Overseer]] AI advisor (see [[How GnollHack is Engineered]]).

Neither game requires an account or an internet connection for local play. Where NetHack relies on public SSH servers for verified scores, tournament games, and shared bones, GnollHack supports those directly in its offline-capable apps when an account is signed in. At the same time, GnollHack connects back into NetHack's community infrastructure: Its account server publishes a standard game log feed to [NetHack Scoreboard](https://nethackscoreboard.org/) and [Junethack](https://junethack.net/), and its text version also runs on [Hardfought](https://www.hardfought.org/).

## 📲 Distribution and App Store Presence

GnollHack is distributed through [Google Play](https://play.google.com/store/apps/details?id=com.soundmindentertainment.gnollhack), the [Apple App Store](https://apps.apple.com/us/app/gnollhack/id1626979951), and [Steam](https://store.steampowered.com/app/3558190/GnollHack/), with age ratings (ESRB Everyone 10+, PEGI 7+, and regional equivalents), and as direct packages on [GitHub](https://github.com/hyvanmielenpelit/GnollHack/releases) (see [[Download]]). Every store version is the developer's own.

The DevTeam distributes NetHack's source code and official binaries only through [`nethack.org`](https://www.nethack.org/) and GitHub. The versions in app stores are made by other developers, such as [iNethack2](https://apps.apple.com/us/app/inethack2/id962114968) (iOS), [Vulture for NetHack](https://store.steampowered.com/app/341390/Vulture_for_NetHack/) (Steam), and [NetHack: Legacy](https://store.steampowered.com/app/837200/NetHack_Legacy/) (Steam), a variant developed independently of the DevTeam (see [[Graphical NetHack Ports and Variants]]).

### Code Signing and Notarization

Windows, macOS, Android, and iOS check who published a program before they install or run it, and a download that fails the check is blocked or takes extra steps to start. GnollHack's builds are signed for each of these systems in the name of Hyvän mielen pelit ry, the association behind Sound Mind Games. The DevTeam's official NetHack binaries are for Windows, MS-DOS, and Amiga only, so on the other platforms signing is up to whoever builds or packages the game.

| Platform | NetHack (DevTeam's Downloads) | GnollHack |
|----------|-------------------------------|-----------|
| **Windows** | ❌ ZIP files for x64 and ARM64 from `nethack.org`, with SHA-256 checksums on the download page. The programs in the x64 package are not code-signed. | ✅ **Steam**: Every program file is signed (GnollHack's own files with a certificate that Microsoft issues to Hyvän mielen pelit ry).<br />**GitHub**: An MSIX package signed with the developers' own certificate, which the player [[installs first|/Development/Installing MSIX Packages on Windows 10 and 11]]. |
| **macOS** | ➖ No official binary; built from source or installed with a package manager such as [Homebrew](https://formulae.brew.sh/formula/nethack). | ✅ Signed with an Apple Developer ID and notarized by Apple, on Steam and as a DMG on GitHub. |
| **Android** | ➖ No official version. | ✅ On Google Play, from a developer account that Google has verified. |
| **iOS** | ➖ No official version. | ✅ On the App Store, reviewed and signed by Apple. |
| **Linux and Steam Deck** | ➖ No official binary; built from source or installed with a package manager. | ➖ On Steam, and as an AppImage on GitHub with SHA-256 checksums. Linux has no publisher check to pass. |

✅ marks a signed build, ❌ an unsigned one, and ➖ a platform with no official binary or no check to pass.

How each platform enforces publisher checks:

- **Windows 11 (Smart App Control)**: When Microsoft's cloud service does not recognize a program, [Smart App Control](https://support.microsoft.com/en-us/windows/security/threat-malware-protection/smart-app-control-frequently-asked-questions) lets it run only if it has a valid signature from a trusted certificate authority. A block cannot be lifted for one program; the player has to turn Smart App Control off altogether. In November 2026, it stopped the Steam version of GnollHack from starting on a player's computer. The Steam build has been signed since then through Microsoft's [Azure Artifact Signing](https://azure.microsoft.com/en-us/products/artifact-signing/).
- **macOS (Gatekeeper)**: Since macOS Catalina, a downloaded app has to be signed with an Apple Developer ID and notarized, which means that Apple has checked it for malicious software. Gatekeeper [refuses to open any other app](https://support.apple.com/en-us/102445) until the player allows it under **System Settings → Privacy & Security → Open Anyway**.
- **Android (developer verification)**: Since September 30, 2026, apps from Google Play and six other stores install on certified Android devices in Brazil, Indonesia, Singapore, and Thailand only if they are registered by a developer whose identity Google has verified. Google plans to [extend the requirement](https://developer.android.com/developer-verification) to all apps on certified devices worldwide in 2027. An app from an unverified developer, such as an APK file downloaded from a website, can then be installed only through Android's advanced flow (a one-time setup requiring developer mode, a restart, and a one-day wait) or from a computer with a developer tool.
- **iOS**: On iPhones and iPads, there are no unsigned downloads. Apps come from the App Store after Apple's review, and in the EU, where other app marketplaces are allowed, Apple still notarizes every app.
- **Linux and Steam Deck**: Neither checks who published a program. Steam installs and updates GnollHack on both, and the SHA-256 checksums on GitHub show that an AppImage was downloaded intact.

### Signing and Store Costs

Each of these checks has a price, along with organization identity verification by Apple, Microsoft, and Google. At list prices, Apple's Developer Program, which covers the Developer ID certificate, notarization, and the App Store, is <span>$</span>99 a year, and Azure Artifact Signing starts at <span>$</span>9.99 a month. Google Play has a one-time registration fee of <span>$</span>25, and Steam charges <span>$</span>100 for each game, repaid only after the game has earned <span>$</span>1,000, which a free game without in-app purchases never does. Sound Mind Games carries these costs, and GnollHack is free on every platform, with no ads or microtransactions.

## 💻 Public Servers

Both NetHack and the text version of GnollHack can be played in a terminal over SSH on public Linux servers, where the server manages saves, game logs, bones files, and live spectating. NetHack has a larger network of community servers. GnollHack runs its own server and is also hosted on the community-run Hardfought network; see [[Public Servers]].

| Aspect | NetHack | GnollHack |
|--------|---------|-----------|
| **Primary Servers** | NAO ([`nethack.alt.org`](https://alt.org/nethack/)) and [Hardfought](https://www.hardfought.org/) (US, EU, and AU) | GnollHack's own server (`server.gnollhack.com`) and [Hardfought](https://www.hardfought.org/) (US, EU, and AU) |
| **Access Methods** | SSH, Telnet, and web terminal | SSH for the text version; the GnollHack app on each platform for the graphical version |
| **Server Management** | `dgamelaunch` (community open-source launcher) | Its own launcher software, based on `dgamelaunch` |
| **Live Spectating** | Built into `dgamelaunch` (`w` key over SSH) | The `w` key in the server menu on both SSH servers; not available in the graphical app |

## 👤 Accounts, Cloud Saves, and Cross-Platform Play

In NetHack, online accounts exist only on public SSH servers. In GnollHack, one optional web account connects the graphical apps across all six platforms for scoring, bones sharing, save transfers, cloud replays, the AI advisor, and tournaments.

| Aspect | NetHack | GnollHack |
|--------|---------|-----------|
| **Account System** | None for local play; a separate account on each public server, created through `dgamelaunch` | One [[GnollHack Account]] at [`account.gnollhack.com`](https://account.gnollhack.com/), used across Android, iOS, Linux, macOS, the Steam Deck, and Windows |
| **Cloud Save Transfer** | Not available for local builds; saves stay on one device or on one public server | [[Save File Transfer]] between devices and platforms through the cloud, for saves from version 3.1 on (see [[Save Game Compatibility]]). Because it moves the file rather than copying it, a save exists in only one place at a time. |
| **Anti-Cheat** | Enforced server-side on public servers, where players have no access to the save file; none for local play | [[Save File Tracking]] checks on desktop builds that a save is loaded only once and has not been modified (required before desktop score posting); enforced server-side on SSH servers |

## 🏆 Scoreboards and Tournaments

| Aspect | NetHack | GnollHack |
|--------|---------|-----------|
| **Score Logging** | Each public server writes an `xlogfile`, a machine-readable extended game log | The app posts scores directly to [`account.gnollhack.com`](https://account.gnollhack.com/), and SSH servers write `xlogfile` entries |
| **Global Aggregation** | [`nethackscoreboard.org`](https://nethackscoreboard.org/) collects the `xlogfile` feeds of NAO, Hardfought, and other servers | [`account.gnollhack.com`](https://account.gnollhack.com/) is the central scoreboard and publishes a game log feed so NetHack Scoreboard also lists the games posted there |
| **Scoring Model** | Gold carried, item values, dungeon depth, and experience | Achievements, with multipliers for difficulty and turn count, conduct bonuses, and role-specific scoring (see [[Scoring]]) |
| **Junethack** | Players play on the servers registered with [Junethack](https://junethack.net/), whose `xlogfile` feeds enter the tournament | The [[GnollHack Account]] is linked to a Junethack username, and scores are posted through the account service. [[Tournament Mode]] enforces [[Classic Mode]], at least Expert difficulty, server posting, and [[Save File Tracking]]. |

NetHack also had the `/dev/null/nethack` tournament, held from 1999 to 2016 and since retired. Instructions for entering GnollHack games in the annual June tournament are on the [[Junethack]] page.

## 🦴 Bones Sharing

Bones files save a dungeon level where a character died, leaving that character's ghost and gear for a later game to encounter. A public SSH server shares bones among its own players in NetHack and GnollHack alike.

For local builds, NetHack has no built-in way to share bones across machines. Players use the third-party [Hearse](https://hearse.krollmark.com/) utility, a client-server tool that exchanges bones files over the internet and hands out only bones from compatible NetHack versions.

GnollHack builds cross-device sharing into the game for [[GnollHack Account]] users through [[Bones Sharing]]. When your character dies, the bones file is uploaded, and other players' games download shared bones automatically. Bones are kept apart by difficulty level and game version, and they are created and shared only in [[Classic Mode]].

## 🎬 Game Recording and Replays

| Aspect | NetHack | GnollHack |
|--------|---------|-----------|
| **Recording Format** | `ttyrec` (timestamped terminal output, recorded server-side) | Built-in input recording in the app (`Record Game` setting), and `ttyrec` on SSH servers |
| **Replay Access** | Web-based `ttyrec` browsers (`browsettyrec`) on NAO and Hardfought | An in-app replay viewer; replays can be uploaded to the cloud automatically or exported as a ZIP file |
| **Livestreaming** | Streaming software such as OBS, to Twitch or YouTube | The same, with [[streaming guides|Live Streaming Instructions]] for Twitch Studio, Streamlabs OBS, and OBS Studio |

## 🤖 AI Advisors, Bots, and Social Features

The [[Gnoll Overseer]] is an optional AI chat advisor built into GnollHack. Opened in an embedded web view, it runs on a dedicated server in the US, uses models from [Google AI](https://ai.google/), [Anthropic](https://www.anthropic.com/), and [OpenAI](https://openai.com/), analyzes snapshots of the live game, and looks up monster and item data, the C source code, and the wikis of both GnollHack and NetHack. NetHack has no built-in advisor; its players ask community IRC bots instead.

| Aspect | NetHack | GnollHack |
|--------|---------|-----------|
| **Event Announcements** | **Rodney** (an IRC bot on [Libera.Chat](https://libera.chat/) `#nethack`) and **Beholder** (bridges server events to IRC and Discord) | The [[Post Game Progress|Share Your Progress to Discord Server Channel]] setting sends events to the Discord `#player-log` channel as they happen |
| **Info and Spoiler Queries** | **Rodney** (`learndb` database) and **Pinobot** (monster and item stats for NetHack and variants) | The [[Gnoll Overseer]], with live game-state analysis and optional spoiler protection |

Players and server admins can also set their own Discord webhook URLs in GnollHack to post progress to their own channels.

## 🌐 Community Platforms

NetHack players chat on IRC on [Libera.Chat](https://libera.chat/) in `#nethack`, `#nethack-variants`, and `#hardfought`, and discuss the game on Reddit ([`r/nethack`](https://www.reddit.com/r/nethack/)) and the NetHack Wiki ([`nethackwiki.com`](https://nethackwiki.com/)), a community-maintained MediaWiki site. There are also NetHack channels on the [Roguelikes Discord server](https://discord.gg/S5F2H32), which have a bridge with the discussions on IRC.

GnollHack's chat and discussion both happen on its [Discord server](https://discord.gg/cQuExnzUQy). Its wiki, [`wiki.gnollhack.com`](https://wiki.gnollhack.com/), runs on Gollum over a Git repository of Markdown files and is maintained by the developers.

## 🔬 AI Research

AI researchers use vanilla NetHack as a test problem because it is very hard and procedurally generated, has permadeath, and requires long-term planning. Facebook AI Research (FAIR, now part of Meta), with researchers from Oxford, UCL, and other universities, built the [NetHack Learning Environment (NLE)](https://github.com/facebookresearch/nle) as a reinforcement learning benchmark and presented it at NeurIPS 2020. Later work includes the [MiniHack](https://minihack.readthedocs.io/) sandbox (NeurIPS 2021) and the [BALROG](https://arxiv.org/abs/2411.13543) LLM evaluation suite (ICLR 2025).

GnollHack is not used as an external reinforcement learning benchmark. Its developers run an internal agentic LLM benchmark, [[GnollBench]], which tests AI models for the [[Gnoll Overseer]] on GnollHack's mechanics and on reasoning about live game states (see [[/Guides/Technological Overview of GnollBench]]).

## 🛠️ Source Code and Development

NetHack's source code is on GitHub at [`NetHack/NetHack`](https://github.com/NetHack/NetHack), developed by the NetHack DevTeam, a volunteer collective. Community infrastructure such as `dgamelaunch`, third-party graphical ports, scoreboards, and bots lives in separate repositories maintained by their own authors.

GnollHack is developed by [[Sound Mind Games|Developer]] (Hyvän mielen pelit ry), a Finnish nonprofit, across ten public repositories under [`hyvanmielenpelit`](https://github.com/hyvanmielenpelit) (see [[/Development/Related Repositories]]):

- **Game engine and client** ([`hyvanmielenpelit/GnollHack`](https://github.com/hyvanmielenpelit/GnollHack)): The C engine and the C# client (.NET MAUI and Avalonia UI), released under the NetHack General Public License (NGPL), the same license as NetHack.
- **Online services** ([`hyvanmielenpelit/MobileGnollHackLogger`](https://github.com/hyvanmielenpelit/MobileGnollHackLogger)): The ASP.NET Core, Angular, and SQL Server backend for GnollHack Account, the Gnoll Overseer, and GnollBench, released under the MIT License.
- **Assets, wiki, and websites**: Separate repositories for the tile set, tile compiler, FMOD audio project, wiki, and website, with art, audio, and wiki content under CC BY-NC 4.0.
- **Crash reporting**: Release builds and web services report native C crashes, .NET exceptions, and engine error logs automatically to Sentry (see [[/Development/Bug Reporting and Debugging Systems]]), whereas official NetHack has no automated crash telemetry and relies on bug reports from players and server operators.

## 📖 See Also

- **[[Comparisons to Other Games]]**
- **[[Technical Systems]]**
- **[[NetHack 5.0 vs. GnollHack Release 3]]**

## 📅 Validity

The GnollHack details are valid for GnollHack 3.39 (4.3.0 Build 39), checked on November 8, 2026. The details of NetHack's servers, IRC channels, and bots date from August 2026. The code signing details and platform rules were checked on December 14, 2026.
