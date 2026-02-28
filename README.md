# audio2pdf

Transcribe audio files to PDF using local Whisper - no API key required!

## Features

- 🎙️ **Local transcription** using OpenAI Whisper (no API key needed)
- 📄 **PDF output** with clean formatting
- 🚀 **Multiple models** (tiny, base, small, medium, large)
- 🌍 **Auto language detection**
- ⚡ **Fast and private** - everything runs on your machine

## Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/audio2pdf.git
cd audio2pdf

# Create virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Usage

```bash
# Basic usage
python audio2pdf.py audio.mp3

# Specify output file
python audio2pdf.py audio.mp3 -o notes.pdf

# Use larger model for better accuracy
python audio2pdf.py audio.mp3 --model base

# Custom title
python audio2pdf.py audio.mp3 --title "Meeting Notes"

# Specify language
python audio2pdf.py audio.mp3 --language en
```

## Model Sizes

| Model | Size | Speed | Accuracy |
|-------|------|-------|----------|
| tiny | ~75 MB | Fastest | Good |
| base | ~150 MB | Fast | Better |
| small | ~500 MB | Medium | Very Good |
| medium | ~1.5 GB | Slow | Excellent |
| large | ~3 GB | Slowest | Best |

## Requirements

- Python 3.8+
- ~100MB RAM (tiny model) to ~4GB RAM (large model)

## License

MIT
