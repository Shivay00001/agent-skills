---
name: free-claude-code-proxy
description: Free Claude Code (Alishahryar1/free-claude-code) local proxy routing Claude Code/Codex/Antigravity to free-tier providers (NVIDIA NIM, Gemini, OpenRouter, Groq, Ollama). Use for zero-cost coding lane setup for Shivam.
---
# Free Claude Code Proxy (verified 2026-12-13)
Source reel: @techwithbaislaji_ Dert-bsy4pO — claim aadha sach.
## Sach
- Repo real: github.com/Alishahryar1/free-claude-code, ~79k stars, active (pushed 2026-12-13), AGPL-3.0-only.
- Ye Claude free nahi deta — local proxy hai (127.0.0.1:8082) jo Claude Code ki API calls free-tier providers pe bhejta hai: NVIDIA NIM, Gemini AI Studio, OpenRouter :free, Groq, Cerebras, Ollama local. Model quality provider ki, Claude Opus nahi.
- "1.3B free tokens" marketing number hai — asal limit har provider ke free tier ki hai, kabhi bhi badal sakti hai. ChatGPT route subscription OAuth se hai, free nahi.
- AGPL: apne use ke liye theek, client product me bundle/host karke bechna nahi (copyleft). Anthropic se affiliated nahi.
## Setup (Shivam PC/VM)
1. Installer: curl -fsSL https://raw.githubusercontent.com/Alishahryar1/free-claude-code/main/scripts/install.sh | bash (script pehle padho)
2. fcc-server chalao, Admin UI http://127.0.0.1:8082/admin
3. Free key lagao: NVIDIA NIM (build.nvidia.com) ya Gemini (aistudio.google.com/apikey — Shivam ka Google OAuth tap, key abhi pending) ya OpenRouter.
4. MODEL set karo e.g. gemini/models/gemini-3.1-flash-lite ya open_router/openrouter/free, Validate, Apply.
5. fcc-claude se Claude Code proxy route pe chalega.
## VQ use
- Bulk coding/tools/blogs code ke liye ₹0 lane, GLM nightly + Groq ke saath teesra fallback.
- Client delivery ispe depend mat karo — free tier band/rate-limit ho sakta hai.
- Keys sirf local Admin UI me, repo/chat me kabhi nahi.
