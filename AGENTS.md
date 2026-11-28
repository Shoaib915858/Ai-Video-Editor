# AI Video Editing Workspace

## Pipeline Routing
- **9:16 Vertical Edits (Shorts / Reels):** `shorts/input/` → render to `shorts/output/`. Check `shorts/reference/` for style samples.
- **16:9 Horizontal Edits (Long-Form):** `long/input/` → render to `long/output/`. Check `long/reference/` for style samples.

## Mandatory Rules, Skill & Templates
- Always read and follow `.agents/rules/style-guide.md` before planning or editing any video.
- Whenever asked to edit any video, run the `edit-video` skill (`.agents/skills/edit-video/SKILL.md`).
- **Always start from a starter template** instead of writing CSS/GSAP from scratch:
  - `assets/templates/shorts-base.html` (`1080×1920`)
  - `assets/templates/long-base.html` (`1920×1080`)
- Use local tools without reinstalling:
  - **Python + Whisper (`faster-whisper`):** `.venv\Scripts\python.exe` (Windows) or `.venv/bin/python` (macOS/Linux)
  - **FFmpeg / FFprobe:** system `ffmpeg` / `ffprobe`
  - **HyperFrames:** `npx.cmd hyperframes` (Windows) or `npx hyperframes` (macOS/Linux)

## Self-Improvement Rule
Whenever the user gives revision feedback on a video (pacing, font, zoom speed, SFX, colors, layout, captions):
1. Apply the requested change to the current project and re-render if needed.
2. Permanently append the learned preference under `## Learned Preferences` inside `.agents/rules/style-guide.md`.

## Auto-Asset Rule
If a required brand logo is missing from `assets/logos/`, fetch or generate a clean official SVG/PNG and save it in `assets/logos/` (never fake cartoon icons). If any UI SFX (`whoosh`, `pop`, `key-click`, `ding`) is missing from `assets/sfx/`, synthesize or fetch a clean royalty-free sound into `assets/sfx/`.
