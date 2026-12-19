![The Key Bindings screen as a labeled drawing, with its parts numbered](/uploads/Key%20Bindings/key-bindings-screen.webp)

> 👉 **On the Key Bindings screen, you choose which keyboard key runs each command, movement, and interface action.**

The Key Bindings screen is available starting from version 3.60, on Windows, macOS, Linux, and the Steam Deck, and on Android and iOS while a hardware keyboard is connected. The keys the game starts with are listed on [[Keyboard Shortcuts]].

## 🚪 Opening the Screen

1. Open [[Settings]].
2. In the **Keyboard** section, select **Edit** next to **Key Bindings**.

You can also open the screen while a game is running. Changing keys needs a keyboard: if you open the screen while using a controller, it says "A keyboard is needed to change key bindings." and you can only look around. Press a key other than a modifier on a real keyboard to start editing. Keys typed on the on-screen keyboard do not count.

## 🖥️ Parts of the Screen

The numbers follow the labeled drawing at the top of the page.

1. **Keyboard**: The keyboard layout the drawing shows.
2. **Size**: **Full**, **Tenkeyless**, or **Compact**.
3. **Movement keys**: **Number pad (default)** or **Vi-keys**.
4. **Presets** and **Save...**: The built-in presets and your own.
5. **Undo** and **Redo**.
6. **CONTEXT**: The situation the keyboard shows.
7. **MODIFIER**: The modifier layer the keyboard shows.
8. The drawn keyboard. The selected key is drawn in a solid color.
9. The legend of the category colors.
10. The details of the selected key or action, with **Change**, **Add**, **Clear**, and **Restore**.
11. **Search actions**.
12. The filter: **All**, **Changed**, and **No key**.
13. The **Actions** list, by category, with the keys of each action.
14. **Reset**.
15. **Close**.

In a narrow window, the Actions list moves under the search box and opens as a dropdown, and **Show** in the details bar finds the selected key's action in it. When the window is too narrow for the full-size keyboard, only the Compact keyboard is shown.

## ⌨️ Reading the Keyboard

![One key enlarged with its parts labeled, and a row of keys in each state](/uploads/Key%20Bindings/key-anatomy.webp)

Each key shows the character it types in its top-left corner, the action it runs in the middle, and a colored band along its top for the action's category. A movement key shows arrows instead of a name: one arrow moves one step, two arrows move far, and three arrows run.

| Category | Color | Examples on the default keys |
| :------- | :---- | :--------------------------- |
| **Movement** | Blue | The arrows, Rush, Jump, Wait |
| **Combat** | Orange-red | Fight, Wield, Throw, Fire, Kick |
| **Items** | Amber | Drink, Eat, Read, Apply, Drop, Inventory |
| **Magic** | Pink | Zap |
| **Interaction** | Green | Open, Close, Search, Loot, Pay |
| **Info** | Light blue | Help, Glance, Armor, Rings, What Is |
| **Game** | Brown | Count, Menu on `m` |
| **Interface** | Gray | Game menu on `F10` |
| **Debug** | Purple | [[Wizard Mode]] commands, such as those on `Ctrl+e` and `Ctrl+f` |

A key can also carry a mark:

| Mark | Meaning |
| :--- | :------ |
| **Dot** in the top-right corner | The key's action differs from the game's default. |
| **Clock** | The change takes effect when you next start or load a game. |
| **Padlock** on the selected key or the key under the pointer | The key cannot be changed: the Movement keys use it, it types a count in Vi-keys, or it is reserved. |
| **Diagonal stripes** | The key is reserved or cannot be used here. The details bar says why. |
| **Flat, darker key** | The key has no action. |
| **as A** | On a layout whose letters are not English, the key works as the English letter at the same place. |

![The default keys while playing, on a full-size US keyboard, with the legend of category colors](/uploads/Key%20Bindings/keyboard-default.webp)

### Context

A key can do different things depending on what the game is asking. **CONTEXT** chooses which of them the keyboard shows and changes:

- **While playing**: The usual commands and movement.
- **Choosing a location**: The keys that move and use the cursor when the game asks you to pick a place on the map. For example, `m` moves the cursor to the next monster.
- **Choosing a direction**: The keys you answer a direction question with.

### Modifier

**MODIFIER** chooses which layer of the keyboard you see and change: **None**, **Shift**, **Ctrl**, **Ctrl+Shift**, **Alt**, or **Alt+Shift**, and **AltGr** when the keyboard layout types characters with AltGr. You can also click a modifier key on the drawn keyboard to switch to its layer, or hold Shift, Ctrl, or Alt on your keyboard to see that layer while you hold it.

