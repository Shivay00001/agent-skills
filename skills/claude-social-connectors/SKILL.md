---
name: claude-social-connectors
description: Connect Instagram + YouTube to Claude via third-party MCP connectors in Anthropic's directory (Buffer, Metricool, Upload-Post, Postproxy) — honest free-tier limits, safety vetting, and why VQ's own CLIs stay primary. Use when a reel/post claims "connect Instagram/YouTube with Claude free" or when planning social posting/analytics from Claude.
---

# Claude Social Connectors (Instagram + YouTube)

Source: Instagram reel Dg198Dwxonc (@token_tadkaa, Akash, 2026-12-12) — "Connect your Instagram and youtube with claude for free". Verified 2026-12-12.

## Honest verdict — aadha sach
- Sach: Claude CAN reach Instagram + YouTube accounts — through third-party MCP connectors listed in Anthropic's connector directory (claude.ai/directory): Buffer (Anthropic-verified, added Aug 2026), Metricool, Upload-Post, Postproxy, PostWire. One connector covers IG + YT + TikTok/X/LinkedIn/Threads etc.; Claude can draft, schedule, publish, read analytics/comments/DMs depending on connector.
- Correction 1: NO official Instagram or YouTube connector exists — not by Anthropic, not by Meta, not by Google (checked Nov–Dec 2026 directory). Every route is a third-party company holding your platform OAuth tokens. Anthropic's own directory warns community connectors are not verified/controlled by Anthropic.
- Correction 2: "Free" = free tiers with caps, not unlimited. Metricool free: 20 scheduled posts/mo, 30-day analytics. Buffer free: limited channels/queue. Socialync free: 3 posts/mo. Claude free plan: only 1 custom connector. Serious volume = paid plan on the connector and/or Claude.
- Scam guard: any site asking for your Instagram/Google password directly = theft. Legit route always sends you to Meta/Google's own OAuth page with scoped permissions. Never paste connector URLs from DMs/comments — only from claude.ai/directory.

## Safe setup (if ever needed)
1. claude.ai / Claude Desktop → Customize → Connectors → Browse directory → search Buffer (verified) or Metricool.
2. Connect → sign in to that service → connect IG/YT inside it via platform OAuth.
3. Claude Code alternative: `claude mcp add --transport http buffer https://mcp.buffer.com/mcp`, then `/mcp` to sign in.
4. Read-only analytics alternative (₹0, self-hosted): nilaydatta1234/mcp-social-tools (MIT) — YouTube Data API v3 key (10k units/day free) + Instagram Graph API long-lived token; read-only, never posts.

## VQ application — ADAPT, don't switch
- We already post natively: instagram-cli, threads-cli, facebook-cli, vidIQ MCP — no third-party token holder, no per-post caps, ₹0. That stays primary; a connector would be a downgrade + new trust surface.
- Useful only as: (a) client-facing offer angle — "your socials managed from one AI chat" for SMB clients who live in Claude/ChatGPT, set up on THEIR accounts with Buffer/Metricool free tier, founding $99+$25 framing, honest caps stated; (b) backup scheduling lane if a native CLI breaks.
- Never claim "official Instagram/YouTube integration with Claude" in client copy — say "via Buffer/Metricool connector".
- Gate before any client setup: connector in Anthropic directory (verified preferred), OAuth-only, disconnect path shown to client, caps in writing.
