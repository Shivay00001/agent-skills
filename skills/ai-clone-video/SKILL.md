# AI Clone Video — apna talking avatar, open-source route (consent-only)

Source reel: @aneesh.js (Aneesh Maury), 2026-12-12. Caption repo name nahi deta — claim generic hai, neeche verified equivalents hain. Verified 2026-12-12 via GitHub API.

## Verified facts
- `meituan-longcat/LongCat-Video` — MIT, 9,914★, Avatar 1.6 (15 Nov 2026): photo + audio → talking video, expressions + body movement. Voice clone nahi karta, audio tum dete ho. NVIDIA GPU chahiye self-host pe; HF demo capped (free ~2-5/day), third-party server pe face upload = privacy risk.
- `TMElyralab/MuseTalk` — MIT, 7,204★, real-time lip-sync (30fps V100-class GPU, 256x256). Halka route.
- `PunithVT/ai-avatar-system` — MIT, 602★, photo + 10s voice clone (Chatterbox) + MuseTalk lip-sync, self-hosted. Hamare Chatterbox stack se match karta hai.
- `KlingAIResearch/LivePortrait` — 19,741★ lekin licence NOASSERTION (clear nahi) — commercial client work me mat use karo bina licence verify kiye.

## Honest limits
- "Free open-source" = code free, GPU tumhara. VM/Oracle free tier pe ye render practical nahi (RAM/GPU nahi hai). ₹0 route = HF demo caps ya Shivay ke PC pe MuseTalk; warna paid GPU/API = client cost.
- Quality HeyGen-level guarantee nahi; uncanny/ lip-sync fail ho sakta hai. Frame-check + hook-monitor gate upload se pehle.

## Consent + safety gate (non-negotiable)
- Sirf apna face/voice, ya client ka written consent ke saath. Kisi aur ka clone = impersonation, kabhi nahi. Election/political use bilkul nahi.
- AI-generated hai toh caption/description me disclose karo jahan platform maangta hai.
- Client ka face/voice data third-party demo server pe upload mat karo; self-host ya client-approved route hi.

## VQ application
1. Shivay ka founder clone: 10s voice sample (owed) + ek saaf portrait → Chatterbox voice + MuseTalk/LongCat test PC pe. Distribution reels bina roz shoot kiye.
2. Client service angle: business owner ka AI presenter (menu/offer videos) founding $99+$25 first 3, half advance, GPU/API cost client ka — honest likho, "unlimited free" kabhi nahi.
3. Pipeline: script (hook 3s) → cloned voice → lip-sync render → kinetic captions → hook-monitor PASS → post.
