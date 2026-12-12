---
name: superpowers-methodology
description: obra/superpowers agentic engineering methodology — brainstorm before code, written plan, TDD RED-GREEN-REFACTOR, systematic debugging, verification before completion. Use for serious VQ/client builds and when setting up Claude Code/Codex/OpenCode on Shivay's PC.
---

# Superpowers Methodology (obra/superpowers)

Source: Instagram reel DgX9Vr9yQz3 (@samar.develops, Samar Singh, 2026-11-30) — "Stop using Claude like a damn intern": skill named Superpowers makes Claude plan first, clear doubts, TDD, verify each phase, open source free. Audio transcribed + verified 2026-12-12.

## Verified facts (GitHub API 2026-12-12)
- Repo: github.com/obra/superpowers (Jesse Vincent / Prime Radiant), MIT licence, 336,637 stars, 30,043 forks, pushed 2026-12-12. In Anthropic's official Claude Code plugin marketplace.
- 15 skills (v7.0.2): brainstorming, writing-plans, executing-plans, subagent-driven-development, dispatching-parallel-agents, test-driven-development, systematic-debugging, verification-before-completion, requesting/receiving-code-review, using-git-worktrees, finishing-a-development-branch, using-superpowers, writing-skills, diagnosing-superpowers.
- Install (Claude Code): `/plugin install superpowers@claude-plugins-official`. Also Codex, Cursor, Gemini CLI, Copilot CLI, OpenCode per README — install separately per agent.

## Honest verdict
- Sach: reel ka claim sahi hai — plan-first, doubt-clearing questions, TDD, per-phase verification, MIT free. Ye textbook senior-engineer workflow ko enforce karta hai, magic nahi.
- Aadha sach: "senior dev ki zarurat nahi" overclaim hai. Method galtiyaan kam karta hai, judgement replace nahi karta. Chhote one-line fixes pe full ceremony = token/time waste; skill bodies bade hain (2,500+ words kuch ke), context cost real hai.
- Free = plugin free; Claude Code/Codex plan paid practical hai. OpenCode free lane ke saath chal sakta hai (opencode-antigravity-bridge skill dekho).

## VQ application
- Bade builds (client system, wacrm, Agent Core): brainstorming gate -> written plan -> TDD -> verification-before-completion. Hamare standing engineering bar (zero logic breaks, verify-before-claim) se seedha match karta hai.
- Chhote tools/one-file utilities: halka version — plan 5 line, test, verify live. Full ceremony nahi, speed bhi chahiye (distribution bottleneck hai, building nahi).
- Shivay ke PC pe Claude Code/OpenCode setup ho toh plugin install karna; yahan Muse runtime me plugin install nahi hota — method yahi skill se apply hota hai.
- Pair: clean-architecture-prompt (structure), root-cause-fix (debugging), goal-verifier (completion proof).
- Client claim kabhi nahi: "AI senior dev replace kar dega" — honest claim: disciplined process, tested delivery.
