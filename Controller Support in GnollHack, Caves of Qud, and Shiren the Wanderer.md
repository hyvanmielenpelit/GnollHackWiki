> 👉 **GnollHack, Caves of Qud, and Shiren the Wanderer: The Mystery Dungeon of Serpentcoil Island all support playing a turn-based grid roguelike with a game controller or a Steam Deck, using different movement models and menu layouts.**

## ℹ️ Three Approaches to Controller Play

Turn-based roguelikes descend from keyboard-driven games with dozens of commands, so bringing them to a controller requires choosing how to handle eight-way movement, facing, targeting, and menus. These three games take distinct approaches:

- **Shiren the Wanderer: The Mystery Dungeon of Serpentcoil Island** comes from a console-first series whose rules and compact command set were designed around a controller. Movement is direct, `A` attacks in the direction you face, and dedicated hold buttons handle diagonal movement, dashing, turning in place, and passing turns. `ZL` and `ZR` hold two sets of shortcuts.
- **Caves of Qud** is a large PC roguelike with point-and-step movement: The left stick points, and `RT` takes the step. Holding `LT` changes what the other buttons do, and Auto explore is on `LT + Y`.
- **GnollHack** adapts NetHack's large command set with the Shiren-style [[Directional Play Style]], radial menus, triggers whose commands you choose, and a strip of button hints. Shiren was the inspiration for the Directional play style, which is the default from version 3.63. The older [[Traditional Play Style]], including its optional **Aim and Confirm** setting, remains available under Controller in [[Settings]].

Each game's buttons are named here as its own documentation names them: Steam Deck names for GnollHack, Xbox names for Caves of Qud, and Nintendo Switch names for Shiren. The same position has a different name on each:

| Position | Steam Deck and Xbox | Nintendo Switch |
| :------- | :------------------ | :-------------- |
| **Bottom face button** | `A` | `B` |
| **Right face button** | `B` | `A` |
| **Left face button** | `X` | `Y` |
| **Top face button** | `Y` | `X` |
| **Shoulder buttons** | `L1` and `R1`, or `LB` and `RB` | `L` and `R` |
| **Triggers** | `L2` and `R2`, or `LT` and `RT` | `ZL` and `ZR` |

GnollHack reads the buttons by position, so with a Nintendo controller its hints show that controller's letters. Shiren's Steam edition keeps the Switch positions by default, and its Controller Settings can reassign the buttons.

## ⚡ At a Glance

| Aspect | GnollHack (Directional) | Caves of Qud | Shiren |
| :----- | :---------------------- | :----------- | :----- |
| **Moving** | Left stick or D-pad walks in eight directions | Left stick points, and `RT` takes the step. The D-pad does not move | Control Stick or +Control Pad walks in eight directions |
| **Diagonals** | Hold `R1` to walk only diagonally | Point diagonally, then `RT` | Hold `R` to walk only diagonally |
| **Attacking** | `A` attacks the square you face | Step into the enemy | `A` attacks in the direction you face |
| **Turning in place** | Hold `X` and push a direction | No facing | Hold `Y` and push a direction; tap `Y` to face a monster next to you |
| **Passing turns** | Hold `A + B` to search in place; `L1 + Y` waits | `B` waits; `LT + B` opens the wait menu | Hold `A + B` to run in place |
| **Shooting and throwing** | Tap `L1` to fire; `R1 + L2` throws | `RB` fires; `LT + RB` throws | `ZL` and a face button uses a registered arrow, rock, or staff |
| **Spells and abilities** | `L1 + R2` casts, from the Spells radial menu | D-pad Left and Right select an ability, and `X` uses it | No spells; scrolls, staves, grasses, pots, and incense from the inventory |
| **Looking at the map** | Right stick pans; `L1` and the right stick look at a square | Right stick looks around | Right stick looks around; `L` shows the floor map |
| **Going far** | Run with `B` held; Travel (`_`) to a square you choose | Auto explore on `LT + Y`; Points of interest on a left stick press | Dash with `B` held |
| **Changing the buttons** | Four trigger commands, two Quick radial menus, and the back grips | Controls can be rebound in the game | Buttons can be reassigned in the game |

