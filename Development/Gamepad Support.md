> 👉 **GnollHack supports game controllers on the Steam Deck, Windows, desktop Linux, macOS, Android and iOS.**

## ℹ️ Overview

GnollHack can be played from start to finish with a game controller on the **Steam Deck**, which is the primary target. The same controls also work with an **Xbox controller** on **Windows**, with a controller on **desktop Linux** and on **macOS**, with a USB or Bluetooth controller on **Android**, and with any controller that iOS supports on **iOS**.

Controller support is built into the shared C# frontend, so all platforms use the same controls, radial menus and on-screen hints. Each platform only adds a small backend that reads the controller. The game never takes input away from the other devices: the first controller press switches the game into controller mode, and touch (except on a button drawn on the map), the mouse, a key or disconnecting the controller switches it back.

> ℹ️ **Note:** Windows and desktop Linux support was added on November 1, 2026, macOS support on November 5, 2026, Android support on November 17, 2026, and iOS support on November 18, 2026. Steam Deck support came first.

The full reference for every button, setting and environment variable is `DEVEL/gamepad_controls.md` in the GnollHack repository.

## 🖥️ Platform Coverage

| Platform | Build | Reads the controller through | Back grips | On-screen keyboard |
|:---------|:------|:-----------------------------|:-----------|:-------------------|
| **Steam Deck** | Avalonia Linux, started from Steam | Steam Input's virtual pad, through evdev | ✅ With the right layout | ✅ Steam's keyboard, in Gaming Mode |
| **Desktop Linux** | Avalonia Linux | evdev: physical pads, and Steam's virtual pads when started from Steam | ❌<sup>1</sup> | ❌<sup>2</sup> |
| **Windows** | WinUI 3 | XInput | ❌ | ❌ |
| **Windows (development)** | Avalonia Windows, not released | XInput | ❌<sup>1</sup> | ❌ |
| **macOS** | Avalonia macOS | Apple's GameController framework | ❌<sup>1</sup> | ❌ |
| **Android** | .NET MAUI | Android's key and joystick motion events | ❌ | ✅ Android's keyboard |
| **iOS** | .NET MAUI | Apple's GameController framework | ❌ | ✅ The iOS keyboard |

- <sup>1</sup> With `GNOLLHACK_GAMEPAD_KEYS=on`, the keys F2-F5 act as the grips on any Avalonia build. This is meant for testing.
- <sup>2</sup> With `GNOLLHACK_STEAM_KEYBOARD=on`, Steam's keyboard is allowed in any Linux session.

Only the Steam Deck is recognized as such, by its Valve model name. Another device running SteamOS counts as desktop Linux: it reads the virtual pad, but by default gets neither Steam's keyboard nor the grips.

On a Steam Deck, the controls only work when the game is started from Steam. Gaming Mode is the real target. In Desktop Mode, Steam's keyboard does not open by itself (Steam + X opens it by hand), and a game started from a terminal does not read the controller at all.

## 🎮 Supported Controllers

| Controller | Steam Deck | Desktop Linux | Windows | macOS | Android | iOS |
|:-----------|:-----------|:--------------|:--------|:------|:--------|:----|
| **Steam Deck's own controls** | ✅ Through Steam Input | | | | | |
| **Xbox and XInput-compatible** | Through Steam Input | ✅ Tested | ✅ Tested | ✅ Supported | ✅ Supported | ✅ Supported |
| **PlayStation** | Through Steam Input | Should work, not tested | Only if Steam presents it as an XInput pad, not tested | ✅ Supported: DualShock 4 and DualSense | ✅ Supported | ✅ Supported: DualShock 4 and DualSense |
| **Nintendo** | Through Steam Input | Should work, not tested | Only if Steam presents it as an XInput pad, not tested | Not tested | Not tested | Not tested |
| **Other gamepads** | Through Steam Input | Should work when the device reports standard gamepad controls, not tested | Only XInput devices | Controllers that macOS supports with an extended gamepad profile, such as MFi controllers | Devices that report themselves as a gamepad, or as a joystick with an X axis, such as USB-C clip-on controllers | Controllers that iOS supports with an extended gamepad profile, such as clip-on and MFi controllers |

On Linux, a device counts as a gamepad when it has a south face button and left stick axes. Motion sensor devices are skipped, and Valve's own physical controllers are never read directly. Sony controllers have their X and Y buttons swapped to the positions the game expects.

