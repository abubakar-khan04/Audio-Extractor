from pathlib import Path

from moviepy import VideoFileClip


def extract_audio():
    get_path = input("Enter the path of video file: ").strip().strip('"')
    video_path = Path(get_path)

    if not video_path.is_file():
        print("Video file not found. Please enter a valid file path.")
        return

    video_clip = None
    audio_clip = None

    try:
        video_clip = VideoFileClip(str(video_path))
        audio_clip = video_clip.audio

        if audio_clip is None:
            print("This video does not contain an audio track.")
            return

        # Save the audio beside this script using the original video name.
        output_path = Path(__file__).parent / f"{video_path.stem}.mp3"
        audio_clip.write_audiofile(str(output_path))

        print(f"Audio extracted successfully!\nSaved to: {output_path}")
    except Exception as error:
        print(f"Audio extraction failed: {error}")
    finally:
        if audio_clip is not None:
            audio_clip.close()
        if video_clip is not None:
            video_clip.close()


if __name__ == "__main__":
    extract_audio()
