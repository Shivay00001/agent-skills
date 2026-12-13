---
name: colab-gpu-lane
description: Google AI (Gemini) plan ke Colab compute units + official colab-mcp se GPU lane — verified limits, burn rates, VQ use (PostTrain LoRA, 3D/video render, private model).
---

# Colab GPU Lane (verified 2026-12-13)

Source reel: instagram.com/reel/Dg2vGyIv-8Y (@ashutoshwithclaude) — "Gemini plan me $8,000 NVIDIA GPU". Verdict ADAPT, claim aadha sach.

## Sach kya hai
- 22 Sep 2026 se paid Google AI plans me Colab compute units included: AI Plus 50/mo, AI Pro 200/mo, AI Ultra 1,000/2,000/mo. Same balance me Colab Pro units ke saath stack hote hain. Units 90 din me expire.
- Free Colab: T4 16GB jab available, session max ~12h, quota unpublished.
- Paid menu: L4 24GB, A100 40/80GB. RTX PRO 6000 96GB (G4) + H100 = Colab Pro+ / Ultra premium GPU access only (Aug 2026 se) — AI Pro pe 96GB guaranteed NAHI, koi GPU guaranteed nahi, availability pe depend.
- Burn rate (measured, Google publish nahi karta): T4 ~1.1-1.9, L4 ~1.5-3, A100 ~5.3-15, G4 ~8.7-13.5 units/hr. Matlab AI Pro ke 200 units = T4 pe ~100+ ghante, A100 pe ~13-38 ghante, G4 pe ~15-23 ghante (agar mile toh).
- Free trial / student promo plan pe Colab benefits NAHI milte (sources ke hisaab se) — pehle Colab me balance check karo, tabhi plan banao.
- Units khatm = runtime ruk jata hai, surprise bill nahi. Idle runtime units khata hai — kaam khatm, disconnect/runtime.unassign() ZAROOR.

## Colab MCP (official, verified)
- github.com/googlecolab/colab-mcp, Apache-2.0. Local agent ko browser me khule Colab session se bridge karta hai; client local hona chahiye + tools/list_changed support (Gemini CLI, Claude Code, Windsurf).
- Setup: `uvx git+https://github.com/googlecolab/colab-mcp` — config `~/workspace/colab-gpu/mcp-config.json`, repo clone `~/workspace/colab-mcp-setup/`, uv `~/workspace/colab-venv/`.
- VM pe server launch hota hai par browser Colab session ke bina initialize response nahi aaya (2026-12-13 test) — asal use Shivam ke PC/laptop pe hoga jahan Colab tab khula ho. Headless VM magic nahi hai.

## VQ use (notebooks/ me ready)
1. PostTrain LoRA training (T4 hi kaafi chhote model ke liye) — adapter Drive pe save, runtime ephemeral hai.
2. Blender/3D render + heavy video export (daily 2D lane VM pe hi rahegi, ye sirf heavy jobs).
3. Private model test (bada model A100 pe, client data kabhi nahi — Google server hai).

## Rules
- Pehle `notebooks/00-gpu-check.py` — kaunsi GPU mili verify, phir kaam.
- Client/private data Colab pe kabhi nahi. Sirf apne models/datasets.
- Paisa: koi naya plan mat lo bina Shivam ke bole — pehle check karo existing plan me units hain ya nahi.
