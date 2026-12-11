---
name: context-mode
description: Keep tool output out of agent context — sandboxed execution + SQLite FTS5 index, only matching parts returned. Use for big logs/files/searches in coding agents (Claude Code, Codex, Gemini CLI, OpenCode, Copilot, OpenClaw...).
---

# Context Mode (mksglu/context-mode)
- 36,184★, ELv2 (source-available: free use incl. work; NO hosted/managed service offering it, no license-key circumvention), v2.2.12, active daily (pushed 2026-12-11), zero telemetry, local-only.
- Idea: tool output context me mat daalo — sandbox me chalao, full output SQLite FTS5 index (~/.context-mode) me, agent ko sirf manga hua hissa. Bench claim: median 99.4% bytes saved (author bench, unverified by us).
- MCP tools: ctx_execute, ctx_batch, ctx_index, ctx_search, ctx_resume, ctx_stats, ctx_doctor, ctx_upgrade, ctx_purge.
- Install: `npx context-mode setup` (agent auto-detect) / `npx context-mode doctor` / MCP stdio: `npx context-mode server --agent <id>`. Verified on VM 2026-12-11: --help works.
- Hamare liye: Muse runtime supported list me nahi hai — direct plugin nahi chalega; lekin pattern ADOPT karo: bade output ko file/index me rakho, grep/head se sirf zaroori hissa context me lao (token economy rule se match). Shivay ke PC pe Claude Code/Codex ho toh wahan install karo. VQ Agent Core me yehi architecture (sandbox+FTS5) dependency product ban sakta hai — ELv2 ki wajah se code copy karke hosted bechna mana hai, apna implementation likho.
- Library: ~/workspace/repo-library/context-mode.zip (11MB) + context-mode-src/
