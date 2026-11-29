> 👉 **GnollHack's graphics, sound effects, music, voice acting, and AI advisor are compared with those of 43 of the best-known free and paid roguelikes and roguelites on mobile, on Steam, and on the Steam Deck.**

## ℹ️ Introduction

Production value means five things here that a player can see or hear: the graphics, the sound effects, the music, the voice acting, and an in-game AI advisor. How good a game is to play, how deep it is, how popular it is, and how it is reviewed are left out on purpose. A game can be excellent with none of the five.

GnollHack is free, with no ads or purchases. It is compared with up to five of the best-known games in each of twelve lists: free and paid games, traditional roguelikes and the wider field of roguelikes and roguelites, on mobile, on Steam, and on the Steam Deck with full controller support. The comparison counts what is published about each game, such as its music tracks and voice actors, and does not judge how good any of it is.

The main result is that none of the 43 compared games lists a larger voice cast than GnollHack's 96 actors or an in-game AI advisor, while several have more music and Hades has about four times the voiced lines.

## 💡 Summary

- **Ahead in voice cast and AI advisor**: The largest cast listed by any of the 43 games is 34, against GnollHack's 96 actors, and none of the 20 free games lists a voice cast at all. None of the 43 lists an in-game AI advisor.
- **Matched**: Several free games also have art and music made for them, and reusing existing music and sound effects is common on both sides.
- **Behind in music and voiced lines**: Twelve games list more than GnollHack's 14 composed tracks, and five of them list more than its whole soundtrack of 38. Hades has 21,020 voiced lines, about four times GnollHack's.
- **Behind in sound, graphics, and Steam Deck rating**: At least four games credit a sound designer or an audio studio, where GnollHack uses a sound library. Some paid games have dynamic lighting, hand-painted environments, or 3D graphics. Valve rates 11 of the 15 compared Steam Deck games Verified and GnollHack Unknown.
- **Closest peer**: Touhou Genso Wanderer -Reloaded-, a turn-based dungeon game for $34.99 with 34 voice actors and a 167-song soundtrack.
- **Cost estimate**: GnollHack's composed music and voice recordings would cost an estimated <span>$</span>47,000 to $93,000 to commission at non-union rates. See [[Appendix: Production Cost Estimate|#appendix-production-cost-estimate]].

