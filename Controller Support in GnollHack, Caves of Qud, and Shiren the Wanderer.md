> 👉 **GnollHack, Caves of Qud, and Shiren the Wanderer: The Mystery Dungeon of Serpentcoil Island all support playing a turn-based grid roguelike with a game controller or a Steam Deck, using different movement models and menu layouts.**

## ℹ️ Three Approaches to Controller Play

Turn-based roguelikes descend from keyboard-driven games with dozens of commands, so bringing them to a controller requires choosing how to handle eight-way movement, facing, targeting, and menus. These three games take distinct approaches:

- **Shiren the Wanderer: The Mystery Dungeon of Serpentcoil Island** comes from a console-first series whose rules and compact command set were designed around a controller. Movement is direct, `A` attacks the square in front, and dedicated hold buttons handle diagonal movement, dashing, turning in place, and passing turns.
- **Caves of Qud (1.0)** adapts a large PC roguelike using point-and-step movement (`Left Stick` + `RT`), an `LT` modifier layer that shifts face buttons and shortcuts, one-button Autoexplore (`LT + Y`), and full-screen tabbed menus built for gamepad navigation.
- **GnollHack 3.63** adapts NetHack's large command set by making the Shiren-style [[Directional Play Style]] its default controller layout, pairing it with radial menus, customizable triggers, and a live hint strip. The older [[Traditional Play Style]], including its optional **Aim and Confirm** setting, remains available under Controller in [[Settings]].

> ℹ️ **Note:** Button names for GnollHack and Caves of Qud on this page follow Steam Deck and Xbox labels (`A` bottom, `B` right, `X` left, `Y` top; `L1`/`R1` or `LB`/`RB`; `L2`/`R2` or `LT`/`RT`). Controls for Shiren follow the official guide's Nintendo Switch labels (`A` right, `B` bottom, `X` top, `Y` left; `L`/`R`). On PC and Steam Deck, Steam Input or in-game settings may map buttons by physical position or by printed label.

## ⚡ At a Glance

| Aspect | GnollHack 3.63 (Directional) | Caves of Qud (1.0) | Shiren: Serpentcoil Island |
| :----- | :--------------------------- | :----------------- | :------------------------- |
| **Movement** | Direct 8-way with `Left Stick` or `D-pad`; optional **Aim and Confirm** in [[Traditional Play Style]] | Point-and-step: Aim with `Left Stick`, pull `RT` to step | Direct 8-way with Control Stick or +Control Pad |
| **Diagonal Lock** | Hold `R1` + `Left Stick` or `D-pad` | Aim diagonally with `Left Stick`, confirm with `RT` | Hold `R` + direction |
| **Attacking** | `A` attacks the square you face (or talks to a peaceful creature); walking into a hostile stops and faces it | Step into an enemy (`Left Stick` + `RT`) to bump-attack | `A` attacks the square you face |
| **Turning in Place** | Hold `X` + direction (11 directions: 8 compass, yourself, up, down); no single-tap auto-face | Not required; directional actions prompt when needed | Hold `Y` + direction (8 directions); tap `Y` to face the nearest enemy |
| **Passing Turns** | Hold `A + B` to search in place, `L1 + Y` to Wait (`.`), or `L1 + R1 + Y` to Rest | Wait and Rest commands on face button and `LT` layer | Hold `A + B` (Run in Place) to pass turns quickly |
| **Ranged and Abilities** | Tap `L1` to Fire (`f`), `R2` (`By Role` default), `L1 + R2` for Spells radial (`Shift+z`), two 8-slot Quick Radials | Ability bar, `LT` modifier shortcuts, and full-screen ability menu | Registered Projectile Shortcuts (`L`) and item menus (scrolls, staves, grasses, pots) |
| **Looking at the Map** | Hold `L1` + `Right Stick` (Look Far (`'`)); `L2`/`R2` jump between monsters, `L1`/`R1` between interesting spots | `Right Stick` moves the look cursor directly | Look-around view and floor map controls |
| **Auto-Navigation** | Run (`B` hold or `L3`) and Travel Mode (Toggles radial on `R3`); no one-button Autoexplore | One-button Autoexplore (`LT + Y`) and Points of Interest auto-walk (`LS` click) | Dash (`B` hold) across rooms and corridors |
| **Button Customization** | Four trigger actions, two 8-slot Quick Radials, and Steam Deck back grips in [[Settings]]; other bindings require Steam Input | Full in-game control rebinding | Preset controller layouts; custom mapping via system or Steam Input |
| **Platforms with Controllers** | Steam Deck, desktop Linux, Windows, macOS, Android, iOS | Windows, macOS, Linux, Steam Deck, Nintendo Switch | Nintendo Switch, Windows, Steam Deck, Android, iOS |
| **Steam Deck Rating** | Unknown (not yet reviewed by Valve; runs natively on Linux via Steam) | Verified | Verified |

