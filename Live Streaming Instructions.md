> 👉 **You may live stream and record GnollHack on computers, the Steam Deck, phones, and tablets with its music and voices on, and monetize your streams and videos without asking for permission.**

GnollHack is a turn-based roguelike with small map text, status bars, and detailed hand-drawn tiles, and most turns have little constant motion. Because viewers read item names, stats, and combat messages on screen, a sharp resolution and a steady bit rate matter more than a high frame rate. A stream that never drops frames looks better than a sharper one that stutters.

You can broadcast or record from a Windows, macOS, or Linux computer, a [[Steam Deck]], or an Android or iOS device, either mirrored to a computer or streamed directly from an app on the device. Before you go live or export a video, check the music credit rule for Eric Matyas's tracks and make sure you never trigger the Elven Bard's unlicensed song.

## 📜 Permission, Monetization, and Artwork

You may stream and record GnollHack with its graphics, sound effects, voice-overs, and licensed music on, and you may earn money from your streams and videos through ads, subscriptions, paid memberships, donations, tips, and sponsorships. No registration, fee, or prior approval is needed. The [[Streaming and Video License]] sets out the full legal terms and lists every music track in its schedules.

| Content or Use | Covered? | Terms and Notes |
| :--- | :---: | :--- |
| **Live streams, VODs, clips, Shorts, and videos** | ✅ Yes | Permitted on Twitch, YouTube, and other platforms, including monetized channels. |
| **Game screenshots in thumbnails, overlays, and channel art** | ✅ Yes | Covered when promoting or identifying your GnollHack streams, videos, or channel. |
| **Official logos and key art** | ✅ Yes | Downloadable from the [[Press Kit]] under its usage terms. Do not recolor or distort the logos. |
| **Music by Avalkis (14 tracks) and game sound effects** | ✅ Yes | Licensed by Sound Mind Games as part of gameplay. A credit for Avalkis is welcome, not required. |
| **Music by Eric Matyas (23 tracks, 22 active)** | ⚠️ Credit required | Licensed directly by Eric Matyas. You must credit him inside the stream or video whenever his music plays. |
| **The Elven Bard's song (*A Elbereth Gilthoniel*)** | ❌ No | Neither Yolanda Mott's recording nor J.R.R. Tolkien's on-screen words are licensed for streams or videos. |
| **Standalone music or asset uploads, Content ID claims, emotes, and merchandise** | ❌ No | Never upload soundtracks or game assets on their own, and never register game audio in a content identification system. |

## 🎵 Audio, Music Credits, and the Elven Bard's Song

### Crediting Eric Matyas

