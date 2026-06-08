# 🎸 RockinPy

[cite_start]**RockinPy** is a lightweight, open-source, and highly customizable music application for Android[cite: 6, 8]. [cite_start]Built with Python and the Kivy framework, it combines a sleek Material Design 3 interface with powerful local and online music management capabilities[cite: 6, 8, 11].

---

## ✨ Key Features

* [cite_start]**🎵 Advanced Local Music Player:** Play your favorite local audio files in MP3, WAV, FLAC, and OGG formats[cite: 10]. [cite_start]It features comprehensive playback controls (Play, Pause, Stop, Next, Previous), alongside Repeat (Off/Single/All) and Shuffle modes[cite: 10].
* [cite_start]**🌐 Integrated YouTube Downloader:** Seamlessly download audio from YouTube URLs directly within the app using `yt-dlp`[cite: 10]. [cite_start]Users can choose between MP3 or WAV formats and monitor downloads via a real-time progress bar (percentage & speed) and a history tracker[cite: 10].
* [cite_start]**📤 Smart Audio Uploader & Metadata Editor:** Easily select audio files from your Android device using the File Manager[cite: 10]. [cite_start]The app automatically reads metadata (ID3 tags) using `mutagen`, allows for manual editing of the title, artist, album, and genre, and supports batch uploads[cite: 10].
* [cite_start]**📚 Efficient Library Management:** Organize your collections with an offline SQLite database capable of handling up to 10,000 songs without a significant performance drop[cite: 11]. [cite_start]Search and filter your collection by Artist, Album, or Playlist[cite: 10].
* [cite_start]**🎨 Sleek Dark Theme UI:** Designed with KivyMD, the app features an intuitive Material Design 3 interface customized with a dark theme and a bold red accent (`#e53935`)[cite: 69, 251]. [cite_start]It includes smooth gesture support and a 5-tab Bottom Navigation (Home, Player, Library, Downloader, Uploader)[cite: 11, 66, 67].
* [cite_start]**🔋 Optimized Performance:** Consumes 150 MB of RAM or less when idle, boasts UI response times under 300 ms, and includes background service optimizations to minimize battery usage while playing music[cite: 11].

---

## 🛠️ Tech Stack & Architecture

[cite_start]RockinPy utilizes a modified **Model-View-Controller (MVC)** architecture specifically adapted for Kivy[cite: 21].

* [cite_start]**Core / Frameworks:** Python, Kivy, KivyMD [cite: 6, 52]
* [cite_start]**Audio & Media:** `pygame.mixer` (playback), `yt-dlp` (downloading), `mutagen` (metadata) [cite: 52]
* [cite_start]**Database:** SQLite3 (Android Internal Storage) [cite: 11, 26]
* [cite_start]**Packaging:** Buildozer [cite: 47, 51]
* [cite_start]**Compatibility:** Android 8.0 - 14 (API 26-34) on ARM64 & ARMv7 architectures [cite: 11]

---

## 🚀 Build and Installation

[cite_start]To build the APK from the source code, you will need to set up the Android build environment using Buildozer[cite: 47, 50].

### Prerequisites
Install Buildozer using pip:
```bash
pip install buildozer
