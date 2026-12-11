---
name: sleepytoken
description: Spend leftover AI subscription quota overnight — Rust CLI mines notes/agent sessions/TODOs, ranks unfinished ideas, writes SPEC.md, runs installed coding agents in parallel until usage resets, morning REPORT.md. For VQ overnight backlog builds on Shivay's PC.
---

# sleepytoken — leftover AI tokens overnight (triaged 2026-12-11)

Source reel: https://www.instagram.com/reel/Dgzmhd0zIg_/ (@lettheprofitflow, "Save Unlimited AI Tokens", comment-for-repo funnel).
Repo: https://github.com/erkamyaman/sleepytoken — MIT, Rust, ~785★ (11 Dec 2026), created 2026-12-08, bahut naya — pehle chhota test.
Library: `~/workspace/repo-library/sleepytoken-2026-12-11.zip` (3.1MB, sha256 aac518c5…29195). Extract/run abhi nahi kiya.

## Kya hai
"You sleep. Your agents don't." Subscription usage window reset hone par bacha quota waste hota hai — sleepytoken usi leftover ko kaam me badalta hai. "Unlimited" reel ka hook hai, sach ye hai: sirf bacha hua quota, paid overage OFF rakho warna bill aayega.

## Pipeline
1. **Mine** — Claude/Codex/Gemini sessions, markdown notes (Obsidian/Logseq), TODO comments, GitHub/Linear/Jira issues padh ke ideas rank karta hai.
2. **Pick** — agent tonight's work chunta hai: unfinished, worth doing, akele kuch ghanto me doable.
3. **Grill** — har idea pe decision questions khud notes se answer karke `SPEC.md` banata hai.
4. **Build** — PATH pe mile saare agents (Claude Code, Codex, Gemini CLI, Grok, Cursor, Copilot, OpenCode, Qwen, Aider…) parallel, alag git worktree/branch pe. Ek limit hit kare toh dusra `NOTES.md` se takeover, window reset pe pehla wapas.
5. **Report** — subah ek `REPORT.md`: kya pick kiya, kya bana, kahan hai. `git push`/publish default blocked, changes local branch pe review ke liye.

## Commands
```
npm install -g sleepytoken   # ya cargo install sleepytoken / GitHub release binary
sleepytoken status           # kaun se agents, kitna quota bacha
sleepytoken ideas            # ranked ideas preview
sleepytoken run --until 07:30
sleepytoken report
sleepytoken replay
```
macOS pe caffeinate se machine awake; laptop plugged-in, lid open.

## VQ use
- Shivay ke PC pe raat bhar backlog: tool builds, blog drafts, repo fixes — subah report review, phir deploy apne gates se (hook monitor, verify-live).
- Safety: paid overage har platform pe OFF confirm karo pehle; headless auto-edit sirf controlled workspace/branch pe; secrets redaction local hota hai phir bhi notes me credentials mat rakho.
- Caveat: 3 din purana repo, quota-reading sirf kuch agents (Codex/Claude) native, baaki limit-message pe rukte hain. VM pe Muse runtime ke saath direct fit nahi — PC lane hai.
