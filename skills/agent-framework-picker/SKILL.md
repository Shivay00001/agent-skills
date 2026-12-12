---
name: agent-framework-picker
description: Pick the right open-source AI agent framework (LangChain/LangGraph/CrewAI/MetaGPT/Dify/AutoGPT) by use-case + license trap check. Use before building any client agent on a third-party framework or quoting a hosted/multi-tenant agent product.
---

# Agent Framework Picker (verified 2026-12-12, GitHub API)
Source reel: @jayeshn.ai Dgy7Z10pBFD — claims verified sach.

| Framework | Stars | License | Kab use karo |
|---|---|---|---|
| LangChain | 150,673 | MIT | LLM ko tools/data/memory se jodna, RAG glue |
| LangGraph | 46,206 | MIT | Agent ka har step control me — stateful graph, human-in-loop, production agents ke liye best default |
| CrewAI | 61,762 | MIT | Agents ki team, har ek ka role (researcher/writer/reviewer type flows) |
| MetaGPT | 71,625 | MIT | AI software-company simulation — BUT last push Jan 2026, stale; naya project ispe mat banao |
| Dify | 162,871 | Modified Apache 2.0 | No-code drag-drop workflows, client ko visual builder dena ho |
| AutoGPT | 188,462 | Platform = Polyform Shield, baaki MIT | Experiment/demo; platform code competing hosted service me NAHI bech sakte |
| AutoGen (Microsoft) | 61,985 | CC-BY-4.0 | ARCHIVED Nov 2026 — no bug/security fix. Naya project bilkul nahi; Microsoft khud Agent Framework bolta hai |

## License traps (client kaam se pehle check)
- Dify: commercial use allowed, BUT multi-tenant SaaS (ek deployment, kai clients) chalane ke liye Dify se written commercial licence chahiye. Single-tenant per client = safe.
- AutoGPT platform (autogpt_platform/): Polyform Shield — competing hosted agent service banana/bechna mana. Repo ka baaki hissa MIT hai.
- MetaGPT/AutoGen: license theek, maintenance dead — client delivery me risk, avoid.

## VQ rule
- Default: apna VQ Agent Core (dependency moat) — framework sirf tab jab client specifically maange ya speed chahiye.
- Framework chahiye to: production agent = LangGraph, role-team flow = CrewAI, client-facing no-code = Dify (single-tenant), RAG glue = LangChain.
- Quote/pitch me framework ka naam backend me rakho, customer ko sirf VisionQuantech dikhao.
- Stars/activity quote karne se pehle GitHub API se fresh check — numbers badalte rehte hain.
