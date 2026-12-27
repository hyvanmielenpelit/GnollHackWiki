> 👉 **Streaming and recording GnollHack on a computer, a Steam Deck, a phone, or a tablet: The settings to use, the music credit to give, and the one song to leave out.**

## ℹ️ Introduction

You may stream and record GnollHack with its music and voices on, and earn money from your streams and videos, without asking for permission. The [[Streaming and Video License]] has the terms.

Take care of these before you go live or publish a video:

- [[Credit Eric Matyas|#crediting-eric-matyas]] in the stream or video, or set **Music** and **Ambient** to **0**. His music plays from the main menu on, and his license requires the credit.
- [[Never ask the Elven Bard to sing|#avoiding-the-elven-bard-s-song]]. Her song is the one piece of the game that is not licensed for streams or videos.
- Keep the dialogs that show a webhook link or a cloud storage string closed, because they show the value in plain text. See [[Keeping Private Information Off Screen|#keeping-private-information-off-screen]].

The setup that suits most people is [OBS Studio](https://obsproject.com/download) on a computer, at the screen's own resolution up to 1920×1080, and at 30 FPS. GnollHack is a turn-based roguelike with small map text, status bars, and detailed hand-drawn tiles, and most turns have little constant motion. Because viewers read item names, stats, and combat messages on screen, a sharp resolution and a steady bit rate matter more than a high frame rate.

On a computer or a [[Steam Deck]], continue with [[Desktop Streaming and Recording|#desktop-streaming-and-recording]]. On a phone or a tablet, continue with [[Mobile Streaming and Recording|#mobile-streaming-and-recording]].

## 📜 Permission, Monetization, and Artwork

You may stream and record GnollHack with its graphics, sound effects, voice-overs, and licensed music on, and you may earn money from your streams and videos through ads, subscriptions, paid memberships, donations, tips, and sponsorships. No registration, fee, or prior approval is needed. The [[Streaming and Video License]] sets out the full legal terms and lists every music track in its schedules.

| Content or Use | Covered? | Terms and Notes |
| :--- | :---: | :--- |
| **Live streams, VODs, clips, Shorts, and videos** | ✅ Yes | Permitted on Twitch, YouTube, and other platforms, including monetized channels. |
| **Game screenshots in thumbnails, overlays, and channel art** | ✅ Yes | Covered when promoting or identifying your GnollHack streams, videos, or channel. |
| **Official logos and key art** | ✅ Yes | Downloadable from the [[Press Kit]] under its usage terms. Do not recolor or distort the logos. |
| **Music by Avalkis (14 tracks)** | ✅ Yes | Licensed by Sound Mind Games as part of gameplay. A credit for Avalkis is welcome, not required. |
| **Sound effects** | ✅ Yes | From ZapSplat, whose license allows them as part of the game in videos and streams. Do not extract them from the game. |
| **Music by Eric Matyas (23 tracks, 22 active)** | ⚠️ Credit required | Licensed directly by Eric Matyas. You must credit him inside the stream or video whenever his music plays. |
| **The Elven Bard's song (*A Elbereth Gilthoniel*)** | ❌ No | Neither Yolanda Mott's recording nor J.R.R. Tolkien's on-screen words are licensed for streams or videos. |
| **Standalone music or asset uploads, Content ID claims, emotes, and merchandise** | ❌ No | Never upload soundtracks or game assets on their own, and never register game audio in a content identification system. |

## 🎵 Music Credits and the Elven Bard's Song

### Crediting Eric Matyas

23 music tracks in GnollHack are by Eric Matyas, published under his [Soundimage International Public License](https://soundimage.org/sample-page/). 22 of them play in the current version, starting on the main menu (*Tower Defense*) and character selection (*RPG Map Music*), while *Ye Olde Pub* is unused. Because his music plays as soon as the main menu opens, credit him in every stream and video that has the game's music on:

- **Live stream:** Show a music credit image from [[Stream Kit]] on screen during the stream (for example in a starting, break, or ending scene, long enough to read), or say "Music by Eric Matyas, www.soundimage.org" aloud during the stream. Showing the image on screen is the credit, so you do not need to say it aloud as well.
- **Recorded video or Short:** Put the credit inside the video itself, for example as an end card. A credit only in the video's description is not enough, because people often do not read the description. Each credit image in [[Stream Kit]] already names all 22 of his tracks that play in the game, in both landscape and portrait sizes, so one card covers any run. If you type your own credit instead, name the tracks of his that your video uses, because the game also plays music by other composers.

To check which tracks you have heard on this device, open **Vault** → **Sound Tracks** on the main screen, or see the full location table on [[Music]]. Note that **Vault** → **Sound Tracks** plays *RPG Map Music* (by Eric Matyas) as soon as you open it, and it omits two of his active tracks: *A Meadow of Mysteries*, which plays on the [[Gnoll Overseer]] page, and *Hazy Darkness*.

The 14 tracks by Avalkis (Jukka Eronen) were composed for GnollHack. A credit for them is welcome, though not required: "Music by Avalkis, composed for GnollHack".

### Streaming Without His Music

> 📢 **Important:** To stream or record without any of Eric Matyas's music, set **both** **Music** **and** **Ambient** to **0** in [[Settings]]. Voice-overs, combat effects, and interface sounds will still play, and no music credit is needed. Setting **Music** to **0** alone is not enough: One of his tracks, *Hazy Darkness*, plays through the **Ambient** slider in the [[/Dungeon/Valley of the Dead]], in [[graveyards|/Rooms/Graveyard]], and in [[deserted shops|/Rooms/Shops/Deserted shop]].

### Avoiding the Elven Bard's Song

> ⚠️ **Warning:** Never ask the Elven Bard Lindisse to sing a song while you stream or record. Her song, *A Elbereth Gilthoniel* (performed by Yolanda Mott, with words by J.R.R. Tolkien), is licensed for playing the game itself, not for streams or videos.

Keep these details in mind so the song never appears by accident:

- **Volume slider:** The song plays at the **Dialogue** volume rather than **Music**, so setting **Music** and **Ambient** to **0** does not silence it. Closing the window with its words stops the song right away.
- **On-screen lyrics:** The game displays the copyrighted words on screen while she sings, so muting your stream's audio alone is not enough while that window remains open.
- **Vault and replays:** Once you have heard the song on a device, it appears in **Vault** → **Sound Tracks** (do not select it on stream), and playing back an in-game **Replay** of a game in which she sang plays the song and shows its words again.

## ⚙️ Game Settings for Streaming

These settings are the same on every device, and all of them are in [[Settings]].

### Frame Rate

The map draws at the **Map FPS** setting under **General**, whose default depends on your display's refresh rate. Its list offers the refresh rate, half of it, and each other whole-number division of it (a third, a fourth, and so on) that is itself a whole number of 20 FPS or more. Pick 30 or 60 FPS when the list offers it. Otherwise, change the display's refresh rate to 60 Hz or 120 Hz.

Whenever **Map FPS** is 30, 60, or 90, tile animations step 30 times per second, so a 30 FPS stream misses none of their frames. Streaming or recording at 60 FPS makes map scrolling, movement bounces, and floating combat text smoother, and it needs a higher bit rate: Twitch lists 4500 kbps for 1920×1080 at 30 FPS and 6000 kbps at 60 FPS.

Motion looks even when your video frame rate divides **Map FPS** evenly:

| Display Refresh Rate | Default Map FPS | For a 30 FPS Stream or Video | For a 60 FPS Stream or Video |
| :--- | :---: | :--- | :--- |
| **60 Hz** | 60 FPS | Keep Default (60) or set **Map FPS** to 30 | Keep Default (60) |
| **90 Hz (Steam Deck OLED and many Android phones)** | 45 FPS | Set **Map FPS** to 30 or 90 | Switch the display to 60 Hz if supported, or record at 30 FPS |
| **120 Hz** | 60 FPS | Keep Default (60) or set **Map FPS** to 30 | Keep Default (60) or set **Map FPS** to 120 |
| **72, 75, 100, 144, or 165 Hz** | 36, 37.5, 50, 48, or 55 FPS | Set the display to 60 Hz or 120 Hz while you stream or record | The same |
| **180 Hz or 240 Hz** | 60 FPS | Keep Default (60) or set **Map FPS** to 30 | Keep Default (60) |

### Text Size, Window, and Volume

- **Screen Scale:** Raises the size of status bars, messages, and menus on high-resolution displays where OS scaling is set to 100% or 125%.
- **Dark Mode:** Switches menus and text windows from light backgrounds to dark backgrounds with white text, avoiding bright flashes for viewers.
- **Windowed Mode:** *(Computers)* Off (fullscreen) by default; changing it requires restarting GnollHack. Turn it **On** on a single-monitor setup if you want GnollHack beside OBS Studio and your chat window.
- **Disable Windows Key:** *(Windows, under System)* Prevents an accidental press of the Windows key from opening the Start menu over your game.
- **Volume:** GnollHack provides separate sliders for **Master**, **Music**, **Ambient**, **Dialogue**, **Effects**, and **Interface** sounds. Lower **Music** (and **Ambient**, if needed) so that your voice stays easy to hear over the soundtrack.
- **On Switching Apps:** *(Under System)* Defaults to **Save Game** on phones and tablets, which saves and closes open menus whenever you leave GnollHack, and to **Checkpoint** on computers. Switching it to **Checkpoint** on a phone or tablet keeps your current screen and menus open if you briefly switch to a chat or streaming app.
- **Hide Navigation and Hide Status Bar:** Keep **Hide Navigation** *(Android)* or **Hide Status Bar** *(iOS)* turned **On** under **General** so system bars stay out of the frame.

### Keeping Private Information Off Screen

- **User names:** Your account **Password** under **Server Posting** is masked, so scrolling past it is safe. The **User Name** in the same section is not masked, and **Whitelist** shows the user names of other players.
- **Secret links:** Do not click **Add** or **Edit** next to **Webhook Link** (under **Forum Posting**) or **Cloud Storage** (under **Replays**) while your screen is live, because the dialog that opens shows the link or the connection string in plain text. The button reads **Add** until a custom value is set, and **Edit** after that.
- **Do Not Disturb / Focus:** On a phone or tablet, turn on **Do Not Disturb** (Android) or **Focus** (iOS) before starting a screen broadcast so text messages, emails, and notifications never pop up on your stream.

## 🖥️ Desktop Streaming and Recording

This section covers Windows, macOS, Linux, and the [[Steam Deck]]. For Android phones, Android tablets, iPhones, and iPads, see [[Mobile Streaming and Recording|#mobile-streaming-and-recording]].

### Capturing the Game in OBS Studio

[OBS Studio](https://obsproject.com/download) is free and runs on Windows, macOS, Linux, and the Steam Deck. [Streamlabs Desktop](https://streamlabs.com/desktop-app) is a free alternative for Windows and macOS. Both stream to Twitch, YouTube, and other RTMP or WHIP services, and both record local video.

To capture GnollHack in OBS Studio, add the window source for your operating system in the **Sources** dock:

| Operating System | OBS Studio Source | Notes |
| :--- | :--- | :--- |
| **Windows** | **Window Capture** | Select the GnollHack window. |
| **macOS** | **macOS Screen Capture** | Set **Method** to **Window Capture** and pick GnollHack, and grant OBS screen recording permission in System Settings if prompted. |
| **Linux and Steam Deck** | **Window Capture (PipeWire)** or **Window Capture (Xcomposite)** | Use PipeWire on Wayland desktops, and Xcomposite (or PipeWire) on X11 and Steam Deck Desktop Mode. |

To show a music credit card from [[Stream Kit]], click **+** in **Sources**, choose **Image**, pick the downloaded PNG file, and keep it above the game source in the list (use **Edit** → **Transform** → **Fit to screen**, or `Ctrl+F` / `Cmd+F`, if it does not fill the canvas). Clicking the eye icon beside the image source shows or hides it.

On Windows and Linux, OBS Studio sends everything the computer plays to the stream through **Desktop Audio** in the **Audio Mixer**, so the game's sound needs no setup. To send the sound of GnollHack alone on Windows, turn on **Capture Audio (BETA)** in the properties of the **Window Capture** source, if it is offered, and set **Desktop Audio** to **Disabled** under **Settings** → **Audio** so the game is not heard twice. On macOS 13 and later, the **macOS Screen Capture** source carries the game's sound with the picture. However the sound is captured, close or mute other programs that play sound: A song playing elsewhere on the computer is not covered by any GnollHack license.

### Live Stream Resolution, Bit Rate, and Encoder

Pick your output resolution from your monitor, then pick your bit rate from your upload speed. Never stream at a higher resolution than your screen's native resolution: A 1366×768 laptop screen stays at 1280×720 on any internet connection.

In OBS Studio, open **Settings** → **Video** and set **Base (Canvas) Resolution** and **Output (Scaled) Resolution** from the table below, **Downscale Filter** to **Lanczos**, and **Common FPS Values** to 30 (or 60 when your upload speed and bit rate support it):

| Computer or Deck Screen | Base (Canvas) Resolution | Output (Scaled) Resolution | Notes |
| :--- | :---: | :---: | :--- |
| **1366×768 or 1600×900** | Screen resolution | 1280×720 | Do not upscale to 1080p. |
| **1920×1080** | 1920×1080 | 1920×1080 | Use 1280×720 when upload speed is under 8 Mbps. |
| **2560×1440** | 2560×1440 | 1920×1080 | Use 2560×1440 on YouTube when upload speed is 30 Mbps or more. |
| **3840×2160, OS scaling 150% or more** | 3840×2160 | 1920×1080 | Use 2560×1440 on YouTube when upload speed is 30 Mbps or more. |
| **3840×2160, OS scaling 100% or 125%** | 3840×2160 | 1920×1080 | Text is drawn small at 4K and blurs when scaled down. Raise **Screen Scale**, or raise OS display scaling to 200%. |
| **16:10 or taller (1920×1200, 2560×1600, MacBook)** | 1920×1080 | 1920×1080 | Fit the game window into the 16:9 canvas with **Edit** → **Transform** → **Fit to screen**. Viewers see narrow bars at the sides. |
| **Steam Deck (1280×800)** | 1280×800 | 1280×800 | Matches the Deck's screen with no scaling, leaving narrow side bars for 16:9 viewers. When docked to an external monitor, use that monitor's row above. |

Run a speed test on the computer you stream from, at the time of day you normally broadcast. Keep your video bit rate at three quarters (75%) of your upload speed or less so connection dips and other household traffic do not drop frames. The table below follows [Twitch's Broadcasting Guidelines](https://help.twitch.tv/s/article/broadcasting-guidelines) and YouTube's [live encoder settings](https://support.google.com/youtube/answer/2853702), placing YouTube bit rates between YouTube's minimum and recommended values:

| Upload Speed | Twitch | YouTube |
| :--- | :--- | :--- |
| **Under 4 Mbps** | Record locally and upload a video instead | Record locally and upload a video instead |
| **4–5 Mbps** | 1280×720, 30 FPS, 3000 kbps | 1280×720, 30 FPS, 3000 kbps |
| **5–8 Mbps** | 1280×720, 30 FPS, 3000 kbps | 1280×720, 30 FPS, 3500 kbps |
| **8–12 Mbps** | 1920×1080, 30 FPS, 4500 kbps | 1920×1080, 30 FPS, 5500 kbps |
| **12–20 Mbps** | 1920×1080, 30 FPS, 6000 kbps | 1920×1080, 30 FPS, 8500 kbps |
| **20–30 Mbps** | 1920×1080, 30 FPS, 6000 kbps | 1920×1080, 30 FPS, 14000 kbps |
| **30 Mbps or more** | 1920×1080, 30 FPS, 6000 kbps | 2560×1440, 30 FPS, 21000 kbps from a 1440p or 4K screen; otherwise 1920×1080, 30 FPS, 14000 kbps |

- **Steam Deck 1280×800 bit rate:** 1280×800 has about 11% more pixels than 1280×720, so use 3500 kbps where the table lists 3000 kbps.
- **60 FPS on Twitch:** Twitch's guidelines list no bit rate above 6000 kbps, and they list that same 6000 kbps for 1920×1080 at 60 FPS. With 12 Mbps upload or more, you can pick 60 FPS on Twitch if smoother scrolling matters more to you than the sharpest text during camera movement.
- **Encoder:** Under **Settings** → **Output**, choose your graphics hardware's encoder so the CPU stays free for the game. Its name depends on the **Output Mode**. In **Simple** mode, the choices are **Hardware (NVENC, H.264)**, **Hardware (AMD, H.264)**, **Hardware (QSV, H.264)**, and **Hardware (Apple, H.264)**. In **Advanced** mode, they are **NVIDIA NVENC H.264**, **AMD HW H.264 (AVC)**, **QuickSync H.264**, **Apple VT H264 Hardware Encoder**, and, on Linux and the Steam Deck, **FFmpeg VAAPI H.264**, which Simple mode does not offer. Use the software encoder (**Software (x264)** in Simple mode) only when hardware encoding is unavailable and the CPU has headroom. In Advanced mode, start with **veryfast** as its **CPU Usage Preset (higher = less CPU)**.
- **Rate control and keyframes:** Twitch and YouTube both expect a constant bit rate and a keyframe every 2 seconds. In **Simple** output mode, OBS Studio uses both for these two services without a setting. In **Advanced** output mode, set **Rate Control** to **CBR** (with NVENC, **Constant Bitrate**) and **Keyframe Interval** to 2 s.
- **Audio bit rate:** Set **AAC**, 128 kbps, stereo (Twitch allows up to 160 kbps).
- **Checking for dropped frames:** Open **Docks** → **Stats** in OBS Studio and watch the first few minutes of your broadcast. If network frames drop, lower the bit rate by one row for your next stream.

### Recording a Video

Local recordings are not constrained by upload speed, so record at your screen's native resolution and at 60 FPS. On a 90 Hz screen, such as the Steam Deck OLED's, set the screen to 60 Hz first or record at 30 FPS, as [[Frame Rate|#frame-rate]] explains. YouTube recommends uploading videos at the same frame rate they were recorded at.

In OBS Studio, open **Settings** → **Output** → **Recording**. In **Simple** output mode, set **Recording Quality** to **Indistinguishable Quality, Large File Size**. For **Recording Format**, keep OBS Studio's default, **Hybrid MP4 (.mp4)** (**Hybrid MOV (.mov)** on macOS), or choose **Matroska Video (.mkv)**. Both stay playable even if the computer or power fails mid-run, which a recording in the plain **MPEG-4 (.mp4)** format does not. An MKV file converts to MP4 losslessly in seconds via **File** → **Remux Recordings**. If you edit the recording in a video editor, export as MP4 (H.264) using YouTube's [recommended upload bit rates](https://support.google.com/youtube/answer/1722171):

| Recorded On | Resolution | FPS | Export Bit Rate | Notes |
| :--- | :---: | :---: | :---: | :--- |
| **Computer, 1366×768 or 1600×900** | 1280×720 | 60 | 7.5 Mbps | |
| **Computer, 1920×1080** | 1920×1080 | 60 | 12 Mbps | |
| **Computer, 2560×1440** | 2560×1440 | 60 | 24 Mbps | |
| **Computer, 3840×2160** | 3840×2160 | 60 | 53–68 Mbps | With 100% or 125% OS display scaling, raise **Screen Scale** so text stays readable on smaller viewer screens. |
| **Computer, 16:10 or taller** | 1920×1080 or 2560×1440 | 60 | 12 or 24 Mbps | Fit the game into a 16:9 canvas, as for live streaming. |
| **Steam Deck LCD** | 1280×800 | 60 | 7.5 Mbps | |
| **Steam Deck OLED** | 1280×800 | 60 | 7.5 Mbps | Set the screen to 60 Hz first. At 90 Hz, record at 30 FPS and 5 Mbps instead, with **Map FPS** at 30 or 90. |

GnollHack also has a built-in **Record Game** toggle under **Replays** in [[Settings]]. That feature saves compact turn-by-turn replay files (`.gnhrec`) playable inside **Vault** → **Replays**, rather than video files; you can play a saved replay back later and capture it with OBS Studio to turn a past run into a video.

### Steam Deck

When streaming or recording on a [[Steam Deck]], keep these Deck-specific points in mind:

- **Live streaming in Desktop Mode:** Switch to **Desktop Mode**, install **OBS Studio** from the **Discover** software center, set both canvas and output resolution to 1280×800, and select the **FFmpeg VAAPI H.264** encoder in **Advanced** output mode, if OBS Studio lists it.
- **Controller input and on-screen keyboard in Desktop Mode:** Launch GnollHack **from Steam** even in Desktop Mode so [[controller support|Steam Deck Controls]] stays active. In Desktop Mode, Steam's on-screen keyboard does not open automatically for text prompts (such as making a wish or naming an item); press `Steam+X` whenever you need to type.
- **Steam Deck OLED refresh rate:** The OLED model's screen runs at 90 Hz by default, where **Map FPS** offers 30, 45, and 90, so only a 30 FPS stream or video fits evenly. For 60 FPS, set the screen to 60 Hz, if the mode you record in offers it, and check that **Map FPS** then offers 60: The OLED model then streams and records like the LCD model. See [[Frame Rate|#frame-rate]].
- **Recording in Gaming Mode:** If you only want to record a video rather than live stream, you do not need Desktop Mode or OBS Studio: Use Steam's built-in **Game Recording** in **Gaming Mode** and export the clip as an MP4 file.

## 📱 Mobile Streaming and Recording

This section covers Android phones and tablets, iPhones, and iPads. You can either mirror your mobile device to a computer running OBS Studio, or broadcast and record directly on the device.

Mirroring to a computer is recommended whenever a computer is nearby: It lets you use wired Ethernet, a desktop microphone, and [[Stream Kit]] image overlays in OBS Studio while keeping encoding heat and battery drain off your phone. Direct on-device apps let you stream from anywhere over Wi-Fi with no extra hardware.

### Mirroring to a Computer

| Method | Devices | How |
| :--- | :--- | :--- |
| **USB mirroring (scrcpy)** | Android → Windows, macOS, or Linux | Connect via USB with USB debugging enabled and run [scrcpy](https://github.com/Genymobile/scrcpy). Capture the `scrcpy` window in OBS Studio with **Window Capture**. On Android 11 and later, `scrcpy` forwards internal game audio automatically (keep the phone unlocked when launching `scrcpy` on Android 11); Android 10 and earlier mirror video only. |
| **macOS USB capture** | iPhone or iPad → macOS | Connect the device to the Mac with a USB cable, tap **Trust** on the device if prompted, and add it in OBS Studio as a **Video Capture Device**. Check that the game's sound reaches OBS Studio before you go live. |
| **HDMI capture card** | iPhone or iPad → Windows or Linux (or Android with DisplayPort alt-mode) | Plug a USB-C Digital AV Multiport Adapter (or Apple Lightning Digital AV Adapter) into an HDMI-to-USB video capture card on the computer, and add the capture card in OBS Studio as a **Video Capture Device**. |

With any of these, show a [[Stream Kit]] PNG image in OBS Studio as on a computer, or speak the credit aloud.

### Streaming from an App on the Device

A mobile live-streaming app such as the Twitch mobile app, the YouTube mobile app, Streamlabs, or PRISM Live Studio broadcasts the screen of an Android device, iPhone, or iPad over Wi-Fi without a computer.

- **Music credit:** Whether an image overlay reaches your viewers depends on the app and the system. PRISM Live Studio adds image overlays to screen broadcasts on Android and iOS; on iOS, viewers see the overlay although your own screen does not show it. Streamlabs turns its widgets off during an iOS screen broadcast. Add a 1920×1080 or 1080×1920 [[Stream Kit]] PNG and run a test stream before you rely on it. Without an overlay, speak "Music by Eric Matyas, www.soundimage.org" aloud during the stream, or set **Music** and **Ambient** both to **0**.
- **YouTube mobile subscriber requirement:** Streaming directly from the YouTube mobile app requires a verified channel with at least 50 subscribers and no live streaming restrictions in the past 90 days. Channels under 50 subscribers can still stream mobile gameplay to YouTube by mirroring the phone or tablet to OBS Studio on a computer, or stream directly with the Twitch mobile app.

### Live Stream Settings

GnollHack sizes its mobile text and controls for small screens, so 1280×720 stays crisp and readable while using modest Wi-Fi bandwidth. Hold the device sideways (landscape) for standard 16:9 Twitch and YouTube streams, or upright (portrait) for vertical mobile streams:

| Orientation | Stream Resolution | FPS | Recommended Bit Rate | Notes |
| :--- | :---: | :---: | :---: | :--- |
| **Landscape (sideways, 16:9)** | 1280×720 | 30 | 3000–3500 kbps | Best balance of text readability, battery life, and Wi-Fi stability, whether mirrored or streamed from an app. |
| **Landscape, high bit rate (16:9)** | 1920×1080 | 30 | 4500–6000 kbps (up to 8500 kbps on YouTube) | Use on fast, stable 5 GHz Wi-Fi or when mirrored to a wired computer with 8–12+ Mbps upload. |
| **Portrait (upright, 9:16)** | 720×1280 or 1080×1920 | 30 | 3000–6000 kbps | Suited to vertical live feeds on YouTube, TikTok, or mobile portrait viewers. |

Before going live on a phone or tablet, go through [[Game Settings for Streaming|#game-settings-for-streaming]]: **Map FPS** on a 90 Hz phone, **On Switching Apps**, the system bars, and notifications.

### Recording a Video and YouTube Shorts

Both Android and iOS include a built-in system screen recorder in Quick Settings (Android) or Control Center (iOS). Make sure the recording includes the device's own sound when you start it; the microphone is optional. You can upload the recorded file directly, or edit it first and add a [[Stream Kit]] end card.

| Video Format | Device Orientation | Resolution | FPS | Export Bit Rate (If Edited) | Notes |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Standard YouTube or landscape video** | Sideways (16:9) | 1920×1080 | 60 | 12 Mbps | Record with the device's built-in screen recorder (upload as-is if unedited) or via computer mirroring in OBS Studio. |
| **YouTube Shorts and vertical video** | Upright (9:16) | 1080×1920 | 60 | 12 Mbps | YouTube Shorts can be up to 3 minutes long. Use the 1080×1920 portrait credit image from [[Stream Kit]], which keeps all text inside the central 900×1400 safe area away from app buttons and captions. |

## 🏷️ Stream Title and Category

- Put "**GnollHack**" in the title of your stream or video (for example, "GnollHack Tournament Play" or "GnollHack Classic Mode Run") so GnollHack and roguelike viewers can find it.
- On Twitch, choose the category **NetHack**, which also covers NetHack variants. We prefer it over the dedicated **GnollHack** category. But the choice is yours.
- On YouTube, choose the category **Gaming**, and pick GnollHack as the game if YouTube's list offers it. It might be useful to mention in the description that GnollHack is a **NetHack** variant, so that NetHack viewers find it, too.

## 📺 Twitch

### Saving Past Broadcasts

> 💡 **Tip:** Check that **Store Past Broadcasts** is turned on in the Creator Dashboard on the web (**Settings** → **Stream**) *before* you go live. The toggle is not available in the Twitch mobile app.

Twitch retains saved past broadcasts for 7 days on standard channels, 14 days for Affiliates, and 60 days for Partners, Prime, and Turbo users. To keep a broadcast permanently, download it from **Content** → **Video Producer** or export it to YouTube before it expires. A downloaded copy of a VOD that Twitch has muted is muted as well, so record in OBS Studio while you stream if you want a copy with all of its sound.

### Appealing Muted VODs

If Twitch's automated audio recognition mutes part of a saved VOD on GnollHack's licensed music, you can appeal the mute:

1. Open **Content** → **Video Producer** in your Creator Dashboard on the web and open the menu of the muted video.
2. Note the track title and rights holder that Twitch names for each muted segment, and verify the track in Schedule A or Schedule B of the [[Streaming and Video License]].
3. Select the eligible tracks and choose the reason **I have permission from all applicable rights holders to use the audio and distribute it on Twitch as part of my video**.
4. Click **Appeal Selected**, attest that you hold the rights to use the audio, enter your full legal name and address as Twitch requires, and submit.

Twitch reviews VOD appeals and emails you the decision (appeals apply to saved VODs only). Please also send the muted track title and the rights holder Twitch named to Sound Mind Games via [[Contact Information]]: Sound Mind Games can confirm its license in writing and follow up on false third-party registrations.

## ▶️ YouTube

### Your First Stream and Archived Streams

> 📢 **Important:** Enabling live streaming on a YouTube channel for the first time can take up to 24 hours to activate. Open [YouTube Studio](https://studio.youtube.com/) and select **Create** → **Go live** at least a day before your first scheduled stream.

YouTube automatically archives live streams shorter than 12 hours. A broadcast longer than 12 hours may not be saved at all, so split marathon runs into separate streams under 12 hours each. Turning on **Enable DVR** in the stream's settings in YouTube Live Control Room lets live viewers pause and rewind during the broadcast.

### Disputing Music Claims

If YouTube's Content ID places a copyright claim on GnollHack's music in your video or archived stream, open **Content** in YouTube Studio, click the notice in the video's row, and choose **View details** → **Take action** → **Dispute**. Of the reasons YouTube offers, choose the one that says you have the rights to use the content, and give the license in your dispute:

- **Tracks by Avalkis (Schedule A):** Cite the [[Streaming and Video License]] by its full web address and the version number at the top of that page, stating that Sound Mind Games owns all composition and sound recording rights and grants a worldwide, monetizable gameplay streaming and video license.
- **Tracks by Eric Matyas (Schedule B):** Cite his [Soundimage International Public License](https://soundimage.org/sample-page/) and confirm in your dispute note that you credited Eric Matyas inside the stream or video as his license requires.

If a third party rejects a valid dispute or claims ownership of an Avalkis track, contact Sound Mind Games through [[Contact Information]] with the track title and claimant name so that it can assist.

## 📅 Validity

As of version 3.56, with OBS Studio 33 and the Twitch and YouTube guidelines of December 17, 2026.