23 music tracks in GnollHack are by Eric Matyas, published under his [Soundimage International Public License](https://soundimage.org/sample-page/). 22 of them play in the current version, starting on the main menu (*Tower Defense*) and character selection (*RPG Map Music*), while *Ye Olde Pub* is unused. Because his music plays as soon as the main menu opens, credit him in every stream and video that has the game's music on:

- **Live stream:** Show a music credit image from [[Stream Kit]] on screen during the stream (for example in a starting, break, or ending scene, long enough to read), or say "Music by Eric Matyas, www.soundimage.org" aloud during the stream. Showing the image on screen is the credit, so you do not need to say it aloud as well.
- **Recorded video or Short:** Put the credit inside the video itself, for example as an end card. A credit only in the video's description is not enough, because people often do not read the description. Each credit image in [[Stream Kit]] already names all 22 of his tracks that play in the game, in both landscape and portrait sizes, so one card covers any run. If you type your own credit instead, name the tracks of his that your video uses, because the game also plays music by other composers.

To check which tracks played during your sessions, open **Vault** → **Sound Tracks** on the main screen, or see the full location table on [[Music]]. Note that **Vault** → **Sound Tracks** plays *RPG Map Music* (by Eric Matyas) as soon as you open it, and it omits two of his active tracks: *A Meadow of Mysteries*, which plays on the [[Gnoll Overseer]] page, and *Hazy Darkness*.

The 14 tracks by Avalkis (Jukka Eronen) were composed for GnollHack. A credit for them is welcome, though not required: "Music by Avalkis, composed for GnollHack".

### Adjusting Volume or Streaming Without Music Credits

Under **Volume** in [[Settings]], GnollHack provides separate sliders for **Master**, **Music**, **Ambient**, **Dialogue**, **Effects**, and **Interface** sounds. Lower **Music** (and **Ambient**, if needed) so that your voice stays easy to hear over the soundtrack.

> 📢 **Important:** To stream or record without any of Eric Matyas's music, set **both** **Music** **and** **Ambient** to **0** in [[Settings]]. Voice-overs, combat effects, and interface sounds will still play, and no music credit is needed. Setting **Music** to **0** alone is not enough: One of his tracks, *Hazy Darkness*, plays through the **Ambient** slider in the [[/Dungeon/Valley of the Dead]], in [[graveyards|/Rooms/Graveyard]], and in [[deserted shops|/Rooms/Shops/Deserted shop]].

### Avoiding the Elven Bard's Song

> ⚠️ **Warning:** Never ask the Elven Bard Lindisse to sing a song while you stream or record. Her song, *A Elbereth Gilthoniel* (performed by Yolanda Mott, with words by J.R.R. Tolkien), is licensed for playing the game itself, not for streams or videos.

Keep three details in mind so the song never appears by accident:

- **Volume slider:** The song plays at the **Dialogue** volume rather than **Music**, so setting **Music** and **Ambient** to **0** does not silence it. Closing the window with its words stops the song right away.
- **On-screen lyrics:** The game displays the copyrighted words on screen while she sings, so muting your stream's audio alone is not enough while that window remains open.
- **Vault and replays:** Once you have heard the song on a device, it appears in **Vault** → **Sound Tracks** (do not select it on stream), and playing back an in-game **Replay** of a game in which she sang plays the song and shows its words again.

## 🖥️ Desktop Streaming and Recording

This section covers Windows, macOS, Linux, and the [[Steam Deck]]. For Android phones, Android tablets, iPhones, and iPads, see [[Mobile Streaming and Recording|#mobile-streaming-and-recording]].

### Software, Capture, and In-Game Settings

[OBS Studio](https://obsproject.com/download) is free and runs on Windows, macOS, Linux, and the Steam Deck. [Streamlabs Desktop](https://streamlabs.com/desktop-app) is a free alternative for Windows and macOS. Both stream to Twitch, YouTube, and other RTMP or WHIP services, and both record local video.

To capture GnollHack in OBS Studio, add the window source for your operating system in the **Sources** dock:

| Operating System | OBS Studio Source | Notes |
| :--- | :--- | :--- |
| **Windows** | **Window Capture** | Select the GnollHack window. |
| **macOS** | **macOS Screen Capture** | Set **Method** to **Window Capture** and pick GnollHack, and grant OBS screen recording permission in System Settings if prompted. |
| **Linux and Steam Deck** | **Window Capture (PipeWire)** or **Window Capture (Xcomposite)** | Use PipeWire on Wayland desktops, and Xcomposite (or PipeWire) on X11 and Steam Deck Desktop Mode. |

To show a music credit card from [[Stream Kit]], click **+** in **Sources**, choose **Image**, pick the downloaded PNG file, and keep it above the game source in the list (use **Edit** → **Transform** → **Fit to Screen**, or `Ctrl+F` / `Cmd+F`, if it does not fill the canvas). Clicking the eye icon beside the image source shows or hides it.

Several desktop options in [[Settings]] help during a broadcast:

- **Windowed Mode:** Off (fullscreen) by default; changing it requires restarting GnollHack. Turn it **On** on a single-monitor setup if you want GnollHack beside OBS Studio and your chat window.
- **Screen Scale:** Raises the size of status bars, messages, and menus on high-resolution displays where OS scaling is set to 100% or 125%.
- **Dark Mode:** Switches menus and text windows from light backgrounds to dark backgrounds with white text, avoiding bright flashes for viewers.
- **Disable Windows Key:** *(Windows, under System)* Prevents an accidental press of the Windows key from opening the Start menu over your game.
- **Secret links and keys:** Your account **Password** under **Server Posting** is masked, so scrolling past it is safe. Do not click **Edit** next to **Webhook Link** (under **Forum Posting**) or **Cloud Storage** (under **Replays**), and do not open your API key settings in the [[Gnoll Overseer]] web interface while your screen is live, because those dialogs show secret URLs or keys in plain text.

### Frame Rate and Display Refresh Rate

The map draws at the **Map FPS** setting under **General** in [[Settings]], which by default follows your display's refresh rate. Whenever **Map FPS** is **30**, **60**, or **90**, tile animations step 30 times per second, so a **30 FPS** stream misses none of their frames. Streaming or recording at **60 FPS** makes map scrolling, movement bounces, and floating combat text smoother, at about 1.5 times the bit rate.

Motion looks even when your video frame rate divides **Map FPS** evenly:

| Display Refresh Rate | Default Map FPS | For a 30 FPS Stream or Video | For a 60 FPS Stream or Video |
| :--- | :---: | :--- | :--- |
| **60 Hz** | 60 FPS | Keep Default (60) or set **Map FPS** to **30** | Keep Default (60) |
| **90 Hz (e.g., Steam Deck OLED)** | 45 FPS | Set **Map FPS** to **30** or **90** | Switch the display to 60 Hz if supported, or record at 30 FPS |
| **120 Hz** | 60 FPS | Keep Default (60) or set **Map FPS** to **30** | Keep Default (60) or set **Map FPS** to **120** |
| **144 Hz or 165 Hz** | 72 or 55 FPS | Set the monitor to **60 Hz** or **120 Hz** in OS display settings while streaming or recording | Set the monitor to **60 Hz** or **120 Hz** in OS display settings while streaming or recording |
| **180 Hz or 240 Hz** | 60 FPS | Keep Default (60) or set **Map FPS** to **30** | Keep Default (60) |

### Live Stream Resolution, Bit Rate, and Encoder

Pick your output resolution from your monitor, then pick your bit rate from your upload speed. Never stream at a higher resolution than your screen's native resolution: A 1366×768 laptop screen stays at 1280×720 on any internet connection.

In OBS Studio, open **Settings** → **Video** and set **Base (Canvas) Resolution** and **Output (Scaled) Resolution** from the table below, **Downscale Filter** to **Lanczos**, and **Common FPS Values** to **30** (or **60** when your upload speed and bit rate support it):

| Computer or Deck Screen | Base (Canvas) Resolution | Output (Scaled) Resolution | Notes |
| :--- | :---: | :---: | :--- |
| **1366×768 or 1600×900** | Screen resolution | 1280×720 | Do not upscale to 1080p. |
| **1920×1080** | 1920×1080 | 1920×1080 | Use 1280×720 when upload speed is under 8 Mbps. |
| **2560×1440** | 2560×1440 | 1920×1080 | Use 2560×1440 on YouTube when upload speed is 30 Mbps or more. |
| **3840×2160, OS scaling 150% or more** | 3840×2160 | 1920×1080 | Use 2560×1440 on YouTube when upload speed is 30 Mbps or more. |
| **3840×2160, OS scaling 100% or 125%** | 3840×2160 | 1920×1080 | Text is drawn small at 4K and blurs when scaled down. Raise **Screen Scale** in [[Settings]], or raise OS display scaling to 200%. |
| **16:10 or taller (1920×1200, 2560×1600, MacBook)** | 1920×1080 | 1920×1080 | Fit the game window into the 16:9 canvas with **Edit** → **Transform** → **Fit to Screen**. Viewers see narrow bars at the sides. |
| **Steam Deck (1280×800)** | 1280×800 | 1280×800 | Matches the Deck's screen with no scaling, leaving narrow side bars for 16:9 viewers. When docked to an external monitor, use that monitor's row above. |

Run a speed test on the computer you stream from, at the time of day you normally broadcast. Keep your video bit rate at **three quarters (75%) of your upload speed or less** so connection dips and other household traffic do not drop frames. The table below follows [Twitch's Broadcasting Guidelines](https://help.twitch.tv/s/article/broadcasting-guidelines) and YouTube's [live encoder settings](https://support.google.com/youtube/answer/2853702), placing YouTube bit rates between YouTube's minimum and recommended values:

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
- **60 FPS on Twitch:** Twitch caps its recommended H.264 bit rate at 6000 kbps and gives the same 6000 kbps ceiling for 1920×1080 at 60 FPS. With 12 Mbps upload or more, you can pick 60 FPS on Twitch if smoother scrolling matters more to you than the sharpest text during camera movement.
- **Encoder:** Under **Settings** → **Output**, choose your graphics hardware's encoder so the CPU stays free for the game: **NVIDIA NVENC**, **AMD HW**, **Intel Quick Sync (QSV)**, **Apple VT H264 Hardware Encoder** on macOS, or **VAAPI** on Linux and the Steam Deck. Use software **x264** (starting with the **veryfast** preset) only when hardware encoding is unavailable and the CPU has headroom.
- **Rate control and keyframes:** Set **Rate Control** to **CBR** (constant bit rate) and **Keyframe Interval** to **2 s**, as both Twitch and YouTube expect.
- **Audio bit rate:** Set **AAC**, **128 kbps**, stereo (Twitch allows up to 160 kbps).
- **Checking for dropped frames:** Open **Docks** → **Stats** in OBS Studio and watch the first few minutes of your broadcast. If network frames drop, lower the bit rate by one row for your next stream.

### Desktop Video Recording

Local recordings are not constrained by upload speed, so record at your screen's native resolution and at **60 FPS** (or **30 FPS** on a 90 Hz Steam Deck OLED). YouTube recommends uploading videos at the same frame rate they were recorded at.

In OBS Studio, open **Settings** → **Output** → **Recording** and set **Recording Quality** to **Indistinguishable Quality, Large File Size** and **Recording Format** to **Matroska Video (.mkv)**. Unlike an unfinished MP4, an MKV file stays playable even if the computer or power fails mid-run; convert it losslessly in seconds afterward via **File** → **Remux Recordings**. If you edit the recording in a video editor, export as **MP4 (H.264)** using YouTube's [recommended upload bit rates](https://support.google.com/youtube/answer/1722171):

| Recorded On | Resolution | FPS | Export Bit Rate | Notes |
| :--- | :---: | :---: | :---: | :--- |
| **Computer, 1366×768 or 1600×900** | 1280×720 | 60 | 7.5 Mbps | |
| **Computer, 1920×1080** | 1920×1080 | 60 | 12 Mbps | |
| **Computer, 2560×1440** | 2560×1440 | 60 | 24 Mbps | |
| **Computer, 3840×2160** | 3840×2160 | 60 | 53–68 Mbps | With 100% or 125% OS display scaling, raise **Screen Scale** in [[Settings]] so text stays readable on smaller viewer screens. |
| **Computer, 16:10 or taller** | 1920×1080 or 2560×1440 | 60 | 12 or 24 Mbps | Fit the game into a 16:9 canvas, as for live streaming. |
| **Steam Deck LCD** | 1280×800 | 60 | 7.5 Mbps | |
| **Steam Deck OLED** | 1280×800 | 30 | 5 Mbps | Set **Map FPS** to **30** or **90** first. |

GnollHack also has a built-in **Record Game** toggle under **Replays** in [[Settings]]. That feature saves compact turn-by-turn replay files (`.gnhrec`) playable inside **Vault** → **Replays**, rather than video files; you can play a saved replay back later and capture it with OBS Studio to turn a past run into a video.

### Steam Deck Specifics

When streaming or recording on a [[Steam Deck]], keep four Deck-specific points in mind:

- **Live streaming in Desktop Mode:** Switch to **Desktop Mode**, install **OBS Studio** from the **Discover** software center, set both canvas and output resolution to 1280×800, and select the **VAAPI** hardware encoder.
- **Controller input and on-screen keyboard in Desktop Mode:** Launch GnollHack **from Steam** even in Desktop Mode so [[controller support|Steam Deck Controls]] stays active. In Desktop Mode, Steam's on-screen keyboard does not open automatically for text prompts (such as making a wish or naming an item); press `Steam+X` whenever you need to type.
- **Steam Deck OLED frame pacing:** On the 90 Hz OLED screen, **Map FPS** defaults to 45, which stutters in a 30 FPS stream or video. Change **Map FPS** to **30** or **90** in [[Settings]] before broadcasting or recording.
- **Recording in Gaming Mode:** If you only want to record a video rather than live stream, you do not need Desktop Mode or OBS Studio: Use Steam's built-in **Game Recording** in **Gaming Mode** and export the clip as an MP4 file.

## 📱 Mobile Streaming and Recording

This section covers Android phones and tablets, iPhones, and iPads. You can either mirror your mobile device to a computer running OBS Studio, or broadcast and record directly on the device.

### Two Ways to Stream from a Phone or Tablet

Mirroring to a computer is recommended whenever a computer is nearby: It lets you use wired Ethernet, a desktop microphone, and [[Stream Kit]] image overlays in OBS Studio while keeping encoding heat and battery drain off your phone. Direct on-device apps let you stream from anywhere over Wi-Fi with no extra hardware.

| Setup Method | Device and Computer | How to Capture Video and Audio | Music Credit Method |
| :--- | :--- | :--- | :--- |
| **USB mirroring (scrcpy)** | Android → Windows, macOS, or Linux | Connect via USB with USB debugging enabled and run [scrcpy](https://github.com/Genymobile/scrcpy). Capture the `scrcpy` window in OBS Studio with **Window Capture**. On **Android 11 and later**, `scrcpy` forwards internal game audio automatically (keep the phone unlocked when launching `scrcpy` on Android 11); Android 10 and earlier mirror video only. | Show a [[Stream Kit]] PNG image in OBS Studio, or speak the credit aloud. |
| **macOS USB capture** | iPhone or iPad → macOS | Connect the device to the Mac with a USB cable, tap **Trust** on the device if prompted, and add it in OBS Studio as a **Video Capture Device** (and enable or add its audio input in OBS). | Show a [[Stream Kit]] PNG image in OBS Studio, or speak the credit aloud. |
| **HDMI capture card** | iPhone or iPad → Windows or Linux (or Android with DisplayPort alt-mode) | Plug a USB-C Digital AV Multiport Adapter (or Apple Lightning Digital AV Adapter) into an HDMI-to-USB video capture card on the computer, and add the capture card in OBS Studio as a **Video Capture Device**. | Show a [[Stream Kit]] PNG image in OBS Studio, or speak the credit aloud. |
| **On-device streaming app** | Android, iPhone, or iPad (no computer) | Broadcast the screen over Wi-Fi using a mobile live-streaming app such as the Twitch mobile app, the YouTube mobile app, Streamlabs, or PRISM Live Studio. | Add a 1920×1080 or 1080×1920 [[Stream Kit]] PNG if your app composites image overlays over screen capture; otherwise speak "Music by Eric Matyas, www.soundimage.org" aloud during the stream, or set **Music** and **Ambient** both to **0**. |

Note two platform limits when streaming directly from a mobile app without a computer:

- **iOS Screen Broadcast overlays:** On iPhones and iPads, Apple's system-wide ReplayKit Screen Broadcast sends the raw game screen directly and prevents most apps from drawing custom PNG overlays on top of gameplay. Give the spoken credit aloud during an iOS screen stream (or mute **Music** and **Ambient**), rather than relying on an overlay that viewers may not see.
- **YouTube mobile subscriber requirement:** Streaming directly from the YouTube mobile app requires a verified channel with at least **50 subscribers** and no live streaming restrictions in the past 90 days. Channels under 50 subscribers can still stream mobile gameplay to YouTube by mirroring the phone or tablet to OBS Studio on a computer, or stream directly with the Twitch mobile app, which has no subscriber minimum.

### Mobile Live Stream Settings and Device Preparation

GnollHack sizes its mobile text and controls for small screens, so 1280×720 stays crisp and readable while using modest Wi-Fi bandwidth. Hold the device sideways (landscape) for standard 16:9 Twitch and YouTube streams, or upright (portrait) for vertical mobile streams:

| Orientation | Stream Resolution | FPS | Recommended Bit Rate | Notes |
| :--- | :---: | :---: | :---: | :--- |
| **Landscape (sideways, 16:9)** | 1280×720 | 30 | 3000–3500 kbps | Best balance of text readability, battery life, and Wi-Fi stability, whether mirrored or streamed from an app. |
| **Landscape, high bit rate (16:9)** | 1920×1080 | 30 | 4500–6000 kbps (up to 8500 kbps on YouTube) | Use on fast, stable 5 GHz Wi-Fi or when mirrored to a wired computer with 8–12+ Mbps upload. |
| **Portrait (upright, 9:16)** | 720×1280 or 1080×1920 | 30 | 3000–6000 kbps | Suited to vertical live feeds on YouTube, TikTok, or mobile portrait viewers. |

Before going live on a phone or tablet, check these settings on your device and in [[Settings]]:

- **Do Not Disturb / Focus:** Turn on **Do Not Disturb** (Android) or **Focus** (iOS) before starting a screen broadcast so text messages, emails, and notifications never pop up on your stream.
- **90 Hz mobile displays:** Many Android phones run at 90 Hz, where **Map FPS** defaults to 45. Just like on the Steam Deck OLED, set **Map FPS** to **30** or **90** in [[Settings]] (or set the phone's display refresh rate to 60 Hz or 120 Hz) so motion divides evenly into a 30 FPS stream. Phones at 60 Hz or 120 Hz already default to 60 Map FPS and need no change.
- **On Switching Apps:** Under **System** in [[Settings]], **On Switching Apps** defaults to **Save Game**, which saves and closes open menus whenever you leave GnollHack. Switching it to **Checkpoint** keeps your current screen and menus open if you briefly switch to a chat or streaming app.
- **Clean screen edges:** Keep **Hide Navigation** *(Android)* or **Hide Status Bar** *(iOS)* turned **On** under **General** in [[Settings]] so system bars stay out of the frame.

### Mobile Video Recording and YouTube Shorts

Both Android and iOS include a built-in system screen recorder in Quick Settings (Android) or Control Center (iOS). Make sure **device audio** (internal audio on Android; system audio with microphone optional on iOS) is enabled when you start recording. You can upload the recorded file directly, or edit it first and add a [[Stream Kit]] end card.

| Video Format | Device Orientation | Resolution | FPS | Export Bit Rate (If Edited) | Notes |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Standard YouTube or landscape video** | Sideways (16:9) | 1920×1080 | 60 | 12 Mbps | Record with the device's built-in screen recorder (upload as-is if unedited) or via computer mirroring in OBS Studio. |
| **YouTube Shorts and vertical video** | Upright (9:16) | 1080×1920 | 60 | 12 Mbps | YouTube Shorts can be up to 3 minutes long. Use the 1080×1920 portrait credit image from [[Stream Kit]], which keeps all text inside the central 900×1400 safe area away from app buttons and captions. |

## 🏷️ Stream Title and Category

Use clear metadata so GnollHack and roguelike viewers can find your broadcast or video:

| Platform | Stream or Video Title | Category |
| :--- | :--- | :--- |
| **Twitch** | Include "GnollHack" in the title (for example, "GnollHack Tournament Play" or "GnollHack Classic Mode Run"). | **NetHack** |
| **YouTube** | Include "GnollHack" in the title. | **Gaming** (name **GnollHack** or **NetHack** if prompted for a game title) |

## 📺 Twitch

> 💡 **Tip:** Turn on **Store Past Broadcasts** in the Creator Dashboard on the web (**Settings** → **Stream**) *before* you go live. Twitch leaves VOD saving off by default, and the toggle is not available in the Twitch mobile app.

Twitch retains saved past broadcasts for **7 days** on standard channels, **14 days** for Affiliates, and **60 days** for Partners, Prime, and Turbo users. To keep a broadcast permanently, download it from **Content** → **Video Producer** or export it to YouTube before it expires.

### Appealing Muted VODs

If Twitch's automated audio recognition mutes part of a saved VOD on GnollHack's licensed music, you can appeal the mute:

1. Open **Content** → **Video Producer** in your Creator Dashboard on the web and open the menu of the muted video (or click **Appeal Muted Audio**).
2. Note the track title and rights holder that Twitch names for each muted segment, and verify the track in Schedule A or Schedule B of the [[Streaming and Video License]].
3. Select the eligible tracks and choose the reason **I have permission from all applicable rights holders to use the audio and distribute it on Twitch as part of my video**.
4. Confirm, attest that you hold the rights to use the audio, enter your full legal name and address as Twitch requires, and submit.

Twitch reviews VOD appeals and emails you the decision (appeals apply to saved VODs only). Please also send us the muted track title and the rights holder Twitch named via [[Contact Information]]: We can confirm our license in writing and follow up on false third-party registrations.

## ▶️ YouTube

> 📢 **Important:** Enabling live streaming on a YouTube channel for the first time can take up to **24 hours** to activate. Open [YouTube Studio](https://studio.youtube.com/) and select **Create** → **Go live** at least a day before your first scheduled stream.

YouTube automatically archives live streams shorter than **12 hours**. A broadcast longer than 12 hours may not be saved at all, so split marathon runs into separate streams under 12 hours each. Turning on **Enable DVR** under **Additional settings** in YouTube Live Control Room lets live viewers pause and rewind during the broadcast.

### Disputing Music Claims

If YouTube's Content ID places a copyright claim on GnollHack's music in your video or archived stream, open **Content** in YouTube Studio, view the claim details, and **Dispute** it on the grounds that you hold a license:

- **Tracks by Avalkis (Schedule A):** Cite the [[Streaming and Video License]] by its full web address and version number (Version 1.0), stating that Sound Mind Games owns all composition and sound recording rights and grants a worldwide, monetizable gameplay streaming and video license.
- **Tracks by Eric Matyas (Schedule B):** Cite his [Soundimage International Public License](https://soundimage.org/sample-page/) and confirm in your dispute note that you credited Eric Matyas inside the stream or video as his license requires.

If a third party rejects a valid dispute or claims ownership of an Avalkis track, contact us through [[Contact Information]] with the track title and claimant name so we can assist.
