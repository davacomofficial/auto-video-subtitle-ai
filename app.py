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

# 🔥 model
model = WhisperModel(
    "large-v3",
    compute_type="int8",
    cpu_threads=4,
    num_workers=1
)

# ===============================
# CLEAN TEXT
# ===============================
def clean_word(text):
    text = text.strip().lower()
    text = re.sub(r'^[^a-z0-9]+|[^a-z0-9]+$', '', text)
    return text

# ===============================
# BUILD DRAWTEXT (🔥 FIXED TOTAL)
# ===============================
def build_drawtext_filter(words):
    filters = []

    for i, w in enumerate(words):
        txt = w["text"]

        start = w["start"] + 0.05

        # 🔥 KUNCI UTAMA: matiin kata lama saat kata baru muncul
        if i < len(words) - 1:
            end = words[i + 1]["start"] + 0.02
        else:
            end = w["end"] + 0.3  # kata terakhir

        # 🔥 anti flicker (super penting)
        if (end - start) < 0.15:
            end = start + 0.15

        # escape ffmpeg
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
            "y=h-360:"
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
                "-af", "highpass=f=200,lowpass=f=3000",
                "-vn",
                audio_path
            ], check=True)

            # ===============================
            # TRANSCRIBE
            # ===============================
            segments, _ = model.transcribe(
                audio_path,
                word_timestamps=True,
                language="id",
                beam_size=5,
                best_of=5,
                temperature=0,
                vad_filter=True
            )

            # ===============================
            # CLEAN WORDS
            # ===============================
            words = []

            for segment in segments:
                for word in segment.words:
                    txt = clean_word(word.word)

                    if not txt:
                        continue

                    words.append({
                        "start": float(word.start),
                        "end": float(word.end),
                        "text": txt
                    })

            # ===============================
            # BUILD FILTER
            # ===============================
            video_rel = video_path.replace("\\", "/")
            output_rel = output_path.replace("\\", "/")

            filter_complex = build_drawtext_filter(words)

            # ===============================
            # RENDER VIDEO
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