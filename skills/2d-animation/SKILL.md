---
name: 2d-animation
description: Code-drawn 1080p animated videos in 4 styles — 2D water documentary, evidence-board documentary, stickman stories, empire map history. Python/numpy/pycairo/ffmpeg engine, offline, Hinglish narration pipeline. For VQ faceless/distribution long-form + shorts.
---

# 2d-animation — TechCM Creative skill (triaged 2026-12-11)

Source: https://github.com/krishnagoswami52/2d-animation (23★, 6 forks, 1 commit, created 2026-11-25).
License: MIT (LICENSE.txt, Copyright 2026 TechCM) — use/modify/commercial OK, notice rakho. Bundled third-party material apni license rakhta hai (`references/credits.md`, `licenses/`).
Library: `~/workspace/repo-library/2d-animation-2026-12-11.zip` (4.9MB, sha256 bfa5b02b…e4def). Extract/run abhi nahi — pehle Shivay approval, phir doctor.py + example render test.

## Kya hai
Ek skill, 4 styles, sab code se draw hota hai, koi AI video tool/download nahi:
1. **Water** — flat vector sea creatures, deep-sea documentary look, size-comparison HUD (`techcm.water`)
2. **Documentary** — evidence board, pinned photos/docs, red string, stamps (`techcm.board/vintage`)
3. **Stickman** — acting stick characters, dusk sets, rain/reflections (`techcm.stick`)
4. **Empire** — parchment map, territory ink-spread, campaign arrows, rolling year (`techcm.empire`)

## Pipeline
Style → viral topic (6 suggestions, Indian angle) → length 1/3/6 min → Hinglish voiceover script (facts verified) → voice MP3 (ElevenLabs/TTS; VQ me Chatterbox/Kokoro ₹0) → `doctor.py` check → `new_film.py <style>` → `align.py` timing → film.py scenes → stills check → render chunks (resume-safe) → qc_sheet check.
Engine: Python + numpy + pycairo + ffmpeg, offline. Render time: 1min = few min, 3min = 10-25min, 6min = 25-60min (author claim, unverified).

## VQ use
- Distribution network faceless lane: stickman/documentary Hinglish long-form (1-6min) — animated-reels (40-60s cartoon) + html-anime (anime look) ke saath teesra lane.
- Empire/map style history niche ke liye; water = animal documentary niche.
- Gates same: hook monitor PASS, frame-check, scene-script match, facts sourced, no copied premise/look.
- Caveats: repo naya (1 commit), render unverified on VM, pycairo install check chahiye, Gemini-skill format hai — Muse me adapt karke chalega, banner/branding rules ignore (apna brand).
