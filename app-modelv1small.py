import os
import re
import uuid
import subprocess
from flask import Flask, render_template, request, send_from_directory
from faster_whisper import WhisperModel

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
OUTPUT_FOLDER = "static/outputs"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

model = WhisperModel("small", compute_type="int8")


# ===============================
# CLEAN TEXT (AMAN)
# ===============================
def clean_word(text):
    text = text.strip().lower()
    # hapus simbol di depan & belakang saja
    text = re.sub(r'^[^a-z0-9]+|[^a-z0-9]+$', '', text)
    return text


# ===============================
# BUILD DRAWTEXT FILTER
# ===============================
def build_drawtext_filter(words):
    filters = []

    for w in words:
        txt = w["text"]
        if not txt:
            continue

        start = w["start"]
        end = w["end"]

        # escape karakter spesial ffmpeg
        txt = txt.replace(":", "\\:").replace("'", "\\'")

        f = (
    "drawtext="
    "fontfile=font/Montserrat-Bold.ttf:"
    "text='{txt}':"
    "fontcolor=yellow:"
    "fontsize=86:"
    "borderw=3:"
    "bordercolor=black:"
    "x=(w-text_w)/2:"
    "y=h-240:"
    "enable='between(t,{start},{end})'"
).format(txt=txt, start=start, end=end)

        filters.append(f)

    return ",".join(filters)


# ===============================
# ROUTE
# ===============================
@app.route("/", methods=["GET", "POST"])
def index():
    video_url = None

    if request.method == "POST":
        file = request.files.get("video")

        if not file or file.filename == "":
            return "Upload video dulu bro 😆"

        filename = str(uuid.uuid4()) + ".mp4"

        video_path = os.path.join(UPLOAD_FOLDER, filename)
        file.save(video_path)

        audio_path = video_path.replace(".mp4", ".mp3")
        output_path = os.path.join(OUTPUT_FOLDER, filename)

        try:
            # ===============================
            # EXTRACT AUDIO
            # ===============================
            subprocess.run([
                "ffmpeg", "-y",
                "-i", video_path,
                "-q:a", "0",
                "-map", "a",
                audio_path
            ], check=True)

            # ===============================
            # TRANSCRIBE
            # ===============================
            segments, _ = model.transcribe(
                audio_path,
                word_timestamps=True,
                language="id",
                beam_size=5
            )

            # ===============================
            # CLEAN WORDS
            # ===============================
            words = []
            for segment in segments:
                for word in segment.words:
                    clean_text = clean_word(word.word)
                    if not clean_text:
                        continue

                    words.append({
                        "start": word.start,
                        "end": word.end,
                        "text": clean_text
                    })

            # ===============================
            # BUILD FILTER
            # ===============================
            video_rel = video_path.replace("\\", "/")
            output_rel = output_path.replace("\\", "/")

            filter_complex = build_drawtext_filter(words)

            # ===============================
            # RENDER VIDEO (DRAW TEXT)
            # ===============================
            subprocess.run([
                "ffmpeg", "-y",
                "-i", video_rel,
                "-vf", filter_complex,
                "-c:a", "copy",
                output_rel
            ], check=True)

            video_url = f"/static/outputs/{filename}"

        except Exception as e:
            return f"Error bro: {str(e)}"

        finally:
            if os.path.exists(audio_path):
                os.remove(audio_path)

    return render_template("index.html", video_url=video_url)


# ===============================
# DOWNLOAD
# ===============================
@app.route("/static/outputs/<filename>")
def output_file(filename):
    return send_from_directory(OUTPUT_FOLDER, filename)


# ===============================
# RUN
# ===============================
if __name__ == "__main__":
    app.run(debug=True)