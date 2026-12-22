> 👉 **GnollHack's modern user interface has commands for inventory, combat, equipment, movement, spellcasting, religion, and more.**

## 🎒 Inventory and Item Management

Commands to view, pick up, and drop in your inventory or on the floor.

| Command | Icon | Hotkey | Description | Notes |
| :--- | :---: | :---: | :--- | :--- |
| **Inventory** | ![Inventory](/uploads/Commands/inventory.webp) | `i` | Display all items currently carried in your inventory. | |
| **Pick Up** | ![Pick Up](/uploads/Commands/pickup.webp) | `,` | Pick up items from the floor at your current position. | |
| **Pick Up and Stash** | ![Stash](/uploads/Commands/picktobag.webp) | `;` | Pick up items and automatically insert them into the best container in your inventory. (See [[Auto-Stashing Algorithm]]) | New in GnollHack. |
| **Autopickup** | ![Autopickup](/uploads/Commands/autopickup.webp) | `@` | Toggle the autopickup option on/off. | |
| **Drop** | ![Drop](/uploads/Commands/dropmany.webp) | `d` | Drop an item onto the floor. | |
| **Drop Multiple** | ![Drop Multiple](/uploads/Commands/dropmany.webp) | `Shift+d` | Drop multiple items from your inventory at once. | Alternate hotkey: `%`. |

## ⚔️ Combat and Attacks

Commands used for attacking, shooting, throwing, and managing active weapons or combat styles.

| Command | Icon | Hotkey | Description | Notes |
| :--- | :---: | :---: | :--- | :--- |
| **Wield Weapon** | ![Wield](/uploads/Commands/wield.webp) | `w` | Wield a weapon or tool as your primary weapon (use `-` to wield bare hands). | |
| **Fire** | ![Fire](/uploads/Commands/fire.webp) | `f` | Shoot or throw ammunition currently loaded in your quiver. | |
| **Throw** | ![Throw](/uploads/Commands/throw.webp) | `t` | Throw an object or weapon from your inventory in a specified direction. | |
| **Swap Weapons** | ![Swap](/uploads/Commands/swap.webp) | `x` | Swap your primary wielded weapon with your secondary/alternate weapon. | |
| **Quiver** | ![Quiver](/uploads/Commands/quiver.webp) | `Shift+q` | Select ammunition (arrows, daggers, etc.) to load into your quiver for firing. | |
| **Fight** | ![Fight](/uploads/Commands/fight.webp) | `Shift+f` | Attack/fight in a specified direction, even if you do not see a monster (forces an attack on a tile, useful for invisible foes). | |
| **Engage** | | `Alt+)` | Attack in a specified direction, or chat with a peaceful creature you see there. | New in GnollHack. Chats as Chat (`Shift+c`) does, and attacks as Fight (`Shift+f`) does. |
| **Dual Weapon Mode** | ![Dual Wield](/uploads/Commands/twoweap.webp) | `Ctrl+x` | Toggle dual-wielding mode (two-weapon combat) on or off. | |
| **Apply Polearm** | ![Polearm](/uploads/Commands/polearm.webp) | `Alt+Shift+p` | Strike a monster from a distance of two tiles using a wielded polearm or lance (can also be a swap weapon). | New in GnollHack. |
| **Wield Previous** | ![Wield Previous](/uploads/Commands/unwield.webp) | `Alt+Shift+w` | Wield the weapon you previously wielded (useful after using a tool). | New in GnollHack. |
| **Handedness** | ![Handedness](/uploads/Commands/handedness.webp) | `Alt+h` | Toggle weapon swapping mode (switch between swapping weapons in the right hand only or in both hands). | New in GnollHack. |

## 👕 Equipment and Wearables

Commands to view, wear, and remove armor, accessories, and other equipped gear.

| Command | Icon | Hotkey | Description | Notes |
| :--- | :---: | :---: | :--- | :--- |
| **Equipment** | ![Equipment](/uploads/Commands/worn.webp) | `*` | Show a list of all your equipped items (combining armor, weapons, rings, amulets, and tools). | |
| **Wear Armor** | ![Wear](/uploads/Commands/wear.webp) | `Shift+w` | Put on a piece of armor (helmet, body armor, gloves, boots, etc.). | |
| **Take Off Armor** | ![Take Off](/uploads/Commands/takeoff.webp) | `Shift+t` | Take off a single piece of armor you are currently wearing. | |
| **Wear Many** | ![Wear Many](/uploads/Commands/wearmany.webp) | `Alt+w` | Put on multiple pieces of armor. | New in GnollHack. |
| **Take Off Many** | ![Take Off Many](/uploads/Commands/takeoffmany.webp) | `Alt+t` | Take off multiple pieces of armor at once. | |
| **Put On Accessory** | ![Put On](/uploads/Commands/puton.webp) | `Shift+p` | Put on an accessory such as a ring, amulet, or pair of glasses. | |
| **Remove Accessory** | ![Remove](/uploads/Commands/remove.webp) | `Shift+r` | Remove an accessory (ring, amulet, etc.) that you are currently wearing. | |

