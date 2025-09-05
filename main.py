import os
from pytubefix import YouTube
from tqdm import tqdm
import sys
from pydub import AudioSegment
import re
from string import punctuation

# Progress bar variables
pbar = None
last_bytes = 0


def safe_name(name):
    safe = re.sub(r'[\\/*?:"<>|]', "", name)
    return safe


def on_progress(streams, chunk, bytes_remaining):
    global pbar, last_bytes
    total_size = streams.filesize
    bytes_downloaded = total_size - bytes_remaining
    chunk_size = bytes_downloaded - last_bytes
    last_bytes = bytes_downloaded
    if pbar is None:
        pbar = tqdm(total=total_size, unit="B", unit_scale=True, desc="Downloading")
    pbar.update(chunk_size)
    if bytes_remaining == 0:
        pbar.close()
        pbar = None
        last_bytes = 0


try:
    url = input("Enter url: ").strip()
    choice = input("Mp3 or Mp4: ").lower()
    yt = YouTube(url, on_progress_callback=on_progress)

    if choice == "mp3":
        print(f"Title: {yt.title}")
        print(f"Views: {yt.views}")
        safe_title = safe_name(yt.title)
        # Download original audio (mp4/webm)
        stream = yt.streams.filter(only_audio=True).first()
        out_file = stream.download(filename=f"{safe_title}.mp4")  # keep original format

        mp3_file = f"{safe_title}.mp3"
        AudioSegment.from_file(out_file).export(mp3_file, format="mp3")

        os.remove(out_file)
        print(f"MP3 saved as: {mp3_file}")

    elif choice == "mp4":
        print(f"Title: {yt.title}")
        print(f"Views: {yt.views}")
        stream = yt.streams.get_highest_resolution()
        stream.download()
        print("MP4 downloaded successfully!")
except Exception as e:
    print(e)
    sys.exit(1)
except KeyboardInterrupt as e:
    print(f"Code Ended{e}")