# PlugKit Social MCP (verified 2026-12-12)

Reel DgzQPE6gz0V (@qerchi): "Claude just plugged into your Instagram" via PlugKit — post/schedule IG/TikTok/YouTube/Facebook/LinkedIn, reply comments/DMs, stats/best-time. Comment "TOOL" DM bait.

## Verdict: sach, "free" nahi
- Real hosted MCP: `https://api.plugkit.co/mcp`, ~103 tools, official platform APIs + OAuth. Claude Code: `claude mcp add -t http plugkit https://api.plugkit.co/mcp`, scopes mcp:read / mcp:write, approval before publish.
- Pricing (plugkit.co, checked Sep–Nov 2026 pages): Creator $49/mo 5 accounts, Pro $97/mo 30, extra $3→$1.50/account. 7-day trial; sources conflict on card-upfront — assume card needed. No permanent free tier. X calls metered pass-through.
- Limits: IG professional/creator account required for publish/DM/stats; Meta cap 100 API posts/24h; LinkedIn member profile only (no company Page/DMs per review); no TikTok/YouTube messaging; tokens held by PlugKit (third party).

## VQ rule: ADAPT, switch nahi
- Native instagram/threads/facebook CLIs ₹0 bina caps already chalte hain — PlugKit $49/mo downgrade hai jab tak revenue nahi.
- Client angle: SMB "socials managed from one AI chat" setup unke account/plan pe, founding $99+$25, PlugKit cost client ka, caps honest. Related: claude-social-connectors skill (Buffer/Metricool comparison).
- Kab reconsider: paying clients ke multi-account distribution pe jab manual CLI time cost > $49/mo, ya comment-to-DM automation client ke liye paid feature bane.
- Safety: legit route platform OAuth page pe bhejta hai; password maangne wali site = theft. Read-only scope pehle, write scope approval ke saath.
