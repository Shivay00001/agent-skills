---
name: html-anime
description: Prompt-to-anime film drawn in HTML/CSS/SVG by a coding agent, no video model — shot sheet first, HyperFrames-timed scenes, Playwright+ffmpeg render. For VQ animated reels/shorts when anime look chahiye.
---

# html-anime — code-drawn anime, no video model

Source: https://github.com/blixvip/html-anime (MIT, 280★, pushed 2026-11-17, triaged 2026-12-11).
Library: `~/workspace/repo-library/html-anime-2026-12-11.zip` (37MB, sha256 b41d5a89…f42d).
NOT extracted/run yet — execution-risk check failed on download; Shivay approval ke baad hi extract/run/test. Neeche method README se hai, verified render claim nahi.

## Idea
Scene prompt → shot sheet (holds, ek expensive shot, closed color script) → coding agent HTML me frames draw karta hai. Pictures HTML hain, HyperFrames timing. Koi video model nahi, ₹0 render (apni machine).

## Repo ke 5 skills (andar hain)
- `html-anime-direct` — kaun se shots exist karte hain
- `html-anime-cel` — frame kaise paint ho
- `html-anime-timing` — twos, holds, smear
- `html-anime-camera` — cut aur frame
- `html-anime-render` — HyperFrames file

## Pipeline (README)
1. Shot sheet: site (browser) ya `harness/compile.js` Node me — logline, seconds 8/12/20, aspect 16:9 ya 9:16, color script (indigo/eclipse/noon/festival), dialogue.
2. Sheet agent ko do (Claude/Codex/Cursor/Grok — AGENTS.md/CLAUDE.md padhta hai), agent scene HTML draw kare.
3. Film pipeline: JSON manifest → `film:demo` (shot sheets+timeline) → `film:preview` (deterministic scene HTML) → `film:render` (Playwright frame-by-frame capture + ffmpeg silent MP4s) → `film:assemble` (final MP4).
4. Needs: Node 20+, ffmpeg/ffprobe, Chromium (Playwright). Output silent — audio mixing implemented nahi; voice/music alag se ffmpeg se jodo.
5. Example 1920×1080 24fps 1440 frames — full render slow + disk heavy. Reels ke liye 9:16, chhota duration rakho.

## VQ use
- Animated reels ka dusra lane: animated-reels-guide (cartoon, Pet Rock) ke saath anime-look shorts — hook story, ek expensive shot, color script discipline.
- Stock-reel gate same: hook monitor PASS (>=75, hook>=20, scene>=14), frame-check, captions kinetic, scene script se match.
- Audio: Chatterbox/Kokoro voice + ffmpeg mux, kyunki render silent aata hai.
- Sirf trusted local scene HTML render karo (README warning).
- MIT license — use/modify/commercial OK, attribution rakho.
