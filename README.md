# 🎥 YouTube Downloader (MP3 / MP4)

A simple Python project to download YouTube videos as MP4 (video) or MP3 (audio only) with a progress bar.
Built using pytubefix, pydub, and tqdm.

# ⚠️ Prerequisite: Install FFmpeg

This project requires FFmpeg for audio conversion. Install it before running the script.

- Windows:

1. Download FFmpeg from ffmpeg.org

2. Extract it → copy the bin folder path (e.g., C:\ffmpeg\bin)

3. Add it to System Environment Variables → PATH

4. Restart terminal / PyCharm

- Linux (Debian/Ubuntu):
  ``` bash
  sudo apt update && sudo apt install ffmpeg
  ```
- macOS (Homebrew):
  ```bash
  brew install ffmpeg
  ```
- Verify installation:
  ```bash
  ffmpeg -version
  ```

# 🚀 Features

- 📥 Download videos in highest MP4 quality

- 🎵 Extract and save MP3 audio

- 📊 Real-time progress bar for downloads

- 🗂️ Automatic file conversion with pydub

- 🛑 Handles keyboard interrupts gracefully

# 🛠️ Installation

1. Clone Repository
   ```bash
      git clone https://github.com/your-username/yt-downloader.git
      cd yt-downloader
   ```
2. Install Dependencies
   ```bash
      pip install pytubefix tqdm pydub
   ```
# ▶️ Usage

Run the script:
   ```bash
      python main.py
   ```
Enter the YouTube URL and choose format:
```yaml
Enter url: https://youtu.be/example
Mp3 or Mp4: mp3
```

# ✅ Output:

- MP3 → saved as video-title.mp3

- MP4 → saved as video-title.mp4

# 📂 Example Output
```yaml
Enter url: https://youtu.be/abcd1234
Mp3 or Mp4: mp3
Title: My Favorite Song
Views: 123456
Downloading: 100%|███████████████████████████████| 4.5M/4.5M [00:05<00:00, 900kB/s]
MP3 saved as: My Favorite Song.mp3
```

# 🧑‍💻 Technologies Used

- Python 3

- pytubefix

- pydub

- tqdm

- ffmpeg

# ⚠️ Disclaimer

This project is for educational purposes only.
Downloading copyrighted material from YouTube may violate YouTube’s Terms of Service.
Use this tool responsibly.

If you like this project, give it a star ⭐ on GitHub!
