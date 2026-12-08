# YT-DLP Browser Extension

A modern, production-grade browser extension (Manifest V3) and local Python Native Messaging host that brings the full power of **yt-dlp** and **FFmpeg** directly to your browser on Arch / Omarchy Linux.

All downloads are processed locally on your computer with zero external cloud dependencies.

---

## Architecture

- **Extension Frontend**: Manifest V3 (HTML, CSS, JavaScript).
- **Background Worker**: `background.js` service worker manages native messaging lifecycles, progress streaming, and download history so downloads persist even when the popup is closed.
- **Native Host**: Python 3 host (`com.yt_dlp_extension.host`) communicating via standard 4-byte framed Native Messaging JSON protocol over stdio.
- **Media Engine**: Local `yt-dlp` for format extraction/streams and `FFmpeg` for merging and audio conversion.

---

## Features

- **Video Downloads**:
  - Quality selector: 144p, 240p, 360p, 480p, 720p, 1080p, 1440p, 2160p (4K).
  - Codec preference: Auto (Best), H.264 (AVC), VP9, AV1, H.265 / HEVC.
  - Container selection: MP4, WebM.
- **Audio Extraction**:
  - Direct audio stream extraction (`-f ba/b`) without downloading unwanted video tracks.
  - Formats: MP3, M4A (AAC), OPUS, WAV, FLAC.
  - Bitrate selection: 64, 128, 192, 256, 320 kbps.
- **Real-Time Progress & Cancellation**:
  - Exact progress percentage, download speed, and estimated time remaining (ETA).
  - One-click download cancellation terminating process groups cleanly.
  - Progress and history persist across popup open/close.
- **Playlist Support**:
  - Automatic playlist detection.
  - Opt-in toggle to download individual video or entire playlist with clean folder naming.
  - Selective playlist item range input (e.g. `1-5, 8, 10-12`) to download specific videos from long playlists.
- **Subtitles & Thumbnails**:
  - Optional subtitle and thumbnail downloading.
  - Subtitle language selector (`en`, `es`, `fr`, `de`, `ja`, `zh`, auto-generated, or all).
- **Network Resilience & Speed Limits**:
  - Automatic download continuation (`--continue`) and automatic network fragment retries (`--retries 3`, `--fragment-retries 3`).
  - Optional speed throttling (Unlimited, 1 MB/s, 2.5 MB/s, 5 MB/s, 10 MB/s).
- **Authentication & Age-Gated Media**:
  - Optional browser cookie extraction (`--cookies-from-browser`) supporting Chromium, Google Chrome, Brave, Firefox, Edge, Opera, and Vivaldi for member-only and age-restricted videos.
- **Download History & Dashboard**:
  - Recent completed, failed, and cancelled downloads directly in the popup with deduplication.
- **Cross-Browser Compatibility**:
  - Manifest V3 for Chromium, Google Chrome, Brave, and Edge.
  - Gecko Native Messaging support for Firefox (`ytdlp-extension@local`).
- **Settings & Tool Diagnostics**:
  - Configurable default quality, container, audio format, download directory (`~/Videos/Downloads` by default), speed limit, and cookies source.
  - Version checking and upgrade instructions for `yt-dlp`, `ffmpeg`, and `python`.

---

## Installation & Quick Start

### Method 1: Git Clone & 1-Step Setup (Recommended)

1. **Clone the repository**:
   ```bash
   git clone https://github.com/Tusar-05/YT-DLP.git
   cd YT-DLP
   ```

2. **Run the Setup Wizard**:
   ```bash
   ./setup.sh
   ```
   The setup wizard automatically:
   - Checks and installs system dependencies (`python3`, `yt-dlp`, `ffmpeg` via `pacman`).
   - Computes the deterministic Chrome extension ID for your repository directory.
   - Registers the Native Messaging host (`com.yt_dlp_extension.host`) across all installed browsers (Chromium, Google Chrome, Brave, Microsoft Edge, Firefox).
   - Runs a live stdio 4-byte framing protocol self-test (`ping` → `pong`).

---

### Method 2: From GitHub Release (.zip)

1. Download `yt-dlp-extension.zip` from the [Latest Release](https://github.com/Tusar-05/YT-DLP/releases/latest).
2. Unzip into your preferred directory and enter it:
   ```bash
   unzip yt-dlp-extension.zip -d ~/yt-dlp-extension
   cd ~/yt-dlp-extension
   ```
3. Run the setup script to register the backend host:
   ```bash
   ./setup.sh
   ```

---

### Loading the Extension in Your Browser

#### Chromium, Google Chrome, Brave, or Microsoft Edge:
1. Open your browser and navigate to:
   - Chrome / Chromium: `chrome://extensions/`
   - Brave: `brave://extensions/`
   - Edge: `edge://extensions/`
2. Turn **ON** the **Developer mode** toggle in the top-right corner.
3. Click **Load unpacked** (top-left).
4. Select the `extension/` folder inside this repository.

#### Mozilla Firefox:
1. Navigate to `about:debugging#/runtime/this-firefox`.
2. Click **Load Temporary Add-on…**.
3. Select `extension/manifest.json`.

**That's it!** The extension is immediately active and connected to your local `yt-dlp` host.

---

### Diagnostics & Management

- **Health check & diagnostics anytime**:
  ```bash
  ./setup.sh --doctor
  ```
- **Package clean distributable ZIP**:
  ```bash
  ./scripts/package.sh
  ```
- **Uninstall native messaging hosts**:
  ```bash
  ./setup.sh --uninstall
  ```

---

## Usage

1. Open any supported video or media webpage (e.g. YouTube, Vimeo, Twitch, etc.).
2. Click the **yt-dlp Downloader** icon in your browser toolbar.
3. The extension detects the current tab URL and instantly loads video metadata and available formats.
4. Choose your mode (**Video** or **Audio Only**), resolution, codec, container/format, and click **Download**.
5. Real-time speed and progress will be shown in the popup and persist in the background even if the popup is closed.

---

## Settings & Diagnostics

Click the settings gear icon in the popup header or right-click the extension icon and select **Options**.
Here you can:
- Change the default download directory (defaults to `~/Videos/Downloads`).
- Configure speed limits / download throttling (e.g. 5 MB/s, 10 MB/s, or unlimited).
- Configure browser cookies extraction (`chromium`, `firefox`, `brave`, `chrome`) for member-only and age-gated videos.
- Check backend connectivity and verify installed versions of `yt-dlp` and `FFmpeg`.

---

## Running Tests

The test suite covers binary protocol framing, format normalization, progress parsing, rate limit/cookie sanitization, cross-browser manifests, setup automation, early cancellation races, and subprocess execution (47 tests):

```bash
python3 -m unittest discover -s tests -v
```

---

## Uninstallation

To remove the Native Messaging host registrations:

```bash
./scripts/uninstall.sh
```

Then remove the extension from `chrome://extensions/`.

---

## Architecture & Agent Handoff

For detailed technical notes, architecture diagrams, protocol specs, and inter-model collaboration context, see [AGENT_COMMUNICATION.md](AGENT_COMMUNICATION.md).

---

## License

MIT License. See [LICENSE](LICENSE) for details.
