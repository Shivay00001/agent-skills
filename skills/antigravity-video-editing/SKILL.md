---
name: antigravity-video-editing
description: Viral-style reel editing with Google Antigravity as coding agent — no timeline/keyframes; agent writes HyperFrames/Remotion code, FFmpeg cuts/exports, Whisper timed captions. Use for prompt-driven video builds on Shivay's PC or Oracle A1.
---

# Antigravity Video Editing (code-driven reels)

Source reel: @techxplain.ai 2026-12-11 (comment EDIT 34-page playbook funnel).
Verified: Antigravity has NO video editor/timeline. It is a coding agent;
video = code it writes/runs. Engines: HyperFrames (designed/effect-heavy
reels, roto, motion graphics) or Remotion (React templates, data-driven,
precise captions) + FFmpeg + Whisper. Free plan quota-limited (weekly,
unpublished); best Gemini models may need paid tier. "Viral" not guaranteed.

## VQ position
Already owned: HyperFrames 0.10.35 on Oracle A1 #2 (~/video-engine),
Remotion skills, animated-reels bundle, hook-monitor gate. Antigravity is
just another agent front-end (PC) — same engines, no new capability.
Use when Shivay is on PC and wants hands-on iteration; pipeline stays ours.

## 5-step workflow (own prompts)
1. Setup: empty folder in Antigravity → "Set up a video engine here:
   HyperFrames + Remotion + FFmpeg + Whisper, 1080x1920 30fps. Check
   what's installed, tell me before installing, confirm each tool runs."
   Then: `npx skills add remotion-dev/skills` and
   `npx skills add heygen-com/hyperframes` (Node 22+).
2. Style: drop 2-3 reference reels/screenshots → "Write STYLE.md: fonts,
   colours, caption style, cut speed, transitions. Follow it every time."
3. Assets: voiceover file + B-roll/images in folder. Voice = cloned
   (Chatterbox) or Gemini TTS; never stock mismatch (scene-match gate).
4. Build: "Transcribe voice.wav with Whisper. Build 1080x1920 reel per
   STYLE.md, word-by-word captions timed to voice, hook in first 3s,
   cut every 2-4s, no static frame >2s. Show one still per scene first."
5. QA/render: frame-check (no clipped text, nothing over text band),
   hook-monitor PASS >=75 before upload, then render MP4.

## Rules
- Remotion licence: free individuals/teams <=3; larger = paid. HyperFrames
  check licence before client delivery.
- Free-tier Antigravity quota can stall mid-build; Oracle HyperFrames is
  the ₹0 fallback with no quota.
- Comment-funnel (EDIT/CLIENT/SECURITY) = lead magnet pattern for VQ too.