The [[Conclusions|#conclusions]] give the details.

## 🐺 GnollHack's Production Assets

| Component | What GnollHack Has | What It Consists Of |
| :--- | :--- | :--- |
| **Graphics** | 23,264 tiles of 64×96 pixels, animated for characters, spells, and traps. See [[Features]] and [[Animations]]. | Compiled from 6,551 images drawn for the game, nearly all of them by the 24 artists in its credits. 3,319 of the images are animation frames. None of the game's art is AI-generated. |
| **Sound effects** | Over 1,100 game sounds with spatial playback. See [[Advanced Sound System]]. | Built from about 700 sound effect recordings and played with the FMOD sound engine. The game's credits name the Zapsplat sound library as the source of the sound effects. |
| **Music** | 38 tracks, one of them on the Gnoll Overseer screen. See [[Music]]. | 14 tracks, 45 minutes in all, were composed for GnollHack by Avalkis. 23 tracks are by Eric Matyas and are in common use on the internet. One is used with the permission of its composer, Yolanda Mott. |
| **Voice acting** | 96 voice actors in 111 roles, with over 5,000 recorded lines in English. See [[Voiceovers]]. | 5,704 voice files recorded for the game, of which 923 belong to the monster voice sets, mostly those of the playable and monster races. Four people are credited with editing the recordings. None of the voices is AI-generated. |
| **AI advisor** | The [[Gnoll Overseer]], a free and optional advisor that answers questions about the game in progress with models from Anthropic, Google, and OpenAI. | About 890,000 lines of source together with [[GnollBench]], the benchmark that tests its models. Needs a [[GnollHack Account]] and an internet connection. |

About 20,100 of the tiles are cut directly from the drawn images, and one image often covers several tiles, as a large monster or an attack frame does. About 2,700 tiles are derived from other tiles by the Tile Set Compiler: statues from monsters, colored variants from templates, flying missiles from item pictures, and plain copies. The rest are interface tiles and empty placeholders.

The line count of the Overseer and GnollBench includes tests, templates, style sheets, and blank lines. About 365,000 of the lines are automated tests, and more than half of the total belongs to the benchmark. The code is written with the help of generative AI, as the [[AI Usage Policy]] describes.

## 📋 Reading the Tables

Each list starts with its result, followed by the way its games were picked and, where the list has games of its own, a table with GnollHack in the first row. A game counts as free only if it has no price, no ads, and no purchase that unlocks gameplay; every other game counts as paid. [[Selection and Definitions|#selection-and-definitions]] has the full definitions and the way the lists were put together.

Three phrases in the tables have a fixed meaning. **Not published** means that the developer or the store does not state the fact; it does not mean none. In the Voice Acting column, **None listed** means that the store page lists no language with full audio and that no credits or developer statement that was found names a voice actor; it does not rule out short voiced sounds. In the AI Advisor column, **None listed** means that the store page and the developer's pages mention no such feature.

## 📱 Mobile

### Free Traditional Roguelikes on Mobile

None of the five games compared lists a voice cast. Shattered Pixel Dungeon comes closest to GnollHack in the rest: It credits three artists, a composer, and a sound designer, and its 20-track soundtrack is about as long as GnollHack's 14 composed tracks, at 42 minutes against 45. At least two of the other four reuse the art and the music of the original Pixel Dungeon.

The five most-installed free traditional roguelikes found on Google Play range from over 5 million installs to over 100,000. Four of the five descend from the open-source Pixel Dungeon.

| Game | Price and Monetization | Graphics | Sound and Music | Voice Acting | AI Advisor |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **[GnollHack](https://play.google.com/store/apps/details?id=com.soundmindentertainment.gnollhack)** | Free on both stores. No ads or purchases | Hand-drawn 2D tiles, animated | Over 1,100 sounds. 38 music tracks, 14 composed for the game | 96 actors, over 5,000 lines | [[Gnoll Overseer]] |
| **[Shattered Pixel Dungeon](https://play.google.com/store/apps/details?id=com.shatteredpixel.shatteredpixeldungeon)** | Free on Google Play with optional supporter purchases<sup>1</sup>. $4.99 on the App Store | Pixel art | 20-track soundtrack composed for the game. 67 sound effects by a credited sound designer and from free sample libraries | None<sup>2</sup> | None listed |
| **[Pixel Dungeon ML](https://play.google.com/store/apps/details?id=br.com.rodriformiga.pixeldungeon)** | Free. No ads or purchases | Pixel art from the original Pixel Dungeon | 3 music tracks and 46 sound effects from the original Pixel Dungeon | None<sup>2</sup> | None listed |
| **[Skillful Pixel Dungeon](https://play.google.com/store/apps/details?id=com.bilboldev.pixeldungeonskills)** | Free with optional supporter purchases<sup>1</sup> | Pixel art, with optional 2.5D and first-person views | Two sets of music: the tracks of the original Pixel Dungeon and a new set by the developer | None listed | None listed |
| **[Pathos](https://play.google.com/store/apps/details?id=com.x10host.pathos)**<sup>3</sup> | Free on both stores. No ads or purchases | Four tile sets, from pixel art to an ASCII-style set | 5 music tracks and about 230 sound effects in its published assets. Composer not published | None listed | None listed |
| **[Your Pixel Dungeon](https://play.google.com/store/apps/details?id=com.dit599.customPD)** | Free. No ads or purchases. Not updated since 2015 | Pixel art from the original Pixel Dungeon | 3 music tracks and 46 sound effects from the original Pixel Dungeon | None<sup>2</sup> | None listed |

- <sup>1</sup> The purchases give cosmetic or convenience extras, such as a golden interface, hero skins, or item renaming. They unlock no gameplay.
- <sup>2</sup> The game's credits list no voice actors, and its published source code contains no voice files. Steam lists full audio for Shattered Pixel Dungeon all the same.
- <sup>3</sup> Death is permanent, with an option to resurrect and continue.

### Free Roguelikes and Roguelites on Mobile

The list is the same as the one above. Four of its five games call themselves a roguelike on Google Play, and Pathos does so on the App Store. Free games without ads or gameplay purchases are rare on mobile: The ones that were found are all traditional roguelikes, and four of these five are open source. No free action roguelite without ads or gameplay purchases was found; the better-known ones are in the paid lists below.

### Paid Traditional Roguelikes on Mobile

None of the five games compared lists a voice cast or more than 14 music tracks made for it, and two name the authors of their music. One of the five is drawn entirely in text characters.

The five most-installed paid traditional roguelikes found on Google Play range from over 1 million installs to over 50,000. None of them has a purchase price there: They earn their money from ads, from in-app purchases, or from a one-time unlock.

| Game | Price and Monetization | Graphics | Sound and Music | Voice Acting | AI Advisor |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **GnollHack** (free, for reference) | Free on both stores. No ads or purchases | Hand-drawn 2D tiles, animated | Over 1,100 sounds. 38 music tracks, 14 composed for the game | 96 actors, over 5,000 lines | [[Gnoll Overseer]] |
| **[OneBit Adventure](https://play.google.com/store/apps/details?id=com.GalacticSlice.OneBitAdventure)**<sup>1</sup> | Free with ads. Purchases of up to $49.99 sell currency, which buys revives and cosmetic skins | One-bit pixel art | 9 music tracks commissioned for the game | None listed | None listed |
| **[Hoplite](https://play.google.com/store/apps/details?id=com.magmafortress.hoplite)** | Free on Google Play, where a one-time purchase unlocks deeper levels and a challenge mode. That purchase and the App Store edition each cost $3.99 | Pixel art | Music by Matt Mcfarland. Track count not published | None listed | None listed |
| **[Caves (Roguelike)](https://play.google.com/store/apps/details?id=thirty.six.dev.underworld)** | Free with ads. Purchases of up to $4.99 | Pixel art | Not published | Not published | None listed |
| **[Remixed Dungeon](https://play.google.com/store/apps/details?id=com.nyrds.pixeldungeon.ml)** | Free with ads. Purchases of up to $69.99 remove the ads, unlock two heroes from the start, and sell cosmetic hats | Pixel art | 17 music tracks by three credited authors and about 58 sound effects in its published source | None<sup>2</sup> | None listed |
| **[Pocket Rogue: ClassicRoguelike](https://play.google.com/store/apps/details?id=com.game.sh_crew.pocketrogue)** | Free with ads | ASCII text | Not published | Not published | None listed |

- <sup>1</sup> Its Classic mode lets a dead character resurrect, and its Hardcore mode has permanent death. Which of the two is the default was not established.
- <sup>2</sup> The game's published source code contains no voice files.

### Paid Roguelikes and Roguelites on Mobile

The five games compared are the most popular in the whole comparison, and their store pages say the least about their production. None of the five publishes a voice cast, a line count, or a soundtrack listing.

The five most-installed games that were found range from over 100 million installs to over 10 million. All five are free to download and sell in-app purchases, and four of them also show ads. Four are real-time action games and one is a card game. Guardian Tales, with over 10 million installs, uses the word roguelite for one of its modes only and is left out.

| Game | Price and Monetization | Graphics | Sound and Music | Voice Acting | AI Advisor |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **GnollHack** (free, for reference) | Free on both stores. No ads or purchases | Hand-drawn 2D tiles, animated | Over 1,100 sounds. 38 music tracks, 14 composed for the game | 96 actors, over 5,000 lines | [[Gnoll Overseer]] |
| **[Soul Knight](https://play.google.com/store/apps/details?id=com.ChillyRoom.DungeonShooter)** | Free with ads. Purchases of up to $25.99 sell currency and heroes | 2D pixel art | Not published | Not published | None listed |
| **[Survivor.io](https://play.google.com/store/apps/details?id=com.dxx.firenow)** | Free with ads. Purchases of up to $199.99 sell currency, resource packs, and monthly cards | 3D cartoon style<sup>1</sup> | Not published | Not published | None listed |
| **[Legends of Runeterra](https://play.google.com/store/apps/details?id=com.riotgames.legendsofruneterra)** | Free. Purchases of up to $99.99 sell currency | Illustrated cards | Not published | Voice lines for its champions and cards. Cast not published<sup>2</sup> | None listed |
| **[Will Hero](https://play.google.com/store/apps/details?id=com.zplay.willhero)** | Free with ads. Purchases of up to $10.99 sell currency, upgrades, and ad removal | Not published | Not published | Not published | None listed |
| **[Shades: Shadow Fight Roguelike](https://play.google.com/store/apps/details?id=com.nekki.shadowfight.shades)** | Free with ads. Purchases of up to $129.99 sell currency packs | 2D, with realistic combat animations | Not published | Not published | None listed |

- <sup>1</sup> As seen in the screenshots of its store listing, which does not describe the graphics in words.
- <sup>2</sup> From news coverage and from one voice actor's own statement, not from the store listing.

## 🖥️ Desktop on Steam

### Free Traditional Roguelikes on Steam

None of the five games compared lists a voice cast or an AI advisor. The closest in amount of content is the Touhou fan game in the Mystery Dungeon style, whose store page credits 99 collaborators and 60 music tracks. Two of the five reuse free art or free music, which GnollHack does too for most of its music and for its sound effects.

Steam lists 29 free games with user reviews under the Traditional Roguelike tag. Most of them are not traditional roguelikes, or they sell in-app purchases or paid content. The five most-reviewed of those that remain have between 80 and 20 user reviews, next to GnollHack's 63.

| Game | Price and Monetization | Graphics | Sound and Music | Voice Acting | AI Advisor |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **[GnollHack](https://store.steampowered.com/app/3558190/GnollHack/)** | Free. No ads or purchases | Hand-drawn 2D tiles, animated | Over 1,100 sounds. 38 music tracks, 14 composed for the game | 96 actors, over 5,000 lines | [[Gnoll Overseer]] |
| **[Touhou Crawl](https://store.steampowered.com/app/3601130/)** | Free | Pixel-art tiles | 14 background tracks from a free music library, and 62 sound effects | None listed | None listed |
| **[The Red Prison](https://store.steampowered.com/app/1074040/)** | Free, in Early Access | Tiles of 24×24 pixels, or ASCII text | Not published | None listed | None listed |
| **[不思議の大冒険 チルノ見参!](https://store.steampowered.com/app/2056110/)**<sup>1</sup> | Free | Pixel art with 50 characters | 60 music tracks, fan arrangements of Touhou Project music<sup>2</sup> | None listed | None listed |
| **[Ashnar's Lair](https://store.steampowered.com/app/5341000/)** | Free | Tiles from the free tile set of Dungeon Crawl Stone Soup, or ASCII text | Music by alkakrab. Track count not published | None listed | None listed |
| **[Amulet of Iovar](https://store.steampowered.com/app/2346540/)** | Free | Pixel-art tiles | None found<sup>3</sup> | None<sup>3</sup> | None listed |

- <sup>1</sup> A Touhou Project fan game in the Mystery Dungeon style, with no English title on Steam. What a defeat costs the player was not established.
- <sup>2</sup> The track count is from the store page. The origin of the music is from the game's fan wiki and a Touhou music database.
- <sup>3</sup> The game's published source code contains no music, sound, or voice files.

### Free Roguelikes and Roguelites on Steam

None of the five games compared lists a human voice cast. Two have a soundtrack listing, and one of those soundtracks is AI-generated, as are most of that game's art and its voices. None of GnollHack's game art, music, or voices is AI-generated; see [[AI Usage Policy]].

In the wider field, most of the best-known free games sell in-app purchases or paid expansions and so belong to the paid lists. The five most-reviewed of those that remain range from about 208,500 user reviews to about 2,000.

| Game | Price and Monetization | Graphics | Sound and Music | Voice Acting | AI Advisor |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **[GnollHack](https://store.steampowered.com/app/3558190/GnollHack/)** | Free. No ads or purchases | Hand-drawn 2D tiles, animated | Over 1,100 sounds. 38 music tracks, 14 composed for the game | 96 actors, over 5,000 lines | [[Gnoll Overseer]] |
| **[Muck](https://store.steampowered.com/app/1625450/)** | Free | 3D | Not published | None listed | None listed |
| **[瘟疫清零计划 Project Zero](https://store.steampowered.com/app/2088250/)** | Free | 3D, with assets bought from the Unreal Marketplace<sup>1</sup> | Not published<sup>1</sup> | None listed | None listed |
| **[群侠传：幸存者](https://store.steampowered.com/app/4957110/)** (Qunxia Survivor) | Free, in Early Access | 2.5D pixel style, partly made with AI image tools<sup>2</sup> | 15-track soundtrack and sound effects, both AI-generated<sup>2</sup> | AI-generated Chinese voices for some lines<sup>2</sup> | None listed |
| **[OMFG: One Million Fatal Guns](https://store.steampowered.com/app/1555710/)** | Free | 3D, minimalist | Not published | None listed | None listed |
| **[Gumballs & Dungeons](https://store.steampowered.com/app/3112010/)** | Free on Steam | 2D cartoon style | 19-track soundtrack by the developer's music team | None listed | None listed |

- <sup>1</sup> The store page says that all in-game resources were bought from the Unreal Marketplace.
- <sup>2</sup> From the game's own AI disclosure and soundtrack page on Steam. It is made by one developer.

### Paid Traditional Roguelikes on Steam

None of the five games compared lists a voice cast. Two have more tracks composed for them than GnollHack's 14, and Caves of Qud has a dedicated sound designer where GnollHack uses a sound library.

The five most-reviewed paid games tagged Traditional Roguelike that fit the definition range from about 12,200 user reviews to about 3,200. Three games with more reviews are left out: Elin, where permanent death is an optional challenge, and ZED ZONE and Low Magic Age, whose store pages do not describe a roguelike.

| Game | Price and Monetization | Graphics | Sound and Music | Voice Acting | AI Advisor |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **GnollHack** (free, for reference) | Free. No ads or purchases | Hand-drawn 2D tiles, animated | Over 1,100 sounds. 38 music tracks, 14 composed for the game | 96 actors, over 5,000 lines | [[Gnoll Overseer]] |
| **[Caves of Qud](https://store.steampowered.com/app/333640/)** | $29.99, with a paid companion pack | Pixel-art tiles | 32-track soundtrack composed for the game. Sound design by an audio studio | None listed | None listed |
| **[Tales of Maj'Eyal](https://store.steampowered.com/app/259680/)** | $6.99, with paid expansions and cosmetic purchases<sup>1</sup> | 2D tiles | Licensed music. Track count not published | None listed | None listed |
| **[Dungeons of Dredmor](https://store.steampowered.com/app/98800/)** | $7.99, with paid expansions | Pixel art with hand-animated monsters | 28-track soundtrack by Matthew Steele | Short announcer lines and monster noises<sup>2</sup> | None listed |
| **[One Way Heroics](https://store.steampowered.com/app/266210/)** | $3.49, with a paid expansion | Pixel sprites and tiles | Not published | None listed | None listed |
| **[Path of Achra](https://store.steampowered.com/app/2128270/)** | $9.99 | Pixel art | Not published | Not published<sup>3</sup> | None listed |

- <sup>1</sup> The game is also free from its developer's website. Death ends the run in its Roguelike mode, and other modes give extra lives.
- <sup>2</sup> From a thread on the game's official forum, where players describe the announcer and a developer discusses the monster sounds. Permanent death is an option chosen at the start of a game.
- <sup>3</sup> Steam lists full audio in English, but no source that was found says what is voiced.

### Paid Roguelikes and Roguelites on Steam

This is the list where GnollHack is furthest behind. Hades has about four times as many voiced lines, and four of the five games have more music composed for them. In graphics, these games offer things that tile graphics do not, such as dynamic lighting and hand-painted scenes. GnollHack's cast of 96 actors is larger than any cast listed for these games, and none of them has an AI advisor.

The five most-reviewed paid games range from about 431,000 user reviews to about 195,000.

| Game | Price and Monetization | Graphics | Sound and Music | Voice Acting | AI Advisor |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **GnollHack** (free, for reference) | Free. No ads or purchases | Hand-drawn 2D tiles, animated | Over 1,100 sounds. 38 music tracks, 14 composed for the game | 96 actors, over 5,000 lines | [[Gnoll Overseer]] |
| **[The Binding of Isaac: Rebirth](https://store.steampowered.com/app/250900/)** | $14.99, with paid expansions | Hand-drawn pixel-style art with dynamic lighting and animated endings | 65-track soundtrack by Ridiculon, who also made the sound design | A narrator<sup>1</sup> | None listed |
| **[Hades](https://store.steampowered.com/app/1145360/)** | $24.99 | Hand-painted environments | 30-track soundtrack by Darren Korb | Fully voiced: 21,020 lines for 30 characters<sup>2</sup> | None listed |
| **[Vampire Survivors](https://store.steampowered.com/app/1794680/)** | $4.99, with paid expansions | Pixel art | 134-track soundtrack, 48 of the tracks bonus tracks from its Castlevania expansion, under license | Two named actors in a paid expansion<sup>3</sup> | None listed |
| **[Slay the Spire 2](https://store.steampowered.com/app/2868840/)** | $24.99, in Early Access | Drawn 2D art | No soundtrack listing yet | None listed | None listed |
| **[Slay the Spire](https://store.steampowered.com/app/646570/)** | $24.99 | 2D | 25-track soundtrack by Clark Aboud | None listed | None listed |

- <sup>1</sup> One voice is credited in credits databases, for the narration.
- <sup>2</sup> Figures published by the developer, Supergiant Games, in December 2020. Steam lists full audio for Hades in English only, so the count includes no lines in other languages. The game's credits name its voice actors, several of whom voice more than one character; a count of them was not found.
- <sup>3</sup> Neil Newbon and SungWon Cho are credited in the description of the trailer for the Ode to Castlevania expansion, and players report hearing them in the expansion. Voice acting in the base game is not published.

## 🎮 Steam Deck with Full Controller Support

> ℹ️ **Note:** Valve rates GnollHack as Unknown on the Steam Deck, which means that Valve has not tested it. According to the developer, Sound Mind Games, it has asked Valve to review the game on the Steam Deck, and Valve has declined because the game is free. In the developer's view, the game meets Valve's criteria for Verified. Whatever the rating, GnollHack has a native Linux build and a controller interface made for the Deck, described in [[Steam Deck Controls]]. The developer's own compatibility notes are in [a post on Steam](https://steamcommunity.com/app/3558190/discussions/0/591766608276434799/).

Valve's published documentation does not mention free games. It says that a game enters the review queue automatically, by Valve's own choice, or at its developer's request, and that Valve starts with the games most played on its hardware.

The games in this section are the ones for which Steam lists full controller support and which Valve does not rate Unsupported. Valve's rating is Verified, Playable, or Unknown.

### Free Traditional Roguelikes on the Steam Deck

GnollHack has nothing to compare it with in this list. Steam's search lists five free games that are tagged Traditional Roguelike and have full controller support. Two of them are unreleased, and two are not traditional roguelikes by their own store text: a fighting roguelite and a pinball deckbuilder. The fifth is GnollHack.

### Free Roguelikes and Roguelites on the Steam Deck

None of the five games compared publishes a voice cast, and one has a soundtrack listing. Two of the five were released as paid games and one is a fan project, and two of the five have Valve's Verified rating, which GnollHack does not have.

The five most-reviewed free games with full controller support that fit the definitions range from about 1,200 user reviews to about 430. Valve has rated 22 of the 25 most-reviewed free games in this field, counted before the screening for purchases and store wording. Further down the ranking, Outcast Tales has a narrator named by its developer, Samuel Barnett.

| Game | Price and Monetization | Graphics | Sound and Music | Voice Acting | AI Advisor | Valve's Rating |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **[GnollHack](https://store.steampowered.com/app/3558190/GnollHack/)** | Free. No ads or purchases | Hand-drawn 2D tiles, animated | Over 1,100 sounds. 38 music tracks, 14 composed for the game | 96 actors, over 5,000 lines | [[Gnoll Overseer]] | Unknown |
| **[Mad Adventures](https://store.steampowered.com/app/1840660/)** | Free, with a cosmetic item store | 3D cartoon style | Not published | Not published<sup>1</sup> | None listed | Unknown |
| **[Death Skid Marks](https://store.steampowered.com/app/326150/)** | Free since August 2022 | 2D sprites | 51-track soundtrack | Not published<sup>1</sup> | None listed | Playable |
| **[FROM ASHES, BLOOM](https://store.steampowered.com/app/2335130/)** | Free, with an optional supporter pack | Minimalist, with procedural animation | Not published | None listed | None listed | Verified |
| **[Infected Shelter](https://store.steampowered.com/app/926390/)** | Free since 2024 | 2D | Not published | Not published<sup>1</sup> | None listed | Verified |
| **[Spartan Survivors](https://store.steampowered.com/app/3997630/)** | Free | Pixel art, with assets from the Halo games<sup>2</sup> | Not published | Not published<sup>1</sup> | None listed | Unknown |

- <sup>1</sup> Steam lists full audio for the game, but no source that was found says what is voiced.
- <sup>2</sup> A fan game made under Microsoft's Game Content Usage Rules, as its store page says.

### Paid Traditional Roguelikes on the Steam Deck

This is the list closest to GnollHack in kind, and the one with its nearest peer: Touhou Genso Wanderer -Reloaded- has 34 voice actors and the largest soundtrack in the comparison. Three of the five games have more tracks made for them than GnollHack's 14, and a fourth, Soulash 2, has fewer tracks but about twice the running time. Three credit a sound designer or an audio studio for their sound. Four of the five are Verified on the Steam Deck.

The five most-reviewed paid games tagged Traditional Roguelike with full controller support that fit the definition range from about 12,200 user reviews to about 1,700. ZED ZONE is left out, as it is on Steam.

| Game | Price and Monetization | Graphics | Sound and Music | Voice Acting | AI Advisor | Valve's Rating |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **GnollHack** (free, for reference) | Free. No ads or purchases | Hand-drawn 2D tiles, animated | Over 1,100 sounds. 38 music tracks, 14 composed for the game | 96 actors, over 5,000 lines | [[Gnoll Overseer]] | Unknown |
| **[Caves of Qud](https://store.steampowered.com/app/333640/)** | $29.99, with a paid companion pack | Pixel-art tiles | 32-track soundtrack composed for the game. Sound design by an audio studio | None listed | None listed | Verified |
| **[Soulash 2](https://store.steampowered.com/app/2399160/)** | $18.99, in Early Access<sup>1</sup> | Pixel art | 13-track soundtrack of 95 minutes by Artur Samociuk | Not published<sup>2</sup> | None listed | Verified |
| **[Shattered Pixel Dungeon](https://store.steampowered.com/app/1769170/)** | $9.99 | Pixel art | 20-track soundtrack composed for the game. 67 sound effects by a credited sound designer and from free sample libraries | None<sup>3</sup> | None listed | Verified |
| **[Jupiter Hell](https://store.steampowered.com/app/811320/)** | $24.99 | 3D | Original score by Roland La Goy, who also made the sound design. No soundtrack listing | The protagonist, voiced by Mark Meer | None listed | Playable |
| **[Touhou Genso Wanderer -Reloaded-](https://store.steampowered.com/app/931500/)** | $34.99, with paid characters<sup>4</sup> | 2D anime-style sprites and illustrations | 167-song soundtrack, sold in a paid pack | A Japanese cast of 34, in the story scenes<sup>5</sup> | None listed | Verified |

- <sup>1</sup> The default mode erases the character on death and keeps the world. A harder mode erases both, and an easier one resurrects the character.
- <sup>2</sup> Steam lists full audio for the game, but no source that was found says what is voiced.
- <sup>3</sup> The game's credits list no voice actors, and its published source code contains no voice files, although Steam lists full audio for it.
- <sup>4</sup> A defeat ends the dungeon attempt, but the character keeps its items.
- <sup>5</sup> The cast is listed on the developer's page for the console edition.

### Paid Roguelikes and Roguelites on the Steam Deck

The five games are the same as in [[Paid Roguelikes and Roguelites on Steam|#paid-roguelikes-and-roguelites-on-steam]]: The Binding of Isaac: Rebirth, Hades, Vampire Survivors, Slay the Spire 2, and Slay the Spire. Steam lists full controller support for all five, and Valve rates all five Verified.

## 💡 Conclusions

The table counts the compared games in each list; 14 is the number of tracks composed for GnollHack. Graphics and sound effects are not in it, because few games publish a figure for them. Where a game's source is public, its number of sound effect files is in the tables above: between 46 and about 230, against about 700 recordings in GnollHack.

| List | Named Voice Actors | More Than 14 Music Tracks Made for the Game |
| :--- | :---: | :---: |
| **Mobile, free traditional** | 0 of 5 | 1 of 5 |
| **Mobile, free roguelikes and roguelites** | 0 of 5 | 1 of 5 |
| **Mobile, paid traditional** | 0 of 5 | 0 of 5 |
| **Mobile, paid roguelikes and roguelites** | 1 of 5 | 0 of 5 |
| **Steam, free traditional** | 0 of 5 | 1 of 5 |
| **Steam, free roguelikes and roguelites** | 0 of 5 | 2 of 5<sup>1</sup> |
| **Steam, paid traditional** | 0 of 5 | 2 of 5 |
| **Steam, paid roguelikes and roguelites** | 3 of 5 | 4 of 5 |
| **Steam Deck, free traditional** | None to compare | None to compare |
| **Steam Deck, free roguelikes and roguelites** | 0 of 5 | 1 of 5 |
| **Steam Deck, paid traditional** | 2 of 5 | 3 of 5 |
| **Steam Deck, paid roguelikes and roguelites** | 3 of 5 | 4 of 5 |

- <sup>1</sup> One of the two soundtracks is AI-generated.

A zero in the first column does not mean that the games are silent. For several of them Steam lists full audio although no cast is published, and those games are marked Not published in the tables above.

### Where GnollHack Is Ahead

None of the 43 games compared lists a voice cast larger than GnollHack's 96 actors. The largest listed cast is 34, in Touhou Genso Wanderer -Reloaded-, and the game with the most voiced lines, Hades, voices 30 characters. Among the 20 free games, none lists a voice cast.

None of the 43 games lists an in-game AI advisor. A separate search for roguelikes and roguelites with an advisor comparable to the [[Gnoll Overseer]], one that answers the player's questions about the game in progress, found none. Such a search cannot prove that none exists.

### Where It Is Matched

Several free games have art and music made for them, as GnollHack has, among them Shattered Pixel Dungeon, Gumballs & Dungeons, and Death Skid Marks.

Reusing existing material is common on both sides. GnollHack takes its sound effects from a sound library, and 24 of its 38 music tracks were not written for it. Among the compared games, Tales of Maj'Eyal uses licensed music, Touhou Crawl uses a free music library, Ashnar's Lair uses a free tile set, and two games are built from purchased or franchise assets.

### Where It Is Behind

In music, many games have more. Twelve of the compared games list more than 14 music tracks made for them, and five of those list more than GnollHack's whole soundtrack of 38 tracks: Touhou Genso Wanderer -Reloaded- (167), Vampire Survivors (134), The Binding of Isaac: Rebirth (65), the Touhou fan game on Steam (60), and Death Skid Marks (51).

Hades has 21,020 voiced lines, about four times GnollHack's, and it is fully voiced, while GnollHack voices part of its text. Both games are voiced in English only, so the two counts compare like with like.

In sound, at least four of the compared games credit a sound designer or an audio studio for their sound: The Binding of Isaac: Rebirth, Caves of Qud, Jupiter Hell, and Shattered Pixel Dungeon. GnollHack's sound effects come from a library.

In graphics, GnollHack draws everything as tiles of 64×96 pixels with frame animation. Some of the paid games offer things outside that format: The Binding of Isaac: Rebirth has dynamic lighting and animated endings, Hades has hand-painted environments, and Jupiter Hell is in 3D. About 2,700 of GnollHack's 23,264 tiles are derived by a tool, not drawn one by one.

On the Steam Deck, nine of the ten paid games compared and two of the five free ones have Valve's Verified rating. GnollHack's rating is Unknown.

### The Closest Peers

The closest peer is **Touhou Genso Wanderer -Reloaded-**, a turn-based dungeon game with 34 voice actors and a 167-song soundtrack. It costs $34.99, with paid characters on top. **Hades** is the nearest in voice acting, with fewer characters than GnollHack has roles and about four times the lines, at $24.99. **Jupiter Hell**, at the same price as Hades, is the other traditional roguelike with a named voice actor, for one character.

## 📏 Selection and Definitions

Each list holds up to five games, the best-known ones that fit the definitions below. Best-known means the most user reviews on Steam, counted in all languages, or the most installs and ratings on Google Play. That measures popularity, not quality, and it favors old and cheap games. By the same measure GnollHack is small: 63 reviews on Steam and over 10,000 installs on Google Play.

- **Traditional roguelike**: A turn-based, grid-based game with procedurally generated levels, played one run at a time, where death ends the run in the default or the original mode. This is how [[Overview]] describes GnollHack, which fits the definition through its [[Classic Mode]]; in the default [[Modern Mode]], the character is resurrected. On Steam, the candidates are the games tagged Traditional Roguelike, each checked against this definition.
- **Roguelike or roguelite**: The store page itself uses one of the two words about the game as a whole, even if only as "roguelike elements". A tag alone is not enough, and neither is the word used for a single mode or feature. This leaves out some well-known games, such as Risk of Rain 2, Deep Rock Galactic, and HoloCure on Steam and Archero on Google Play.
- **Free**: No price, no ads, and no purchase that unlocks gameplay. An optional supporter pack or soundtrack does not make a game paid.
- **Paid**: A purchase price, or a free download with ads, in-app purchases, or paid content.

Demos, prologues, and unreleased games are left out. The Steam lists come from Steam's own search listings for the tags Roguelike, Roguelite, Action Roguelike, Roguelike Deckbuilder, and Traditional Roguelike. Google Play and the App Store have no public listing that can be filtered and sorted in the same way, so the mobile lists are the best-known games found by searching both stores and recurring recommendation lists. They are not a store ranking.

## 💰 Appendix: Production Cost Estimate

The table estimates what GnollHack's assets would cost to commission at published rates, most of them from the United States. It is not a statement of what was spent on GnollHack, and it says nothing about quality.

| Asset | Amount | Published Rate | Estimate |
| :--- | :--- | :--- | :--- |
| **Composed music, at the indie rate** | 14 tracks, 45 minutes | $407 per finished minute<sup>1</sup> | $18,000 |
| **Composed music, at the mid-core rate** | 14 tracks, 45 minutes | $1,000 per finished minute<sup>1</sup> | $45,000 |
| **Voice acting, non-union, by the line** | 5,704 recorded files | $5 per line<sup>2</sup> | $29,000 |
| **Voice acting, non-union, by the hour** | 96 actors, two hours each | $250 per hour, with a two-hour minimum<sup>2</sup> | $48,000 |
| **Voice acting, union scale** | 96 actors, one session each | $1,169 per four-hour session, plus 17.5% in health and retirement contributions<sup>3</sup> | $132,000 |
| **Tile graphics** | 6,551 drawn images | No published rate found<sup>4</sup> | None |
| **Sound effects** | About 700 recordings | Licensed from a sound library, not commissioned | Not applicable |

- <sup>1</sup> The median rates that composers reported for indie games and for mid-core games, the survey's tier between indie and AAA games, in the GameSoundCon Game Audio Industry Survey 2025.
- <sup>2</sup> The Voice Acting Club's Indie Rate Guide: Its suggested rate per line, and the rate it gives as the Los Angeles standard for non-union game work. The guide also suggests a minimum of $200 for each actor at the per-line rate, which is not applied here.
- <sup>3</sup> The off-camera day performer rate of the SAG-AFTRA Interactive Media Agreement from November 1, 2026, for a session of up to three voices. The union's own wage table could not be opened directly, so the rate was read from search excerpts and published copies of it, and the contribution rate from a law firm's summary of the agreement.
- <sup>4</sup> Wage statistics exist, such as a median of $49.06 per hour for special effects artists and animators in the United States, but no published figure says how many tiles an hour of work produces. Studio price lists quote prices for each prop, icon, or character, not for tiles.

At non-union rates, the two components with a published rate come to between **$47,000** and **$93,000**. With every actor paid at full union scale, the upper figure rises to $177,000; the union also has an agreement with lower rates for games with small budgets. The estimate leaves out the studio time, casting, direction, and editing of the voice recordings, and it gives no figure for the tile graphics or for the Gnoll Overseer, whose size is given in lines of source in the table of GnollHack's production assets.

The estimate shows an order of magnitude and is not a budget. Budgets of the compared games are rarely published; one figure that is public is the £70,067 that Jupiter Hell raised on Kickstarter.

## 📖 See Also

- **[[Comparisons to Other Games]]**
- **[[GnollHack's Production Value Compared to Cross-Platform Games]]**

## 📖 References

- [GameSoundCon Game Audio Industry Survey 2025](https://www.gamesoundcon.com/post/gamesoundcon-game-audio-industry-survey-2025): Music rates per finished minute.
- [Voice Acting Club Indie Rate Guide](https://www.voiceactingclub.com/rates/): Non-union voice acting rates.
- [SAG-AFTRA 2025–2028 Interactive Media Agreement wage table](https://www.sagaftra.org/sites/default/files/2025-2028%20Interactive%20Media%20Agreement%20Wage%20Table.pdf): Union session rates.
- [U.S. Bureau of Labor Statistics, Special Effects Artists and Animators](https://www.bls.gov/ooh/arts-and-design/multimedia-artists-and-animators.htm): Median hourly wage.
- [Frankfurt Kurnit Klein & Selz on the 2025 Interactive Media Agreement](https://fkks.com/?passle-post=102mewu): The schedule of raises and the contribution rate.
- [Steam Deck and Steam Machine Compatibility Review](https://partner.steamgames.com/doc/steamhardware/compat): Valve's description of its ratings and of how games enter its review queue.
- [Supergiant Games on the voice lines of Hades](https://twitter.com/SupergiantGames/status/1343986323007238144): The developer's figures of December 29, 2020, also reported by [Nintendo Life](https://www.nintendolife.com/news/2020/12/supergiant_shares_hades_voiceover_stats_charon_hardly_gets_a_word_in).
- [Touhou Genso Wanderer -Reloaded-, official product page](https://www.aquastyle.org/fushigentod_r/product.html): The voice cast.
- [Jupiter Hell press kit](https://chaosforge.org/presskit/jupiter_hell): Credits, voice acting, and music.
- [Jupiter Hell on Kickstarter](https://www.kickstarter.com/projects/2020043306/jupiter-hell-a-modern-turn-based-sci-fi-roguelike): The amount raised.

## 📅 Validity

As of version 3.45, with store data read on November 28, 2026.
