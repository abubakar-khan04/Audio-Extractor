Audio Extractor
===============

Extracts a video file's audio track and saves it as an MP3 in this folder.

Requirements
------------
- Python 3.10 or newer
- FFmpeg available on your system path (required by MoviePy for MP3 output)

Setup and Run (Windows PowerShell)
----------------------------------
1. Open PowerShell in this folder.
2. Create a local virtual environment:
   python -m venv .venv
3. Activate it:
   .\.venv\Scripts\Activate.ps1
4. Install this project's dependencies:
   python -m pip install -r requirements.txt
5. Run the script:
   python audio_extractor.py

Enter the full path of the video file when asked. Generated audio files and
the virtual environment are ignored by Git.
