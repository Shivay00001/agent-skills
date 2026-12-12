---
name: wepocketmodel-on-device
description: Tencent WeChat AI WePocketModel (WePM) 2B/4B unified on-device multimodal model — one checkpoint for generation + embeddings/retrieval + typed decisions, Apache-2.0. Use for VQ sovereign/offline AI, private SMB document/photo search, and VQ Agent Core local brain+judge evaluation.
---

# WePocketModel / WePM (verified 2026-12-12)
Source reel: @biswash.ai (futurewithbiswash) DgzqfqTiXw3 — claim mostly sach, 2 corrections neeche.
Primary sources: github.com/Tencent/WePocketModel, HF tencent/WePocketModel1.0-4B / -2B (+ -GGUF, -MLX variants), arXiv 2611.27365.

## Sach kya hai
- Real hai: Tencent WeChat AI ka WePM 1.0, open source 2026-11-23. 2B (2.21B params) aur 4B (4.54B params) variants, Qwen3.5 backbone + Qwen3-VL vision tower fine-tune.
- Ek hi checkpoint, 3 capability families: (1) Generation — OCR, captioning, visual QA, summarization; (2) Embedding — L2-normalized text+image vectors (2048-dim 4B), retrieval/ranking, MRL support; (3) Decision — typed option selection, ordinal score, binary judgment. Matlab photos/screenshots search + docs/receipts padhna + jawab + routing decision, sab ek model se.
- Memory comparison real hai lekin BF16 weights-only: 4B ~8GB BF16 vs 6 specialist stacks (generation+embedding+d3-4.5B decision) 21–43GB. Harmonic score WePM-4B 65.06 vs stacks 64.21–64.82 (Tencent self-reported; embedding avg 72.86, generation 62.41, decision 61.11). KV cache/activations/runtime overhead excluded — pitch me ye caveat rakho.
- Licence Apache-2.0 (weights + inference code). Training code/data included nahi. Commercial use/self-host allowed.
- Formats: Transformers safetensors, GGUF (CPU, Tencent ke pinned libwepm_gguf runtime se — stock llama.cpp nahi), MLX (Apple silicon, 2026-11-25 se). LoRA fine-tune single-task support 2026-12-01 se. Downloads 15k+ (repo news 2026-12-09).

## Reel corrections (aadha sach yahin hai)
- "Sirf 3.2GB" = 4B GGUF Q4_K_M language + shared multimodal weights ka DISK size (~3.19GiB). BF16 weights ~8.5GiB hain; Transformers CPU FP32 ~17GiB weights, 24GiB RAM recommended; CUDA BF16 16GiB VRAM recommended. MLX 4-bit M3 Pro pe peak 4.25GiB @30.6 tok/s (2B: 2.76GiB @55.8 tok/s) — ye Tencent ke numbers hain.
- "Phone ke andar" abhi proof nahi: official runtime laptop/desktop class hai (GGUF CPU / MLX Mac / CUDA). Android/iOS SDK repo me nahi dikha; demos "fully on device" hain lekin device/latency specs repo me pending note hai. Client ko phone-ready mat bolo jab tak khud test na ho.

## VQ use (ADAPT)
- Sovereign pitch ka sabse strong candidate: ek model = private doc/photo search (embedding) + jawab (generation) + routing (decision). SMB use-cases: dukaan ke bills/receipts search, property photos + documents retrieval (real-estate segment), clinic reports OCR+search — data client ke machine pe, API cost ₹0, vendor lock-in nahi. Founding $99+$25/mo me setup, hardware client ka.
- VQ Agent Core: weak-local-LLM + DECIDE judge dono ek checkpoint me mil sakte hain — pehle eval, phir wire.
- Size choice: Oracle A1 / client laptop pe 2B GGUF Q4 (~1.98GB combined) se shuru karo; 4B tab jab RAM headroom confirm ho. Is VM pe test mat karo (2026-12-12: sirf ~359Mi RAM available).
- Eval gate (khud chalakar, claim se pehle): Hindi/Hinglish OCR (bill, banner text), receipt fields extraction accuracy, photo retrieval top-3 hit rate apne sample set pe, decision routing accuracy 20 cases, tok/s + peak RAM measure. Numbers jo measure hue wahi bolo.
- Fallback: Groq free (cloud) abhi production lane hai; WePM offline/private tier hai, replacement claim eval ke baad hi.

## Runbook (eval jab A1 disk/RAM free ho)
1. `git clone https://github.com/Tencent/WePocketModel.git` — Python 3.10–3.13.
2. GGUF CPU: CMake 3.20+ + C++17 compiler, repo script pinned llama.cpp se `libwepm_gguf` build karta hai.
3. Weights: `hf download tencent/WePocketModel1.0-2B-GGUF --exclude language-BF16.gguf` (Q4_K_M ~1.98GB combined).
4. Examples repo me: text generation, interleaved image-text, embeddings, decisions — chaaron chalakar output save karo, phir Hindi sample set pe eval.
5. A1 #2 disk 99% full hai (2026-12-11) — wahan download se pehle disk expansion; A1 #1 pe Ollama gemma3:4b pehle se hai, RAM contention check karo.
