> 👉 **How GnollHack reads game controllers on each platform, and how one shared service turns their input into the same controls everywhere.**

What players can do with a controller is described in [[/Gamepad Support]], and the controls in [[/Steam Deck Controls]]. The full reference for every button, setting, environment variable and log line is `DEVEL/gamepad_controls.md` in the GnollHack repository.

## ℹ️ Overview

Controller support is built into the shared C# frontend, so all platforms use the same controls, radial menus and on-screen hints. Each platform only adds a small backend that reads the controller.

| Platform | Build | Reads the controller through |
|:---------|:------|:-----------------------------|
| **Steam Deck** | Avalonia Linux, started from Steam | Steam Input's virtual pad, through evdev |
| **Desktop Linux** | Avalonia Linux | evdev: physical pads, and Steam's virtual pads when started from Steam |
| **Windows** | WinUI 3 | XInput |
| **Windows (development)** | Avalonia Windows, not released | XInput |
| **macOS** | Avalonia macOS | Apple's GameController framework |
| **Android** | .NET MAUI | Android's key and joystick motion events |
| **iOS** | .NET MAUI | Apple's GameController framework |

Only the Steam Deck is recognized as such, by its Valve model name. Another device running SteamOS counts as desktop Linux: it reads the virtual pad, and it gets Steam's keyboard when Steam started the game in its Gaming Mode session, but not the grips.

On a Steam Deck, the controls only work when the game is started from Steam. Gaming Mode is the real target. In Desktop Mode, Steam's keyboard does not open by itself (Steam + X opens it by hand), and a game started from a terminal does not read the controller at all.

Two environment variables lift these limits for testing:

- With `GNOLLHACK_GAMEPAD_KEYS=on`, the keys F2-F5 act as the grips on any Avalonia build.
- With `GNOLLHACK_STEAM_KEYBOARD=on`, Steam's keyboard is allowed in any Linux session.

## 🏗️ Architecture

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

## 🔌 Backends

- **evdev (Linux)** reads `/dev/input/event*` directly and never grabs a device. A device counts as a gamepad when it has a south face button and left stick axes. Motion sensor devices are skipped, and Valve's own physical controllers are never read directly. The backend watches `/dev/input` with inotify, so plugged-in controllers appear by themselves, and so does the new virtual pad when Steam recreates it. It honors the device lists Steam sets to hide the controllers it wraps. On a Steam launch it also reads the file that names the real controller behind each virtual pad, which decides the hint labels. Sony controllers have their X and Y buttons swapped to the positions the game expects. A Nintendo controller read directly has not been tested, and its X and Y may come out reversed.
- **XInput (Windows)** calls `xinput1_4.dll`, a part of Windows. It polls connected slots every frame, and checks one empty slot every 0.5 seconds, so hot-plugging works for up to four controllers. Only XInput is read, so DirectInput devices and native PlayStation or Nintendo support are not available.
- **GameController (macOS)** reads controllers through Apple's GameController framework. A controller paired in System Settings → Bluetooth or connected by USB is read when it has an extended gamepad profile, and others are skipped. The backend reads the controller list every frame, so a controller works when switched on before or during the game. The Home button keeps its macOS action.
- **Android** reads Android's key and joystick motion events. A controller is any device that is not virtual and reports itself as a gamepad, or as a joystick with an X axis, connected by USB or Bluetooth. Modal pages have windows of their own, so their window callback is wrapped to pass the same events on (WA-MAUI-0013). The backend starts a second after the first frame. Android reports the right stick and the triggers on different axes for different controllers, so each controller gets an axis layout from the axes it reports (`Standard`, `RxRyStick` or `LinuxGamepad`), and a controller with analog triggers has its L2 and R2 keys ignored. The glyph style comes from the USB vendor ID, then from the device name. The Guide button is never consumed, so it always goes home. With Use Controller off the backend consumes nothing, so the buttons do what Android's own handling does.
- **iOS** reads controllers through Apple's GameController framework, resolving each controller's buttons and axes when it connects and reading them every frame. A controller is read when it has an extended gamepad profile, such as a clip-on controller, or an Xbox, DualShock 4, DualSense or Nintendo Switch controller, and others are skipped. The backend starts a second after the first frame. The Home button and an Xbox controller's Share button keep their iOS actions. With Use Controller on, the backend disables the system gestures of the Menu and View buttons, which iOS would otherwise wait for before passing a press on, and on iOS 18 and later adds a `GCEventInteraction` to the window while a controller is connected, so that UIKit does not act on the controller too. While a view controller other than the game's own pages is presented, such as a share sheet, a file picker or the system browser, the controller is held back.
- **Back-grip key bridge (Avalonia)** is an auxiliary backend. Steam's virtual pad has no paddle buttons, so GnollHack's layout sends the grips as the keys F2, F3, F4 and F5, and the bridge turns those back into grip presses (WA-STEAM-0001). It runs by default only on a Steam Deck started from Steam. Paddles on other controllers, such as the Xbox Elite controllers, are not read.

