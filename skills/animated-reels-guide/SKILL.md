---
name: animated-reels-guide
description: Code-drawn animated cartoon reels (1080x1920, 40-60s) — true story with twist, yellow 1-3 word captions, voice-locked timing, contact-sheet review. Adapted from Animated Reels Guide (Pet Rock system) for VisionQuantech pipeline; bundle renderer NOT included.
---

# Animated Reels — code-drawn cartoon shorts

Source: `~/workspace/user/files/Animated-Reels-Guide_10_jmaw.pdf` (8pp, read 2026-12-11).
Original system needs `video-system-bundle*.tar.gz` (736-944MB renderer+Kokoro+cast library) — NOT in our possession. Without bundle, use method below with our stack (Python/SVG/ffmpeg, Remotion/MLT, Chatterbox voice) + hook monitor gate. Never claim Pet Rock renderer available.

## Story gate (all must hold)
- True + checkable: named person, year, >=3 hard numbers (price/qty/time).
- Twist in one line: worthless/ignored/laughed-at thing wins.
- Opening image strange/extreme alone, no explanation needed.
- Every beat showable with objects/faces; abstract beat (strategy, market shift) = reject.
- Stageable with existing cast/props/sets, else say what's missing before writing.
- Offer 2-3 candidates (twist + closing lesson), recommend one.

## Fact sheet first
- List every claim + source before narration. Disputed number -> safe wording ("more than a million") or drop. No source = remove. Never invent quote/number.

## Script (12-20 lines, ~2.9 words/sec)
- 115-130 words = 40-45s (default); 170-180 = 60s.
- L1 hook by 4s: strangest true moment, present tense, with number.
- L2 jump back: underdog in one line. Middle: small physical steps, fragments OK.
- One running gag paying off 3x. Rise: 3 quick escalations, one line each.
- Turn: one quiet reframe line. Last: repeatable lesson. End card: 2 short lines.
- Present tense, >=3 numbers/100 words, every clause visible on screen, TTS-readable (no brackets/abbrev).

## Shot list (18-22 shots / 45s; ~30 / 60s)
- 1 shot per sentence/clause, 1-3s, one idea, one thing moves fast (2-3 frames) then holds.
- Camera always moves: push-in 1.2-1.6x or pull-out; dead-still only joke hold, max 2/film.
- Alternate close-up/insert/wide; never 3 same in row. Hard cuts; 4-6 frame whip only place/time change, max 6.
- Expression change on named word, 2-frame blink before. No close-up hands — objects act alone.
- Props on surfaces with contact shadow, set scale, no drawing/set edge in frame, open sharp on subject, inserts ~75% frame width, lettering <=4 words, historically true, readable >=10 frames.
- Bottom fifth free: captions yellow 1-3 words, never over face/hero/lettering (set caption_y per shot).

## Production stages (director + parallel workers)
1. Narration+timing first, voice LOCKED; picture/sound cut to word/event frames (timings.json: words, shot starts, events).
2. Direction: per-shot staging note (set/anchor, size, move-on-word, camera zoom numbers, focus, transition). Worker never invents staging.
3. Animate halves in parallel (separate files), each renders + labelled contact sheet (start+2/mid/end-2 per shot), looks, fixes floating/scale/edge/caption/focus/static defects.
4. Sound parallel: effect on every event frame; master -14 LUFS, true peak <=-1 dBTP, voice >=12dB above bed; music stops for joke + quiet turn.
5. Director reviews contact sheets (never worker's own verdict), one numbered fix round.
6. Full render, check ~12 frames from final mp4, upload copy ffmpeg crf20/aac192k/faststart.

## VQ gates (mandatory, guide ke upar)
- Hook monitor PASS: `python3 ~/workspace/video-monitor/monitor.py <mp4> --script script.txt --scenes scenes.json` (>=75, hook>=20, scene>=14) + LLM judge.
- Frame-check: no clipped text, nothing in caption band, visuals illustrate script line.
- Honest delivery: weak points list; stills reviewed, motion/mix not heard — say so.
- Script approval before narration; script change after voice lock = re-time cost, tell user.

## Worker brief templates
See references/worker-briefs.md.
