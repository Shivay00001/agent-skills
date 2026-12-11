# Drive open.zip triage — 2026-12-11

Source: user's Google Drive folder https://drive.google.com/drive/folders/1LwDkUCxf9BUfNvFZxIEgegSYDfClaBvJ → `open.zip`, 1,239,557,392 bytes, downloaded to `~/workspace/repo-library/drive-open-2026-12-11.zip` (size verified exact; first attempt truncated at 1,224,210,922 B by SIGTERM, retry succeeded). Extracted outer zip to `~/workspace/repo-library/drive-open/` — 52 nested zips, 1,249.1 MB uncompressed.

## What it is
Shivay's own archive bundle: book manuscripts/covers (170 DOCX/PDF, All 98 DOCX/PDF/EPUB/covers, all-books-*, 01-tech-books, 1-tech-skills-books, all-research-books, all-dharm-books, books-rest, Covers part 5, Tech_reels_2026-11-23), research papers, class 11/12 Hindi-medium material, RailSanya PSC data, his System-Builder Replit project, JaatRam Chrome extension (x2, duplicate), LUT packs, and third-party repo zips.

## ADOPT — installed to ~/workspace/custom-skills/ (94 → 131)
From `ai-agent-skills-main.zip` (Shivay's own collection, VisionQuantech Custom Commercial License, 218 SKILL.md) — 34 installed, secret-scan clean:
flick, bug-bounty-prevention, browser-automation, diagram-generator, docs-generator, github-management, marketing-and-pr, omnichannel-promotion, main-researcher-system, production-readiness-audit, safe-coding-practices, api-security, llm-security, supply-chain-security, database-security, email-security, security-guidance, code-audit, awesome-design-md, engineering-mastery, uaaf-lean, reticle, minimal-fix, ponytail-review, goal-verifier, skill-repair, changelog-scan, draft-release-notes, issue-triage, ci-triage, dependency-triage, devops-checklist, codebase-flow-diagrams, antigravity_guide.
Plus: `3d-animator` (code-only cinematic 3D films, three.js headless render, kit/ included) and `sculta` (SKILL.md only — Rust 3D engine binary still needs building from the zip).

## ADAPT / kept in library, not installed
- LUT packs (Complete_Pro_LUT_Pack_Edge40_Rec709 + Universal_All_Phones_LUT_Pack): 16 .cube files extracted to `video-editing/luts/` for the reels color-grade pipeline.
- OpenCut-main (video editor), cicada-main, kitesurf-main, Mika-main (Android agent), antigem-standalone, minimind-master (LLM training), YouPI-PG-main (payments), openfuse-main, hyperswitch-main (payments infra), openclaw-android-0.5.1: kept as zips in `drive-open/`; evaluate on demand.
- ai-agent-skills remainder (~184 skills): competition-* offensive-security pack (~40), bigquery/gcp pack, reverse-engineering pack, pentest/CTF tooling — left in the zip; install on demand. remotion-video skipped (duplicate of installed remotion-* set), open-seo skipped (needs OpenSEO MCP; ai-seo covers), scrapegraph-ai skipped (scraping — Lead Finder stop order), watermarks-remover skipped (ToS-grey).

## SKIP / already in library (duplicates inside open.zip)
supoclip-main, clipsai, postiz-app, yt-dlp, mcp-for-blender-main, rust-blender-mcp-main, xtool-main — already in repo-library from earlier batches. cicada-main-1.zip = duplicate of cicada-main.zip; JaatRam-extension (1).zip = duplicate. blender-main.zip = Blender source (MANIFEST rule: use prebuilt binary, don't build from source). System-Builder.zip = his Replit project incl. `.local/state/replit/agent/*.bin` — NOT extracted further, NOT pushed anywhere (possible session state/secrets). 5437cce9-*.zip = crawler scripts (crawl*.py) — kept unextracted. Book/research/class archives kept as zips in `drive-open/` (his own content, no extraction needed).

## Sync
New skills + this log pushed to private repo Shivay00001/agent-skills under `skills/<name>/` and `docs/drive-open-triage-2026-12-11.md`.
