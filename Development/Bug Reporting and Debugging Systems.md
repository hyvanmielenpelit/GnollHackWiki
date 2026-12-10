> 👉 **GnollHack finds its bugs through several systems at once: the game engine records what it was doing, Sentry collects crashes and errors from every client and server, the Gnoll Overseer reports gaps and tool faults it runs into, and players report what they see. A fix starts from the evidence these systems collect and ends with a check that the problem does not come back.**

## 🗺️ The Cycle

Every bug goes through the same five steps, whichever system catches it:

1. **Record:** While the game runs, the engine and the client keep a record of what just happened: the last code paths the engine passed, the state of the game, and the player's last actions.
2. **Report:** When something goes wrong, the record is sent with the error, to Sentry or to the Overseer's feedback store.
3. **Diagnose:** A developer, usually with a coding agent, reads the report against the source code of the build that sent it.
4. **Fix:** The fix is planned, approved, made, and tested. A defect in a framework gets a workaround and an upstream report.
5. **Watch:** After the release, the same report channel shows whether the problem is gone.

| System | What It Catches | Where It Lands |
|:-------|:----------------|:---------------|
| **Debug buffers and game state** | The engine's last 40 code paths and its state at an error | Attached to every Sentry event from the engine |
| **Engine error reports** | Inconsistencies the engine detects itself, from survivable to fatal | Sentry, as events named after the kind of error |
| **Sentry .NET** | .NET exceptions, crashes, hangs, memory and display problems in the clients | Sentry, project `gnollhack` |
| **sentry-native** | Native crashes on the desktop clients | Sentry, sent at the next start |
| **App log and panic log** | The client's own log, and the engine's error log | Files on the device, viewable and shareable from **About** |
| **The Overseer's feedback tool** | Facts missing from the wiki, faulty tools, and the AI's own mistakes | **Admin → Feedback** in Overseer |
| **Overseer and website Sentry** | Bugs in the server software | Sentry, projects of their own |
| **Players** | Anything they notice | The GnollHack Discord server |

## 🧠 What the Game Engine Records

### 📝 Debug Buffers

The engine keeps a ring of the 40 most recent debug prints. Several hundred calls across the engine add a short line to it as the game passes them, such as the name of the function and the item or monster involved, or a bare `Line 1005 in shk.c` position marker. When the ring is full, a new line overwrites the oldest one.

- **Repeats are collapsed.** Identical lines in a row take one slot, with a count such as ` (x12)`. A loop that prints the same text costs one slot; a loop whose text varies flushes the ring.
- **Newest first.** In a report, entry `1` is the last print before the error, so the list is read backward to follow events in order.
- **Tied to the build.** A `Line N in file.c` marker means that line in the source the build was made from, not in today's code.

The ring is cheap enough to run in every release build. When a crash leaves too little evidence, the usual next step is to add a few prints in the suspected area and wait for the next report.

### 🎲 Game State

With each report, the engine writes its state as one line of `key:value` pairs. During a game it holds the hero's position, the dungeon and level, the turn count, the role and race, the game mode and difficulty, conditions such as hallucination, blindness and polymorph, the shop and the steed, and a set of flags that tell what the engine was doing: generating a level, processing bones, saving, restoring, writing a checkpoint, ending the game, or already handling an earlier error. Outside a game, only the flags are written.

The flags narrow most investigations to one part of the engine at once: a crash with the level generation flag set is a level generation bug until proven otherwise. A report from a wizard-mode game, or from a save that crash recovery has already rebuilt, is also visible here.

### ⚠️ Errors the Engine Reports Itself

The engine checks its own data, and reports what should not happen. Each kind becomes its own type of Sentry event, carrying the debug buffers and the game state of that moment:

| Kind | What the Player Sees | Sentry Event |
|:-----|:---------------------|:-------------|
| **Impossible** | An error message ("Program in disorder!"), and the game goes on | `Impossible` |
| **Silent impossible** | Nothing | `Silent Impossible` |
| **Nonfatal error** | An error notice, and the game goes on | `Error` |
| **Silent error** | Nothing | `Silent Error` |
| **Fatal error** | A notice, then the game ends without being treated as a bug in GnollHack | `Fatal Error` |
| **Panic** | The game stops; the client offers to send a crash report | `Panic` |

