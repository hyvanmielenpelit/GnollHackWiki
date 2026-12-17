> 👉 **How to stream and record GnollHack on Twitch, YouTube, and other platforms: the software, the settings, the music credits, and what to do when a video is muted.**

## 📜 Your Permission to Stream

You may stream and record GnollHack with its sound on, and you may earn money from your streams and videos. You do not need to ask us. The [[Streaming and Video License]] has the terms and lists every music track.

## 🎥 Streaming Software

[OBS Studio](https://obsproject.com/download) is free and runs on Windows, macOS, and Linux. [Streamlabs Desktop](https://streamlabs.com/desktop-app) is a free alternative for Windows and macOS. Both stream to Twitch and YouTube.

To show the game in OBS Studio, add a source that captures its window: **Window Capture** on Windows, **macOS Screen Capture** on macOS, and **Window Capture (PipeWire)** or **Window Capture (Xcomposite)** on Linux.

## ⚙️ Stream Settings

**Name:** Include "GnollHack" in your stream name. It can be something like "GnollHack Tournament Play".

**Category:** Choose **NetHack** on Twitch and **Gaming** on YouTube.

## 🎞️ Frame Rate

GnollHack's animations are timed for 40 frames per second. The map is drawn at the **Map FPS** setting in [[Settings]], which by default follows the display: 60 FPS on 60 Hz and 120 Hz displays, and 45 FPS on the 90 Hz screen of the Steam Deck OLED. At 60 FPS, the tiles animate 30 times a second, so a 30 FPS stream misses none of their frames. 60 FPS makes scrolling, movement, and floating text smoother, and takes about 1.5 times the bit rate.

Motion looks even when the video's frame rate divides the Map FPS evenly. Use Map FPS 30, 60, or 90 for a 30 FPS video, and 60 for a 60 FPS video. On a Steam Deck OLED, set Map FPS to 30 or 90 before you stream at 30 FPS. A 144 Hz or 165 Hz monitor offers no such value, so set it to 60 Hz or 120 Hz in the operating system's display settings while you stream or record.

## 🎬 Live Stream Settings

The map's text and tiles are small, and most turns have little motion, so a sharp picture matters more than a high frame rate. Pick the resolution from your screen, then the bit rate from your upload speed. A stream that never drops frames is better than a sharper one that does.

### Resolution

In OBS Studio, set these under **Settings** → **Video**: **Base (Canvas) Resolution** to your screen's resolution, **Output (Scaled) Resolution** from the table, **Downscale Filter** to **Lanczos**, and **Common FPS Values** to **30**.

| Device and screen | Output resolution | Notes |
|---|---|---|
| **Computer, 1366×768 or 1600×900** | 1280×720 | |
| **Computer, 1920×1080** | 1920×1080 | 1280×720 when your upload speed is under 8 Mbps. |
| **Computer, 2560×1440** | 1920×1080 | 2560×1440 on YouTube, with an upload speed of 30 Mbps or more. |
| **Computer, 3840×2160, display scaling 150% or more** | 1920×1080 | 2560×1440 on YouTube, with an upload speed of 30 Mbps or more. |
| **Computer, 3840×2160, display scaling 100% or 125%** | 1920×1080 | The game's text is drawn small and blurs when the stream scales it down. Raise **Screen Scale** in [[Settings]], or the display scaling to 200%. |
| **Computer with a 16:10 or taller screen, such as 1920×1200, 2560×1600, or a MacBook** | 1920×1080 | Set the canvas to 1920×1080 too, and fit the game into it with **Transform** → **Fit to Screen**. This leaves narrow bars at the sides. |
| **Steam Deck, 1280×800** | 1280×800 | The Deck's own resolution, so nothing is scaled. Set the canvas to 1280×800 too. Stream from Desktop Mode with OBS Studio, installed from the Discover app. Viewers see narrow bars at the sides. When the Deck is docked to a monitor, use the computer rows for that monitor. |
| **Phone or tablet, mirrored to a computer** | 1280×720 | Hold the device sideways. The game's text is sized for a small screen, so 1280×720 stays readable. Mirror an Android device with [scrcpy](https://github.com/Genymobile/scrcpy) over USB. Connect an iPhone or iPad to a Mac with a cable, and add it in OBS Studio as a **Video Capture Device**. |
| **Phone or tablet, streaming app on the device** | 1280×720, if the app lets you choose | Hold the device sideways, use Wi-Fi, and turn on Do Not Disturb so that notifications do not appear on the stream. |

### Bit Rate

Measure your upload speed with a speed test on the device you stream from, at the time of day you stream. Keep the bit rate at about three quarters of that speed or less, so that dips in the connection and other traffic in your home do not drop frames. The values follow [Twitch's Broadcasting Guidelines](https://help.twitch.tv/s/article/broadcasting-guidelines) and YouTube's [live encoder settings](https://support.google.com/youtube/answer/2853702), with the YouTube values between its minimum and recommended bit rates.

| Upload speed | Twitch | YouTube |
|---|---|---|
| **Under 4 Mbps** | Record and upload a video instead | Record and upload a video instead |
| **4–5 Mbps** | 1280×720, 30 FPS, 3000 kbps | 1280×720, 30 FPS, 3000 kbps |
| **5–8 Mbps** | 1280×720, 30 FPS, 3000 kbps | 1280×720, 30 FPS, 3500 kbps |
| **8–12 Mbps** | 1920×1080, 30 FPS, 4500 kbps | 1920×1080, 30 FPS, 5500 kbps |
| **12–20 Mbps** | 1920×1080, 30 FPS, 6000 kbps | 1920×1080, 30 FPS, 8500 kbps |
| **20–30 Mbps** | 1920×1080, 30 FPS, 6000 kbps | 1920×1080, 30 FPS, 14000 kbps |
| **30 Mbps or more** | 1920×1080, 30 FPS, 6000 kbps | 2560×1440, 30 FPS, 21000 kbps from a 2560×1440 or 3840×2160 screen, otherwise 1920×1080, 30 FPS, 14000 kbps |

Never stream at a higher resolution than your screen's: A 1366×768 screen stays at 1280×720 on any connection. The Steam Deck's 1280×800 takes about 10% more than 1280×720, so use 3500 kbps where the table says 3000 kbps. Twitch's guidelines stop at 6000 kbps, and they give the same bit rate for 1920×1080 at 60 FPS, so on 12 Mbps or more you can choose 60 FPS on Twitch if smooth movement matters more to you than the sharpest text.

### Encoder and Audio

- **Encoder:** The graphics hardware's encoder, which leaves the processor to the game: NVIDIA NVENC, AMD, Intel Quick Sync, or Apple VideoToolbox, and VA-API on the Steam Deck. The x264 encoder works when the processor has power to spare. Start with its **veryfast** preset.
- **Rate control:** CBR (constant bit rate), which both Twitch and YouTube ask for.
- **Keyframe interval:** 2 seconds.
- **Audio:** AAC, 128 kbps, stereo. Twitch allows at most 160 kbps.
- **Dropped frames:** Watch the **Stats** dock in OBS Studio during the first minutes of a stream. If frames drop, move one row down in the bit rate table.

## 📼 Recorded Video Settings

A video that you record and upload to YouTube is not limited by your upload speed, so record at your screen's resolution and at 60 FPS. YouTube asks for videos to be uploaded at the frame rate they were recorded at.

In OBS Studio, under **Settings** → **Output**, set **Recording Quality** to **Indistinguishable Quality, Large File Size** and **Recording Format** to **MKV**. An MKV file survives a crash. Turn it into an MP4 file with **File** → **Remux Recordings** before you upload it. If you edit the video, export it as MP4 with H.264 at the bit rate in the table, which is YouTube's [recommended upload bit rate](https://support.google.com/youtube/answer/1722171).

| Recorded on | Resolution | FPS | Bit rate | Notes |
|---|---|---|---|---|
| **Computer, 1366×768 or 1600×900** | 1280×720 | 60 | 7.5 Mbps | |
| **Computer, 1920×1080** | 1920×1080 | 60 | 12 Mbps | |
| **Computer, 2560×1440** | 2560×1440 | 60 | 24 Mbps | |
| **Computer, 3840×2160** | 3840×2160 | 60 | 53–68 Mbps | With display scaling of 100% or 125%, raise **Screen Scale** in [[Settings]] so that the text stays readable on smaller screens. |
| **Computer with a 16:10 or taller screen** | 1920×1080 or 2560×1440 | 60 | 12 or 24 Mbps | Fit the game into a 16:9 canvas, as for streaming. |
| **Steam Deck LCD** | 1280×800 | 60 | 7.5 Mbps | |
| **Steam Deck OLED** | 1280×800 | 30 | 5 Mbps | Set Map FPS to 30 or 90 first. |
| **Phone or tablet, sideways** | 1920×1080 | 60 | 12 Mbps | Mirrored to a computer, as for streaming. The device's own screen recorder also works: Upload its file as it is. |
| **Phone, upright, for YouTube Shorts** | 1080×1920 | 60 | 12 Mbps | Shorts are up to 3 minutes long. The phone's own screen recorder is enough. [[Stream Kit]] has portrait music credit images. |

## 🔊 Game Audio

The game has separate volume sliders for **Music**, **Ambient**, **Dialogue**, **Effects**, and **Interface** sounds, under Volume Settings in [[Settings]]. Lower **Music** to keep your voice easy to hear.

With **Music** and **Ambient** both at 0, none of Eric Matyas's music plays and no music credit is needed, while voices and effects still play. **Music** at 0 alone is not enough: One of his tracks, *Hazy Darkness*, is part of the ambient sound in the Valley of the Dead, in graveyards, and in deserted shops.

## 🎵 Music Credits

23 of the game's music tracks are by Eric Matyas, and his license requires a credit. The main menu already plays his music, so credit him in every stream and video that has the music on:

- **Live stream:** Show the credit image from [[Stream Kit]] during the stream, for example in a starting or ending scene, or say "Music by Eric Matyas, www.soundimage.org".
- **Video:** Show the credit in the video itself, for example at the end. A credit only in the description is not enough. The credit image from [[Stream Kit]] names all of his tracks that play in the game, so you do not need to pick out the ones your video uses. If you write your own credit, name the tracks of his that the video uses, because the game also has music by other composers. [[Music]] lists where each track plays.

**Vault** → **Sound Tracks** in the game lists the tracks you have heard, with their composers. It leaves out two of his tracks: *A Meadow of Mysteries*, which plays on the Gnoll Overseer page, and *Hazy Darkness*.

The 14 tracks by Avalkis were composed for GnollHack. A credit for them is welcome but not required: "Music by Avalkis, composed for GnollHack".

## 🧝 The Elven Bard's Song

The license does not cover one song, *A Elbereth Gilthoniel*, or its words, which the game shows on screen while it plays. The Elven Bard Lindisse sings it only when you chat with her and ask her to sing a song, so do not ask her while you stream or record.

The song plays at the **Dialogue** volume, so turning the music off does not silence it. It stops when you close the window with its words. After you have heard it, it is also in the **Sound Tracks** list of the Vault, and a replay of that game plays it again.

## 🖼️ Thumbnails and Logos

You may use screenshots of the game in thumbnails, overlays, and channel art for your streams and videos. Emotes and merchandise are not covered. The [[Press Kit]] has the logos and key art, with the terms for using them, and [[Stream Kit]] has the music credit images.

## 📺 Twitch

Turn on **Store Past Broadcasts** in Stream Settings in the Creator Dashboard on the web, before you go live. Otherwise, Twitch does not save your streams. The setting is not in the mobile app.

Twitch keeps past broadcasts for 7 days, 14 days for Affiliates, and 60 days for Partners, Prime, and Turbo users. To keep one longer, download it in **Video Producer**.

### Muted VODs

If Twitch mutes part of a VOD, you can appeal:

1. Open **Video Producer** in your dashboard and open the menu of the muted video.
2. Note the track that Twitch names for each muted part, and look it up in the schedules of the license.
3. Select the tracks and choose the reason **I have permission from all applicable rights holders to use the audio and distribute it on Twitch as part of my video**.
4. Confirm, attest that you have the right to use the audio, and submit. Twitch asks for your full legal name and address.

Twitch reviews the appeal and emails you the outcome. Appeals are for VODs only. Please also tell us which track was muted and which rights holder Twitch named, through [[Contact Information]]: We can confirm the license and follow up on wrong claims.

## ▶️ YouTube

Enabling live streaming on a channel for the first time can take up to 24 hours, so do it a day before your first stream: select **Create** → **Go live** in YouTube Studio.

YouTube saves streams shorter than 12 hours automatically. A longer stream may not be saved at all, so divide long games into several streams. **Enable DVR**, under Additional settings in your stream settings, lets viewers pause and rewind while you are live.

If a video gets a claim on the game's music, dispute it on the grounds that you have a license. For a track by Avalkis, cite the [[Streaming and Video License]]. For a track by Eric Matyas, cite his [Soundimage International Public License](https://soundimage.org/sample-page/) and confirm that you credited him.
