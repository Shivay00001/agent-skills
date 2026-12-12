# ECC — Everything Claude Code (affaan-m/ECC)

Source: Karan Soun reel DgkQEszqGXW (2026-12-05) — "72 agents for Claude Code, whole repo free".
Verified 2026-12-12: github.com/affaan-m/ECC, MIT, ~319k stars, v2.2.3.
Re-verified 2026-12-12 (farzi_omer reel Dg2CEiDt7Ia): 321,552 stars, 47,059 forks, MIT, pushed 2026-12-10. Reel numbers (60+ agents/250+ skills/80+ hooks) understate actual counts (72/328/~99). "CEO shocked" = unverified hype, no primary source. Reel install command `npx secret-repo@latest` is a placeholder/fake — official only: plugin marketplace or `npx ecc-universal setup`.
Library zip counted directly: agents/ = 72 entries, skills/ = 328 dirs, commands/ ~99 shims.
Zip: ~/workspace/repo-library/ai-agents/ECC-2026-12-10.zip (39MB, 6,757 files). Not extracted/run.

## What it is
Agent-harness kit on top of Claude Code (also Codex/OpenCode/Cursor adapters):
planner-before-code, TDD, code/security review (AgentShield), memory/instincts,
continuous learning, skill-create from git history, hooks + rules packs.

## Install (official channels only — mirrors are a supply-chain risk)
Inside Claude Code: `/plugin marketplace add https://github.com/affaan-m/ECC` then `/plugin install ecc@ecc`.
Or guided: `npx ecc-universal setup` (Node 18+, Claude Code 2.1+).
Pin a tag (e.g. #v2.2.3) — main moves fast and manifest counts drift.

## Rules for VQ use
- Do NOT install all 328 skills: context bloat. Pick per-job skills only
  (planner, security scan before client handover, skill-create) — reel's own advice.
- Read any skill/hook before enabling: hooks run code on your machine.
- Needs Claude Code subscription to run — repo free, harness is not. ₹0 route = mine patterns
  (planner-first, security-scan gate, skill-from-history) into own skills/Agent Core, no copy-paste of code without MIT attribution.
- Best VQ value: security-scan gate before client delivery + planner pattern for builds.
