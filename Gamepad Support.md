> 👉 **GnollHack can be played with a game controller on the Steam Deck, Windows, Linux, macOS, Android, and iOS.**

The controls, the radial menus, and the button hints are the same on every platform. The first press of a controller button switches the game to controller mode. Touching the screen, using the mouse, pressing a key, or disconnecting the controller switches it back, except that a tap on a button drawn on the map keeps it.

The controls are listed in [[Steam Deck Controls]], and the controls on the map in [[Directional Play Style]] and [[Traditional Play Style]].

## 💻 Platforms

| Platform | Version of the Game | Since Version | Back Grips | On-Screen Keyboard |
| :------- | :------------------ | :------------ | :--------- | :----------------- |
| **Steam Deck** | [[Linux Version]], from Steam | 3.32 | ✅ | ✅ Steam's keyboard, in Gaming Mode |
| **Windows** | [[Modern Windows Version]] | 3.35 | ❌ | ❌ |
| **Linux** | [[Linux Version]], from Steam or as an AppImage | 3.35 | ❌ | ❌ |
| **macOS** | [[macOS Version]] | 3.37 | ❌ | ❌ |
| **Android** | [[Android Version]] | 3.42 | ❌ | ✅ Android's keyboard |
| **iOS** | [[iOS Version]] | 3.42 | ❌ | ✅ The iOS keyboard |

