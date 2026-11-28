---
trigger: always_on
---

# Faceless Screen-Recording Style Guide

## 1. Content-Aware Video Modes (Classify First)
Before building any visuals, classify the voiceover/transcript into **one** of these 4 modes and **only** apply graphics matching that mode:

| Mode | When to Use | Top Pill / Callout | Brand Logos & Layout | Forbidden Elements |
|---|---|---|---|---|
| **Comparison / VS** | Comparing 2+ AI tools or workflows | `1 PROMPT • 2 AI` / winner callouts | Dual logos + `VS` badge + split-screen outro | — |
| **Tech / AI News** | Announcements, model releases, updates | `TECH NEWS` / `AI UPDATE` + key date/stat badges | Single subject logo centered | **NO `VS` badge**, no split-screen |
| **Tool / Website Tutorial** | How-to walkthrough of a tool/site | `FREE TOOL` / URL pill + `STEP 1 / 2 / 3` badges | Single tool logo + deep UI/button zooms | **NO `VS` badge** |
| **Prompt / Workflow Demo** | Showing a prompt, automation, or result | `PROMPT TEST` / `WORKFLOW` pill + result highlight | Single/active tool logo + prompt-box zoom | **NO `VS` badge** |

## 2. Visual Format, Aurora & Rim-Light
- **Faceless Screen-Recording Style:** No facecam. Keep 100% focus on the screen recording + crisp motion-graphic overlays.
- **Starter Templates (Mandatory):** Always clone `assets/templates/shorts-base.html` (`1080×1920`, `9:16`) or `assets/templates/long-base.html` (`1920×1080`, `16:9`).
- **Animated Aurora Background:** `#06080F` base with slow-drifting cyan, indigo, and emerald ambient orbs + faint dot texture.
- **Dynamic AI Rim-Light:** Glassmorphic browser frame whose border and soft glow shift color to match the active tool/brand (e.g., indigo/blue for Gemini, emerald/teal for ChatGPT, cyan/gold for neutral/comparison).

## 3. Captions
- **Placement:** Lower safe zone — `bottom: 21%` for Shorts (`9:16`, directly below the browser card so Reels/Shorts UI never overlaps) and `bottom: 8%` for Long (`16:9`).
- **Styling:** Bold sans-serif font (`Inter`) with a dark pill (`rgba(15, 23, 42, 0.92)`) and high-contrast border so text stays readable over bright browser UIs.
- **Word-by-Word Highlight:** Highlight the actively spoken word in gold (`#F5C451`).
- **Language & Spelling:** Support Hinglish, Hindi, and English accurately while keeping tech terms (`Gemini`, `ChatGPT`, `DeepSeek`, `Qwen`, `Grok`, `Prompt`, `Enter`, `URL`) in clean English spelling.

## 4. Voice-Synced Fast Zooms
- **Trigger:** When voice mentions UI actions (opening browser, search bar, typing/pasting prompt, clicking a tab, pressing Enter/Submit, testing buttons).
- **Timing:** Fast zoom-in (`1.5x–2.2x` in `0.25s–0.35s` with snappy `power3.out` easing), hold for the action, then fast zoom-out (`0.3s`) back to `1.0x`.
- **Coordinate Lock (Mandatory):** Always extract PNG frames at exact trigger timestamps via `extract_frame.py` and visually inspect them to lock accurate `(x, y)` zoom coordinates before coding the zoom.

## 5. Motion Graphics, Logos & Outro CTA
- **Brand Logos:** Use real official SVG/PNG logos from `assets/logos/` (never fake cartoon icons) with spring pop-ins (`back.out`).
- **Kinetic Badges:** Spring pop-in (`back.out(2.2)`) whenever the top status pill text changes.
- **Universal Outro CTA (Final 2.5–3s, never covering captions):**
  - *Shorts:* Glassmorphic pill (`FOLLOW FOR DAILY AI & TECH` or topic-adapted) with animated cursor click transforming `FOLLOW` → `SUBSCRIBED ✓` + bell ring glow + `pop` & `ding` SFX.
  - *Long:* Clean YouTube-style Subscribe + Bell card (`SUBSCRIBE FOR MORE` → `SUBSCRIBED ✓`) with spring pop-in, click ripple, and `pop` + `ding` SFX.

## 6. Audio & SFX
- **Studio-Mic Voice Chain (FFmpeg):**
  `highpass=f=85,afftdn=nf=-25,equalizer=f=150:width_type=o:width=1.5:g=3,equalizer=f=3500:width_type=o:width=1.5:g=3.5,acompressor=threshold=-18dB:ratio=3:attack=5:release=60,loudnorm=I=-14:TP=-1.0:LRA=7`
- **SFX (`assets/sfx/`):** Layer `whoosh` on zooms/transitions, `pop` on logos/badges, `key-click` on paste/Enter, and `ding` on the Subscribe/Follow bell click.
- **BGM Ducking (`assets/music/`):** Auto-duck background music (`-24dB` base) during speech via FFmpeg `sidechaincompress`.

## Learned Preferences
- Always map raw video timestamps scene-by-scene to each spoken sentence before rendering, and never generate fake cartoon icons for well-known brand logos.
- Use an animated dark aurora/mesh background (`#06080F` with drifting cyan/indigo/emerald ambient orbs + subtle dot texture) and dynamic AI-matched rim-light glow around the floating browser window (indigo/blue for Gemini, emerald/teal for ChatGPT).
- Place Shorts captions at `bottom: 21%` (just below the browser card) so Reels/Shorts UI never overlaps them.
- Process voiceovers with the studio-mic FFmpeg chain (`highpass=f=85,afftdn=nf=-25,equalizer=f=150:width_type=o:width=1.5:g=3,equalizer=f=3500:width_type=o:width=1.5:g=3.5,acompressor=threshold=-18dB:ratio=3:attack=5:release=60,loudnorm=I=-14:TP=-1.0:LRA=7`) and auto-duck background music (`-24dB`) during speech.
- Use a universal animated Follow/Subscribe CTA (`FOLLOW` / `SUBSCRIBE` → `SUBSCRIBED ✓` with cursor click, bell ring, and `pop` + `ding` SFX) in the final 2.5–3s, positioned cleanly below captions.
