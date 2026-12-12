---
name: mcp-market-skills-vetting
description: MCP Market (mcpmarket.com/tools/skills) Agent Skills directory — honest verdict on "142,000 free skills" claims, safe discovery + vetting gate before installing any third-party SKILL.md, and listing angle for VQ's own skills. Use when a reel/post promotes free skill marketplaces or when hunting a ready skill instead of writing one.
---

# MCP Market Skills — Discovery + Vetting Gate

Source: Instagram reel DZu9DQ7TGvw (@aiwithunnati, Unnati Tripathi, 2026-06-18) — "Comment Skills, I'll DM setup guide"; demo: mcpmarket.com Agent Skills, 142,000 skills, download SKILL.md, drop into Claude/Codex/Gemini. Verified 2026-12-12 against mcpmarket.com/tools/skills live.

## Honest verdict — aadha sach
- Sach: directory real hai. mcpmarket.com/tools/skills = Agent Skills directory + marketplace for Claude/ChatGPT/Codex; SKILL.md download + install paths real hain (~/.claude/skills/, .claude/skills/, ~/.codex/skills/). Skills format open standard hai (Anthropic-origin, agentskills.io), ~100 tokens scan / <5,000 activated.
- Correction 1: "sab free" galat hai. Live page pe premium skills $19 each listed hain ("buy premium skills from verified sellers"); free wala hissa open-source indexed skills hai. Reel ka "142,000" count live page pe ab confirm nahi hota — indexed/scraped count lagta hai, duplicates + quality variance ke saath. Count ko capability mat samjho.
- Correction 2: risk-free nahi hai. Skill = instructions + optional scripts jo agent ke apne access (files, shell, network, credentials) se chalte hain. Anthropic guidance: sirf trusted source, poora folder audit karo, install ko software install jaisa treat karo. Comments me bhi log malware/reverse-shell + 403 ki chinta utha rahe the — sahi chinta hai.
- DM-gated setup guide engagement bait hai; link public hai, comment karne ki zaroorat nahi.

## Vetting gate (koi bhi third-party skill install karne se pehle, bina exception)
1. Source repo dekho: author, licence, last commit, stars — marketplace page pe rukna mat, asal GitHub repo kholo.
2. Poora folder padho: SKILL.md + scripts/ + references/. Shell commands, network fetches, credential reads, "hide this / don't tell user" type instructions = reject.
3. allowed-tools frontmatter check karo — ye pre-approval hai, sandbox nahi.
4. Licence commercial use allow kare tabhi client kaam me; AGPL/proprietary = internal-only ya reject.
5. Pin karo: exact commit/version record karo; update = dobara review.
6. Pehle isolated test: dummy data, koi secret nahi; output verify karke hi library me daalo, apni SKILL.md apne shabdon me likho (copy-paste nahi).

## VQ application — ADAPT
- Hum already ~190 custom skills + public agent-skills repo (VisionQuantech Commercial Business Licence) chala rahe hain — marketplace hamare liye discovery source hai, dependency nahi. Naya topic aaye toh pehle apni library, phir MCP Market/GitHub search, phir khud likho.
- Listing angle: VQ skills ko marketplace/directories pe list karna distribution lane hai (daily listing rule) — lekin commercial licence terms saaf likh ke; free download deke licence todna nahi.
- Client copy me kabhi "142,000 skills" ya "risk-free" claim nahi; bolna hai toh "vetted skills, audit karke install".
- ₹0 rule: premium $19 skills nahi kharidne; free open-source + vetting hi route hai.
