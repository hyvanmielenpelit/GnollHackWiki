> 👉 **GnollHack as a whole package, from its game engine to its online services, is set against NetHack variants and ports, Pathos, and six well-known indie games.**

## ℹ️ Introduction

GnollHack began in July 2019 as a variant of NetHack 3.6.2, and its game engine still is one. A variant is usually only that: A changed copy of NetHack's engine. GnollHack has grown seven more layers around its engine, from a client of its own to an AI advisor.

The main result is that GnollHack has all eight layers of the package described below, and no other project compared here does. A NetHack variant has one of them, NetHack 3D two, Pathos six, and the indie games five or six. Layer by layer, GnollHack is built like a commercial indie game with online services of its own, and it is free.

The comparison is about how much has been built, not about how good it is. A variant's worth is in its design, and a small game can be the better one. [[Where It Is Smaller|#where-it-is-smaller]] lists where GnollHack is behind.

## 💡 Quick Summary

- **GnollHack**: An engine, a client, graphics, sound and music, voice acting, store releases, online services, and an AI advisor, in about 1.1 million lines of code and nine repositories.
- **NetHack variants**: One layer, the engine. As an engine, GnollHack is one large variant among others, and dNetHack has more commits of its own.
- **NetHack 3D**: A client with graphics and sound for unmodified NetHack.
- **Pathos**: Six layers, with no voice acting or AI advisor listed. It has more installs and languages than GnollHack, and co-op play.
- **Indie games**: Five layers, and six in Hades, which has voice acting. They cost <span>$</span>9.99 to $29.99 on Steam and have far larger audiences.

## 🐺 The Whole Package

GnollHack is about 1.1 million lines of code in nine repositories, with 15,861 commits since July 2019, released for six platforms on three stores.

| Layer | What GnollHack Has | Size |
| :--- | :--- | :--- |
| **1. Engine** | NetHack's rules, reworked since the fork. See [[How GnollHack differs from NetHack]]. | About 450,000 lines of C, up from 213,000 |
| **2. Client** | One app with touch, keyboard, mouse, and controller play. See [[Improved Graphical Interface]]. | Over 180,000 lines of C# and XAML |
| **3. Graphics** | Animated tiles drawn for the game. See [[Animations]]. | 23,264 tiles from 6,551 drawn images |
| **4. Sound and music** | Spatial sound effects and a soundtrack. See [[Advanced Sound System]] and [[Music]]. | Over 1,100 sounds and 38 tracks, 14 composed for the game |
| **5. Voice acting** | Voiced characters, in English. See [[Voiceovers]]. | 5,704 voice files by 96 subcontracted voice actors in 111 roles, the whole cast |
| **6. Store releases** | Google Play, the App Store, and Steam, for Android, iOS, Windows, macOS, Linux, and the Steam Deck. See [[Download]]. | 265 releases on GitHub |
| **7. Online services** | The [[GnollHack Account]] server with accounts, top scores, [[Bones Sharing]], [[Save File Transfer]], cloud replays, and tournament feeds, and a [[public server|Public Servers]] for the text version. | About 480,000 lines of server code with layer 8, not counting tests |
| **8. AI advisor** | The [[Gnoll Overseer]], which answers questions about the game in progress, and [[GnollBench]], which tests its AI models. | Counted in layer 7 |

Around the layers are this wiki of 2,483 pages, the gnollhack.com website, crash reporting, and the tools that build the tiles and the sound. The [[official repositories|/Development/Related Repositories]] hold all of it, and [[How GnollHack is Engineered]] shows how the parts fit together.

## 📊 The Package Compared

✅ means that the project has the layer as work of its own, 🟡 that it has a part of it, and ❌ that its repository, store page, or downloads list none. The variants and the indie games are named in the sections below.

| Layer | GnollHack | Four NetHack variants | NetHack 3D | Pathos | Six indie games |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Engine** | ✅ NetHack's, reworked | ✅ NetHack's, reworked | ❌ Unmodified NetHack | ✅ Its own | ✅ Their own, one of them a fork |
| **2. Client** | ✅ | ❌ NetHack's interfaces | ✅ In 3D | ✅ | ✅ |
| **3. Graphics** | ✅ | ❌ Except a tile set in EvilHack | ✅ Built-in tile sets | ✅ Four tile sets | ✅ |
| **4. Sound and music** | ✅ | ❌ | 🟡 Sound effects only | ✅ 5 music tracks | ✅ A soundtrack each |
| **5. Voice acting** | ✅ | ❌ | ❌ | ❌ | 🟡 Hades only |
| **6. Store releases** | ✅ Three stores | ❌ Windows downloads for three | ❌ Downloads for five platforms | ✅ Four stores | ✅ Steam, and phones for two |
| **7. Online services** | ✅ | ❌ Community servers | ❌ | ✅ Hall of fame, bones sharing | 🟡 Steam's cloud saves in four, online co-op in one |
| **8. AI advisor** | ✅ | ❌ | ❌ | ❌ | ❌ |
| **Layers of eight** | 8 | 1 | 2 | 6 | 5, and 6 in Hades |
| **Price** | Free | Free | Free | Free, and <span>$</span>19.99 on Steam | <span>$</span>9.99 to $29.99 on Steam |

