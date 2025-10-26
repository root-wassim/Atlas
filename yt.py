from pytubefix import YouTube
from pytubefix.cli import on_progress
import subprocess

def main():
    url = input("🎥 Enter YouTube URL: ").strip()
    yt = YouTube(url, on_progress_callback=on_progress)
    print(f"Title: {yt.title}")

    video = yt.streams.filter(adaptive=True, only_video=True).order_by("resolution").desc().first()
    audio = yt.streams.filter(adaptive=True, only_audio=True).order_by("abr").desc().first()
    if not (video and audio):
        print("Adaptive streams not found; downloading highest combined stream.")
        yt.streams.get_highest_resolution().download()
        return

    video.download(filename="video_temp.mp4")
    audio.download(filename="audio_temp.mp4")
    subprocess.run(["ffmpeg", "-y", "-i", "video_temp.mp4", "-i", "audio_temp.mp4", "-c", "copy", "final_output.mp4"])
    print("✅ Download and merge completed. Saved as final_output.mp4")

if __name__ == "__main__":
    main()
