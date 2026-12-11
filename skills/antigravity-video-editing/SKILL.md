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

## Playbook merge (TechXplain PDF, Shivay upload 2026-12-12, paraphrased)
7-step loop: references → Style Bible → plan/storyboard approve → assets →
swarm build → retire swarm + fix Draft 1 → render/check → /learn save style.
Golden rules: never start empty (2-4 refs), approve on paper (storyboard
fix = 1 msg, render fix = rebuild), never stop at Draft 1 (3-5 exact
timestamped fixes). Folders: refs/ bible/ plan/ assets/ src/ audio/ qa/
out/ backups/ — one owner per file in swarm.
- Style Bible prompt: extract frames 0.5s + audio from refs, write
  bible/STYLE_BIBLE.md with measurable numbers only (beat interval, cuts/min,
  camera moves+easing, exact HEX, fonts, words/s, music LUFS, silence
  length) + "Never do" list; every rule cites a timestamp; stop for review.
  Vague adjective ("dynamic") → demand number + timestamp.
- Plan prompt: /plan (topic known) or /grill-me (rough idea, interviews
  1 Q at a time). Shot table: time/VO line/picture/camera/transition/sound;
  VO budget ~2.3 words/s, max words/scene; 0.3s near-silence before reveal;
  Asset Manifest (size, transparent y/n); storyboard grid image; wait approval.
- Assets prompt: generate manifest items in bible HEX palette; textures flat
  evenly-lit front-on, characters/objects transparent cutouts; check alpha
  edges/halos; contact sheet before continuing.
- Swarm prompt: director (camera/timeline), builder (scenes), sound
  (audio, -14 LUFS), tester (qa: errors, blank frames, text overflow,
  contact sheet). Film = pure function of time t (frame-stepped render).
  Coordinator merges; preview link + report; then wait.
- Fix round: retire swarm, backup Draft 1, fixes as [0:04-0:06] wrong→wanted
  + global notes; before/after contact sheet on changed seconds only.
- Render check: ffprobe (resolution/fps/duration/audio), ebur128 loudness
  ~-14 LUFS, 16-frame contact sheet; safe zone: text out of bottom ~20%.
  Targets: 1080x1920, 30fps (60 UI films).
- /learn: save bible+plan template+swarm roles+fixes as named style skill;
  test in fresh chat on new topic.
Recipes: A 3D science explainer (Three.js, ~30s, camera flies not cuts,
hook "Ever noticed [odd thing]?", 5 scenes x ~14 words); B map/archive doc
(2D, ~60s, Natural Earth maps + Wikimedia CC prints, CREDITS.md licences,
every number sourced, hook big-number+tiny-place); C product launch
(Three.js 60fps, ONE continuous camera, manager writes src/contract.js
locking timestamps/camera spline/tokens/easing before swarm, big number
~0:48, hook problem→product→number); D stop-motion diorama (camera 24fps,
poses on twos 12fps, bg split 3 depth layers, beats action→flashback→plan→
catch→twist, /grill-me story); E photoreal trailer (Blender Cycles local,
estimate render time first via /btw, lower samples+denoiser, swarm builds
scripts NOT render, invented brand only).
Review checklist (score 1-10, fix 3 lowest): hook first 2s, readability,
motion every 2s, continuity, sync to word (0.1s), light/colour vs HEX,
sound/silence, ending+CTA. Self-review prompt: harsh motion director,
frame-by-frame scores+timestamps, propose 3 fixes, change nothing yet.
Quota: bible/storyboard high thinking, fixes medium; swarm only first
build; still sheets before full render; /compact long chats; /btw side Qs.
Refs ethics: study pace/camera/colour only, never copy characters/logos/
script/music/footage; licensed assets + CREDITS.md; disclose AI where asked.
Tools: Node, FFmpeg/ffprobe, yt-dlp, Python, edge-tts (free VO fallback;
VQ prefers cloned voice), Blender (Recipe E). Commands: /plan /grill-me
/swarm /btw /browser /goal /learn /compact /usage; /boost /teamwork paid.

## Rules
- Remotion licence: free individuals/teams <=3; larger = paid. HyperFrames
  check licence before client delivery.
- Free-tier Antigravity quota can stall mid-build; Oracle HyperFrames is
  the ₹0 fallback with no quota.
- Comment-funnel (EDIT/CLIENT/SECURITY) = lead magnet pattern for VQ too.
