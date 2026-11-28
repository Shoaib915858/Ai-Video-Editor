# AI Video Editor (Faceless Screen-Recording Studio)

Automated, content-aware video editing workspace for **9:16 Shorts/Reels** and **16:9 Long-Form** tech/AI videos using **FFmpeg**, **Whisper (`faster-whisper`)**, and **HyperFrames**.

## Features
- **4 Content-Aware Modes:** Automatically adapts visuals for `Comparison / VS`, `Tech / AI News`, `Tool / Website Tutorial`, and `Prompt / Workflow Demo`.
- **Studio-Grade Visuals:** Animated dark aurora background, dynamic AI-matched rim-light glow, spring brand logo pop-ins, and animated `FOLLOW / SUBSCRIBE → SUBSCRIBED ✓` outro CTA.
- **Coordinate-Locked Fast Zooms:** Extracts PNG frames via FFmpeg to lock exact `(x, y)` UI zoom coordinates.
- **Studio-Mic Audio + Auto-Ducked BGM:** FFmpeg noise cleanup, `-14 LUFS` normalization, synced SFX (`whoosh`, `pop`, `key-click`, `ding`), and `-24dB` sidechain-ducked background music.
- **Self-Improving:** Revision feedback is saved permanently to `.agents/rules/style-guide.md`.

## Setup (Windows / macOS / Linux)
1. **Install FFmpeg & Node.js (v22+)** on your system `PATH`.
2. **Python environment:**
   ```bash
   python -m venv .venv
   # Windows: .venv\Scripts\pip install -r requirements.txt
   # macOS/Linux: .venv/bin/pip install -r requirements.txt
   ```
3. **Node dependencies (HyperFrames):**
   ```bash
   npm install
   ```

## Usage
1. Drop raw screen recording (+ optional voiceover) into `shorts/input/` or `long/input/`.
2. Ask your AI coding agent (Antigravity, Claude Code, Codex, Cursor) to edit the video.
3. Rendered MP4s are saved to `shorts/output/` or `long/output/`.
