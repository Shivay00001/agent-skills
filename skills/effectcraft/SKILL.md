---
name: effectcraft
description: EffectCraft — open-source After Effects alternative in pure Rust (MIT/Apache-2.0, alpha v0.26, 9.7k stars) built for agents — MCP server, CLI with JSON output, JSON control channel, readable JSON project files (.ecproj), Lottie import/export, 308 effects, expressions, 3D cameras. Use whenever Shivay mentions EffectCraft, After Effects alternative, motion graphics compositor, Lottie editing/export, or agent-driven compositing outside Remotion/HyperFrames. Source zip in repo-library/video-editing/effectcraft-2026-12-11.zip.
---

# EffectCraft — agent-first AE alternative

Verified 2026-12-11 (storytold/effectcraft, created 2026-10-01, pushed
2026-12-11, v0.26.0, alpha, MIT OR Apache-2.0, Rust 1.95+).
Native macOS/Windows/Linux + browser build. No FFmpeg inside — pure-Rust
codecs (H.264, ProRes, HEVC, VP9, AV1, Opus).

## Why it matters for VQ
- **Everything scriptable**: menu actions, timeline edits, property changes
  are commands. Engine commands via CLI, JSON control channel, and MCP.
- **MCP server**: `effectcraft-cli mcp` (stdio). Drives open window when
  ArtCraft Launcher "AI agents" switch is on; headless engine commands
  otherwise (UI-only `ui_*` tools need the running app/bridge).
  Repo ships ready `.mcp.json`. Docs: `docs/agents.md`,
  `docs/control-protocol.md` in repo.
- **CLI one-shots with JSON output**, e.g.
  `effectcraft-cli set Main '#1' transform/position '[100,360]' --time 0 main.ecproj --save`
  `effectcraft-cli render --comp Main --out main.mp4`
  `effectcraft-cli exec file.exportLottie '{"comp":"Main","path":"main.json"}' main.ecproj`
- **Control channel**: `effectcraft --control 9877` JSON lines, per-launch
  token; `effectcraft-cli --bridge 9877`.
- **Project = versioned JSON `.ecproj`** — agent can author/edit/diff it
  directly, no GUI needed for many tasks.
- **Lottie in/out built in** (precomps, shapes, text, masks, mattes,
  expressions optional) — fills VQ's Lottie-editor gap.
- 308 effects, layer styles, expressions, 3D cameras/lights, render queue
  (H.264/ProRes alpha/HEVC/AV1/WebM alpha/PNG/EXR/GIF).

## Honest limits
- **Alpha**: compatibility/rendering fidelity still refining; young project
  (Oct 2026), very fast-moving — pin version, expect breaking changes.
- Building from source = Rust toolchain; prefer release binaries from
  GitHub Releases / getartcraft.com/apps/effectcraft on Shivay's PC.
- Headless render on this VM unproven — test small comp before promising.
- Not a Remotion replacement: Remotion/HyperFrames stay for code-driven
  reels; EffectCraft is for AE-style comps, templates, Lottie.

## Use pattern
1. Author `.ecproj` JSON or drive via CLI/MCP; render via CLI render queue.
2. Lottie deliverables: export JSON/.lottie for web/apps.
3. Title/template packs exist (e.g. revsync09-dot/titlekit) — check before
   building from scratch.
