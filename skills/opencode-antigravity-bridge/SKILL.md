---
name: opencode-antigravity-bridge
description: Bridge OpenCode free models with Google Antigravity safely — shared workspace/memory/skills, MCP tool bridge, free provider config. Use when user wants free models inside Antigravity or OpenCode+Antigravity connected.
---

# OpenCode ↔ Antigravity Bridge (verified 2026-12-12)

Source reel Dg1iJBroH6c (@pratham_ai): free models from OpenCode
(OpenRouter/NVIDIA/Token Harbor) running in Antigravity, both sharing
sessions/memory/skills/directory, OpenCode delegating a PDF read to Antigravity.

## Sach / aadha sach
- OpenCode free models: SACH. Built-in limited-time free models in /models,
  plus /connect providers (OpenRouter :free, Groq) and custom
  OpenAI-compatible providers (NVIDIA NIM integrate.api.nvidia.com/v1)
  in opencode.json. Rate-limited, can vanish, some retain data while free.
- "Free models inside Antigravity as its reasoning model": AADHA SACH.
  Antigravity plans docs: no BYOK/BYOE for custom endpoints. Since app
  2.39.0 (8 Dec 2026) personal accounts can add a *Gemini* API key only
  (Settings > Models > API Keys) — Hydrogen free tier, Neon/Carbon paid.
  OpenRouter/NVIDIA/Nemotron cannot become Antigravity's core model
  through any supported setting. Proxy/login-token hacks = unsupported,
  ToS/account risk, never use.
- "Same sessions/memory": no native session sync. What works is a shared
  workspace: same folder, AGENTS.md/rules, skills dir, memory files.
  Delegation works via MCP: expose one agent as a tool to the other.

## Safe bridge architecture (₹0)
1. One workspace folder opened in both. AGENTS.md = shared rules/memory
   index; memory/ notes both read+write; skills/ shared (symlink if needed).
2. OpenCode side: /connect OpenRouter (free key, no card) + Groq;
   custom provider for NVIDIA NIM in opencode.json with env-var key,
   never key in file. Pick :free models; expect 429s, add fallback order.
3. Antigravity side: built-in selector models, or own Gemini key
   (Hydrogen free tier; content may be used by Google on free tier —
   no client secrets there).
4. Delegation: local MCP server (stdio) exposing `opencode_run(prompt, dir)`
   as a tool inside Antigravity, and/or `agy` CLI call from OpenCode.
   Approval modal on for shell/file writes; workspace boundary only.
5. Handoff protocol: task file in workspace (task.md → result.md) so both
   agents see state; never paste API keys/tokens into chat or repo.

## VQ use
Free coding lane on Shivay PC: OpenCode free models for bulk work,
Antigravity Gemini for planning/review, shared VQ skills+memory.
Client/FDE angle: sovereign setup on client machine, data stays local,
founding $99+$25 first 3, half advance — honest: free tiers rate-limited,
paid key is client's cost.