## 🕹️ Coming from Shiren the Wanderer

GnollHack's default [[Directional Play Style]] was built around the same persistent-facing loop that Mystery Dungeon players already know, while adding radial menus and modifier layers to hold NetHack's larger set of commands.

### What Carries Over

- **Persistent facing:** Your character stays facing the last direction moved, shown by a gold marker on the map.
- **Attacking in front:** `A` attacks the square in front of your character, or talks to a peaceful creature or pet standing there.
- **Diagonal lock:** Holding `R1` restricts the left stick and D-pad to diagonal steps only.
- **Running:** Holding `B` while moving runs across open ground and corridors, matching Shiren's Dash.
- **Stepping in place:** Pressing `A + B` together passes a turn in place (searching (`s`) in GnollHack), and holding both keeps passing turns.
- **Turning without moving:** Holding `X` lets you pivot without spending a turn, filling the same role as holding `Y` on Switch in Shiren.

### What Works Differently

- **Stopping before hostiles:** Walking into a hostile creature or a remembered unseen monster does not bump-attack it. Your character stops and turns to face it without spending a turn, and you press `A` to attack. Pushing into a peaceful creature stops and faces it on the first push, and the next push displaces it or asks for confirmation.
- **Taps versus holds:** `X`, `B`, and `L1` do one action when tapped and released quickly (context action or Actions radial, Inventory (`i`), and Fire (`f`)) and another when held (turn in place, run, and hold modifier).
- **Eleven facing directions:** Besides the eight compass directions, you can face yourself (`X + L1` or `X + L3`), up (`X + R1 + D-pad Up`), or down (`X + R1 + D-pad Down`) for spells and wands. Pressing `View` while holding `X` toggles a gold line ahead.
- **Radial menus and triggers:** Instead of Shiren's compact main menu and Projectile Shortcuts, GnollHack uses the Actions radial, the Spells radial, two 8-slot Quick Radials (`L1` then `R1`, or `R1` then `L1`), and customizable triggers (`R2`, `L2`, `L1 + R2`, `R1 + L2`).
- **No single-tap auto-face:** GnollHack has no single-tap button that snaps your facing to the nearest monster like Shiren's tap-`Y`.

### Quick Control Translation

| Action | Shiren: Serpentcoil Island (Switch labels) | GnollHack 3.63 Directional (Steam Deck labels) |
| :----- | :----------------------------------------- | :--------------------------------------------- |
| **Walk in 8 directions** | Control Stick or +Control Pad | `Left Stick` or `D-pad` |
| **Diagonal movement only** | Hold `R` + direction | Hold `R1` + `Left Stick` or `D-pad` |
| **Dash or run** | Hold `B` + direction | Hold `B` + `Left Stick` or `D-pad` (or press `L3`, then a direction) |
| **Attack square in front** | `A` | `A` (talks if a peaceful creature or pet is in front) |
| **Turn in place** | Hold `Y` + direction (tap `Y` to face nearest enemy) | Hold `X` + `Left Stick` or `D-pad` (no single-tap auto-face) |
| **Pass turns in place** | Hold `A + B` (Run in Place) | Hold `A + B` (Search (`s`) in place); `L1 + Y` to Wait (`.`); `L1 + R1 + Y` to Rest |
| **Fire projectile** | Projectile Shortcut (`L`) | Tap `L1` to Fire (`f`), or `R2` (`By Role` default for non-spellcasters) |
| **Inventory and main menu** | `X` opens the main menu | Tap `B` for Inventory (`i`); `Menu` opens the Game menu |
| **Interact or context action** | `A` on stairs or objects, or menu | Tap `X` for the square's action or Actions radial; `L1 + A` for Commands radial |
| **Look at the map** | Look-around view and map display | Hold `L1` + `Right Stick` (Look Far (`'`)); `L2`/`R2` cycle monsters, `L1`/`R1` cycle spots |
| **Magic and thrown items** | Scrolls, staves, grasses, and pots from menu or shortcuts | `L1 + R2` opens the Spells radial (`Shift+z`); `R1 + L2` throws (`t`) |