## 🧙‍♂️ NetHack Variants and Ports

A variant changes NetHack's rules, monsters, items, and levels, and is played through the interfaces that NetHack already has: in a terminal, in the Windows build, or on a community server such as Hardfought. That is layer 1 of the package. [[Comparison to Other NetHack Variants]] describes what three of the four change.

On that one layer, GnollHack is not the largest. Counted in commits of its own, dNetHack has 13,334, GnollHack's main repository 11,994, EvilHack 5,542, UnNetHack 3,060, and xNetHack 2,883, and all four variants were started before GnollHack.

NetHack 3D is the opposite case. It is a client for unmodified NetHack 5.0, NetHack 3.6.7, and SLASH'EM, with 1,015 commits since 2025, and it changes no rules. [[Comparison of NetHack GUIs]] sets it beside GnollHack, and [[Graphical NetHack Ports and Variants]] lists the other graphical versions.

GnollHack is both at once, a variant's engine and a client of its own, with six more layers on top.

## 📱 Pathos

Pathos is the nearest project in kind: A free NetHack-like game with its own client on phones and computers. It is not a variant. Its developer, Callan Hodgskin, wrote its engine from scratch, and it has been on the App Store since October 2015. Its store page credits a community with level design, tile art, and translations.

Pathos has six of the eight layers. Its public content files hold four tile sets of about 2,300 to 2,600 images each, about 230 sound effects, and 5 music tracks, against GnollHack's 6,551 drawn images, over 1,100 sounds, and 38 tracks. It lists no voice acting and no AI advisor.

Pathos is ahead in reach: It has over 500,000 installs on Google Play against over 10,000, 16 languages on Steam against English only, split-screen co-op, a level editor, an Xbox version, and a version that runs in a web browser. [[GnollHack vs. Pathos vs. NetHack]] compares how the two play.

## 🎮 Indie Games

The six games are complete commercial packages: an engine, a client, art, and a soundtrack, sold in stores. GnollHack has the same five layers and adds voice acting, which only Hades also has, a server of its own, and an AI advisor.

| Game | Made by | In development | Music and voice acting | Steam price |
| :--- | :--- | :--- | :--- | :--- |
| **GnollHack** | See [[Credits]] | Since 2019 | 38 tracks, 14 composed for it. 5,704 voice files by 96 actors | Free |
| **Shattered Pixel Dungeon** | One developer | Since 2014 | 20-track soundtrack | $9.99 |
| **FTL: Faster Than Light** | Two people | Shown in 2011, released in 2012 | 29-track soundtrack | $9.99 |
| **Stardew Valley** | One developer | At least 4.5 years, to 2016 | 100-track soundtrack | $14.99 |
| **Dwarf Fortress** | One programmer, with his brother on design | Since 2002 | Two soundtrack albums | $29.99 |
| **Caves of Qud** | Freehold Games | 17 years, to version 1.0 in 2024 | 32-track soundtrack | $29.99 |
| **Hades** | Fewer than 20 people | Early Access in 2018, version 1.0 in 2020 | 30-track soundtrack. 21,020 voiced lines for 30 characters | $24.99 |

Few games publish how large they are. Dwarf Fortress's programmer counted 711,000 lines of code in 2021, the same order as the about 630,000 of GnollHack's engine and client, and Shattered Pixel Dungeon has 9,213 commits against the 11,994 of GnollHack's main repository. [[GnollHack's Production Value Compared]] has the details of graphics and audio.

## ⚖️ Where It Is Smaller

- **Audience**: GnollHack has 63 user reviews on Steam and over 10,000 installs on Google Play. Each of the six indie games has more reviews, from about 2,200 to about 909,000, and Pathos has over 500,000 installs. See [[What Makes GnollHack Unique]].
- **An inherited engine**: Layer 1 started as NetHack 3.6.2, with its 213,000 lines and its dungeon, monsters, and items. Pathos's engine was written from scratch. Shattered Pixel Dungeon is a fork too, of Pixel Dungeon.
- **Variant history**: dNetHack has more commits of its own, and all four variants are older.
- **Community roguelikes**: Dungeon Crawl Stone Soup has 75,446 commits and Cataclysm: Dark Days Ahead 130,924, about 6 and 11 times those of GnollHack's main repository. Cataclysm credits over 1,000 volunteers.
- **Music and voiced lines**: Each of the five soundtracks counted has more tracks than the 14 composed for GnollHack, and Hades has about four times the voiced lines.
- **Reach**: Pathos is translated into 16 languages on Steam and runs on Xbox and in a web browser. GnollHack is in English only.
- **AI-assisted code**: Since summer 2026, much of the client and server code has been written with coding agents under human review, as [[How GnollHack is Engineered]] and the [[AI Usage Policy]] describe. None of the game's art, music, or voices is AI-generated.

