"""Extract single PNG frames at specified timestamps using FFmpeg."""
import argparse
import subprocess
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description="Extract still PNG frames at exact timestamps.")
    parser.add_argument("input", help="Path to input video file")
    parser.add_argument("-t", "--timestamps", nargs="+", type=float, required=True, help="One or more timestamps in seconds (e.g. -t 4.5 12.2)")
    parser.add_argument("-o", "--out-dir", default="work/frames", help="Output directory for PNG frames (default: work/frames)")
    args = parser.parse_args()

    src = Path(args.input)
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    for ts in args.timestamps:
        out_png = out_dir / f"{src.stem}_{ts:.2f}s.png"
        cmd = [
            "ffmpeg", "-y", "-ss", f"{ts:.3f}", "-i", str(src),
            "-frames:v", "1", str(out_png), "-loglevel", "error",
        ]
        subprocess.run(cmd, check=True)
        print(f"Extracted: {out_png}")


if __name__ == "__main__":
    main()
