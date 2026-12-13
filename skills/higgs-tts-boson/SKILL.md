---
name: higgs-tts-boson
description: Boson AI Higgs TTS 3.1 — expressive multilingual TTS for voice agents, 197 languages, emotion/prosody/sfx tags, voice cloning, streaming WebSocket. Use for Hindi/Hinglish voice-agent TTS trials, receptionist voice, reel voiceover comparison vs Piper/Chatterbox/Gemini TTS.
---

# Higgs TTS 3.1 — Boson AI (verified 2026-12-13)

Source reel: @aiguruji97 Dg4IdkVBjQz (12 Dec 2026). Verified vs boson.ai/blog/higgs-tts-3-1 + docs.boson.ai/pricing + docs overview. Verdict: REAL.

## Facts (official)
- Released 2 Dec 2026. Model id `higgs-tts-3.1`, OpenAI-compatible: POST https://api.boson.ai/v1/audio/speech, base https://api.boson.ai/v1. Voice Studio no-code try.
- 197 languages (110 benchmarked, 101 with WER/CER <5; Hindi included — quality to self-test, not assumed). 21 emotion tags `<|emotion:enthusiasm|>`, prosody speed/pause tags, sfx (laughter), voice cloning from ref_audio+ref_text, preset voices.
- Streaming: wss://api.boson.ai/v1/audio/speech/live takes LLM tokens, speaks at first clause, word timestamps for interruption handling. Reel claim 0.67s vs 2.35s = Boson's own diagram; Cekura #1/36 naturalness (2 Dec 2026), 14% fewer errors = vendor-cited benchmark, treat as marketing until own test.
- Pricing: $0.014/1K input chars ($14/1M), audio free, tags not counted. New account $10 free trial credit, no payment method (~710K chars ≈ 13h narration). Prepaid after that.
- Weights: 3.1 hosted-only (not confirmed released). Higgs TTS 3 weights on HF = research/non-commercial licence only; production/resale needs commercial licence. Do NOT self-host 3 for clients.

## VQ use + gates
- ADAPT: trial lane for AI receptionist / Kekiz Hindi voice + reel voiceover A/B vs Piper/Chatterbox. $10 credit = free test budget; Shivam creates account/API key (his tap, Google OAuth if offered), key in Secure Vault only.
- Self-test before any claim: Hindi + Hinglish lines, emotion tags, latency, cloning with Shivam's own 10s sample only (consent). Never clone third-party voices.
- Client production = paid API cost passes to client (API charges client bears rule) or commercial licence; never promise ₹0 hosted TTS.
- Sovereign/offline lane stays Piper/Chatterbox/Ollama; Higgs = cloud quality lane.