## 🗺️ Coming from Caves of Qud

Players moving from Caves of Qud's 1.0 controller layout will recognize the modifier-layer approach and live button glyphs, while noticing a direct-step default and radial menus in place of tabbed full-screen sheets.

### What Carries Over

- **Matched button glyphs:** Both games display button prompts matching the connected controller family (Steam Deck, Xbox, PlayStation, or Nintendo).
- **Modifier-held layers:** Holding `L1`, `R1`, or `L1 + R1` in GnollHack changes what the face buttons and triggers do while updating the hint strip, similar to holding `LT` in Caves of Qud.
- **Right-stick map inspection:** Holding `L1` and pushing the `Right Stick` starts Look Far (`'`) in GnollHack, compared with moving the `Right Stick` directly in Caves of Qud. Once looking, `L2`/`R2` cycle between monsters and `L1`/`R1` cycle between interesting spots.
- **Optional point-and-confirm movement:** If you prefer choosing a square with the left stick before stepping, switch **Play Style** to [[Traditional Play Style]] and turn on **Aim and Confirm** under Controller in [[Settings]]. The left stick then aims a gold chevron at an adjacent square, and `A` steps there (hold `A` to keep walking, `R1 + A` to run).

### What Works Differently

- **Direct movement and separate attack button:** GnollHack's default [[Directional Play Style]] walks directly with the left stick or D-pad (holding `R1` for diagonal-only movement) and attacks the faced square with `A`, rather than pointing with the left stick and pulling `RT` to step or bump-attack.
- **Immediate directional commands:** Commands that take a direction (Fire, Kick, Throw, Zap, and directional spells) act immediately in the direction your character faces, with no extra direction prompt.
- **No one-button Autoexplore:** GnollHack does not have Caves of Qud's `LT + Y` Autoexplore or `LS`-click Points of Interest auto-walk. Fast travel uses Run (`B` hold or `L3`) and Travel Mode in the Toggles radial (`R3`).
- **Radial menus instead of ability bars:** Rather than cycling an ability bar and paging full-screen character sheets, GnollHack puts spells in a 24-slot Favorites Spells radial (plus a 12-school ring when you know more than 16 spells) and groups map commands in the Actions and Quick Radials.
- **Narrower in-game remapping:** GnollHack lets you customize the four trigger actions (`R2`, `L2`, `L1 + R2`, `R1 + L2`), both 8-slot Quick Radials, and Steam Deck back grips inside [[Settings]] but does not offer free per-command remapping of every button. Changing fixed buttons requires Steam Input on Steam.

### Quick Control Translation

