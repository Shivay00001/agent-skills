---
name: gemini-transcribe
description: Google Gemini Transcribe 1 / Transcribe Live 1 speech-to-text — model IDs, pricing, limits, and VQ voice-agent integration route.
---

# Gemini Transcribe (verified 2026-12-12)

Source reel: instagram.com/reel/Dgz1u8lhW4r (@the.ai.drill). Claim verified sach.

## Models (launched 2026-12-10, Gemini API + Google AI Studio)
- `gemini-transcribe-live-1` — realtime streaming (Live API WebSocket), 88 languages, 8kHz telephony + 16kHz PCM, 10 min/session (resumable). Voice Arena streaming #1 (WER + entity accuracy, Google-cited); Artificial Analysis streaming WER 2.6% (#3).
- `gemini-transcribe-1` — batch recordings, 93 languages, up to 8 hours/request, word timestamps, diarization up to 8 speakers (<15 min clips), ~30% faster than Gemini 3.5 Transcribe, non-streaming WER 2.2%.
- Both: up to 1,000 custom vocabulary terms/request, auto language ID + code-switching.

## Pricing (paid tier, Google pricing page 2026-12-10)
- Transcribe 1: $1.25/1M audio input + $7.50/1M text output ≈ $0.19/hour.
- Transcribe Live 1: $2.50/1M + $15.00/1M ≈ $0.38/hour.
- Free tier in AI Studio exists — BUT free-tier audio may be used by Google to improve products. Client calls = paid tier only (privacy).

## VQ use
- Dograh/Kapso voice receptionist STT upgrade candidate (8kHz phone audio native) — test Hindi/Hinglish accuracy vs current Sarvam/browser STT before switching; language list me Hindi confirm karna hai.
- Batch: call recordings, meeting/podcast transcription, captions for reels (word timestamps).
- Blocker: Gemini API key abhi nahi hai — AI Studio me Google OAuth se key banana Shivay ka tap hai; key mile toh pehle Hindi sample test, phir integration.

## Update 2026-12-12 (reel Dg2F_r_hkxS @trendcanvas.ai)
Reel claim re-verified vs blog.google: Transcribe 1 WER 2.2% (prev 2.6%, Artificial Analysis), 93 languages batch / 88 Live, ~30% faster, 8h continuous, diarization <15min, 1,000 custom vocab terms — sab sach. YouTube captions (Shorts samet) isi model pe shift ho rahe hain. Reel khud honest: "numbers authors ke apne hain, khud test nahi kiya" — hamara Hindi test bhi API key ke baad hi hoga.