## 📋 How the Figures Were Counted

- **Layers**: A project has a layer when it is its own work. NetHack's interfaces and tiles in a variant, and Steam's cloud saves in a game, are not counted as that project's layer.
- **Own commits**: The commits on a project's default branch that are not in NetHack's official repository.
- **Lines of code**: All lines of the source files, blank lines and comments included, so the figures are rounded. The engine count covers the game's C source and header files; with its build tools and the interface code it shares with NetHack, it comes to the about 500,000 lines given in [[How GnollHack is Engineered]]. The client and server counts leave out tests, generated code, and third-party code.
- **Other projects**: Only what their developers, stores, and public repositories publish. Dwarf Fortress's line count was made in a different way, so the comparison is rough.
- **Not estimated**: Working hours and budgets. No game here publishes them.

## 💡 Insights

- **"Variant" describes one layer of eight**: The word is accurate for GnollHack's engine, where it is one large variant among others and not the largest. It leaves out the other seven layers.
- **The size is in the breadth**: On single layers, other projects are larger: dNetHack in engine commits, Stardew Valley in music, Hades in voiced lines, and Pathos in installs and languages. None of them has all eight layers.
- **Most of the code is outside the engine**: The client and the server hold about 660,000 of the about 1.1 million lines, and the engine began with 213,000 lines of NetHack's. More code has been written around NetHack's rules than into them, much of it with coding agents.
- **Its peers by package are paid games**: The projects nearest in layers are Pathos, with six, and the indie games, with five or six, which cost <span>$</span>9.99 to $29.99 on Steam. GnollHack is free on every store.
- **Its services are its own**: The variants are played on community servers, and four of the indie games use Steam's cloud saves. GnollHack runs its own account server, public server, and AI advisor, and of the others, only Pathos has online services of its own.
- **The package is larger than its audience**: GnollHack has 63 user reviews on Steam. The indie games, with five or six of the eight layers, have from about 2,200 to about 909,000.

## 📖 References

- [dNetHack](https://github.com/Chris-plus-alphanumericgibberish/dNAO), [EvilHack](https://github.com/k21971/EvilHack), [UnNetHack](https://github.com/UnNetHack/UnNetHack), [xNetHack](https://github.com/copperwater/xNetHack), [NetHack 3D](https://github.com/JamesIV4/nethack-3d), and [NetHack](https://github.com/NetHack/NetHack) on GitHub: Commit histories, files, and releases.
- [Pathos on Steam](https://store.steampowered.com/app/5062560/Pathos), [on Google Play](https://play.google.com/store/apps/details?id=com.x10host.pathos), [its website](https://pathos-game.onrender.com/), and [its content repository](https://github.com/callanh/pathos-official): Price, languages, installs, platforms, and published files.
- [Shattered Pixel Dungeon on GitHub](https://github.com/00-Evan/shattered-pixel-dungeon) and [About Shattered Pixel](https://shatteredpixel.com/about): Commits and developer.
- [The making of FTL](https://www.pocketgamer.biz/feature/58956/ftw-the-making-of-faster-than-light/) and [its soundtrack](https://benprunty.bandcamp.com/album/ftl): Team and track count.
- [Road to the IGF: Stardew Valley](https://www.gamedeveloper.com/design/road-to-the-igf-concernedape-s-i-stardew-valley-i-) and [its soundtrack](https://concernedape.bandcamp.com/album/stardew-valley-ost): Development time and track count.
- [How Dwarf Fortress is built](https://stackoverflow.blog/2021/07/28/700000-lines-of-code-20-years-and-one-developer-how-dwarf-fortress-is-built/): Line count, start year, and who writes the code.
- [Caves of Qud 1.0 out now](https://freeholdgames.itch.io/cavesofqud/devlog/845582/caves-of-qud-10-out-now): Years of development.
- [Hades's development process](https://www.gamedeveloper.com/design/supergiant-s-fourth-outing-i-hades-i-introduces-a-more-mature-organized-dev-process), [its voice lines](https://twitter.com/SupergiantGames/status/1343986323007238144), and [its soundtrack](https://supergiantgames.bandcamp.com/album/hades-original-soundtrack): Team size, voiced lines, and track count.
- [Dungeon Crawl Stone Soup](https://github.com/crawl/crawl) and [Cataclysm: Dark Days Ahead](https://github.com/CleverRaven/Cataclysm-DDA) on GitHub: Commits and volunteers.

## 📅 Validity

As of version 3.48, with repository and store data read on December 2, 2026.
