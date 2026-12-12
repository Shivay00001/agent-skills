---
name: openmontage-video-studio
description: OpenMontage agentic video production system — 12 pipelines, 100+ tools, 700+ skill files, script se render tak inside coding assistant. Use for full video production workflows. Verified 2026-12-12 via reel DgzoGAXSTTe triage. AGPL-3.0 — licence gate mandatory.
---

# OpenMontage (verified 2026-12-12)

Source: https://github.com/OpenMontageInc/OpenMontage (also calesthio/OpenMontage) — real, 12 production pipelines, 100+ tools, 700+ skill/knowledge files claim repo README se match karta hai. Pipelines: Animated Explainer, Animation, Avatar Spokesperson, Cinematic, Clip Factory, Documentary Montage, Hybrid, Localization & Dub, Podcast Repurpose, Screen Demo, Talking Head, Character Animation. Free stock/open-archive real-footage workflow bhi hai (zero API key run possible claim).

## Honest limits — sabse important
- **AGPL-3.0 copyleft**, MIT nahi. Client ko hosted/closed service ke roop me bechna = AGPL compliance bina nahi. Internal use theek, productize karne se pehle licence review.
- Skill free hai, chalane wala coding assistant (Claude Code/Cursor/etc.) apna plan maang sakta hai. Kai tools paid APIs use karte hain — retry = paisa. Provider selector cost rank karta hai, phir bhi budget cap set karo.
- Setup real work hai: Python 3.10+, FFmpeg, Node 18+/22+, `make setup`.

## Install
```
git clone https://github.com/calesthio/OpenMontage.git
cd OpenMontage && make setup
# phir repo ke andar coding assistant kholo, plain language me video bolo
```

## VQ use
- Video service ka production backbone candidate (explainer/demo/documentary pipelines), lekin pehle: (1) AGPL boundary likho — internal only ya compliant open release, (2) ₹0 provider-only test render, (3) hook monitor + frame-check gate.
- Existing lanes (anything2explainer, ffmpeg-skill, HyperFrames, animated-reels) replace mat karo bina A/B test ke.
