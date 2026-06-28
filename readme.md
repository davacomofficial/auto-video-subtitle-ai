# 🎬 Auto Video Subtitle AI

AI-powered automatic subtitle generator using Faster-Whisper and FFmpeg.

Upload video → AI transcription → Subtitle rendering → Download final video 🔥

---

# ✨ Features

- 🤖 AI Subtitle Generation
- ⚡ Faster-Whisper Integration
- 🕒 Word-by-Word Timestamps
- 🎨 Burn Subtitle Directly into Video
- 🌙 Modern Glassmorphism UI
- 🇮🇩 Indonesian Language Optimized
- 📦 Automatic AI Model Download
- ✨ Animated Loading Overlay
- 🎬 FFmpeg Video Rendering

---

# 📸 Workflow

```text
Upload Video
      ↓
Extract Audio
      ↓
AI Transcription
      ↓
Generate Subtitle
      ↓
Render Final Video
      ↓
Download Result
```

---

# 🧠 Tech Stack

- Python
- Flask
- Faster-Whisper
- FFmpeg
- HTML
- CSS
- JavaScript

---

# 📦 Requirements

Install these first:

- Python 3.10+
- FFmpeg
- Git

---

# ⚡ Install FFmpeg

## Windows

Download FFmpeg:

```text
https://ffmpeg.org/download.html
```

Extract FFmpeg.

Add FFmpeg `bin` folder to Windows PATH.

Example:

```text
C:\ffmpeg\bin
```

Check installation:

```bash
ffmpeg -version
```

---

# 🚀 Installation

Clone repository:

```bash
git clone https://github.com/davacomofficial/auto-video-subtitle-ai.git
```

Open project:

```bash
cd auto-video-subtitle-ai
```

---

# ▶️ Run Project

Simply run:

```bash
start.bat
```

The starter automatically:

- Creates virtual environment
- Installs requirements
- Activates venv
- Starts Flask server

---

# 🤖 Whisper Model

This project uses:

```python
large-v3
```

The model automatically downloads on first startup.

First run may take several minutes depending on internet speed.

Model cache location:

```text
C:\Users\YOUR_USERNAME\.cache\huggingface\
```

---

# 📁 Project Structure

```bash
auto-video-subtitle-ai/
│
├── app.py
├── start.bat
├── requirements.txt
│
├── font/
│   └── Montserrat-Bold.ttf
│
├── templates/
│   └── index.html
│
├── static/
│   ├── uploads/
│   └── outputs/
```

---

# 📌 Notes

- FFmpeg must be installed globally
- First startup is slower because AI model downloads
- `large-v3` requires decent CPU/RAM
- Recommended for desktop/server usage

You can replace the model for lighter hardware usage:

```python
model = WhisperModel("medium")
```

---

# 🌟 Future Improvements

- Real-time progress tracking
- Multi-language subtitle support
- Subtitle style customization
- GPU acceleration
- Drag & drop upload
- SRT export
- Live preview editor

---

# 📄 License

Free to use for learning and personal projects.