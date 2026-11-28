"""Transcribe video/audio to word-level timestamp JSON using faster-whisper."""
import argparse
import json
from pathlib import Path
from faster_whisper import WhisperModel


def main() -> None:
    parser = argparse.ArgumentParser(description="Output word-level timestamp JSON via faster-whisper.")
    parser.add_argument("input", help="Path to input video or audio file")
    parser.add_argument("-o", "--output", default=None, help="Output JSON path (default: work/<stem>_words.json)")
    parser.add_argument("--model", default="small", help="Whisper model size: tiny, base, small, medium (default: small)")
    parser.add_argument("--language", default=None, help="Optional language code (e.g. hi, en)")
    args = parser.parse_args()

    src = Path(args.input)
    out_path = Path(args.output) if args.output else Path("work") / f"{src.stem}_words.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)

    model = WhisperModel(args.model, device="cpu", compute_type="int8")
    segments, info = model.transcribe(str(src), word_timestamps=True, language=args.language)

    words = []
    full_segments = []
    for seg in segments:
        seg_words = []
        if seg.words:
            for w in seg.words:
                entry = {"word": w.word.strip(), "start": round(w.start, 3), "end": round(w.end, 3)}
                words.append(entry)
                seg_words.append(entry)
        full_segments.append({
            "start": round(seg.start, 3),
            "end": round(seg.end, 3),
            "text": seg.text.strip(),
            "words": seg_words,
        })

    payload = {"language": info.language, "duration": round(info.duration, 3), "words": words, "segments": full_segments}
    out_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Language: {info.language} | Words: {len(words)} | Saved: {out_path}")


if __name__ == "__main__":
    main()
