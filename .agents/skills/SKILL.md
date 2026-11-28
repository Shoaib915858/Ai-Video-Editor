---
name: edit-video
description: End-to-end content-aware faceless screen-recording video editing workflow using FFmpeg, Whisper, and HyperFrames.
---

# Edit Video Skill

Follow these steps in order whenever editing any video from `shorts/input/` or `long/input/`:

## Step 1: Read Rules, Check References & Classify Mode
- Read `.agents/rules/style-guide.md` (including `## Learned Preferences`).
- Check `shorts/reference/` (for `9:16`) or `long/reference/` (for `16:9`) for any reference clips or notes.

## Step 2: Trim Silences (>0.35s) & Studio-Mic Polish
- Run `silence_cut.py` (or FFmpeg `silenceremove` for audio-only voiceovers) to trim silences `>0.35s`, and apply the studio-mic FFmpeg EQ/compression/`-14 LUFS` chain from `style-guide.md`.

## Step 3: Word-Level Transcription & Mode Classification
- Run `transcribe.py` (Whisper) on the cleaned voiceover to output word-level timestamp JSON in `work/`.
- **Classify the video into 1 of the 4 Content Modes** in `style-guide.md` (`Comparison / VS`, `Tech / AI News`, `Tool / Website Tutorial`, or `Prompt / Workflow Demo`). Only use badges/logos/layouts allowed for that mode.

## Step 4: Scene-by-Scene Mapping & PNG Coordinate Lock
- Map raw screen-recording timestamps **scene-by-scene** to each spoken sentence (never use blind linear mapping). Pre-build a deterministic synced video clip via FFmpeg if speed-ramping or trimming segments.
- Extract still PNG frames at every UI action/trigger timestamp using `extract_frame.py` and visually inspect them to lock exact `(x, y)` zoom coordinates (`1.5x–2.2x`).

## Step 5: Clone Base Template & Build Composition
- **Clone the matching starter template** into `work/<project>/index.html`:
  - `assets/templates/shorts-base.html` for `shorts/` (`1080×1920`, captions `bottom: 21%`)
  - `assets/templates/long-base.html` for `long/` (`1920×1080`, captions `bottom: 8%`)
- Populate the mode-appropriate logos (`assets/logos/`), top status pills, coordinate-locked zooms, word-highlighted captions, synced SFX (`whoosh`, `pop`, `key-click`, `ding`), `-24dB` auto-ducked BGM (`assets/music/`), and the animated `SUBSCRIBED ✓` outro CTA.

## Step 6: Render, Visually Verify & Collect Feedback
- Render the final MP4 to `shorts/output/` or `long/output/` via HyperFrames (`npx hyperframes render ... --quality looks`).
- Extract sample PNG frames from the rendered MP4 (`extract_frame.py`) and inspect them to verify caption readability, zero UI overlap, and accurate zoom framing; verify audio levels via `volumedetect`.
- Share the rendered file path and ask the user for feedback; append any new preferences to `.agents/rules/style-guide.md` under `## Learned Preferences`.