No setup is needed in the game, because **Use Controller** is on by default. On the Steam Deck, start the game from Steam; if the controls do nothing, see [[Setting Up the Steam Deck|Steam Deck Controls#setting-up-the-steam-deck]]. On the other platforms, connect the controller, or pair it in the system's Bluetooth settings, and press any button.

The Steam Deck's controls are made for Gaming Mode. In Desktop Mode, Steam's keyboard opens only when you press the Steam button and X, and a game started outside Steam does not read the Deck's controls.

Another device that runs SteamOS works as a Linux computer does. It gets Steam's keyboard in Gaming Mode, but not the back grips.

The legacy versions of GnollHack, listed in [[Legacy Information]], have no controller support.

## 🎮 Supported Controllers

| Controller | Steam Deck | Windows | Linux | macOS | Android | iOS |
| :--------- | :--------- | :------ | :---- | :---- | :------ | :-- |
| **The Steam Deck's own controls** | ✅ Supported | | | | | |
| **Xbox and other XInput controllers** | Through Steam Input | ✅ Supported | ✅ Supported | ✅ Supported | ✅ Supported | ✅ Supported |
| **PlayStation controllers** | Through Steam Input | Only if Steam presents them as XInput controllers; not tested | Should work; not tested | ✅ Supported: DualShock 4 and DualSense | ✅ Supported | ✅ Supported: DualShock 4 and DualSense |
| **Nintendo controllers** | Through Steam Input | Only if Steam presents them as XInput controllers; not tested | Should work; not tested | Not tested | Not tested | Not tested |
| **Other gamepads** | Through Steam Input | Only XInput controllers | Should work if the gamepad reports standard gamepad controls; not tested | Controllers that macOS supports as gamepads, such as MFi controllers | Controllers that Android supports as gamepads, such as USB-C clip-on controllers | Controllers that iOS supports as gamepads, such as clip-on and MFi controllers |

The buttons work by position, not by the letters printed on them, and the button hints show the labels of the controller you are using. The names are compared in [[Button Names on Other Controllers|Steam Deck Controls#button-names-on-other-controllers]].

You can connect several controllers, but only the one you used last is active.

The game does not read the Home, Guide, and Steam buttons, so they keep what they do in the system.

## 🕹️ Play Styles

There are two ways to move and fight on the map with a controller. Choose between them with **Play Style** in [[Settings]], under Controller. Directional is the default starting from version 3.63, and earlier versions have only the controls of the Traditional play style.

In the **Directional** play style, your character faces a direction, as in console roguelikes such as Shiren the Wanderer. A attacks or talks to whatever is in front of your character, and every command that needs a direction goes the way your character faces. Walking into a monster does not attack it.

In the **Traditional** play style, walking into a monster attacks it, as it does with a keyboard. A does what is possible on your own square, and a radial menu asks for the direction each time a command needs one.

With no other button held, the two styles differ in these controls:

| Control | [[Directional Play Style]] (default) | [[Traditional Play Style]] |
| :------ | :----------------------------------- | :------------------------- |
| <img src="/uploads/Steam%20Deck%20Controls/glyph-a.webp" alt="A" height="22" style="vertical-align: middle" /> | Attack the square you face, or talk to a peaceful creature there | The action available on your square |
| <img src="/uploads/Steam%20Deck%20Controls/glyph-b.webp" alt="B" height="22" style="vertical-align: middle" /> | Tap: Inventory. Hold: Run | Search |
| <img src="/uploads/Steam%20Deck%20Controls/glyph-x.webp" alt="X" height="22" style="vertical-align: middle" /> | Tap: The action available on your square or the square you face. Hold: Turn in place | Pick Up |
| <img src="/uploads/Steam%20Deck%20Controls/glyph-y.webp" alt="Y" height="22" style="vertical-align: middle" /> | Pick Up | Repeat |
| <img src="/uploads/Steam%20Deck%20Controls/glyph-l1.webp" alt="L1" height="22" style="vertical-align: middle" /> | Tap: Fire the way you face. Hold: Changes what the other buttons do | Hold: Changes what the other buttons do |
| <img src="/uploads/Steam%20Deck%20Controls/glyph-r1.webp" alt="R1" height="22" style="vertical-align: middle" /> | Hold: The left stick and the D-pad walk only diagonally | Hold: Changes what the other buttons do |
| <img src="/uploads/Steam%20Deck%20Controls/glyph-view.webp" alt="View" height="22" style="vertical-align: middle" /> **View** | Toggle the minimap | Inventory |
| **Walking into a monster** | Stops and faces it; A attacks | Attacks it |
| **A command that asks for a direction** | Goes the way you face | The Direction radial menu opens |

The triggers, Menu, the D-pad, the sticks, L3, and R3 do the same in both styles when no other button is held. The Quick radial menus, the back grips, looking with the right stick, and choosing a position are also shared; see [[On the Map in Both Styles|Steam Deck Controls#on-the-map-in-both-styles]].

Each style has one setting of its own: **Grid While Turning** for Directional and **Aim and Confirm** for Traditional. Both are described in [[Controller Settings|Settings#controller-settings]].

Players coming from Shiren the Wanderer or Caves of Qud can see how the controls compare in [[Controller Support in GnollHack, Caves of Qud, and Shiren the Wanderer]].

## ✅ What Works with a Controller

The controller works in every part of the game, with the exceptions listed in [[Limitations|#limitations]]. A strip of button hints shows what each button does at the moment. The controls of each part are described here:

- **The map:** [[Directional Play Style]] and [[Traditional Play Style]].
- **Radial menus:** The Actions, Toggles, Quick, and Spells radial menus reach the commands that have no button of their own. See [[Radial Menus|Steam Deck Controls#radial-menus]].
- **Menus, prompts, and pages:** The game's menus, yes/no prompts, text windows, and replays, and the pages outside the game, such as the main menu, Settings, Library, and Top Scores. See [[Menus and Dialogs|Steam Deck Controls#menus-and-dialogs]].
- **Text:** Where an on-screen keyboard is available, it opens when the game asks you to type. See [[Typing Text|Steam Deck Controls#typing-text]].
- **The wiki and other web pages:** A gold focus ring moves between the links and controls of a page. See [[The Wiki and Web Pages|Steam Deck Controls#the-wiki-and-web-pages]].
- **The Gnoll Overseer:** The chat page is divided into areas that the controller steps through. See [[Gnoll Overseer|Steam Deck Controls#gnoll-overseer]].
- **Files:** Attaching, importing, sharing, and saving files use a file dialog made for the controller. See [[File Dialogs|Steam Deck Controls#file-dialogs]].

## ⚙️ Settings and Remapping

The Controller section of [[Settings]] appears on the Steam Deck from the start, and on the other platforms once the game has detected a controller. **Use Controller** there turns controller support off.

You can choose the play style, the four trigger commands, the eight actions of each Quick radial menu, the commands of the four back grips, the size of the button hints, and which on-screen buttons are hidden while you use the controller. These settings are described in [[Controller Settings|Settings#controller-settings]] and, for the Quick radial menus, in [[Quick Radials Settings|Settings#quick-radials-settings]].

The other buttons cannot be remapped in the game. On Steam, Steam Input's own remapping can change what the buttons send.

## ❌ Limitations

- **Typing text:** Only the Steam Deck in Gaming Mode, Android, and iOS open an on-screen keyboard. Elsewhere you need a keyboard to type a wish, an engraving, or a name, to fill in a text field, to write to the [[Gnoll Overseer]], and to enter a turn number in a replay. You can still name your character and choose a wish from a list with the controller alone.
- **Back grips and paddles:** The back grips work only on a Steam Deck started from Steam. Paddles on other controllers, such as the Xbox Elite controllers, are not read.
- **Rumble and motion:** Rumble, gyro, and motion controls are not used.
- **Touchpads:** The touchpads of other controllers are not read. On the Steam Deck, the right trackpad stays a mouse, and clicking the left trackpad does the same as pressing L3.
- **Windows:** Only XInput controllers are read, so a PlayStation or Nintendo controller works there only if Steam presents it as an XInput controller.
- **Web pages on Android and iOS:** Most web links open in the system's browser, where the controller's focus ring is not available.
- **File dialogs:** The controller's file dialog opens files only from a few folders and saves only to a `GnollHack` folder. For anything else, use the mouse, or Desktop Mode on the Steam Deck. Android and iOS always use the system's own file dialogs.
- **A few screens:** Selecting several replays at once needs touch or the mouse. The equipment view of an inventory menu cannot be navigated: Menu returns to the item list, and B closes the menu. A command cannot be picked on the More Commands screen; the Actions radial menu has the same commands.

## ❓ Troubleshooting

| Problem | What to Do |
| :------ | :--------- |
| **The Steam Deck's controls do nothing, but touch works** | The game's Steam Input layout sends only keyboard and mouse input. Press the Steam button, open Controller Settings, and select "GnollHack (Steam Deck)" from the official layouts, or the template "Gamepad with Mouse Trackpad". Steam keeps a layout that you chose earlier, so a new default layout does not replace it. |
| **The Steam Deck's controls still do nothing** | Steam Input may be turned off for the game. Turn it on in the game's Properties in Steam, under Controller. |
| **The back grips do nothing** | The layout does not send the back grips to the game. Select GnollHack's layout, or bind L4, L5, R4, and R5 to the keys F2, F3, F4, and F5 in your own layout. |
| **Settings has no Controller section** | The game has not detected a controller since it started. Connect the controller, press a button, and open Settings again. |
| **A controller does nothing on Windows** | It may not be an XInput controller. Only XInput controllers are read. |
| **A controller does nothing on Linux** | Your user account may not have permission to read the controller's input device. |
| **A controller does nothing on macOS** | Pair a wireless controller in System Settings → Bluetooth first. The controller must be one that macOS supports as a gamepad. |
| **A controller does nothing on Android or iOS** | Pair a wireless controller in the device's Bluetooth settings first, and check that **Use Controller** is on in [[Settings]], under Controller. The controller must be one that the system supports as a gamepad. |
| **The button hints disappear while you play** | Touching the screen, using the mouse, or pressing a key ends controller mode. Press any button of the controller to return to it. |

The game also logs what it detects about controllers. The log lines are described in [[Diagnostics|/Development/Design Details of Gamepad Support#diagnostics]].

## 📅 Validity

As of the development code on `master`, December 26, 2026.
