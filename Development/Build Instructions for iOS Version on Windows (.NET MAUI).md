## Preparations

### Devices

You need the following devices to follow these instructions:
1. **Windows computer** — Windows 10 or later, 16 GB or 32 GB RAM, 512 GB or 1 TB SSD space.
2. **Mac computer** — macOS 26 (Tahoe) or later, M1 processor or better, 16 GB or more RAM, 512 GB or more SSD space.
3. **iPhone or iPad** — iOS 15.0 or later (as defined by `SupportedOSPlatformVersion` in `GnollHackM.csproj`), 3 GB or more RAM, 4 GB or more free storage space. (Note: iOS 14.0 was supported until 4.3.0 Build 7, but was updated to 15.0 thereafter due to App Store requirements).

### Build Native Library and Assets (GnollHack.sln)

### 📋 Prerequisites for Native Library Build

1. [[/Development/Install Windows Subsystem for Linux]] — WSL with SSH is needed because `dlbdroid` generates the `nhdat` game data archive inside WSL.
2. [[/Development/Set Up SSH Access to the Mac for Native Libraries]] — key-based SSH access to the Mac is needed for building the C++ static library (`libgnollhackios.a`), which the build compiles on the Mac with Xcode and copies back to Windows. No `vcremote` is needed on the Mac. How the build works, and its troubleshooting: [[/Development/Building iOS and macOS Native Libraries over SSH]].

1. Start the SSH service in WSL: `sudo service ssh start`
2. Ensure the Mac is awake and reachable over SSH (the C++ static library project `gnollhackios.vcxproj` copies the native C code to the Mac and compiles it there).
3. Connect to your Mac build host using the **Pair to Mac** wizard in Visual Studio (this is used by the .NET MAUI project `GnollHackM.csproj` for building and deploying the C# app).
4. Open the native solution `win\win32\vs\GnollHack.sln`.
5. Select the **iPhone** solution platform in the menu bar.
6. Rebuild the solution. Visual Studio compiles the C core on the Mac over SSH, copies the static library `libgnollhackios.a` back to Windows, and runs the XAML translation.

### Software Installation for .NET MAUI

1. On Windows, install the latest Visual Studio version with up-to-date support for .NET MAUI.
2. On Mac, install [Xcode](https://apps.apple.com/us/app/xcode/id497799835) 27.2 (as of .NET 11.0.1, SDK 11.0.101 — the required Xcode version depends on the .NET SDK version) from App Store or from [xcodereleases.com](https://xcodereleases.com/).
    - You can do this just by drag-and-dropping the downloaded Xcode from Downloads or where it is unpacked to Applications folder

When building the native iOS library from the GnollHack solution, the build process copies the tile sets and sound banks to the appropriate `GnollHackM` directories (see [[/Development/Install Tile Sets and FMOD Sound Banks]]). Also, you must copy the secrets file separately (see [[/Development/Install Secrets File]]).

### Provisioning

1. Create an Apple developer account if you don't already have one (already needed for the Xamarin iOS version) at [developer.apple.com](https://developer.apple.com/)
2. Create an App ID for GnollHack at [developer.apple.com](https://developer.apple.com/) if you do not have one, and enable the **Extended Virtual Addressing** capability for it. If you enable it later, generate your provisioning profiles again; with an older profile, the build stops with the error `MT7140`.
3. Create provisioning profiles for GnollHackM at [developer.apple.com](https://developer.apple.com/)
    - Development profile for debugging on your device
    - If need be, distribution profile for distribution on App Store
4. In Visual Studio 2026 > Tools > Options > .NET MAUI > Apple > Accounts, press Configure
    - In Visual Studio 2022, go to Tools > Options > Xamarin > Apple Accounts instead
    - Add your developer AppleID
    - Then select your team on the right-hand side box and press View Details
    - The dialog box should show all of your certificates and provisioning profiles
    - Click Download All Profiles. Visual Studio 2026 saves them in `%LOCALAPPDATA%\maui\iOS\Provisioning\Profiles`
5. Set the provisioning profile information in `GnollHackM.csproj` project file to your profiles
    - Open `GnollHackM.csproj` and update `<CodesignKey>` and `<CodesignProvision>` under the appropriate `<PropertyGroup>` for Debug and Release configurations with your Apple Developer Certificate name and Provisioning Profile name.
    - Debug configuration should use Development profile
    - Release configuration can use either Development profile (if you do not plan to distribute on App Store) or Distribution profile
6. On Mac, open Xcode and add your Apple developer account to Xcode 27.2 in Xcode > Settings > Accounts if it is not already there
    - Press the + in the left bottom corner of the dialog box
    - You can also download the manual profiles by clicking Download Manual Profiles and adding them then to Keychain Access, but this may not be necessary

## Starting Debugging or Creating Archive

1. [[/Development/Open GnollHackM Solution in Visual Studio]]. This is different from the normal GnollHack solution.
2. Select the right solution configuration in the menu bar:
    - **Debugging** — Select **Debug**.
    - **Archiving** — Select **Release**.

## Debugging

1. Attach your iOS device to your Mac using a USB cable.
2. Connect to Mac via Pair to Mac button in the toolbar
3. Select your device from the dropdown menu associated with the green **Start button** (it normally says something like Windows Machine), from under iOS Remote Devices
    - If your connected device does not show up there, then there is a problem with the Mac connection
4. Hit the green **Start button** to start debugging.

## 🛠️ CLI Build Command

```powershell
dotnet build win/win32/xpl/GnollHackM/GnollHackM.csproj -c Debug -f net11.0-ios
```

## Troubleshooting

If you run into trouble, you can try any of the following:

1. On Windows, delete `obj` and `bin` directories under `win\win32\xpl\GnollHackM`
2. On Windows, run `dotnet restore` command via Tools > Command Line > Developer PowerShell
3. On Windows, Visual Studio > Build > Clean Solution
4. On Windows, Visual Studio > Build > Rebuild Solution
5. On Mac, delete `Users/[username]/Library/Caches/maui/PairToMac/Builds` directory
6. On Mac, if the build tools are broken, then deleting some directories under `Users/[username]/Library/Caches/maui/PairToMac/SDKs` directory can help, too.
