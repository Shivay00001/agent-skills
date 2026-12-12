---
name: copy-any-style
description: Study the STYLE of a reference animation (pacing, cuts, camera, colour, captions, voice speed) and make a NEW original film in that style from proven Blender/2D recipes, with detail+pace gates. Use when Shivay shares a reel/channel and says "isi style me banao". Source sannatkrdev-art/copy-any-style (MIT).
---

# Copy Any Style (animation style study → original film)

Source: https://github.com/sannatkrdev-art/copy-any-style — MIT, 13★/3 forks,
created+pushed 2026-12-08, 4.5MB cloned `~/workspace/repo-library/copy-any-style/`.
Triaged 2026-12-12. NOTE: animation-film skill hai, website/UI style copying nahi.

## What it does (loop)
1. **Study** — reference videos/frames measure: cuts/transitions, shot length,
   camera moves, colour, detail, captions, loudness, voice speed → style profile.
2. **Match** — rank proven recipes vs profile (eye first, then numbers), name 2
   closest + changes; no close recipe = honestly "LOW confidence" (e.g. Kurzgesagt).
3. **Adapt** — start from a finished recipe film script (not empty template):
   6 Blender recipes (heart-film, circles-film, human-xray, inside-body,
   sticker-folk, doodle-history) + 17 toonshorts 2D styles (companion skill).
4. **Gates** — measure own film same way; detail (texture/colour/empty area/
   secondary motion) + pace (shot length/changes/camera speed) miss = NOT DONE.

## Copyright rule (skill khud lock karta hai, hum bhi)
Style only: pacing, rhythm, camera feel, colour, light, caption habit, voice pace.
NEVER copy channel ke videos, frames, characters, mascots, logos, voice, music,
scripts. Output "in the style of", original story/script/assets. Reference
videos study ke baad delete. Client work me bhi yahi line — inspiration haan,
asset/code/character uthana nahi.

## Security audit (2026-12-12)
Safe. No credential/env-secret access (env = render knobs only), no telemetry.
Network sirf: Microsoft Rocketbox avatars download (MIT, get_character.sh),
optional toonshorts repo fetch, pip numpy/faster-whisper in local venv.
subprocess = ffmpeg/ffprobe/tesseract local. rm -rf sirf apne tmp/film dirs pe.

## Stack / VQ use
- Needs Blender 5.x + ffmpeg + Python3/numpy; optional tesseract, faster-whisper.
  VM pe Blender missing hai (hybrid-3d smoke test 2026-12-12) — render Shivay ke
  PC pe, ya pehle Blender install. Recipe render 1.1–6.0 s/frame = PC-class.
- VQ use: distribution reels — kisi viral animation style ko study karke apni
  original business/money story usi pacing/look me. Voice Chatterbox clone route,
  paid TTS nahi. Upload se pehle hook-monitor gate (score≥75, hook≥20, scene≥14)
  + frame-check (text clip/cover nahi) mandatory, jaise baaki videos pe.
- Related: cinematic-film, hybrid-3d-explainer-shorts, directing-stickman-videos,
  cartoon-reels-claude-skill. Ye unke upar style-measurement layer hai.