The message of such an event usually names the problem directly, such as an item missing from a shop bill, so searching the source for its text finds the check that failed. All of them except silent impossibles are also written to the panic log on the device.

### 📸 Crash Context Snapshots

A native crash never runs the code that attaches the debug buffers. To cover it, the engine also copies the buffers and the game state into Sentry's scope at fixed points: when a game starts or is restored, on every level change, and at the command prompt once 50 turns have passed since the last copy. Every later event, including native crashes, .NET exceptions and hangs, carries the latest copy, stamped in the `Crash Context Snapshot` extra with its sequence number and time. The copy is cleared when a game ends.

The stamp matters: a snapshot can be minutes older than the crash, and the time between the two goes into every diagnosis.

## 🐞 Sentry in the Clients

### 📱 What Every Client Sends

All modern clients, on Android, iOS, Windows, Linux, macOS and the Steam Deck, report to one Sentry project. The WinUI 3, Android and iOS versions use Sentry's .NET MAUI integration, and the Avalonia builds use the core Sentry .NET package. Besides the engine's own reports, an event carries:

- **Breadcrumbs** of the last actions, in four categories of GnollHack's own: app life cycle and memory warnings, commands sent to the engine, the engine's requests to the user interface (windows, questions, menus, text entry), and button presses.
- **Device and memory figures:** free disk space, used and total memory, and on Windows a full process memory record: handles, committed memory, GPU memory budgets, window and display state, and how these have grown since the start. On Windows, a separate `Handle growth warning` event is also sent once per run when handles or committed memory grow past a threshold, so that a leak shows up before it crashes the game.
- **Graphics context:** the map's GPU cache setting and limit, and the largest texture the GPU accepts.
- **Platform tags,** such as the Linux package type and session type, or Smart App Control's state on Windows.

Heavy diagnostics, such as the memory records, run only where a pause is not noticed: on a level change, when the game menu closes, at the end of a game, and when the app goes to the background.

### 🖥️ Native Crashes on the Desktop

On Android and iOS, the Sentry package brings its own native crash handling. On the desktop clients it does not, so GnollHack starts **sentry-native** itself, beside Sentry .NET, with crash reporting libraries of its own:

| Client | Library |
|:-------|:--------|
| **Windows (WinUI 3 and Avalonia)** | `gnhsentry.dll`: the Sentry package's sentry-native, linked with a small crash shim of GnollHack's |
| **Linux** | `libsentry.so`, built from sentry-native's source without a network transport |
| **macOS** | `libgnhsentry.dylib`, the Sentry package's sentry-native in a universal library |

A native crash is written to disk inside the crashing process and sent at the **next start** with a network connection, from an outbox of its own. It carries the same crash context as a .NET event, because GnollHack copies Sentry .NET's tags, extras and breadcrumbs into sentry-native as they change. A build-time check makes sure all three libraries come from the same sentry-native version as the Sentry package in use. The design, and why each part is built the way it is, are on [[/Development/Design Details of Native Crash Reporting]].

### 🔣 Debug Symbols

Release builds ship without the symbols that name the engine's functions. A Release publish uploads them to Sentry, so that a stack trace from a player's device shows function names, files and lines. A computer that makes release builds needs [[/Development/Set Up Sentry Symbol Upload]] once.

## 📂 On the Device

Not every problem reaches Sentry, and some need files that Sentry does not carry. The **About** page of the modern clients has:

- **View App Log:** The client's own log, `log/ghlog.txt` in the game's data folder. It is written only when **Debug Logging** is on (with [[/Developer Mode]] on in release builds), and **Low-Level Logging** adds much more detail. The log keeps its newest half once it grows past 4 MB. The page has a Share button.
- **View Panic Log:** The engine's `paniclog`, one line per impossible, error and panic, with the version, date, and game mode.
- **Crash Report:** Packs the game's data folder, with the saved games, dumplogs, snapshots and logs but without replays, into an archive, and opens the system's share sheet so that the player can send it. The same offer appears after a panic and when the client finds that a game crashed in its previous run.