The buttons are positional, not printed labels: A is the south button, B the east, X the west and Y the north. The on-screen hints draw the labels of the controller in use, such as Cross and Circle on PlayStation or B and A on Nintendo.

Several controllers can be connected at once, but they do not play separately. The last one with a button press or a clear stick or trigger push becomes the active one. Stick drift does not count.

Rumble, gyro and motion controls are not used. Controller touchpads are not read, and neither are the Guide and Steam buttons.

## 🚦 The Service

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

## 👁️ Controller Mode

The service tracks whether the last input came from the controller, and pages use this to show or hide the controller's interface. The game never takes input away from the other devices.

On pages and in dialogs, the press that enters controller mode only reveals the focus and the hints, so it cannot activate something the player did not see. On the map, in radial menus, targeting prompts and replays, and on pages that use the keyboard adapter, the first press already acts, and so do the sticks. While editing a web page's text field, A, B, L1/R1 and L2/R2 act too.

Touch, moving the mouse, a key or disconnecting the controller leaves controller mode, and a controller press returns to it. There are four exceptions:

- A tap or click on a visible button drawn on the map: the buttons below the orbs, the context buttons, the orbs, the status bar and the pets work, and controller mode stays. A tap that just misses a group of buttons does nothing and keeps it too.
- In Gaming Mode, the Steam Deck reports a tap as a mouse move followed by a press, so a pointer move leaves controller mode only when no press follows it within a tenth of a second.
- Typing on Steam's, Android's or the iOS keyboard keeps controller mode.
- On Avalonia, the first pointer move after the pointer re-enters the window does not end it, as happens when Steam's overlay goes away.

## 🌐 Web Pages

The wiki, the Overseer and other web pages are real web pages, so the focus ring has to be drawn inside them. The script `gamepad_web.js` is injected into each document, and it collects the geometry of the links and controls, draws the ring, scrolls and activates controls. On an ordinary page, the C# side picks the target from that geometry. A page that marks its zones with `data-gnh-pad-zone` attributes gets zone navigation instead, with the script moving the ring, and this is how the Overseer gets its zones. A profile (`GHWebGamepadProfile`) sets a page's hint labels and page-specific actions; only the Overseer has its own.

The script is evaluated directly through the web view, not through .NET MAUI's wrapper, because a page with a strict Content Security Policy refuses the wrapper's `eval`. Under Chromium on Linux, `CefBrowser.GoBack` does nothing after a link followed by a script, so the game uses `history.back()` (WA-CEF-0004). On WinUI 3, a page's file input is intercepted through the DevTools protocol while the controller is active, since WebView2 has no public way to replace its file dialog (WA-WINUI-0009).

On Android, only the game menu's Wiki and the Overseer open in the in-app browser, and every other web link opens the system browser, without the focus ring. On iOS, the Overseer uses the in-app browser, and the game menu's Wiki does so only while Use Controller is on and a controller has been seen in the session. Otherwise the Wiki, like every other web link, opens the system browser, which holds the controller back while it is up.

## 📁 File Dialogs

An in-page dialog replaces the system's file dialog: always in Gaming Mode, and on Windows, Linux and macOS while the controller is the active input. It deliberately does less than the system's:

- It reads only from named places: Pictures, Documents and Downloads, plus GnollHack Exports when importing. On Linux it also lists removable media and, on a Steam launch, GnollHack Screenshots.
- It saves only to a `GnollHack` folder under Documents or Downloads, or on Linux on removable media, and never overwrites a file. A second copy gets a new name.
- It cannot change a file. Anything else is done in Desktop Mode or with the mouse.

On the unreleased Avalonia Windows build, A on the Overseer's `+` opens Windows' own dialog, which a controller cannot use. Android and iOS have no in-page dialog and always open the system's.

## 🚂 Steam Input

GnollHack does not use the **Steam Input API**. It reads the virtual pad, so it has no in-game action sets.

- **Without a gamepad layout there is no virtual pad**. Steam's default for a game with no declared controller support sends only keyboard and mouse, which makes the controller appear dead.
- **A player's earlier layout choice is kept**. Publishing a new default does not reach a player who already selected another layout.
- **The Windows Steam depot has no layout**, and how XInput behaves under Steam Input on Windows has not been tested.

GnollHack's layout, "GnollHack (Steam Deck)", is Steam's **Gamepad with Mouse Trackpad** template with the right trackpad's click as the left mouse button instead of R3, the left trackpad's click as L3, the back grips bound to F2-F5 and gyro off. It ships with the game as an Action Manifest in the Linux Steam depot, in `steam_input/`, so no Steam account is attached to it and it is versioned with the code. The source files are in `win/win32/xpl/GnollHackM/Platforms/Linux/Packaging/steam/input/`.