## 🎮 The Three Layouts on a Steam Deck

All three games run on the Steam Deck, so each layout is drawn here on the same device, with no button held.

![What each control does on the map in GnollHack's Directional play style with no button held](/uploads/Steam%20Deck%20Controls/map-controls-directional.webp)

*GnollHack, Directional play style.*

![What each control of a Steam Deck does in Caves of Qud with no button held](/uploads/Controller%20Support%20in%20GnollHack,%20Caves%20of%20Qud,%20and%20Shiren%20the%20Wanderer/controls-caves-of-qud.webp)

*Caves of Qud, default layout. LB is left out, because sources disagree on its default.*

![What each control of a Steam Deck does in Shiren the Wanderer with no button held](/uploads/Controller%20Support%20in%20GnollHack,%20Caves%20of%20Qud,%20and%20Shiren%20the%20Wanderer/controls-shiren.webp)

*Shiren, default layout. The buttons keep their positions from the Nintendo Switch, so the button marked B here is A on a Switch.*

## 🕹️ Coming from Shiren the Wanderer

GnollHack's default [[Directional Play Style]] took Shiren as its inspiration, and it adds radial menus and held buttons for NetHack's larger set of commands.

### Same as in Shiren

- **Facing:** Your character keeps facing the way it last moved or turned. In GnollHack, a gold marker on the map shows the direction.
- **Attacking and talking:** `A` attacks in the direction you face, or talks to a character there.
- **Diagonals:** Holding `R1` walks only diagonally, as holding `R` does in Shiren.
- **Running:** Holding `B` while you move runs, as Shiren's Dash does.
- **Inventory:** Tapping `B` opens the inventory.
- **Passing turns:** Holding `A + B` passes turns in place.
- **Turning in place:** Holding the left face button and pushing a direction turns your character on the spot. In GnollHack, turning takes no game time.

Walking into a monster does not attack it in GnollHack: Your character stops and faces it, which takes no time, and `A` attacks. The same goes for a monster you remember but cannot see. Pushing into a peaceful creature stops and faces it on the first push, and the next push displaces it or asks whether you really want to attack.

### Different from Shiren

- **Button positions:** The letters match, but the positions do not. GnollHack's `A` is the bottom face button and its `B` the right one, and a Switch has them the other way around, so attack and run trade places.
- **Shooting:** Tapping `L1` fires what you have readied, in the direction you face. There are no registered shortcuts like Shiren's on `ZL`.
- **No tap to face a monster:** Tapping `X` does not turn you toward a monster next to you, as tapping `Y` does in Shiren.
- **Eleven facing directions:** Besides the eight compass directions, you can face yourself (`X + L1` or `X + L3`), up (`X + R1 + D-pad Up`), or down (`X + R1 + D-pad Down`), for spells and wands. Pressing `View` while holding `X` shows or hides a gold line ahead.
- **Taps and holds:** `X`, `B`, and `L1` do one thing when tapped and another while held: `X` does the action of your square or turns in place, `B` opens the inventory or runs, and `L1` fires or changes what the other buttons do.
- **Radial menus and triggers:** Commands are in the Actions radial menu and in two Quick radial menus of eight slots each, opened with `L1` then `R1`, or `R1` then `L1`. Spells are in the Spells radial menu. `R2` runs By Role by default: Cast Quick for Healers, Monks, Priests, and Wizards, Polearm for Knights, and Fire for the other roles.
- **The map:** Shiren shows the floor map on `L`. In GnollHack, `View` toggles the minimap.

### Shiren Controls in GnollHack

| Action | Shiren (Switch names) | GnollHack (Steam Deck names) |
| :----- | :-------------------- | :--------------------------- |
| **Walk in eight directions** | Control Stick or +Control Pad | Left stick or D-pad |
| **Walk only diagonally** | Hold `R` and push a direction | Hold `R1` and push the left stick or the D-pad |
| **Dash or run** | Hold `B` and push a direction | Hold `B` and push a direction, or press `L3` and then a direction |
| **Attack** | `A` | `A` |
| **Talk** | `A` at a character in front | `A` at a peaceful creature or a pet in front |
| **Turn in place** | Hold `Y` and push a direction; tap `Y` to face a monster next to you | Hold `X` and push the left stick or the D-pad |
| **Pass turns in place** | Hold `A + B` | Hold `A + B` to Search (`s`); `L1 + Y` to Wait (`.`); `L1 + R1 + Y` to Rest |
| **Fire a projectile** | `ZL` and a face button (Projectile Shortcut) | Tap `L1` to Fire (`f`) |
| **Inventory and menu** | Tap `B` for the inventory; `X` opens the menu | Tap `B` for Inventory (`i`); `Menu` opens the game menu |
| **Look at the map** | Right stick; `L` shows the floor map | Right stick pans the map; hold `L1` and push the right stick for Look Far (`'`); `View` toggles the minimap |
| **Magic and thrown items** | Scrolls, staves, grasses, pots, and incense from the inventory | `L1 + R2` for Cast (`Shift+z`), which opens the Spells radial menu; `R1 + L2` to Throw (`t`) |

## 🗺️ Coming from Caves of Qud

Caves of Qud players will find a held modifier layer and button hints that follow the controller. Movement is the main change: GnollHack walks at once and has an attack button.

### Same as in Caves of Qud

- **Button hints that follow the controller:** Both games show the buttons of the controller you are using.
- **A held modifier layer:** Holding `L1`, `R1`, or both changes what the other buttons do, and the hint strip changes with them, as holding `LT` does in Caves of Qud.
- **Looking with the right stick:** The right stick pans the map, and holding `L1` while you push it starts Look Far (`'`), which moves a cursor over the map. Once you are looking, `L2` and `R2` jump between monsters, and `L1` and `R1` between interesting spots.
- **Optional point-and-confirm movement:** If you prefer choosing a square with the left stick before stepping, switch **Play Style** to [[Traditional Play Style]] and turn on **Aim and Confirm** under Controller in [[Settings]]. The left stick then aims a gold chevron at an adjacent square, and `A` steps there (hold `A` to keep walking, `R1 + A` to run).

### Different from Caves of Qud

- **Direct movement and an attack button:** The left stick or the D-pad walks at once, and `A` attacks the square you face. In Caves of Qud, the left stick points, `RT` takes the step, and stepping into an enemy attacks it.
- **Commands take the direction you face:** Fire, Kick, Throw, Zap, and spells go the way your character faces, and the game does not ask. Caves of Qud has no facing: A command uses the left stick's direction or opens a picker.
- **No Auto explore:** GnollHack has no Auto explore. Hold `B` to run, or use Travel (`_`) from the Commands pages of the Actions radial menu to walk to a square you choose with the cursor. While you choose, `L1` and `R1` jump between interesting spots. Travel can also be set on a trigger, a Quick radial slot, or a back grip.
- **Radial menus:** The Spells radial menu has a Favorites tab of 24 slots and a Known Spells tab, which starts with a ring of the twelve schools once you know more than 16 spells. Commands are in the Actions and Quick radial menus.
- **Fewer buttons that can be changed:** You can set the four trigger commands (`R2`, `L2`, `L1 + R2`, `R1 + L2`), the slots of both Quick radial menus, and the Steam Deck's back grips in [[Settings]]. The other buttons are fixed. On Steam, Steam Input can remap them; elsewhere nothing can.

### Caves of Qud Controls in GnollHack

| Action | Caves of Qud (Xbox names) | GnollHack (Steam Deck names) |
| :----- | :------------------------ | :--------------------------- |
| **Move one step** | Point the left stick and pull `RT` | Push the left stick or the D-pad |
| **Melee attack** | Step into the enemy | `A` attacks the square you face |
| **Modifier layer** | Hold `LT` | Hold `L1`, `R1`, or both |
| **Use** | `A` (Use); `LT + A` (Use direction) | Tap `X` for the action of your square, or the Actions radial menu if there are several; `L1 + A` opens the Commands radial menu |
| **Fire and throw** | `RB`; `LT + RB` | Tap `L1` to Fire (`f`); `R1 + L2` to Throw (`t`) |
| **Going far** | `LT + Y` (Auto explore); left stick press (Points of interest); `Y` (Move to edge) | Hold `B` and push a direction to run; Travel (`_`) |
| **Wait** | `B` waits; `LT + B` opens the wait menu | `L1 + Y` to Wait (`.`); `L1 + R1 + Y` to Rest; hold `A + B` to search in place |
| **Stairs** | D-pad Up and Down | Tap `X` on the stairs |
| **Look at the map** | Right stick | Hold `L1` and push the right stick for Look Far (`'`) |
| **Abilities and spells** | D-pad Left and Right select, `X` uses; `LT + X` opens the ability menu | `L1 + R2` for Cast (`Shift+z`), which opens the Spells radial menu; `L1 + Menu` for Abilities (`Shift+a`) |
| **Inventory and equipment** | Character screens from the right menu button | Tap `B` for Inventory (`i`); `L1 + View` for the [[Equipment Screen]] (`]`) |

## ⚙️ Menus and Text Entry

The commands that have no button of their own are in a different place in each game:

- **GnollHack:** The Actions, Quick, Toggles, and Spells radial menus, and a hint strip that changes with the button you hold. **Hint Size** in [[Settings]] scales the hints from 100% to 200%.
- **Caves of Qud:** An ability bar, an ability menu, and the `LT` layer.
- **Shiren:** The menu on `X`, and the shortcut sets on `ZL` and `ZR`.

When GnollHack asks you to type text, the on-screen keyboard opens by itself on the Steam Deck in Gaming Mode, on Android, and on iOS. A wish can be chosen from the **Suggest** menu on `X` instead of typed. On Windows, desktop Linux, and macOS, text is typed on a keyboard, and in the Steam Deck's Desktop Mode, the Steam button and `X` open the on-screen keyboard; see [[Typing Text|Steam Deck Controls#typing-text]]. In Shiren, you can give an unidentified item a name of your own, and doing so is optional.

The controller also works in GnollHack's in-app browser, which shows this wiki, in the [[Gnoll Overseer]], and in the file dialogs.

## 💻 Platforms and Steam Deck Support

| Aspect | GnollHack | Caves of Qud | Shiren |
| :----- | :-------- | :----------- | :----- |
| **Platforms with controller support** | Steam Deck, desktop Linux, Windows (XInput controllers), macOS, Android, and iOS | Windows, macOS, and Linux on Steam, with the Steam Deck<br />Nintendo Switch (February 16, 2026), and a Nintendo Switch 2 Edition (December 17, 2026) | Nintendo Switch, also supported on the Nintendo Switch 2<br />Windows on Steam, with the Steam Deck<br />Android and iOS |
| **Steam Deck build** | Native Linux build on Steam. Do not force Proton, which downloads the Windows build | Native Linux build on Steam | Windows build on Steam, which runs through Proton |
| **Valve's Steam Deck rating** | Unknown: Not yet reviewed by Valve; see [[Steam Deck]] | Verified | Verified |
| **Steam Deck back grips** | `L4`, `L5`, `R4`, and `R5` can be set in [[Settings]] with GnollHack's own Steam Input layout; they run no command by default | Through Steam Input | Through Steam Input |
| **Input** | Switches at once between controller, touch, mouse, and keyboard, without a setting | The gamepad works without changing a setting<br />Button glyphs for Xbox and PlayStation controllers | Controller on Steam<br />A virtual on-screen gamepad or a physical controller on Android and iOS |

## 💡 Summary

- **GnollHack:** Direct movement with facing, modeled on Shiren, and radial menus for NetHack's command set, free on six platforms. It has no Auto explore, fewer buttons that can be changed than Caves of Qud, and no Steam Deck rating from Valve yet.
- **Caves of Qud:** Point-and-step movement with the left stick and `RT`, an `LT` layer, Auto explore, and rebinding in the game. It is Steam Deck Verified, and it is available on the Nintendo Switch and the Nintendo Switch 2.
- **Shiren:** Controls made for a controller: Direct movement, an attack button, hold buttons for diagonals, dashing, and turning, and two sets of shortcuts on `ZL` and `ZR`. It is Steam Deck Verified, and it has no Linux or macOS edition.

## 📖 See Also

- **[[Steam Deck Controls]]** — Setup, button glyphs, radial menus, and shared controller reference for GnollHack.
- **[[GnollHack vs. Shiren the Wanderer]]** — Rules, defeat penalties, platforms, and price compared between GnollHack and Serpentcoil Island.
- **[[Comparisons to Other Games]]** — All GnollHack comparison articles.

## 📖 References

- [Spike Chunsoft: Beginner's Guide for Shiren](https://www.spike-chunsoft.co.jp/pages/shiren6/en/guide/): Moving, attacking, turning in place, diagonal moves, running in place, dashing, the item categories, and naming unidentified items. The publisher's [Shiren Lesson page](https://www.spike-chunsoft.co.jp/pages/shiren6/en/video/) describes the Projectile Shortcut in Lesson 6.
- [Spike Chunsoft: Beginner's guide in Japanese](https://www.spike-chunsoft.co.jp/pages/shiren6/guide/): Tapping `Y` to face a nearby monster.
- [Gamers-high: Controls list](https://gamers-high.com/shiren6/basis/control.html), a fan guide in Japanese: The buttons of the floor map, the shortcuts, the menu, the inventory, talking, and looking around.
- [Kamigame: Settings list](https://kamigame.jp/shiren6/page/300656035205502500.html), a fan guide in Japanese: Controller Settings and the shortcut sets.
- [Rogueliker: Shiren the Wanderer on PC](https://rogueliker.com/shiren-the-wanderer-the-mystery-dungeon-of-serpentcoil-island-pc/): The Nintendo control scheme as the default on PC, and swapping the inputs.
- [Steam store page: Shiren the Wanderer: The Mystery Dungeon of Serpentcoil Island](https://store.steampowered.com/app/2178480/): Windows edition, full controller support, and the Steam Deck Verified rating.
- [Nintendo eShop: Shiren the Wanderer: The Mystery Dungeon of Serpentcoil Island](https://www.nintendo.com/us/store/products/shiren-the-wanderer-the-mystery-dungeon-of-serpentcoil-island-switch/): Nintendo Switch 2 support.
- [Pocket Gamer review](https://www.pocketgamer.com/shiren-serpentcoil-island/review): On-screen controls and controller support in the mobile editions.
- [Steam store page: Caves of Qud](https://store.steampowered.com/app/333640/): Windows, macOS, and Linux platforms, full controller support, and the Steam Deck Verified rating.
- [Caves of Qud Wiki: Controls](https://wiki.cavesofqud.com/wiki/Controls), a player-edited wiki: The default gamepad bindings, in its Steam Deck section.
- [Freehold Games: Feature Friday, July 12, 2024](https://freeholdgames.itch.io/cavesofqud/devlog/764265/feature-friday-july-12-2024): Changes to the default gamepad bindings.
- [Freehold Games: Creatures of the 7th Plague, full patch notes](https://freeholdgames.itch.io/cavesofqud/devlog/636198/creatures-of-the-7th-plague-full-patch-notes): Gamepad input without a setting, button glyphs for Xbox and PlayStation controllers, and the keybind screen.
- [Nintendo eShop: Caves of Qud](https://www.nintendo.com/us/store/products/caves-of-qud-switch/) and [Caves of Qud Nintendo Switch 2 Edition](https://www.nintendo.com/us/store/products/caves-of-qud-nintendo-switch-2-edition-switch-2/): The release dates of the two editions.
- [Steam store page: GnollHack](https://store.steampowered.com/app/3558190/GnollHack/) and [GnollHack Steam Deck developer notes](https://steamcommunity.com/app/3558190/discussions/0/591766608276434799/): Native Linux Steam Deck build and Valve Unknown rating note.

## 📅 Validity

As of version 3.63, with store and control documentation checked on December 22, 2026.
