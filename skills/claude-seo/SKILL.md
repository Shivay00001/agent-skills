---
name: claude-seo
description: Claude SEO (AgriciDaniel/claude-seo) — 19-agent SEO audit plugin for Claude Code. Use for full site audit, GEO/AI-citation check, schema, sitemap, CWV, prioritized fix plan with /100 score; also as free-audit lead magnet for prospects.
---

# Claude SEO — 19-Agent Audit

Source reel: @numanxbt (2026-12-10) comment-SEO funnel; claim verified 2026-12-12.
Repo: github.com/AgriciDaniel/claude-seo — MIT, free/open-source, ~28k+ stars (reel figure; trackers show higher), 26 sub-skills + 19 specialist sub-agents, up to 17 parallel.
Already saved locally: ~/workspace/claude-seo-save (Nov 2026 copy, README-VQ.md present) — do not re-download; refresh only on Shivay's go-ahead (execution-risk check on the saved tree).

## What it does
- `/seo audit <url>` full audit: technical (crawl/index/CWV-INP), content E-E-A-T, schema, sitemap, performance, visual, GEO.
- Ranking gaps from Search Console data: high impressions + low clicks queries.
- GEO: is brand cited/recommended in ChatGPT/Gemini/Perplexity/AI Overviews.
- Output: exact score /100 + Critical→Low prioritized fix plan (not 200 vague warnings).
- Extras: local, ecommerce, hreflang, drift snapshots, agentic readiness (llms.txt/WebMCP).

## Install (Claude Code, Shivay PC)
`/plugin marketplace add AgriciDaniel/claude-seo` then `/plugin install claude-seo@agricidaniel-claude-seo`, `/seo setup`. Needs Claude Code 1.0.33+, Python 3.11-3.14.
Manual: git clone + read install.sh before running (never curl|bash).

## Honest limits
- Reel's 0→54,500 clicks / 1.05M impressions / $0 ads = creator's mock/self-reported dashboard, not proof for VQ.
- Full audit burns heavy Claude quota (many agents, some Opus); single-page check cheaper.
- AI recommendations (schema/canonical/redirects) need human review before production.
- VQ use: audit visionquantech.com + prospect sites as free-audit hook (Floto-style) → founding $99+$25 fix offer; pair with ai-seo + vibe-coding-security skills.
