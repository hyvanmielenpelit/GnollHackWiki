## Download Visual Studio 2022 Community

- [Download Visual Studio 2022](https://learn.microsoft.com/en-us/visualstudio/releases/2022/release-history). Visual Studio 2026 has no Xamarin, so it cannot build the legacy mobile versions.
- These installation instructions pertain to Visual Studio 2022 Community 17.3.2 and later

### Last Known Working Version

If you run into problems building GnollHack, it might be that there's some problem with the Visual Studio version you are using. The last known working version ***(this info might be old)*** is **Visual Studio 2022 Community 17.11.1**. You can install it from [here](https://learn.microsoft.com/en-us/visualstudio/releases/2022/release-history). You need to download the Enterprise version installer, close the first window, and then select Visual Studio Community.

You can also install this version side-by-side with your normal Visual Studio installation in the case you need the latest version of Visual Studio for some other tasks. The instructions for side-by-side installation can be found [here](https://learn.microsoft.com/en-us/visualstudio/install/install-visual-studio-versions-side-by-side?view=vs-2022).

## Workloads

Install the following workloads:

1. Desktop development with C++
2. .NET Multi-platform App UI Development
3. .NET desktop development
4. Universal Windows Platform development
5. Mobile development with C++
6. Linux and embedded development with C++

### Optional Workload Components

Click on **Installation details → .NET Multi-platform App UI development** on the right hand side of the screen and make sure that **Optional → Xamarin** is checked.

![visual-studio-installation-for-mobile-development](/uploads/Development/Visual%20Studio%20Installation%20for%20Mobile%20Version%20Development/visual-studio-installation-for-mobile-development.webp)

## Individual components

Install the following individual components:

1. Windows 10 SDK 10.0.19041.0
2. Windows 11 SDK 10.0.22621
3. C++ iOS development tools *(under Development activities)*
4. MSVC v143 - VS 2022 C++ x64/x86 build tools