On macOS, a controller paired in System Settings → Bluetooth or connected by USB is read when it has an extended gamepad profile, and others are skipped. It works when switched on before or during the game. The Home button keeps its macOS action.

On Android, a controller is any device that is not virtual and reports itself as a gamepad, or as a joystick with an X axis, connected by USB or Bluetooth. Android reports the right stick and the triggers on different axes for different controllers, so each controller gets an axis layout chosen from the axes it reports. The glyph style comes from the USB vendor ID, then from the device name. The Guide button is never consumed, so it always goes home.

On iOS, a controller is read when it has an extended gamepad profile, such as a clip-on controller, or an Xbox, DualShock 4, DualSense or Nintendo Switch controller, and others are skipped. The Home button and an Xbox controller's Share button keep their iOS actions. With Use Controller on, the game disables the system gestures of the Menu and View buttons, which iOS would otherwise wait for before passing a press on.

The buttons are positional, not printed labels: A is the south button, B the east, X the west and Y the north. The on-screen hints draw the labels of the controller in use, such as Cross and Circle on PlayStation or B and A on Nintendo. A Nintendo controller read directly on desktop Linux has not been tested, and its X and Y may come out reversed. Button names on this page follow the Steam Deck; on an Xbox controller L1/R1 are LB/RB, L2/R2 are LT/RT, View is Back and Menu is Start.

Several controllers can be connected at once, but they do not play separately. The last one with a button press or a clear stick or trigger push becomes the active one. Stick drift does not count.

## 🕹️ What Is Covered

### 🗺️ On the Map

The map has two play styles, chosen with **Play Style** in Settings: Directional, the default starting from version 3.63, and Traditional, the only one before it. Their controls are listed in [[/Directional Play Style]] and [[/Traditional Play Style]].

In the Directional style, the hero faces a compass direction, itself, up or down. A attacks the faced square or talks to a peaceful creature there through the Engage command (`Alt+)`), holding X turns in place through the Face command (`Alt+(`), holding B runs, holding R1 locks the left stick and the D-pad to the diagonals and shows white arrows at the corners of the hero's square, and every direction prompt is answered with the facing, so the direction radial does not open. X, B and L1 act as taps when released unused: the context command, Inventory and Fire. A and Y (Pick Up) act at the press. With B held, A waits a turn, Y shows or hides More Messages, and L1, L2, R2, L3 and the back grips do nothing, so that an accidental press costs nothing. With X held, L1 faces the next creature beside the hero, the hostile ones first, and the map shows its grid. A step toward a creature it would attack, or toward a remembered unseen monster, stops and faces it instead.

In this style, the context commands are those of the hero's own square and the faced one: Open and Close for a door, Untrap for a known trap that can be disarmed, Loot for a wall decoration with something in it, Chat and Mount. X, the Actions radial and the context buttons on the map all follow the facing. A single command runs from the tap, and the hint strip names it when it is for the faced square, but Untrap opens the Actions radial first, because a failed attempt can set the trap off.

The facing marker, and the chevron of Aim and Confirm, are gold, orange while the hero is confused and red while stunned. Up and down stay gold, because confusion and stunning never change them.

The rest of this section describes the Traditional style. L1 and R1 are hold modifiers, and neither does anything on its own. L1 changes the right-side controls and R1 the left-side controls. A hint strip always shows the current layer. Holding one shoulder, pressing the other and releasing either with nothing pressed in between opens a Quick radial: L1 then R1 opens Right Quick, and R1 then L1 opens Left Quick. Any other press while both are held, such as Y for Rest, cancels that. L2, R2 and the back grips do nothing then and do not cancel it.

