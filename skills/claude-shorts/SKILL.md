---
name: claude-shorts
description: Longform-to-shortform skill (AgriciDaniel/claude-shorts) — long YouTube/podcast video se AI segment scoring karke vertical Shorts/Reels with Remotion animated captions. Use for clipping long videos into shorts. Verified 2026-12-12 via reel DgzoGAXSTTe triage.
---

# Claude Shorts (verified 2026-12-12)

Source: https://github.com/AgriciDaniel/claude-shorts — real. 10-step pipeline: preflight → faster-whisper word timestamps → content classify → Claude scores 8-12 candidate segments (hook/coherence/emotion/value/payoff rubric) → human approval → FFmpeg extract + reframe → Remotion 1080x1920 animated captions → platform export (Shorts/TikTok/Reels).

## Honest limits
- Claude Code chahiye (paid plan practical). NVIDIA GPU recommended, CPU fallback slow.
- Windows = WSL2 only. Remotion commercial licence terms check karo client work se pehle.
- Demo video repo me "coming soon" tha — quality claim self-reported hai, hamara test pending.

## Install
```
git clone https://github.com/AgriciDaniel/claude-shorts.git
cd claude-shorts && bash install.sh
# Claude Code me: /shorts ~/Videos/my-talk.mp4
```

## VQ use
- Distribution network clipping lane: long video → shorts, segment scoring rubric hamare hook-monitor se align karta hai.
- Client podcasts/webinars clipping service ke liye candidate; pehle ek test clip pe hook score + frame-check pass karna hai, tabhi client claim.
- Copyright: sirf apna/client ka authorized content clip karo; third-party clip = rights holder permission bina nahi.