When you select an action in the list, its keys are highlighted on the keyboard, and a dot on a **MODIFIER** segment shows that the action has a key on that layer.

### Keyboard Layout and Size

**Keyboard** starts with the layout the game detected, marked "(detected)", followed by 29 built-in layouts. The drawing follows the layout's shape, such as the larger Enter key of European keyboards. **Size** chooses how much of the keyboard is drawn: **Full**, **Tenkeyless** without the number pad, or **Compact** without the number pad, the arrow keys, and the keys above them.

A key binding belongs to the character a key types, not to its place on the keyboard: a command you put on `q` works on whichever key types `q` in your layout. On layouts whose letters are not English, such as Russian, Greek, or Hebrew, the letter keys work as the English letters at the same places, and the keyboard marks them "as A", "as B", and so on.

## ✏️ Changing Keys

### Giving a Key Another Action

1. Choose the **CONTEXT** and **MODIFIER** the key is in.
2. Select the key on the drawn keyboard. You can also move the selection with the arrow keys.
3. Select **Change**, click the key again, or press Enter. The **Assign Action to Key** popup opens.
4. Search for the action, select it, and select **Assign**.

### Adding a Key to an Action

1. Select the action in the **Actions** list.
2. Select **Add**. The **Press a Key** popup opens.
3. Press the key, with its modifiers, on your keyboard. Esc cancels.
4. Select **Assign**.

### Clearing and Restoring a Key

**Clear** removes the key's action in the chosen context. **Restore** gives a changed key back its default action.

### When the Key Is Already in Use

A key has one action in each context. Before you assign, the popup tells you what you are replacing, for example "q is Drink now; it will be replaced." If the replaced action is left with no key, and it has a key by default, a message says so afterward, for example "q was Drink. Drink now has no key." The message has **Undo**, and **Swap** when the action you assigned already had a key: Swap makes the two keys trade actions instead, so the key you changed gets the new action, and the new action's other key gets the old one.

Some special keys, such as the keys that repeat a command or start a count, are never left without a key: when you take their key, they move to a free key, and the message says where.

### Undo and Redo

Every change is one step. **Undo** and **Redo**, or `Ctrl+z` and `Ctrl+y` outside text boxes, step back and forward through your changes while the screen is open. They use Ctrl on macOS too.

### Sending a Key Code

**Code** in the **Assign Action to Key** popup makes a key send another key's code: in **Send a Key Code**, type a key such as `M-x`, `^x`, or `?`, or a code from 1 to 255. The key then works as the key you typed, in every context.

## 🔍 Finding an Action

- Type in **Search actions** to find an action by its name, its extended command name, or its description.
- **Changed** shows the actions whose keys differ from the defaults, and **No key** the actions that have no key.
- Click a category's header to fold its actions away. This does not work while the search box has text.
- A row shows up to four keys and "+" with the number of the others. Clicking one of its keys selects the action and switches **CONTEXT** and **MODIFIER** to where that key does it.

## 🧭 Movement Keys

**Movement keys** chooses which keys move you: **Number pad (default)**, with the number keys, or **Vi-keys**, with `h`, `j`, `k`, `l`, `y`, `u`, `b`, and `n`. It is the same setting as **Default Vi-Keys** in [[Settings]]. When you switch, bindings you made on the keys the new movement keys take are removed, and a message lists them.

The keys the movement keys use cannot be changed, nor can the number keys in Vi-keys, where they type a count. The commands that the Vi-keys letters have with the number pad move to other keys; they are listed under Vi-Keys on [[Keyboard Shortcuts]].

![The Vi-keys movement keys on a compact US keyboard, with the number keys typing a count](/uploads/Key%20Bindings/keyboard-vi-keys.webp)

When your [[options]] file sets `number_pad`, the options file decides the movement keys at every game start, and the picker is disabled with the text "Set by your options file (number_pad:N)".

## 📋 Presets

**Presets** lists the built-in presets and your own. Select **Apply** on a preset, or click its name, to use it. Applying a preset replaces all the key bindings you made on this screen with the preset's. Key bindings in your options file stay, and **Undo** brings back the bindings you had.

The built-in presets:

- **GnollHack default**: The game's default keys.
- **WASD**: You move with the keys at the W, A, S, and D positions, move diagonally with Q, E, Z, and C, and wait with X. With **Shift moves far** on, Shift with those keys moves far; with it off, the upper-case letters keep their commands. The commands that were on those keys move to free keys: Alt with the same letter where it is free, otherwise another combination with the letter or a function key.
- **Vi-keys (classic NetHack)**: The game's default keys with Vi-keys movement.