| Control | Alone | L1 held | R1 held |
|:--------|:------|:--------|:--------|
| **A** | Context command, or the Actions radial when there are several | Commands radial | |
| **B** | Closes an overlay if one is open, else interrupts an occupation, else Search (`s`) | Search 20 times | |
| **X** | Pick Up (`,`) | Pick Up and Stash (`;`) | |
| **Y** | Repeat (`Ctrl+a`) | Wait (`.`) | |
| **L1 + R1 + Y** | Rest | | |
| **L1 + R1 + A** | Actions radial on its context page | | |
| **R2** | Command set in Settings, by default By Role: Cast Quick, Polearm or Fire | L1 + R2 Action, by default Cast (`Shift+z`) | |
| **L2** | Command set in Settings, by default Kick (`k`) | | R1 + L2 Action, by default Throw (`t`) |
| **R1** | Modifier | Right Quick radial, on release | |
| **L1** | Modifier | | Left Quick radial, on release |
| **Menu** | Game menu | Abilities (`Shift+a`) | |
| **View** | Inventory (`i`) | | [[/Equipment Screen]] (`]`) |
| **D-pad** | Walk one step, repeating while held | | Zoom, minimap |
| **Left stick** | Walk in 8 directions; with Aim and Confirm, aim, and A moves | | Run; with Aim and Confirm, aim, and A runs |
| **Right stick** | Pan the map | A firm push starts Look Far (`'`), and the right stick then moves the cursor; see [[Looking with the Right Stick|/Steam Deck Controls#looking-with-the-right-stick]] | |
| **L3** | Run: the next direction runs, as the `Shift+g` prefix does; L3 again or B cancels | | Center the map on the hero |
| **R3** | Toggles radial | | |
| **L4, L5, R4, R5** | Configurable; no command by default | Nothing | Nothing |

### ⚙️ Radial Menus and Quick Actions

Radial menus stay open until an item is chosen or they are closed, except for the direction radial while its trigger is held. Either stick selects, or D-pad Left/Right step and Up/Down jump to the top and bottom slots. The center hub describes the highlighted command. A activates, B closes, Menu closes the radial and opens the game menu, and L1/R1 change the page. In a Quick radial, the shoulder pressed second to open it closes it.

- **Actions radial**: the current context commands, followed by the commands pages, eight slots per page. The first is the **Quick Commands** page: Rest, Search 20 and Extended, then, from Southeast to Northwest, Monster, Polearm, Effects, Wield Last or Unwield, and Skills, in the order of their buttons on the game screen. Each sits in its own slot when its button would show, whether or not the others do. The other commands of the commands page follow in alphabetical order. This is how commands without a button of their own are reached. On the map it has all of them except Back to Game, the count pad and, outside wizard mode, the wizard commands. X returns to the context page, Y goes to the Quick Commands page, and L2/R2 jump to the first and last commands pages. In position prompts, L3 opens it without the commands.
- **Toggles radial**: two pages. View has Status Screen, Auto-Center, Max Hit Points, Minimap, More Messages, Alternative Zoom, Max Mana and Center on Hero, an action that centers the map and closes the radial. Map Clicks & Moving has Travel Mode, Look Mode, Ignore Stopping and Auto-Dig.
- **Quick radials**: Holding L1 and pressing R1 opens Right Quick, and holding R1 and pressing L1 opens Left Quick, when a shoulder is released. Pressing the second shoulder again closes them. Each has eight actions, set in Settings, and runs the chosen one at once, with the direction radial if it asks for a direction in the Traditional style.
- **Trigger commands**: R2 and L2 alone run their own commands, set with the R2 Action and L2 Action settings. With the other side's shoulder held, each runs a secondary command, set with L1 + R2 Action and R1 + L2 Action. With both shoulders held, neither does anything. When a trigger's command is Cast Quick, its hint names the quick spell, and while R2 is Cast Quick, the hint strip also shows L1 + R2's command.
- **Direction radial**: in the Traditional style, when a command asks for a direction, a violet, see-through radial opens. Select with a stick or the D-pad and press A to confirm. L1 selects self, R1 + D-pad Up and Down select up (`<`) and down (`>`), R1 + D-pad Left and Right step through the directions and those three, and Y answers self at once. While a trigger is held through its own command's prompt, alone or with a shoulder, a stick already pushed when the radial opens counts at once, releasing the trigger confirms, and releasing with nothing selected cancels the command. Force Fight, a prefix, does not open it.
- **Command radial**: A on a picker of commands in Settings shows its commands, eight per page, opening on the page with the current one. L1/R1 change the page, a stick or the D-pad selects, A sets and B closes.

| Radial | Actions by default |
|:--------|:-------------------------|
| **Right Quick** | 2-Weapon, Swap (`x`), Chat (`Shift+c`), Throw (`t`), Cast (`Shift+z`), Cast Quick, Zap (`z`), Zap Quick |
| **Left Quick** | Apply (`a`), Drop Items, Drop Types (`Shift+d`), Pray (`Alt+p`), Yell (`Alt+y`), Engrave (`Shift+e`), Pick-axe (`Alt+Shift+x`), Polearm (`Alt+Shift+p`) |

### 💬 In-Game Prompts

All of these are covered, and show their controls in a hint strip:

- **Menus**: a gold focus selector, with row counts and row actions on a long A press, and X as OK. In an inventory menu, Menu flips between the item list and the equipment view. In menus with [[stash marks|/Auto-Stashing Algorithm#stash-marks-in-menus]], Menu marks the focused item and View is Stash all.
- **Yes/no prompts, message boxes, text windows, the count dialog and the tips**.
- **Choosing a position**: the left stick moves the cursor, and the shoulder buttons and triggers jump between interesting spots and monsters. In a look started with L1 and the right stick, the right stick moves the cursor, and a firm push of the left stick ends the look.
- **Choosing a direction**: the direction radial; see above.
- **Text prompts**, such as wishing or naming, as far as text can be entered; see [[Text Entry|#text-entry]].
- **More Messages and the Status Screen**, which scroll while the left stick still walks.
- **Replays**: A pauses, L1/R1 and L2/R2 change the speed, D-pad Right steps forward, Y opens Go to Turn and B quits.

### 📄 Pages Outside the Map

| Page | Coverage |
|:-----|:---------|
| **Main menu** | ✅ Focus over the buttons and the mode switches, with shortcut buttons |
| **Game menu** | ✅ Focus navigation |
| **Settings** | ✅ Every row: switches, pickers, sliders and text fields, with L1/R1 jumping between sections. A on a picker of commands opens a paged radial, and A on a list of two or more opens a scrolling list |
| **About, Reset, Import/Export, Vault, Version** | ✅ Focus navigation |
| **Library, Oracle, Music, Snapshots, Achievements, Save Transfer** | ✅ Focus over the rows and buttons |
| **Top Scores, Replays** | ✅ List selection, except multiple selection in Replays |
| **Text viewer** | ✅ Scrolling and paging of text; an HTML view has only its buttons |
| **Name page** | ✅ Starts on the name field |
| **Wiki and other web pages** | ✅ A gold focus ring moves between the page's links and controls |
| **Gnoll Overseer chat** | ✅ The page is divided into zones, and the composer, model selector and text cursor all work |
| **File dialogs** | ✅ An in-page dialog replaces the system's: always in Gaming Mode, and on Windows, Linux and macOS while the controller is the active input |
| **Message popups** | ✅ On every page |
| **Tombstone** | 🟡 Either A or B dismisses it |
| **Editor, performance suite** | 🟡 Developer pages; B closes them, and nothing else works |

On most pages with a scrolling list, the right stick scrolls it and L2/R2 go to its first and last entries. The exceptions are the game menu, where neither does anything, and Top Scores and Replays, where the right stick does nothing and L2/R2 move between the list and the last button. Web pages use L2/R2 for Page Up and Page Down.

### ⚙️ Settings

The **Controller** section of Settings appears only when a controller can be used: on a Steam Deck started from Steam from the start, and elsewhere, Android and iOS included, once a controller has been detected in the session.

- **Use Controller** turns the whole feature off.
- **Hide Command Bar**, on by default, hides the command bar and the menus' OK and Cancel buttons while the controller is the active input. They keep their space, so nothing on the screen moves.
- **Hide Stone Buttons**, on by default, hides the image buttons in the top-right corner of the game screen, such as Menu, Cancel and Minimap, while the controller is the active input. The first touch where a hidden button was only brings the buttons back.
- **Move Left Buttons**, on by default and available only while Hide Stone Buttons is on, moves the buttons below the health and mana orbs (Monster, Polearm, Effects, Wield Last and Skills) to the top-right corner on a landscape screen, so that they do not cover the messages. They take two rows of two, or one row of two to four when the screen is too low for that. When it is off, and always on a portrait screen, they stay below the orbs, and the context buttons on the right can reach up to the status bar.
- **Hint Size**, from 100% to 200%, enlarges every hint strip, the hint bar below radial menus and their L1/R1 page chips. A game page strip that runs out of width shrinks back toward 100%, and the one-line strips of the Wiki, the Overseer and the file dialogs first drop their last hints.
- **Play Style** chooses between the Directional and the Traditional style; see [[On the Map|#on-the-map]].
- **Grid While Turning**, on by default and used only in the Directional style, shows the map's grid while X is held. The grid fades in, so that a tap of X barely shows it, and it is not drawn in ASCII graphics.
- **Aim and Confirm**, used only in the Traditional style, makes the left stick only aim on the map: a chevron on the edge of the hero's square points at the square next to the hero in that direction, and a hostile monster in view there is tinted red, with its name above it. A moves there, and holding A keeps walking. R1 + A, or L3 and then A, runs once. Releasing the stick ends the aim. The D-pad and the position and direction prompts are unchanged.
- **R2 Action and L2 Action** set what the triggers run when pressed alone, to any command the bar buttons can hold, None, or **By Role**, R2's default, which runs Cast Quick for Healers, Monks, Priests and Wizards, Polearm for Knights, and Fire for the others.
- **L1 + R2 Action and R1 + L2 Action** set each trigger's secondary command, run with the other side's shoulder held, by default Cast (`Shift+z`) and Throw (`t`). They take the same choices as R2 Action and L2 Action.
- **Back Grip L4, L5, R4 and R5** set the grips' commands, None by default, and appear only when the controller has grips.
- **Quick Radials** is a section of its own, between Controller and Bar Commands, setting the eight actions of each Quick radial to any command the bar buttons can hold. It appears while the Controller section is shown and Use Controller is on. Bar Commands is then hidden if Hide Command Bar is on, and shown next to it if off.

## ❌ What Is Not Covered

### 📱 Platforms

- **Xamarin.Forms and the other legacy clients** are not supported.

### ⌨️ Text Entry

By default, only the Steam Deck in Gaming Mode, Android and iOS open an on-screen keyboard, and Android and iOS do not open it while a hardware keyboard is connected. On Windows, desktop Linux and macOS, and in the Deck's Desktop Mode without Steam + X, text must be typed on a keyboard. This affects:

- **Text prompts in the game**, such as wishing, engraving and naming. A is OK and submits what has been typed so far, and B cancels or, when wishing, picks at random. Some prompts also offer a list of choices with X.
- **Text fields on pages**, such as Settings and the name page, where A only focuses the field.
- **Web pages**, including the Overseer's chat entry.
- **Go to Turn in replays**, where a controller can only confirm or cancel the number.

### 🕹️ Controller Hardware and Features

- **Rumble, gyro and motion controls** are not used. GnollHack's Steam Input layout has gyro off.
- **Controller touchpads** are not read. The Steam Deck's right trackpad stays a mouse.
- **The Guide and Steam buttons** are not read.
- **Back grips** work by default only on a Steam Deck started from Steam. Paddles on other controllers, such as the Xbox Elite controllers, are not read.
- **Other controllers on Windows without Steam**: only XInput is read, so DirectInput devices and native PlayStation or Nintendo support are not available.
- **Local multiplayer** does not apply: one controller is active at a time.

### 🎛️ Customization

There is no free button remapping. Only the trigger actions, the Quick radials' slots and the back grips can be changed in the game. Everything else is fixed, although Steam Input's own remapping can change what the buttons send on Steam.

### 🚂 Steam Input

- GnollHack does not use the **Steam Input API**. It reads the virtual pad, so it has no in-game action sets.
- **Without a gamepad layout there is no virtual pad**. Steam's default for a game with no declared controller support sends only keyboard and mouse, which makes the controller appear dead.
- **A player's earlier layout choice is kept**. Publishing a new default does not reach a player who already selected another layout.
- **The Windows Steam depot has no layout**, and how XInput behaves under Steam Input on Windows has not been tested.

### 📁 File Dialogs

The in-page dialog deliberately does less than the system's:

- It reads only from named places: Pictures, Documents and Downloads, plus GnollHack Exports when importing. On Linux it also lists removable media and, on a Steam launch, GnollHack Screenshots.
- It saves only to a `GnollHack` folder under Documents or Downloads, or on Linux on removable media, and never overwrites a file. A second copy gets a new name.
- It cannot change a file. Anything else is done in Desktop Mode or with the mouse.

On the unreleased Avalonia Windows build, A on the Overseer's `+` opens Windows' own dialog, which a controller cannot use. Android and iOS have no in-page dialog and always open the system's.

### 🌐 Web Pages

On Android, only the game menu's Wiki and the Overseer open in the in-app browser, and every other web link opens the system browser, without the focus ring. On iOS, the Overseer uses the in-app browser, and the game menu's Wiki does so only while Use Controller is on and a controller has been seen in the session. Otherwise the Wiki, like every other web link, opens the system browser, which holds the controller back while it is up.

### 📋 Smaller Gaps

- **Multiple selection in Replays** is left to touch and the mouse.
- **The equipment side of an inventory menu** has no navigation of its own: only Menu, which returns to the list, and B.
- **The touch command canvas** (More Commands) can be paged and closed, but a command cannot be picked on it. The Actions radial is the controller's way to the same commands.
- **The number pad** and other waits for an unknown key take only B, which cancels them.
- **The tombstone, the editor and the performance suite** only get the basic keys listed in the table above.

## 🏗️ How It Is Implemented

### 🧱 Layers

Input travels from a backend through a shared service to whichever page is on top. Code above the backends never asks which backend is in use; it checks the controller's capabilities instead, such as whether it has analog triggers or grips.

| Layer | What it does | Code |
|:------|:-------------|:-----|
| **Backends** | Read the hardware and report buttons, sticks and triggers | `GHEvdevGamepadBackend`, `GHXInputGamepadBackend`, `GHGameControllerBackend`, `GHAndroidGamepadBackend`, `GHiOSGamepadBackend`, `GHGamepadKeyBridge`; the shared mapping files `GHAndroidGamepadMapping`, `GHAndroidGamepadDevice` and `GHAppleGamepadMapping` |
| **Frame glue** | Registers the backends and polls the service once per UI frame | `GHAvaloniaGamepad`, `GHWinUIGamepad`, `GHAndroidGamepad`, `GHiOSGamepad` |
| **Service** | Applies the gates, tracks presses, derives triggers and stick directions, and routes the events | `GHGamepadService`, `GHGamepadButtonTracker`, `GHGamepadControllerSelector`, `GHGamepadPressRouter` |
| **Pages** | Handle focus and actions | `IGHGamepadHandlingPage`, `GHGamepadPageNavigator`, `GHGamepadFocusList` |
| **Game page** | Map controls, dialogs and radial menus | `GamePage.Gamepad.cs`, `GamePage.GamepadDialogs.cs`, `GamePage.Radial.cs`, `Radial/` |
| **Hints and focus** | Draw the button badges and the focus highlight | `GHGamepadHintRenderer`, `GHGamepadGlyphs`, `GHGamepadFocusGlow` |
| **Web pages** | Move a focus ring inside the page | `GHWebGamepadNavigator`, `gamepad_web.js`, `GHAvaloniaWebScriptHost`, `GHWinUIWebScriptHost`, `GHAndroidWebScriptHost`, `GHiOSWebScriptHost` |
| **File dialogs** | An in-page dialog that takes the controller | `GHFileDialogHost`, `FileDialogView` |
| **On-screen keyboard** | Opens Steam's, Android's or the iOS keyboard for the field | `GHScreenKeyboard`, `GHAvaloniaSteamKeyboard`, `GHAndroidScreenKeyboard`, `GHiOSScreenKeyboard` |

Most of this is in `win/win32/xpl/GnollHackX/GnollHackX/Gamepad/`. The Windows XInput backend is `GnollHackM/GHXInputGamepadBackend.cs`. The evdev backend is in `GnollHackM/Platforms/Linux/` and the GameController backend in `GnollHackM/Platforms/MacOS/`, and the platform glue is in `GnollHackM/Platforms/Avalonia/` and `GnollHackM/Platforms/Windows/`. The Android and iOS backends, with their glue, keyboards and web script hosts, are in `GnollHackM/Platforms/Android/` and `GnollHackM/Platforms/iOS/`.

### 🔌 Backends

- **evdev (Linux)** reads `/dev/input/event*` directly and never grabs a device. It watches `/dev/input` with inotify, so plugged-in controllers appear by themselves, and so does the new virtual pad when Steam recreates it. It honors the device lists Steam sets to hide the controllers it wraps. On a Steam launch it also reads the file that names the real controller behind each virtual pad, which decides the hint labels.
- **XInput (Windows)** calls `xinput1_4.dll`, a part of Windows. It polls connected slots every frame, and checks one empty slot every 0.5 seconds, so hot-plugging works for up to four controllers.
- **GameController (macOS)** reads controllers through Apple's GameController framework. It reads the controller list every frame, so a controller works when switched on before or during the game, and skips controllers without an extended gamepad profile.
- **Android** reads Android's key and joystick motion events. Modal pages have windows of their own, so their window callback is wrapped to pass the same events on (WA-MAUI-0013). The backend starts a second after the first frame. Each controller gets an axis layout from the axes it reports (`Standard`, `RxRyStick` or `LinuxGamepad`), and a controller with analog triggers has its L2 and R2 keys ignored. With Use Controller off it consumes nothing, so the buttons do what Android's own handling does.
- **iOS** reads controllers through Apple's GameController framework, resolving each controller's buttons and axes when it connects and reading them every frame. It starts a second after the first frame. With Use Controller on, it disables the system gestures of the Menu and View buttons, and on iOS 18 and later adds a `GCEventInteraction` to the window while a controller is connected, so that UIKit does not act on the controller too. While a view controller other than the game's own pages is presented, such as a share sheet, a file picker or the system browser, the controller is held back.
- **Back-grip key bridge (Avalonia)** is an auxiliary backend. Steam's virtual pad has no paddle buttons, so GnollHack's layout sends the grips as the keys F2, F3, F4 and F5, and the bridge turns those back into grip presses (WA-STEAM-0001). It runs by default only on a Steam Deck started from Steam.

### 🚦 The Service

`GHGamepadService` runs on the UI thread, once per frame:

1. **Pump** every backend, so nothing queues up.
2. **Apply the gates**. Input is discarded when Use Controller is off, the window is inactive, the app is suspended or the keyboard hook is disabled. Presses held at that moment end as cancelled. A gap of over 0.25 seconds between frames also resynchronizes the backends silently, so a stall cannot cause phantom presses.
3. **Derive buttons** from analog values: L2/R2 from the triggers, and four virtual directions per stick.
4. **Track presses** into Pressed, Released, ShortPressed, LongPressed and Repeat events.
5. **Route the events**, then the stick values, to the top target.

The routing order is an open message popup, then an open file dialog, then a page that handles the controller itself, and finally the **keyboard adapter**. The adapter is the fallback for pages without their own handling, and sends A as Enter, B as Escape, directions as arrow keys and L1/R1 as Page Up and Page Down. A press belongs to the target it started on, so it cannot act on a page or popup that opens while it is held.

If a frame fails, the error is logged at most once every 10 seconds, and 30 failed frames in a row stop the controller for the session rather than risking the game.

| Timing | Value |
|:-------|:------|
| **Long press** | 0.5 s |
| **Repeat** | After 0.4 s, then every 0.09 s |
| **Stick deadzone** | Radial, 0.15 on Steam's virtual pad and 0.24 on physical pads and XInput; full push at 0.95 |
| **Trigger press and release** | 0.55 and 0.35 of full travel |
| **Stick direction press and release** | 0.6 and 0.4 of full push |

### 👁️ Controller Mode

The service tracks whether the last input came from the controller, and pages use this to show or hide the controller's interface. On pages and in dialogs, the press that enters controller mode only reveals the focus and the hints, so it cannot activate something the player did not see. On the map, in radial menus, targeting prompts and replays, and on pages that use the keyboard adapter, the first press already acts, and so do the sticks. While editing a web page's text field, A, B, L1/R1 and L2/R2 act too. Touch, moving the mouse or a key leaves controller mode, and a controller press returns to it. A tap or click on a visible button drawn on the map is an exception: the buttons below the orbs, the context buttons, the orbs, the status bar and the pets work, and controller mode stays. A tap that just misses a group of buttons does nothing and keeps it too. In Gaming Mode, the Steam Deck reports a tap as a mouse move followed by a press, so a pointer move leaves controller mode only when no press follows it within a tenth of a second. Typing on Steam's, Android's or the iOS keyboard keeps controller mode. On Avalonia, the first pointer move after the pointer re-enters the window does not end it, as happens when Steam's overlay goes away.

### 🌐 Web Pages

The wiki, the Overseer and other web pages are real web pages, so the focus ring has to be drawn inside them. The script `gamepad_web.js` is injected into each document, and it collects the geometry of the links and controls, draws the ring, scrolls and activates controls. On an ordinary page, the C# side picks the target from that geometry. A page that marks its zones with `data-gnh-pad-zone` attributes gets zone navigation instead, with the script moving the ring, and this is how the Overseer gets its zones. A profile (`GHWebGamepadProfile`) sets a page's hint labels and page-specific actions; only the Overseer has its own.

The script is evaluated directly through the web view, not through .NET MAUI's wrapper, because a page with a strict Content Security Policy refuses the wrapper's `eval`. Under Chromium on Linux, `CefBrowser.GoBack` does nothing after a link followed by a script, so the game uses `history.back()` (WA-CEF-0004). On WinUI 3, a page's file input is intercepted through the DevTools protocol while the controller is active, since WebView2 has no public way to replace its file dialog (WA-WINUI-0009).

### 🚂 The Steam Input Layout

GnollHack's layout, "GnollHack (Steam Deck)", is Steam's **Gamepad with Mouse Trackpad** template with the right trackpad's click as the left mouse button instead of R3, the left trackpad's click as L3, the back grips bound to F2-F5 and gyro off. It ships with the game as an Action Manifest in the Linux Steam depot, in `steam_input/`, so no Steam account is attached to it and it is versioned with the code. The source files are in `win/win32/xpl/GnollHackM/Platforms/Linux/Packaging/steam/input/`.

## ❓ Troubleshooting

| Problem | Cause and solution |
|:--------|:-------------------|
| **The Deck's controls do nothing, but touch works** | The Steam Input layout sends only keyboard and mouse. Open the Steam button menu, Controller Settings, and select "GnollHack (Steam Deck)" from the official layouts, or the template "Gamepad with Mouse Trackpad". |
| **The Deck's controls still do nothing** | Steam Input may be off for the game. Turn it on in the game's Properties, Controller. |
| **The back grips do nothing** | The layout does not send the grips as keys. Use GnollHack's layout, or bind L4, L5, R4 and R5 to F2, F3, F4 and F5 in your own layout. |
| **No Controller section in Settings** | No controller has been detected in this session. Connect the controller and open Settings again. |
| **A controller does nothing on desktop Linux** | The user may not have access to the device. Look for `open=EACCES` on the `GAMEPAD dev` lines of the game's standard error. |
| **A controller does nothing on Windows** | It may not be an XInput device. Only XInput controllers are read. |
| **A controller does nothing on macOS** | It may not have an extended gamepad profile. Look for a `GAMEPAD gc skip` line in the game's log. |
| **A controller does nothing on Android** | It may not report itself as a gamepad. Look for `GAMEPAD android` lines in `adb logcat -d`: a `skip` line names a device that was not taken as a controller. |
| **A controller does nothing on iOS** | It may not have an extended gamepad profile. Look for a `GAMEPAD ios skip` line in the debugger's output, or in the app log with debug logging on. |
| **Controller mode ends unexpectedly** | Look for the `GAMEPAD inactive: <cause>` line, which names the key, pointer, touch or setting that ended it. |

On Linux, every run writes lines starting with `GAMEPAD` to standard error at startup and on every hot-plug, naming each device and why it was accepted or skipped. They also reach the game's log when its debug logging is on. `GNOLLHACK_GAMEPAD_LOG=raw` additionally logs every input event. On macOS, the game writes a `GAMEPAD gc` line for each controller that connects, disconnects or is skipped; started outside Terminal, these go to `~/Library/Logs/GnollHack/GnollHack.log`. On Android, the `GAMEPAD android` lines go to logcat, which `adb logcat -d | Select-String 'GAMEPAD'` filters, and with debug logging on also to the app log. On iOS, the `GAMEPAD ios` lines go to standard error, which the debugger's output shows, and with debug logging on also to the app log, which About, View App Log shows on the device. Every build writes `GAMEPAD inactive: <cause>` when controller mode ends, to standard error and as a Sentry breadcrumb. On Windows, only failures and `GAMEPAD inactive` are logged.

## 🧪 Testing

A change to what a controller does or shows is not considered verified until it has been tested on a real device:

- **Shared controller code** is tested on the Steam Deck in Gaming Mode.
- **Code specific to one platform** is tested on that platform. Android and iOS code is tested on a phone or tablet with a real controller.
- **Before a release**, the Windows WinUI 3 build gets a short smoke test on an Xbox controller.

The Avalonia Windows build is a backup for an unavailable Deck, but it cannot speak for evdev, Steam Input, the grips, Steam's keyboard or Gaming Mode.

Unit tests in `win/win32/xpl/GnollHackTests/` cover the decoding and logic: the evdev protocol, decoder and device filter (with the capability data of Steam's virtual pad, measured on a Deck, and raw dumps as fixtures), the Android key and axis mapping and controller state, the Apple glyph mapping, press tracking, routing, controller selection, stick math, button labels, the key bridge, radial geometry and selection, web navigation, and file dialogs. They do not replace a device.

Setting up a Deck for testing is explained in [[/Development/Testing Avalonia Linux Version on Steam Deck]].

## 📖 Learn More

- [[/Development/Testing Avalonia Linux Version on Steam Deck]]
- [[/Development/Design Details of Linux Avalonia Port]]
- [[/Development/Design Details of macOS Avalonia Port]]
- [[/Development/Avalonia Port]]
- [[/Commands]]
- [[/Development Information]]

## 📅 Validity

As of the development code on `master`, December 25, 2026.