## 🚧 Limits

What a player cannot do with a controller is listed in [[Limitations|/Gamepad Support#limitations]]. These are the gaps that only show in the code:

- **The tombstone, the editor and the performance suite** keep the keyboard adapter. Either A or B dismisses the tombstone. The editor and the performance suite are developer pages: B closes them, and nothing else works.
- **The number pad** and other waits for an unknown key take only B, which cancels them.
- **Xamarin.Forms and the other legacy clients** are not supported.

## 🔍 Diagnostics

Every build writes lines that start with `GAMEPAD`. Where they go depends on the platform:

| Platform | Where the `GAMEPAD` lines go |
|:---------|:-----------------------------|
| **Linux** | Standard error, at startup and on every hot-plug, naming each device and why it was accepted or skipped. They also reach the game's log when its debug logging is on. `GNOLLHACK_GAMEPAD_LOG=raw` additionally logs every input event |
| **macOS** | A `GAMEPAD gc` line for each controller that connects, disconnects or is skipped. Started outside Terminal, these go to `~/Library/Logs/GnollHack/GnollHack.log` |
| **Android** | The `GAMEPAD android` lines go to logcat, and with debug logging on also to the app log |
| **iOS** | The `GAMEPAD ios` lines go to standard error, which the debugger's output shows, and with debug logging on also to the app log, which About, View App Log shows on the device |
| **Windows** | Only failures and `GAMEPAD inactive` are logged |

Every build writes `GAMEPAD inactive: <cause>` when controller mode ends, to standard error and as a Sentry breadcrumb. On Android, this filters the lines out of logcat:

```powershell
adb logcat -d | Select-String 'GAMEPAD'
```

What to look for when a controller does nothing:

- **Desktop Linux**: `open=EACCES` on the `GAMEPAD dev` lines means that the user has no access to the device.
- **macOS**: A `GAMEPAD gc skip` line names a controller without an extended gamepad profile.
- **Android**: A `GAMEPAD android` line with `skip` names a device that was not taken as a controller.
- **iOS**: A `GAMEPAD ios skip` line names a controller without an extended gamepad profile.
- **Controller mode ends unexpectedly**: The `GAMEPAD inactive: <cause>` line names the key, pointer, touch or setting that ended it.

## 🧪 Testing

A change to what a controller does or shows is not considered verified until it has been tested on a real device:

- **Shared controller code** is tested on the Steam Deck in Gaming Mode.
- **Code specific to one platform** is tested on that platform. Android and iOS code is tested on a phone or tablet with a real controller.
- **Before a release**, the Windows WinUI 3 build gets a short smoke test on an Xbox controller.

The Avalonia Windows build is a backup for an unavailable Deck, but it cannot speak for evdev, Steam Input, the grips, Steam's keyboard or Gaming Mode.

Unit tests in `win/win32/xpl/GnollHackTests/` cover the decoding and logic: the evdev protocol, decoder and device filter (with the capability data of Steam's virtual pad, measured on a Deck, and raw dumps as fixtures), the Android key and axis mapping and controller state, the Apple glyph mapping, press tracking, routing, controller selection, stick math, button labels, the key bridge, radial geometry and selection, web navigation, and file dialogs. They do not replace a device.

Setting up a Deck for testing is explained in [[/Development/Testing Avalonia Linux Version on Steam Deck]].

## ⚠️ Workarounds

The defects in .NET MAUI, Steam, CEF and WinUI that this design works around are recorded, with their symptoms, causes and removal conditions, in the GnollHack repository's workaround register, in `DEVEL/workarounds/`. The register is kept current as workarounds are added and removed; the `WA-` numbers on this page refer to its entries.

## 📁 Files

Most of the code is in `win/win32/xpl/GnollHackX/GnollHackX/Gamepad/`. The Windows XInput backend is `GnollHackM/GHXInputGamepadBackend.cs`. The evdev backend is in `GnollHackM/Platforms/Linux/` and the GameController backend in `GnollHackM/Platforms/MacOS/`, and the platform glue is in `GnollHackM/Platforms/Avalonia/` and `GnollHackM/Platforms/Windows/`. The Android and iOS backends, with their glue, keyboards and web script hosts, are in `GnollHackM/Platforms/Android/` and `GnollHackM/Platforms/iOS/`.

## 📖 Learn More

- [[/Gamepad Support]]
- [[/Development/Testing Avalonia Linux Version on Steam Deck]]
- [[/Development/Design Details of Avalonia Port]]

## 🔗 External Links

- [Gamepad controls reference (gamepad_controls.md)](https://github.com/hyvanmielenpelit/GnollHack/blob/master/DEVEL/gamepad_controls.md)
- [GnollHack workaround register](https://github.com/hyvanmielenpelit/GnollHack/tree/master/DEVEL/workarounds)

## 📅 Validity

As of the development code on `master`, December 25, 2026.