## 🛠️ General Item Commands

Commands to eat, drink, read, apply tools, dig, engrave, dip, or break items.

| Command | Icon | Hotkey | Description | Notes |
| :--- | :---: | :---: | :--- | :--- |
| **Apply Tool** | ![Apply](/uploads/Commands/apply.webp) | `a` | Apply (use) a tool, such as a key, lamp, or pick-axe. | |
| **Eat** | ![Eat](/uploads/Commands/eat.webp) | `e` | Eat food or another edible item in your inventory or on the floor. | |
| **Drink (Quaff)** | ![Drink](/uploads/Commands/quaff.webp) | `q` | Drink a potion, water, or other beverage from your inventory or the floor. | |
| **Read** | ![Read](/uploads/Commands/read.webp) | `r` | Read a scroll or spellbook. | |
| **Zap Wand** | ![Zap](/uploads/Commands/zap.webp) | `z` | Zap a magic wand in a specified direction. | |
| **Dig** | ![Dig](/uploads/Commands/dig.webp) | `Ctrl+g` | Dig the ground or a wall (requires a pick-axe or other digging tool). | New in GnollHack. |
| **Engrave** | ![Engrave](/uploads/Commands/engrave.webp) | `Shift+e` | Write a message on the floor using a tool or your fingers (dust). | |
| **Engrave Quick** | ![Engrave Quick](/uploads/Commands/engravequick.webp) | `Alt+Shift+e` | Quickly engrave on the floor using a predefined style or finger. | New in GnollHack. |
| **Rub** | ![Rub](/uploads/Commands/rub.webp) | `Alt+r` | Rub a lamp or another object (rubbing a [[/Items/magic lamp]] can summon a genie if successful). | |
| **Dip** | ![Dip](/uploads/Commands/dip.webp) | `Alt+d` | Dip an object into a potion, fountain, sink, or pool of water. | |
| **Apply Pick-axe Quick** | ![Pick-axe](/uploads/Commands/pickaxe.webp) | `Alt+Shift+x` | Quickly apply a pick-axe, mattock, or another cutting tool to dig or cut in a direction. | New in GnollHack. |
| **Break** | ![Break](/uploads/Commands/break.webp) | `Ctrl+b` | Break an item in your inventory to release its magic or contents (e.g., breaking a wand). | New in GnollHack. |
| **Light / Snuff** | ![Light Snuff](/uploads/Commands/light.webp) | `Ctrl+l` | Light or snuff out a nearby light source, like a lamp or candle. | New in GnollHack. |
| **Invoke** | ![Invoke](/uploads/Commands/invoke.webp) | `Alt+i` | Invoke the powers of a magical object or artifact. | |

## 🚪 Containers and Door Interaction

Commands for interacting with doors, containers, chests, and bags.

| Command | Icon | Hotkey | Description | Notes |
| :--- | :---: | :---: | :--- | :--- |
| **Open Door** | ![Open](/uploads/Commands/open.webp) | `o` | Open an adjacent closed door. | |
| **Close Door** | ![Close](/uploads/Commands/close.webp) | `c` | Close an adjacent open door. | |
| **Loot** | ![Loot](/uploads/Commands/loot.webp) | `l` | Loot a container on the floor, saddle/unsaddle a steed, or retrieve items from decorations (such as torch holders). | Alternate hotkey: `Alt+l`. |
| **Take Out of Bag** | ![Take Out of Bag](/uploads/Commands/lootout.webp) | `b` | Take one or more items out of a container in your inventory. | New in GnollHack. |
| **Put Into Bag** | ![Put Into Bag](/uploads/Commands/lootin.webp) | `Shift+b` | Put one or more items into a container in your inventory. | New in GnollHack. |
| **Kick** | ![Kick](/uploads/Commands/kick.webp) | `k` | Kick an adjacent door, chest, monster, or another object. | Alternate hotkey: `Ctrl+d`. |
| **Force Lock** | ![Force Lock](/uploads/Commands/forcelock.webp) | `Alt+f` | Force a lock on a chest or door using a weapon or tool. | |
| **Untrap** | ![Untrap](/uploads/Commands/untrap.webp) | `u` | Attempt to disarm a trap, untrap a container/door, or rescue a trapped monster. | Alternate hotkey: `Alt+u`. |