| Action | Caves of Qud (1.0, Xbox/Deck labels) | GnollHack 3.63 Directional (Steam Deck labels) |
| :----- | :----------------------------------- | :--------------------------------------------- |
| **Move one step** | Point `Left Stick` + pull `RT` | Push `Left Stick` or `D-pad` (`R1` locks diagonals); optional **Aim and Confirm** (`Left Stick` + `A`) in [[Traditional Play Style]] |
| **Melee attack** | Step into enemy (`Left Stick` + `RT`) | `A` attacks the square you face (walking into a hostile stops and faces it) |
| **Modifier layer** | Hold `LT` | Hold `L1`, `R1`, or `L1 + R1` (plus `X` hold to turn and `B` hold to run) |
| **Context interact** | `A` (and `LT + A` for nearby interaction list) | Tap `X` (square action or Actions radial if several); `L1 + A` for Commands radial |
| **Auto-explore or fast move** | `LT + Y` (Autoexplore); `LS` click (Points of Interest auto-walk) | Hold `B` + direction or `L3` + direction (Run); Travel Mode via Toggles radial (`R3`). No one-button Autoexplore |
| **Wait or rest** | Wait and Rest commands (face button and `LT` layer) | `L1 + Y` to Wait (`.`), `L1 + R1 + Y` to Rest, or hold `A + B` to search in place |
| **Look at the map** | `Right Stick` directly | Hold `L1` + `Right Stick` (Look Far (`'`)); `L2`/`R2` jump between monsters, `L1`/`R1` between interesting spots |
| **Abilities and spells** | Ability bar and full-screen ability screen | `L1 + R2` opens the Spells radial (`Shift+z`); `R2` defaults to `By Role` (Cast Quick, Polearm, or Fire); `L1 + Menu` opens Abilities (`Shift+a`) |
| **Inventory and equipment** | Full-screen tabbed character and inventory sheets | Tap `B` for Inventory (`i`); `L1 + View` for [[Equipment Screen]] (`]`) |
| **Button customization** | Full in-game control rebinding | Trigger actions (`R2`, `L2`, `L1 + R2`, `R1 + L2`), two 8-slot Quick Radials, and Steam Deck back grips in [[Settings]]; other buttons via Steam Input |

## ⚙️ Menus, Spells, and Text Entry

Because each game exposes a different number of commands, their menus and text-entry paths differ sharply on a controller:

- **Commands and abilities:** Shiren keeps its dungeon command set compact, relying on a short main menu and registered Projectile Shortcuts so few layers are needed. Caves of Qud maps its large skill, mutation, and equipment systems onto an ability bar, an `LT` modifier layer, and full-screen tabbed interface panels. GnollHack pairs a live morphing hint strip (scalable from 100% to 200% via **Hint Size** in [[Settings]]) with the Actions radial, two customizable 8-slot Quick Radials, a 24-slot Favorites Spells radial (with a 12-school ring once a character knows more than 16 spells), and a role-based `R2` trigger default (`By Role`: Cast Quick for Healers, Monks, Priests, and Wizards; Polearm for Knights; Fire for other classes).
- **Text entry and extra screens:** Shiren avoids free-text input during dungeon runs. Caves of Qud opens Steam's on-screen keyboard where text entry is needed, such as naming or filtering. GnollHack opens the on-screen keyboard automatically on Steam Deck in Gaming Mode, Android, and iOS, and adds a **Suggest** menu (`X`) at wish prompts so typing a wish is optional. GnollHack also supports controller focus navigation inside its in-app Wiki browser, the [[Gnoll Overseer]], and its in-page file dialogs. On desktop Windows, Linux, and macOS (and in Steam Deck Desktop Mode without pressing `Steam+X`), text prompts in GnollHack still require a physical keyboard.

## 💻 Platforms and Steam Deck Support

| Aspect | GnollHack 3.63 | Caves of Qud (1.0) | Shiren: Serpentcoil Island |
| :----- | :------------- | :----------------- | :------------------------- |
| **Platforms with Controller Support** | Steam Deck, desktop Linux, Windows (XInput), macOS, Android, and iOS | Windows, macOS, Linux, Steam Deck, and Nintendo Switch (released February 16, 2026) | Nintendo Switch (also supported on Nintendo Switch 2), Windows and Steam Deck via Steam, Android, and iOS (virtual on-screen pad plus physical controllers) |
| **Steam Deck Build** | Native Linux build on Steam (runs in the Steam Linux Runtime; do not force Proton, which downloads the Windows build) | Native Linux and Windows builds on Steam | Windows build on Steam (runs through Proton) |
| **Valve's Steam Deck Rating** | Unknown (not yet reviewed by Valve; see [[Steam Deck]]) | Verified | Verified |
| **Steam Deck Back Grips** | `L4`, `L5`, `R4`, and `R5` can be bound directly in [[Settings]] when using GnollHack's Steam Input layout; unassigned by default | Configured through Steam Input if desired | Configured through Steam Input if desired |
| **Input Switching** | Switches immediately between controller, touch, mouse, and keyboard without changing a setting | Switches between controller and keyboard/mouse input with matching prompt glyphs | Supports controller, keyboard, and mouse on Steam, and touch or physical controllers on mobile |