With [[/Developer Mode]] on, the in-game **Developer** menu adds tools that save evidence of their own: **Export Messages**, **Dump Frame Log** and **Analyze Hitches** for stutter, **Test Performance** for a repeatable performance report, and **Export AI Snapshot**, the same game snapshot the Overseer receives. The **Frame Time Profiler**, **Show FPS** and **Show Memory** settings measure the client while it runs.

For testing the reporting itself, [[/Wizard Mode]] has two commands: `#panic` raises a panic, and `#crashtest` crashes the game on purpose, so that a native crash report can be checked end to end. How to test the reports is in [[Test Crash Reporting|/Development/Build Instructions for Native Crash Reporting#9-test-crash-reporting]].

## 🐺 The Gnoll Overseer

The [[Gnoll Overseer|/Guides/Introduction to Gnoll Overseer]] takes part in two ways.

### 🔧 Helping Players with Technical Problems

With **Client Data Access** on, the Overseer can ask the client for its app log, panic log, save file information and performance reports. A player who opens it from the About menu can ask about a crash or a broken save, and the Overseer reads the same files a developer would.

### 📮 The Feedback Tool

The Overseer, and the AI models tested in GnollBench when a run offers it, have a tool for sending a short report to the developers when something went wrong in a conversation in a way the developers can fix. There are three kinds:

| Category | When the AI Files It |
|:---------|:---------------------|
| **Missing information** | It searched the wiki, the knowledge base or the game's source for a fact that should be there, and did not find it |
| **Tool problem** | A tool returned an error, malformed output, or a result that contradicts its own description |
| **Own mistake** | Something it told the player earlier was wrong, noticed through the player's correction, a tool result or its own review |

A report never changes the answer: the AI corrects itself first and goes on with the player's question. It can name what it searched for, where it expected to find it, which tools were involved, and what it thinks the cause was. That cause is a guess written afterward, and it is treated as one.

Reports are grouped into **issues** like errors in Sentry. Each report is an occurrence of an issue, and reports with the same category and the same subject, after normalizing, belong to the same issue; for a tool problem, the tool must be the same too. An issue is **New** until an administrator marks it **Acknowledged**, **Resolved** or **Dismissed**. A resolved issue that is reported again becomes **Regressed** by itself, so a fix that did not hold is noticed without anyone looking for it.

Administrators turn the tool on and off for the chat on **Admin → Feedback**, and each player can withhold it under **Settings → AI Permissions → Feedback to developers** on the Overseer site. The chat removes credentials, card numbers, e-mail addresses and phone numbers from a report before it is stored, and an exported report holds no user names or conversation identifiers.

The work on an issue goes like this:

1. An administrator selects issues on **Admin → Feedback** and exports them as a YAML file.
2. A coding agent works through the file. Everything the AI wrote in a report is treated as untrusted text: every claim is checked against the game's source, the wiki and the tools before anything is changed, and an "own mistake" is checked too, because a retraction can itself be the mistake.
3. Each issue goes where its fix belongs: a missing or wrong fact to the wiki, an Overseer topic to the knowledge base, a tool defect to an Overseer release with a test, a game defect to a GnollHack release, and an index or configuration problem to the server.
4. The agent writes a resolution message for each issue: what changed, where, how it was verified, and when it goes live. The administrator pastes it into the issue, or imports a file of them for several issues at once.

Many of the reports point at the wiki. A wiki change that comes from a report is first checked against the game's source, and only then made.

### 📊 GnollBench

GnollBench, the Overseer's AI benchmark, runs the production chat against sets of graded questions. Besides comparing AI models, it is a test of the chat itself: every tool call, its arguments and its result are stored, so a tool that returns nothing, the wrong data, or an error shows up as a pattern across a run. Findings are sorted into faults of the benchmark, of the question set, of the chat, and of the data the tools read, and only the chat's faults lead to changes in the chat.

## 🌐 Server Software

The Overseer and the GnollHack Account website report to Sentry as well, each in a project of its own:

- **Overseer** reports its server code and its Angular client, which sends its events through the Overseer server rather than straight to Sentry. Source maps are uploaded so that the client's errors show the original code. Sentry is kept for real bugs: AI provider outages, rate limits and dropped connections are handled in the code and are filtered out, as are errors from requests that are not signed in. Login data, cookies, keys and user details are removed from the server's events before they are sent.
- **The website** reports server errors only: unhandled exceptions, and the failures of the game's API for top scores, bones files, replays and saved game tracking.

## 💬 Players

Players report bugs on the [GnollHack Discord server](https://discord.gg/cQuExnzUQy), where they can also share snapshots and dumplogs in **#snapshots**. A crash report from the About page can be sent the same way. The GnollHack repository on GitHub has issues turned off.

## 🔍 From Report to Diagnosis

Sentry issues are analyzed with coding agents connected to Sentry through its MCP server. The method is written down as a skill in the GnollHack repository, and its main rule is that a wrong diagnosis is worse than none.

1. **Fetch everything.** The issue, its breadcrumbs, and every event, not only the latest. Events from one player within a minute are one incident; the same crash from many players and platforms points at shared code.
2. **Find the build.** The release name ends in the build number, which brackets the source between two version commits. Stack frames and `Line N` markers are read there, not in today's code.
3. **Check how fresh the context is.** Engine error events carry their own debug buffers and game state. Native crashes and .NET exceptions carry the last snapshot, whose age is in its stamp.
4. **Read the evidence together.** The debug buffers in order, the game state flags, the breadcrumbs, and the stack trace. The function that crashed is often a victim of state that went wrong earlier, and the last breadcrumb is often not the cause.
5. **Check the workaround register.** When the trail leads into a framework, the register in `DEVEL/workarounds/` may already describe the defect, or a known issue may already be waiting for the framework's fix.
6. **Rate the confidence.** High, medium, low or insufficient. Below medium, the report says that the cause cannot be found from the data, and recommends debug prints to add, or a way to reproduce the problem in [[/Wizard Mode]], instead of a fix.

The report keeps players anonymous: no character names, user identifiers or text the player typed.

## 🛠️ From Diagnosis to Fix

- **Plan first.** A fix that touches more than one file is written as a plan, approved by a person, and only then made. A fix that comes from a Sentry report of the Overseer is always planned first.
- **Framework bugs.** When the cause is in .NET MAUI, SkiaSharp, the .NET runtime, WinUI, Avalonia, CEF, FMOD, Sentry or the operating system, the framework's source is read at the version GnollHack ships. The fix in GnollHack is a workaround, recorded in the [workaround register](https://github.com/hyvanmielenpelit/GnollHack/blob/master/DEVEL/workarounds/README.md) with an ID that the code carries as a tag, and a check keeps the two in step. The defect is reported upstream with a small project that reproduces it. A defect GnollHack cannot work around is recorded as a known issue, linked to its Sentry issue.
- **Tests on real devices.** What a person still has to check, such as a test on a phone or a Steam Deck, goes into a developer runbook beside the plan.
- **Watch after the release.** The runbook also lists the Sentry issues to watch once the fix is out. An issue that comes back in Sentry, or a feedback issue that becomes Regressed, reopens the cycle.

## 💡 Summary

The engine keeps a short memory of what it did and writes down its state whenever something goes wrong. Sentry carries that memory, with the client's own breadcrumbs and memory figures, from every platform, and GnollHack's own sentry-native libraries extend it to native crashes on the desktop. The Overseer reports the gaps and faults it meets in the wiki, its tools and its own answers, and these are triaged like crashes. A fix is made against the build that failed, recorded if it works around someone else's bug, and confirmed by watching the same channel after the release.

## 📖 Learn More

- [[/Development/Design Details of Native Crash Reporting]]
- [[/Development/Build Instructions for Native Crash Reporting]]
- [[/Development/Testing and Debugging]]
- [[/Troubleshooting]]
- [[/Guides/Technological Overview of Gnoll Overseer]]

## 🔗 External Links

- [GnollHack workaround register](https://github.com/hyvanmielenpelit/GnollHack/blob/master/DEVEL/workarounds/README.md)
- [GnollHack Discord server](https://discord.gg/cQuExnzUQy)
- [Sentry](https://sentry.io/)

## 📅 Validity

As of version 3.51 and Overseer 1.4.10.