## 🧭 Movement

Commands to navigate the dungeon, climb stairs, travel, and jump.

| Command | Icon | Hotkey | Description | Notes |
| :--- | :---: | :---: | :--- | :--- |
| **Go Down** | ![Go Down](/uploads/Commands/stairs-down.webp) | `>` | Go down a staircase or ladder to the next level. | While you levitate by the [[/Spells/Levitation]] spell and nothing else keeps you up, it pauses the spell and you land. |
| **Go Up** | ![Go Up](/uploads/Commands/stairs-up.webp) | `<` | Go up a staircase or ladder to the previous level. | Away from an up staircase or ladder, it resumes a paused [[/Spells/Levitation]] spell. |
| **Travel** | ![Travel](/uploads/Commands/travel.webp) | `_` | Automatically travel to a selected map tile using a pathfinding algorithm. | |
| **Jump** | ![Jump](/uploads/Commands/jump.webp) | `j` | Jump to a nearby tile (requires jumping ability). | Alternate hotkey: `Alt+j`. |
| **Face** | | `Alt+(` | Turn to face a specified direction without moving. Takes no game time. | New in GnollHack. |

## 🗣️ Communication and Interaction with NPCs and Pets

Commands to converse with NPCs, pay shopping bills, mount steeds, or call pets.

| Command | Icon | Hotkey | Description | Notes |
| :--- | :---: | :---: | :--- | :--- |
| **Chat** | ![Chat](/uploads/Commands/chat.webp) | `Shift+c` | Chat with an adjacent monster, pet, or NPC. | |
| **Yell for Pets** | ![Yell](/uploads/Commands/yell.webp) | `Alt+y` | Yell to summon your pets to your side. | New in GnollHack. Alternate hotkey: `Ctrl+y`. |
| **Pay Bill** | ![Pay Bill](/uploads/Commands/pay.webp) | `p` | Pay your shopping bill to the shopkeeper. | |
| **Ride** | ![Ride](/uploads/Commands/ride.webp) | `Alt+Shift+r` | Mount or dismount a saddled steed. | |

## 📖 Game Information

Commands to search surroundings, view character stats or abilities, look at tiles, and review dungeon or monster history.

| Command | Icon | Hotkey | Description | Notes |
| :--- | :---: | :---: | :--- | :--- |
| **Search** | ![Search](/uploads/Commands/search.webp) | `s` | Search adjacent tiles for secret doors and traps (success depends on perception and luck). | |
| **Examine** | ![Examine](/uploads/Commands/examine.webp) | `Alt+x` | Examine an item to view its detailed statistics and properties. | New in GnollHack. |
| **Abilities** | ![Abilities](/uploads/Commands/abilities.webp) | `Shift+a` | View your character's active and passive abilities (opens the status screen). | New in GnollHack. |
| **Character Details** | ![Character Details](/uploads/Commands/you.webp) | `}` | Display detailed information, statistics, and attributes of your character. | New in GnollHack. |
| **Look Far** | ![Look Far](/uploads/Commands/lookfar.webp) | `'` | Look at a distant tile on the map to identify what the symbol represents. | |
| **Dungeon Overview** | ![Dungeon Overview](/uploads/Commands/overview.webp) | `Ctrl+o` | Show the dungeon overview screen listing visited levels and features. | |
| **Near Look** | ![Near Look](/uploads/Commands/lookhere.webp) | `:` | Look at the ground/items present at your current tile. | |
| **Vanquished Creatures** | ![Vanquished](/uploads/Commands/killed.webp) | `Alt+k` | Show the list of monsters you have killed during the game. | |
| **Genocided Monsters** | ![Genocided](/uploads/Commands/genocided.webp) | `Alt+g` | Show a list of all genocided monster species. | |

## 🔮 Spellcasting

Commands to cast spells, view the spell menu, or mix spell components.

| Command | Icon | Hotkey | Description | Notes |
| :--- | :---: | :---: | :--- | :--- |
| **Cast Spell** | ![Cast](/uploads/Commands/cast.webp) | `Shift+z` | Cast a spell that you have learned. | |
| **Spell Menu** | ![Spell Menu](/uploads/Commands/spells.webp) | `+` | Open the spell menu to view or cast spells. | New in GnollHack. Alternate hotkey: `Alt+z`. |
| **Mix Spells** | ![Mix](/uploads/Commands/mix.webp) | `Shift+x` | Mix material components (reagents) for a spell. | New in GnollHack. |