## 💡 Summary

- **GnollHack 3.63:** Combines a Shiren-inspired default [[Directional Play Style]] with radial menus, customizable triggers, a scalable live hint strip, and native Steam Deck back-grip settings across six platforms for free. Trade-offs include tap-versus-hold inputs on `X`, `B`, and `L1`, narrower in-game remapping than Caves of Qud, no one-button Autoexplore, and an Unknown Valve Steam Deck rating.
- **Caves of Qud (1.0):** Pairs deliberate point-and-step movement (`Left Stick` + `RT`) with an `LT` modifier layer, one-button Autoexplore, Points of Interest auto-walk, full in-game rebinding, a Valve Verified Steam Deck rating, and a Nintendo Switch edition. Trade-offs include a two-input step rhythm that takes adjustment and dense full-screen menus for character management.
- **Shiren the Wanderer: The Mystery Dungeon of Serpentcoil Island:** Offers the most compact controller layout of the three because its command set was designed around gamepads from the start, with a Valve Verified Steam Deck rating and native Nintendo Switch support. Trade-offs include a smaller command and magic scope than NetHack-derived or Qud-style roguelikes, Nintendo Switch button labels in official documentation, and no native Linux or macOS edition.

## 📖 See Also

- **[[Steam Deck Controls]]** — Setup, button glyphs, radial menus, and shared controller reference for GnollHack.
- **[[GnollHack vs. Shiren the Wanderer]]** — Rules, defeat penalties, platforms, and price compared between GnollHack and Serpentcoil Island.
- **[[Comparisons to Other Games]]** — All GnollHack comparison articles.

## 📖 References

- [Spike Chunsoft: Shiren the Wanderer: The Mystery Dungeon of Serpentcoil Island official website](https://www.spike-chunsoft.co.jp/pages/shiren6/en/): Basic controls (move, attack, dash, diagonal move, turn in place, run in place) and Projectile Shortcuts.
- [Steam store page: Shiren the Wanderer: The Mystery Dungeon of Serpentcoil Island](https://store.steampowered.com/app/2178480/): Windows edition, full controller support, and Valve Steam Deck Verified rating.
- [Steam store page: Caves of Qud](https://store.steampowered.com/app/333640/): Windows, macOS, and Linux platforms, full controller support, and Valve Steam Deck Verified rating.
- [Caves of Qud Wiki: Controls](https://wiki.cavesofqud.com/wiki/Controls) and [Freehold Games: Caves of Qud 1.0 out now](https://freeholdgames.itch.io/cavesofqud/devlog/845582/caves-of-qud-10-out-now): Controller input design, point-and-step movement, modifier layers, and 1.0 gamepad UI integration.
- [Nintendo eShop: Caves of Qud](https://www.nintendo.com/us/store/products/caves-of-qud-switch/) and [Nintendo Life: Caves of Qud review](https://www.nintendolife.com/reviews/switch-eshop/caves-of-qud): Nintendo Switch release (February 16, 2026) and Switch controller coverage.
- [Steam store page: GnollHack](https://store.steampowered.com/app/3558190/GnollHack/) and [GnollHack Steam Deck developer notes](https://steamcommunity.com/app/3558190/discussions/0/591766608276434799/): Native Linux Steam Deck build and Valve Unknown rating note.

## 📅 Validity

As of version 3.63, with store and control documentation checked on December 22, 2026.
