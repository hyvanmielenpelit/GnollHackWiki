![Engineering Achievements](/uploads/Technological%20Features/engineering-achievements-q85.webp)

> 👉 **GnollHack is an open-source game that runs NetHack's C game engine inside a .NET MAUI app, built for Android, iOS, Linux, macOS, and Windows from one codebase.**

## 🏆 Engineering Highlights

- **NetHack's C code in a .NET app:** The game logic is [NetHack](https://www.nethack.org/)'s decades-old C code, extended for GnollHack, built as a native library and called from [C#](https://dotnet.microsoft.com/en-us/languages/csharp). The rules were carried over, not rewritten.
- **.NET MAUI as a game engine:** [.NET MAUI](https://github.com/dotnet/maui) is usually used for business apps. GnollHack uses it to run an interactive 2D game.
- **One codebase for five platforms:** The same [.NET](https://dotnet.microsoft.com/) code and native bridge build the Android, iOS, Linux, macOS, and Windows versions, so there is little platform-specific code to maintain.
- **Separate threads:** The C game loop runs on its own thread, apart from the threads that run the .NET MAUI UI and draw the [Skia](https://skia.org/) graphics, which keeps the frame rate up while the game works out a turn.
- **Native libraries:** [SkiaSharp](https://github.com/mono/SkiaSharp) draws the 2D graphics with GPU acceleration, [FMOD](https://www.fmod.com/) plays sound and music, and [Sentry](https://sentry.io/) reports crashes.
- **AI advisor and benchmark:** The optional [[Gnoll Overseer]], built into the game client, answers players' questions with frontier AI models, using the live game state, the game's C source code, and the GnollHack and NetHack wikis. [[GnollBench]] tests models from several AI providers, grades them on accuracy, speed, and cost, and penalizes dangerous mistakes.

## 💻 Technologies Behind GnollHack

### UI Framework: .NET MAUI

_(Originally Xamarin.Forms)_

GnollHack is one of very few games made with [.NET MAUI](https://github.com/dotnet/maui), which is mainly a framework for cross-platform apps; GnollHack uses it to build a full 2D game. .NET MAUI runs GnollHack on Android, iOS, and Windows. On Linux and macOS, the same .NET MAUI app runs on [Avalonia UI](https://avaloniaui.net/).

Its ready-made controls, such as text entries, multiline text boxes, in-game web views, and layouts that size themselves to their content, make a complex UI quick to build.

GnollHack runs on .NET 11. On Android and iOS, it uses the CoreCLR runtime instead of Mono, and release builds are precompiled with ReadyToRun, so less code is compiled while the game runs.

### Graphics Drawing Engine: SkiaSharp

GnollHack draws its graphics with [SkiaSharp](https://github.com/mono/SkiaSharp), which is built on Google's [Skia](https://skia.org/) graphics engine and is fast and easy on the battery. SkiaSharp draws bitmaps, shapes, and text on a canvas, optionally with GPU acceleration.

The GPU backend depends on the platform:

- **Android:** OpenGL ES.
- **iOS:** OpenGL ES by default, with Metal as an option.
- **macOS:** Metal.
- **Windows:** Direct3D through ANGLE. On a computer with more than one graphics card, the game picks one automatically.
- **Linux and the Steam Deck:** OpenGL.

### Sound Middleware: FMOD

GnollHack plays its sound and music with [FMOD](https://www.fmod.com/), a commercial cross-platform audio library, on all platforms.

### Native C Code Integration

The game logic is a native C library based on [NetHack](https://www.nethack.org/)'s source code. The same C code is compiled into a native library for every supported platform.

### Multi-Threaded

GnollHack runs on two or three threads, depending on the operating system, not counting FMOD's own threads. The game runs on its own thread, and the graphics are drawn on the UI thread, or on a separate GL thread on Android. That keeps the game fast, but it means the code needs several thread-safety measures.

### Game Controllers

Game controllers work on every platform, with radial action menus. Each platform reads the controller with its own interface: XInput on Windows, evdev on Linux, Steam Input on the Steam Deck, Apple's GameController framework on macOS and iOS, and Android's own input events on Android. See [[/Development/Design Details of Gamepad Support]].

### Crash Reporting: Sentry

[Sentry](https://sentry.io/) reports crashes and errors from the game client. On Windows, Linux, and macOS, it also catches crashes inside the native C game engine. See [[/Development/Design Details of Native Crash Reporting]].

### Agentic AI & Benchmarking: Gnoll Overseer and GnollBench

The [[Gnoll Overseer]] is an optional full-stack AI advisor built on ASP.NET Core (Web API + SignalR) and Angular. Its tools work on live game snapshots sent by the client, an in-memory C lexer and source index for both GnollHack and NetHack, the exact monster, item, and artifact definitions, and Lucene.NET indexes of the wikis. Spoiler guardrails are configurable, and a chat can be Confidential, encrypted with a key of its own, or Incognito, kept only in memory, as described in [[/Guides/Chat Confidentiality Modes in Gnoll Overseer]]. See [[/Guides/Technological Overview of Gnoll Overseer]].

Because one wrong answer can end a permadeath game, [[GnollBench]] tests candidate models with the same prompt and tools the live Overseer uses. A panel of two AI graders from two different providers scores the answers, an optional claim verifier checks disputed claims against the source code and the wikis, and strict comparability rules apply to intelligence, latency, and cost. See [[/Guides/Technological Overview of GnollBench]].

## 📖 Learn More

- [[How GnollHack is Engineered]] — How the engine, the client, the servers, and the tools fit together, for beginning developers.
- [[/Guides/GnollHack, Gnoll Overseer, and GnollBench for Software Engineers]] — A technical overview of how GnollHack, the Gnoll Overseer, and GnollBench are built and tested.
- [[/Guides/Technological Overview of Gnoll Overseer]] — Architecture and tools of the Gnoll Overseer service.
- [[/Guides/Technological Overview of GnollBench]] — Scoring model, grading panel, and statistics of GnollBench.
- [[/Development/Avalonia Port]] — How the modern .NET MAUI client runs on Linux, the Steam Deck, and macOS via Avalonia UI.

## 📅 Validity

As of version 3.47.
