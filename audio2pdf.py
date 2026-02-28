#!/usr/bin/env python3
"""
audio2pdf - Transcribe audio files to PDF using local Whisper.

A simple CLI tool that converts audio files to PDF transcriptions
using OpenAI's Whisper model locally - no API key required!
"""

import argparse
import sys
from pathlib import Path

try:
    import whisper
    from reportlab.lib.pagesizes import letter
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
    from reportlab.lib.styles import getSampleStyleSheet
    from reportlab.lib.units import inch
except ImportError as e:
    print(f"Error: Missing dependency - {e}")
    print("Install with: pip install openai-whisper reportlab")
    sys.exit(1)


def transcribe_audio(audio_path: Path, model_size: str = "tiny") -> dict:
    """Transcribe audio using local Whisper model."""
    print(f"🎙️  Loading Whisper model '{model_size}'...")
    model = whisper.load_model(model_size)
    
    print(f"📝 Transcribing: {audio_path.name}")
    result = model.transcribe(str(audio_path))
    
    return result


def create_pdf(text: str, output_path: Path, title: str = None) -> None:
    """Create PDF from transcription text."""
    print("📄 Generating PDF...")
    
    doc = SimpleDocTemplate(
        str(output_path),
        pagesize=letter,
        rightMargin=72,
        leftMargin=72,
        topMargin=72,
        bottomMargin=18
    )
    
    styles = getSampleStyleSheet()
    story = []
    
    # Title
    display_title = title or f"Transcription: {output_path.stem}"
    story.append(Paragraph(display_title, styles['Title']))
    story.append(Spacer(1, 0.2*inch))
    
    # Content
    paragraphs = text.split('\n')
    for para in paragraphs:
        if para.strip():
            story.append(Paragraph(para.strip(), styles['Normal']))
            story.append(Spacer(1, 0.1*inch))
    
    doc.build(story)


def main():
    parser = argparse.ArgumentParser(
        description="Transcribe audio files to PDF using local Whisper",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s audio.mp3
  %(prog)s audio.mp3 -o output.pdf
  %(prog)s audio.mp3 --model base --title "My Recording"
        """
    )
    
    parser.add_argument(
        "audio_file",
        type=Path,
        help="Path to audio file (mp3, wav, m4a, etc.)"
    )
    
    parser.add_argument(
        "-o", "--output",
        type=Path,
        default=None,
        help="Output PDF path (default: <audio_file>.pdf)"
    )
    
    parser.add_argument(
        "--model",
        choices=["tiny", "base", "small", "medium", "large"],
        default="tiny",
        help="Whisper model size (default: tiny)"
    )
    
    parser.add_argument(
        "--title",
        type=str,
        default=None,
        help="Custom title for the PDF"
    )
    
    parser.add_argument(
        "--language",
        type=str,
        default=None,
        help="Language code (e.g., 'en', 'zh', auto-detect if not specified)"
    )
    
    args = parser.parse_args()
    
    # Validate input file
    if not args.audio_file.exists():
        print(f"❌ Error: File not found: {args.audio_file}")
        sys.exit(1)
    
    # Set default output path
    if args.output is None:
        args.output = args.audio_file.with_suffix('.pdf')
    
    # Ensure output directory exists
    args.output.parent.mkdir(parents=True, exist_ok=True)
    
    # Transcribe
    try:
        result = transcribe_audio(args.audio_file, args.model)
        text = result["text"].strip()
        word_count = len(text.split())
        detected_lang = result.get("language", "unknown")
        
        print(f"✅ Transcribed {word_count} words (language: {detected_lang})")
        
        # Create PDF
        create_pdf(text, args.output, args.title)
        print(f"✅ PDF saved: {args.output}")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
