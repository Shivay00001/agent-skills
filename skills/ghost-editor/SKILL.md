---
name: ghost-editor
description: Open-source AI video editor skill (kurbaitaev/ghost-editor) — raw talking-head recording in, finished 1080x1920 reel out, 19 named styles, word-timed captions, checked B-roll. Use when Shivay gives a raw talking-head take and wants a styled reel. Verified 2026-12-12 via reel DgzoGAXSTTe triage.
---

# Ghost Editor (verified 2026-12-12)

Source: https://github.com/kurbaitaev/ghost-editor — real, open source (mixed/MIT per listings), ~1.2K stars Dec 2026. 19 styles claim sach hai (Clean OS, Seoul list, RESULT/Face RESULT, Whiteboard, Caption News, News Package, Telestrator, Hologram HUD + presets clean/editorial/meme/cinematic/launch/kinetic/pop).

## Honest limits (reel me nahi tha)
- Skill free hai, lekin **Claude Code paid plan** chahiye chalane ke liye.
- Built/tested on **Apple silicon Mac**; caption check macOS text recognition use karta hai — Linux/Intel untested. Hamari VM pe direct run guarantee nahi.
- Install ~4GB (ffmpeg, Node, Python, Whisper, OpenCV).
- B-roll check ke liye free Gemini API key (frames Google ko jaate hain); bina key step skip. ElevenLabs key sirf explainer narrator ke liye.

## Install (Mac/PC jahan Claude Code ho)
```
git clone https://github.com/kurbaitaev/ghost-editor.git ~/.claude/skills/ghost-editor
bash ~/.claude/skills/ghost-editor/scripts/doctor.sh
```
Phir: "edit this in Clean OS" style naam bolke raw take do. Approval page + B-roll picks + preview pe rukta hai — final render approval ke baad.

## VQ use
- Shivay ke talking-head reels / client demo reels ke liye best fit jab Mac/PC available ho.
- VM pipeline (stock-reel + hook monitor) isse replace nahi hota; ye talking-head lane hai.
- Publish se pehle hamara gate: frame-check (text clip/cover nahi) + hook monitor PASS.
