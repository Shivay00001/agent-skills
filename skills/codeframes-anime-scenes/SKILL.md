---
name: codeframes-anime-scenes
description: One sentence -> painterly anime landscape drawn entirely in code (Remotion canvas) - 15 tree species, thousands of grass blades, cloth bushes, cumulus clouds, poles/fences, layered wind. Use for anime nature backgrounds/b-roll in VQ reels, calm scenes, seasonal variants.
---

# Code Frames anime scenes (verified 2026-12-13)

Source: https://github.com/code-frames/codeframes-anime-scenes (MIT, 516KB, last commit 2026-12-07).
Engine copied here: `engine/anime/` (3,278 lines TS, deps only react+remotion, security scan clean — no eval/fetch/network).
Sub-guides: anime-trees/ anime-grass/ anime-bushes/ anime-clouds/ anime-poles/ (read trees first, core).

## Verified on this VM
- Copied engine into ~/workspace/remotion-poc/src/anime, registered Hillside-still, rendered still
  `out/hillside.png` (273KB) — real painterly hillside: hero oak, autumn accents, path, clouds, grass. PASS.
- Heavy: default 33s delayRender timeout FAILS on 1.5-CPU VM. Working flags: `--scale=0.25 --timeout=240000`
  (~97s/still). Full 1080p video = minutes/frame territory here — render stills/short clips, or scale 0.5,
  concurrency low. PC/Colab for full clips.

## Method (from upstream SKILL, condensed)
- Defaults: afternoon, summer, steady breeze + gust ~7s, 1920x1080@30. Autumn = species autumn/rust/faded + warm:1.
- Species mix 70/20/10, vary seed/scale/spacing, never identical row.
- Layers far->near: sky/clouds, hazy far hills, tree line, midground, hero tree, bushes, near grass. Parallax+haze by depth.
- Plant don't place: plant(id, seed, x, base, scale, par, look) paints once. Bushes = one cloth piece, grass cut at bush base.
- Wind in layers (trunk lean, branch pivot, leaf ripple, grass wave same field, clouds drift) — never one jelly warp.
- Still first, fix framing, then video. Frames pure function of frame number: seeds only, no Math.random/clock.
- No outlines, no neon, no lens flare: soft painted light.

## VQ use + gates
- ADOPT for: anime nature b-roll/backgrounds behind kinetic text, calm/hook opener scenes, seasonal posts.
  Vertical reels: compose 1080x1920 crop/reframe, keep text band clear (frame-check rule), hook+monitor gate still applies.
- MIT = commercial use OK with copyright notice kept. Keep LICENSE attribution in repo copies.
- Remotion licence note: free for individuals/small teams; company >3 people needs Remotion licence — check before scaling team use.
- Not a replacement for ASML-style data explainers; this is scenery, not story. Scene must match script line (stock gate applies).
