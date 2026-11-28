"""Detect and trim silences (>0.35s by default) from a video using FFmpeg."""
import argparse
import re
import subprocess
import sys
from pathlib import Path


def detect_silences(src: Path, noise_db: str, min_silence: float) -> list[tuple[float, float]]:
    cmd = [
        "ffmpeg", "-i", str(src),
        "-af", f"silencedetect=noise={noise_db}:d={min_silence}",
        "-f", "null", "-",
    ]
    res = subprocess.run(cmd, stderr=subprocess.PIPE, stdout=subprocess.DEVNULL, text=True)
    starts = [float(x) for x in re.findall(r"silence_start:\s*([0-9.]+)", res.stderr)]
    ends = [float(x) for x in re.findall(r"silence_end:\s*([0-9.]+)", res.stderr)]
    return list(zip(starts, ends))


def get_duration(src: Path) -> float:
    cmd = [
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", str(src),
    ]
    out = subprocess.check_output(cmd, text=True).strip()
    return float(out)


def build_keep_segments(duration: float, silences: list[tuple[float, float]], pad: float) -> list[tuple[float, float]]:
    keeps: list[tuple[float, float]] = []
    cursor = 0.0
    for s_start, s_end in silences:
        seg_end = min(duration, s_start + pad)
        if seg_end - cursor > 0.05:
            keeps.append((max(0.0, cursor), seg_end))
        cursor = max(cursor, s_end - pad)
    if duration - cursor > 0.05:
        keeps.append((max(0.0, cursor), duration))
    return keeps


def main() -> None:
    parser = argparse.ArgumentParser(description="Trim silences from video using FFmpeg.")
    parser.add_argument("input", help="Path to input video file")
    parser.add_argument("-o", "--output", required=True, help="Path to trimmed output MP4")
    parser.add_argument("--min-silence", type=float, default=0.35, help="Minimum silence duration in seconds (default: 0.35)")
    parser.add_argument("--noise", default="-35dB", help="Silence noise threshold (default: -35dB)")
    parser.add_argument("--pad", type=float, default=0.06, help="Padding kept around speech edges in seconds (default: 0.06)")
    args = parser.parse_args()

    src = Path(args.input)
    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)

    duration = get_duration(src)
    silences = detect_silences(src, args.noise, args.min_silence)
    keeps = build_keep_segments(duration, silences, args.pad)

    if not silences or not keeps:
        print("No silences above threshold detected; copying input.")
        subprocess.run(["ffmpeg", "-y", "-i", str(src), "-c", "copy", str(out)], check=True)
        return

    filter_parts = []
    concat_inputs = []
    for idx, (start, end) in enumerate(keeps):
        filter_parts.append(f"[0:v]trim=start={start:.3f}:end={end:.3f},setpts=PTS-STARTPTS[v{idx}];")
        filter_parts.append(f"[0:a]atrim=start={start:.3f}:end={end:.3f},asetpts=PTS-STARTPTS[a{idx}];")
        concat_inputs.append(f"[v{idx}][a{idx}]")

    filter_complex = "".join(filter_parts) + "".join(concat_inputs) + f"concat=n={len(keeps)}:v=1:a=1[outv][outa]"
    cmd = [
        "ffmpeg", "-y", "-i", str(src),
        "-filter_complex", filter_complex,
        "-map", "[outv]", "-map", "[outa]",
        "-c:v", "libx264", "-crf", "16", "-preset", "fast",
        "-c:a", "aac", "-b:a", "192k",
        str(out),
    ]
    subprocess.run(cmd, check=True)
    print(f"Trimmed {len(silences)} silence(s) -> {out}")


if __name__ == "__main__":
    main()
