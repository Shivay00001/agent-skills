---
name: hybrid-3d-explainer-shorts
description: Hybrid real-photo hook + Blender 3D cutaway explainer Shorts (9:16) — photorealistic handheld-object opening, X-ray wipe into procedural blueprint-grid mechanism animation synced frame-for-frame to narration beats, animated 3D subscribe outro. Use for "how it works" engineering/science Shorts and reels. Source pandeymynk/hybrid-3d-explainer-shorts (MIT).
---

# Hybrid 3D Explainer Shorts

Source: https://github.com/pandeymynk/hybrid-3d-explainer-shorts — MIT licence
(commercial use OK with copyright notice), 38 stars, ~183 KB, created/pushed
2026-12-01. Local copy: `~/workspace/repo-library/hybrid-3d-explainer-shorts/`.
Triaged 2026-12-12. It is itself an Antigravity/Agent-Skills skill: SKILL.md +
references (storytelling formula, Blender templates) + 4 scripts (env check,
voice synthesis, outro render, mux) + sample beats JSON.

## What it does (5 beats, 1080x1920, 30 fps, ~24–31 s)
1. **Real hook:** photorealistic 9:16 photo of a hand holding the real object,
   slow push-in, cyan X-ray scanner wipe.
2. **Beats 2–4:** hard cut to a procedural Blender "BlueprintGrid" stage;
   3D cutaway of the hidden mechanism animated in sync with exact audio cut
   frames from a beats JSON (trigger → macro mechanism → payoff).
3. **Beat 5:** 106-frame (3.53 s) animated 3D subscribe outro — brand
   medallion/logo, cursor click, shockwave, bell, click+chime SFX.
Audio is generated FIRST so camera cuts match speech frame-for-frame;
mastered -14 LUFS / 48 kHz. Mandatory 5-still preview gate before full render.

## Stack / prerequisites
- Blender 4.x/5.x (EEVEE) — renders cutaway + outro. Heavy: GPU-class render,
  PNG frame sequences.
- FFmpeg/FFprobe — mux, loudness, metadata verify.
- Python 3.10+; optional voice cloning via Chatterbox MLX (`mlx`, `mlx-audio`)
  — Apple Silicon Mac oriented. On Linux use our existing Chatterbox TTS setup
  instead (voice sample still owed by Shivay).
- Opening hook photo must be generated or supplied (accurate hand anatomy,
  no text/watermark) — check frame before use.

## Honest limits
- Smoke test 2026-12-12 (Shivay confirmed running scripts): env check ran
  clean (exit 0) — Python 3.12.3, ffmpeg/ffprobe 8.1.2, numpy OK;
  **Blender MISSING in this VM** (not in PATH, /usr/bin, /opt, or home).
  Outro script py_compile OK; direct run fails as expected:
  `ModuleNotFoundError: No module named 'bmesh'` (bpy/bmesh exist only
  inside Blender). No render output produced here; render times/quality
  remain unverified until a Blender 4.x/5.x host (Shivay's PC) runs the
  preview-only outro. VM RAM available was ~619 MB — EEVEE 1080x1920
  here is impractical even if Blender were installed.
- Blender EEVEE in this VM / Oracle A1: no GPU, disk constrained — full render
  likely slow or impractical here; realistic home is Shivay's PC or a
  Blender-capable host. Do not promise same-day renders from the sandbox.
- "Viral" is the author's framing, not a guarantee. Our hook-monitor gate
  still applies: PASS >=75, hook >=20/30, scene-match >=14/20, frame-check
  (no clipped text, nothing covering text band, visuals illustrate script).
- Voice cloning: only Shivay's own voice with his sample; never clone others.

## Fit with VQ pipeline (what's new vs duplicate)
- NEW vs animated-reels-guide / claude-3d-animated-shorts / html-anime:
  real-photo hook → X-ray transition → true Blender mechanical cutaway,
  audio-beat frame sync, and a ready 3D subscribe outro generator.
- Use for: engineering "how it works" Shorts (distribution channel content),
  product-mechanism demos where a cutaway sells (e.g. how an AI receptionist
  call flows — only if the 3D scene truly illustrates the script).
- English public content, kinetic captions still required by our gate
  (add caption pass after mux if the render has none).

## How to use (when test-approved)
1. Pick topic + brand/tagline; write 4-beat script (hook question, trigger,
   macro mechanism, payoff), 20–27 s + outro.
2. Generate narration first (our Chatterbox clone), extract cut frames,
   save beats JSON.
3. Make/verify 1080x1920 hook photo (hand anatomy, object in focus).
4. Build Blender cutaway per upstream references; render 5 preview stills,
   inspect every frame, fix clipping/washout before full render.
5. Render main + outro frames, mux, verify ffprobe (1080x1920, 30 fps,
   yuv420p, 48 kHz), frame-check + hook-monitor, then upload per daily
   video rules.

## Test steps
- DONE 2026-12-12 in sandbox: env check + py_compile + outro attempt
  (blocked: no Blender — see Honest limits).
- On Shivay's PC/Blender host: install Blender 4.x/5.x, run
  `scripts/check_env.sh`, then outro preview-only render
  (`blender -b --python scripts/render_subscribe_outro.py -- --out-dir <dir> --preview-only`),
  frame-check 4 previews (no clipped text), then full 106-frame outro.
- One 20 s sample topic end-to-end; measure render time; hook-monitor score.