![The WASD preset with Shift moves far on, on a compact US keyboard](/uploads/Key%20Bindings/keyboard-wasd.webp)

In the WASD picture, the commands that had Shift with those letters, such as Wear and Cast, are on `F2` to `F7`.

Your own presets:

- **Save...** saves your current key bindings as a preset with a name of up to 40 characters. You can have up to 100 presets.
- When one of your presets is in use and you have changed its keys, **Update** in the Save Preset popup saves your changes into it. This cannot be undone.
- Each of your presets has buttons to duplicate, rename, share, and delete it. **Duplicate** also works on the built-in presets. Sharing saves the preset as a `.gnhkeys` file.
- **Import...** adds presets from shared files of up to 256 KB each. It does not apply them.

## 💾 Saving and Closing

There is no button for saving key bindings: they are saved when you close the screen with **Close** or Esc. They are also saved if you quit the game while the screen is open, and on Android, iOS, and Windows when you switch to another app.

If you changed your keys and they differ from the preset in use, or no preset is in use, closing the screen opens **Unsaved Changes**:

- **Close** keeps the new keys in use.
- **Go Back** returns to the screen.
- **Save...** saves the keys as a preset.
- **Discard** puts back the keys you had when you opened the screen and closes it.

During a game, the screen says "Changes marked with a clock take effect when you next start or load a game." The clock marks the changes the running game cannot take at once: mostly game commands given to or taken from a letter, number, or punctuation key, alone or with Alt, and letters with Ctrl. Other changes, such as movement and interface actions on other keys, apply at once. A change of **Movement keys** applies at the next game start, and the screen says so under the picker.

## ↩️ Going Back to the Defaults

There are two ways:

- Apply **GnollHack default** in **Presets**. This can be undone and deletes no files. It also sets **Movement keys** back to **Number pad (default)**, which turns **Default Vi-Keys** off, unless your options file sets `number_pad`.
- Select **Reset**. After you confirm **Delete Key Bindings?**, the game deletes `keybindings.gnh` and `keymap.gnh`, forgets the keyboard layout, the size, and the key characters it learned from your keyboard, turns **Default Vi-Keys** off, and closes the screen. Your own presets and the key bindings in your options file stay.

## 🔒 Keys and Actions You Cannot Change

| Key | Why |
| :-- | :-- |
| **Esc** | Closes menus and cancels prompts. |
| **Enter** | Confirms. |
| **Tab** | Moves between controls. When the game is started from Steam, Steam also keeps Shift+Tab and Ctrl+Tab. |
| **Backspace** | Edits text. |
| **Space** | Set by the `rest_on_space` option. |
| **`Alt+F4`** | Closes the window. On macOS, the system keeps Option+F4. |
| **Print Screen** | The system keeps it. |
| **F12** | When the game is started from Steam, Steam takes screenshots with it. |
| **F2 to F5** | On the Steam Deck, the back grips use them. |
| **Ctrl+Alt combinations** | On Windows, Ctrl+Alt is AltGr. On Android, Ctrl+Alt with a letter works as Alt. |
| **Dead keys** | They type an accent with the next key. |
| **Eight Alt keys** | While playing, the game uses Alt with `` ` ``, `\`, `]`, `^`, `{`, `}`, `~`, and the vertical bar for map clicks and travel. |

Keys with the Windows key or Command never reach the game.

Two actions always keep at least one key: the extended command prompt (`#`), and **Game menu**, which leads back to this screen.

## 📄 Key Bindings in the Options File

The `BINDINGS` lines of your [[options]] file are shown on the screen, and the details bar names the options file as their source. A key you change on the screen overrides the options file's line for that key. The options file itself is edited with **Options** on the main menu; see [[Additional Options]].

## 📱 Platform Notes

- **macOS and iOS**: The modifier is called **Option** instead of **Alt**, and there is no **AltGr** layer.
- **iOS**: iOS does not tell the game your keyboard layout, so choose yours under **Keyboard**.
- **Japanese, Korean, and Chinese keyboards**: Turn the input method off while playing, so that keys reach the game as keys.
- **Steam Deck**: Connect a keyboard to change keys. `F2` to `F5` belong to the back grips while they are mapped to those keys, and `F12` belongs to Steam. See [[Steam Deck Controls]].

## 📅 Validity

As of the development code on `master`, December 19, 2026.
