> 👉 **GnollHack for macOS is a native app for Macs with Apple Silicon, available on Steam and as a DMG download on GitHub.**

## ⬇️ Download Options

GnollHack's macOS version has two download options:

- **Steam** — Recommended download option. A native Mac app with full keyboard, mouse, and game controller support.
- **DMG** — The same native Mac app as a disk image available on GitHub that you can use without Steam.

The iOS version from the App Store is not available for Macs.

### Steam

<a href="https://store.steampowered.com/app/3558190/GnollHack/?utm_source=wiki">![Available on Steam](/uploads/Download/steam-q90.webp)</a>

The Steam version is a native Mac app, signed and notarized by Apple. It has the same desktop interface as the Linux and Windows versions; see [[Desktop Features]].

**Reverting to a Previous Version**

You cannot disable auto-update in Steam, but if your saved games become invalid after an update, you can revert to a compatible version of GnollHack:

1. [[Contact the GnollHack Dev Team|Contact Information]] and ask for the previous game version to be made available. They will give you a code.
2. Open GnollHack's **Properties** in Steam.
3. Go to the **Game Versions & Betas** tab.
4. Enter the code under **Private Versions** and click **Check Code**.
5. The requested game version becomes available to select.

### DMG

<a href="https://github.com/hyvanmielenpelit/GnollHack/releases">![Download on GitHub](/uploads/Download/github-download-q90.webp)</a>

- The disk image has the `.dmg` extension; the macOS download is the file ending in `macos-arm64.dmg`.
- It contains the same native Mac app as the Steam version, signed and notarized by Apple.
- To install, open the DMG and drag GnollHack to the Applications folder. The first time you start it, macOS asks whether to open an app downloaded from the Internet; click **Open**.
- The DMG version does not have built-in auto-update. Update it manually by downloading a newer DMG and replacing the app in the Applications folder.

## 📋 System Requirements

- A Mac with Apple Silicon (M1 or later). Intel Macs are not supported.
- macOS 15 (Sequoia) or later.
- In-game web pages, such as this wiki and the [[Gnoll Overseer]], use the WebKit engine built into macOS, so nothing else needs to be installed.

## 🖥️ Graphics

The native Mac app draws the game with **Metal**, Apple's current graphics interface. If the game window flickers, stays black, or shows graphical glitches, turn **Metal Rendering** off under System in [[Settings]] to draw with OpenGL instead. The change takes effect when you start GnollHack the next time.

## ⌨️ Keyboard

The **Option** key works as the **Alt** key of GnollHack's [[Keyboard Shortcuts]]. For example, `Option+P` is Pray (`Alt+p`).

If your keyboard layout types characters with the Option key, such as `@` on `Option+2` in the Finnish layout, turn on **Allow Option Keys** under System in [[Settings]]. Option and a key then types the character your layout puts there, and other Option combinations remain Alt commands. Text fields always accept the characters that Option types.

`Cmd+Q` and `Cmd+W` close the game the same way as the game's own exit. Quitting from the Dock, or logging out of macOS, saves the game without asking.

## 🎮 Game Controllers

You can play both the Steam version and the DMG version with a game controller. The controls are the same as on the Steam Deck; see [[Steam Deck Controls]].

- Xbox controllers and PlayStation DualShock 4 and DualSense controllers are supported, as are other controllers that macOS supports as gamepads.
- Pair a wireless controller in **System Settings → Bluetooth**, or connect it with a USB cable. The controller can be switched on before or during the game.
- Nintendo controllers have not been tested. Their face buttons may work by label rather than by position.
- The paddles of Xbox Elite controllers are not read, and the Home button keeps its usual macOS action.
- There is no on-screen keyboard, so type text, such as a wish or a name, on a keyboard.

## 💾 Files and Logs

- **Saved games and settings:** `~/Library/Application Support/GnollHack`
- **Log file:** `~/Library/Logs/GnollHack/GnollHack.log`, and the previous run's log in `GnollHack.previous.log` in the same folder.

If you [[contact the GnollHack Dev Team|Contact Information]] about a problem, attaching the log file helps.
