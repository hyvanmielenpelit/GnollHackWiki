> 👉 **The modern Windows version of GnollHack is available on Steam and as an MSIX installer on GitHub, with keyboard, mouse, and XInput controller support.**

## ⬇️ Download Options

GnollHack's modern Windows version has two download options:

- **Steam** — Recommended download option.
- **MSIX installer** — An alternative installer on GitHub if the Steam version does not work for you.

### Steam

<a href="https://store.steampowered.com/app/3558190/GnollHack/?utm_source=wiki">![Available on Steam](/uploads/Download/steam-q90.webp)</a>

**Reverting to a Previous Version**

You cannot disable auto-update in Steam, but if your saved games become invalid after an update, you can revert to a compatible version of GnollHack:

1. [[Contact the GnollHack Dev Team|Contact Information]] and ask for the previous game version to be made available. They will give you a code.
2. Open GnollHack's **Properties** in Steam.
3. Go to the **Game Versions & Betas** tab.
4. Enter the code under **Private Versions** and click **Check Code**.
5. The requested game version becomes available to select.

### MSIX Installer

<a href="https://github.com/hyvanmielenpelit/GnollHack/releases">![Download on GitHub](/uploads/Download/github-download-q90.webp)</a>

- The MSIX package has the `.msix` extension.
- Install the game using these instructions: [[/Development/Installing MSIX Packages on Windows 10 and 11]] (requires administrator rights).
- The icon of GnollHack installed using the MSIX package has a blue background.
- The MSIX version does not have built-in auto-update. Update it manually by installing a newer version.

## 🖥️ Graphics and GPU

### Dedicated GPU Used by Default

If your computer has both an integrated and a dedicated GPU, GnollHack draws the game on the dedicated (high-performance) GPU by itself, as long as **GPU Acceleration** is on in GnollHack's settings, which it is by default. You do not need to change anything in Windows.

With **GPU Acceleration** off, GnollHack uses the GPU Windows chooses for it, usually the integrated one.

### Choosing the GPU in Windows

You can still choose the GPU for GnollHack in **Windows Settings → System → Display → Graphics**:

- **Power Saving** — GnollHack uses the integrated GPU, which saves battery.
- **High Performance** — GnollHack uses the dedicated GPU, even with **GPU Acceleration** off.

Select the app for your installation type and choose its **GPU Preference**:

- **Steam Version:** Add the desktop app `C:\Program Files (x86)\Steam\steamapps\common\GnollHack\GnollHackM.exe`.
- **MSIX Version:** Add **GnollHack (Microsoft Store App)**.

## ⚙️ Recommended Graphics Settings

- **GPU Acceleration:** On
- **Map FPS:** Default
- **Screen Resolution:** Recommended (Default) — _Maximum Resolution @ Maximum Refresh Rate_
- **Screen Scale:** Default
- **Platform Render Loop:** On

> ℹ️ **Note:** Screen resolution and refresh rate can only be adjusted in full-screen mode.

## 🎮 Game Controllers

You can play the modern Windows version with an Xbox controller or another XInput-compatible controller. Connect the controller and press any button, and the game switches to controller mode. The controls are the same as on the Steam Deck; see [[Steam Deck Controls]].

- Up to four controllers can be connected, and they can be plugged in while the game is running. The last controller you use is the active one.
- Only XInput controllers are supported. PlayStation and Nintendo controllers may work if Steam presents them as XInput controllers, but this has not been tested.
- There is no on-screen keyboard, so type text, such as a wish or a name, on a keyboard.

## 📖 More Information

- [[System Requirements for Modern Windows Port|/Development/System Requirements for Modern Windows Port (.NET MAUI ∕ WinUI 3)]]
- [[CPU and GPU Usage Modes in Modern Windows Port|/Development/CPU and GPU Usage Modes in Modern Windows Port (.NET MAUI ∕ WinUI 3)]]
- [[Known Issues in Modern Windows Port|Known Issues in Modern Windows Port (.NET MAUI ∕ WinUI 3)]]
- [[How Modern Windows Version Differs from Legacy Windows Version]]
- [[Hotkey Support in Modern Windows Port]]