## ⚙️ System

Commands to repeat the previous action, specify action repetition counts, or run extended command prompts.

| Command | Icon | Hotkey | Description | Notes |
| :--- | :---: | :---: | :--- | :--- |
| **Repeat** | ![Repeat](/uploads/Commands/repeat.webp) | `Ctrl+a` | Redo/repeat the previous command. | |
| **Number of Actions**<sup>1</sup> | ![Number of Actions](/uploads/Commands/count.webp) | `n` | Specify a repetition count before entering a command. | New in GnollHack. Alternate hotkey: `Alt+n`. |
| **Extended Command** | ![Extended Command](/uploads/Commands/extended.webp) | `#` | Prompt for and execute an extended command (e.g., `#pray`, `#sit`, or `#chat`). | |

- <sup>1</sup> Number of actions works like this: press `n`, then write the number of actions in numerals, and then choose the action. For example, `n20s` searches 20 times.

## 🛐 Religion

Commands to pray to your deity for intervention or offer sacrifices at altars.

| Command | Icon | Hotkey | Description | Notes |
| :--- | :---: | :---: | :--- | :--- |
| **Pray** | ![Pray](/uploads/Commands/pray.webp) | `Alt+p` | Pray to your deity for help, healing, or safety. | See the [[Praying]] guide for details. |
| **Offer Sacrifice** | ![Offer](/uploads/Commands/offer.webp) | `Alt+o` | Offer an item or corpse as a sacrifice on an altar to your deity. | |

## 🧩 Other Commands

Miscellaneous utility commands for resting, naming, sitting, using polymorphed monster abilities, controlling spell effects, wiping your face, and viewing help.

| Command | Icon | Hotkey | Description | Notes |
| :--- | :---: | :---: | :--- | :--- |
| **Wait** | ![Wait](/uploads/Commands/wait.webp) | `.` | Rest or wait for one turn (does nothing; useful to let monsters approach or to pass the time). | |
| **Name** | ![Name](/uploads/Commands/name.webp) | `Shift+n` | Name a specific monster, individual item, or category of items. | |
| **Sit** | ![Sit](/uploads/Commands/sit.webp) | `Ctrl+s` | Sit down on the floor, a throne, or another seat (sitting on a throne can trigger magical effects). | |
| **Use Monster Ability** | ![Monster Ability](/uploads/Commands/monster.webp) | `Alt+Shift+m` | Use a special ability of your current monster form (if polymorphed). | A Monster button appears on the left side of the screen while you have a monster ability to use. |
| **Effects** | ![Effects](/uploads/Commands/effects.webp) | `Alt+Shift+z` | Pause, resume, or end your spell effects. [[/Spells/Levitation]] and [[/Spells/Passwall]] can be paused and resumed while their spell lasts; [[/Spells/Invisibility]] and the conflict of [[/Spells/Mass conflict]] or a [[/Items/scroll of conflict]] can be ended early. | New in GnollHack. An Effects button appears on the left side of the screen while you have an effect to control, and **Abilities** (`Shift+a`) lists it as Spell effects. |
| **Wipe Face** | ![Wipe](/uploads/Commands/wipe.webp) | `Alt+e` | Wipe off dirt, grease, slime, or other substances from your face. | |
| **Help** | ![Help](/uploads/Commands/help.webp) | `h` | Display the help menu with game information and commands. | Alternate hotkey: `?`. |

## 🧙‍♂️ Wizard Mode Commands

Developer-only debug commands available when playing in [[Wizard Mode]].

| Command | Icon | Hotkey | Description |
| :--- | :---: | :---: | :--- |
| **Wish** | ![Wish](/uploads/Commands/wish.webp) | `Ctrl+w` | Make a wish for any item. |
| **Reveal Map** | ![Reveal Map](/uploads/Commands/reveal.webp) | `Ctrl+f` | Reveal the entire map of the current level. |
| **Identify** | ![Identify](/uploads/Commands/identify.webp) | `Ctrl+i` | Identify all items in your inventory. |
| **Level Teleport** | ![Level Teleport](/uploads/Commands/levelport.webp) | `Ctrl+v` | Teleport to a different level of the dungeon. |
| **Genesis** | ![Genesis](/uploads/Commands/genesis.webp) | `Alt+m` | Create a monster. |
