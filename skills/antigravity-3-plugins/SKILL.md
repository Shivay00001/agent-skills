# Antigravity 3 Plugins — Mobbin, Context7, Supabase

Stop using Google Antigravity without these three plugins. Cloned from @codehype_'s reel (3 Dec 2026): "Stop using Antigravity without these 3 plugins!!"

Source: https://www.instagram.com/reel/DgfDgJQs7cD/ (watched frame by frame, 4 Dec 11:44–12:03 IST). Install commands below were verified against the official pages the reel shows — the reel itself shows no copy-pasteable commands and no links (its CTA is: comment "plugins" and the creator DMs the links).

## The claim

Without these plugins you are using ~1% of Antigravity, and the agent builds generic "AI slop" frontend instead of real designs. With them, the agent works from real shipped screens, current docs, and your real backend.

## 1. Mobbin (Mobbin MCP) — real designs, not AI slop

- **What it is:** a design-reference library of **600,000+ real shipped app screens**. Its MCP server gives the agent access to those screens, so it builds on design patterns that already work instead of guessing.
- **Reel demo:** a Neobank KYC flow — the agent pulls real KYC / checkout / pricing screens from top fintech apps (Wise, Binance, Qantas screens shown on mobbin.com's MCP page). Diagram shows Mobbin connected to Claude, ChatGPT, v0, etc.
- **Why:** so the agent's apps look like real products, especially frontend work.
- **Install in Antigravity (verified from Mobbin's official docs, docs.mobbin.com/mcp/clients/antigravity-app, updated 3 Nov 2026):**
  1. In Antigravity, click **Customizations** in the left sidebar.
  2. On the **Marketplace** tab, search for **Mobbin** and click the Mobbin plugin.
  3. Click **Add**.
  4. A browser window opens — sign in with your Mobbin account and click **Continue** to authorize.
  5. Copy the code from the "Google Antigravity" page, paste it into the **Paste code** field in Antigravity, click **Submit**.
  6. Open the plugin's **MCP** tab — once connected, the Mobbin MCP server shows its tools as enabled.
- **First try (from the docs):** "Search Mobbin for onboarding screens from banking apps"
- **Cost note (not a reel claim):** Mobbin's own site, as shown in the reel, says its MCP is "Available on Pro & Team plans" with unlimited usage during beta. The reel itself makes no free/paid claim — check the plan before assuming it is free.

## 2. Context7 — up-to-date docs for the agent

- **What it is:** "Up-to-date docs for AI agents." It feeds the agent up-to-date, version-specific documentation and code examples straight from the source.
- **Why:** without it the agent relies on outdated or generic information — code examples based on year-old training data, hallucinated APIs that don't even exist, generic answers for old package versions.
- **Install (verified from the official README, github.com/upstash/context7, 65,854 stars, MIT):**
  - One command (needs Node.js 22.13+): `npx ctx7 setup` — authenticates via OAuth, generates an API key, installs the skill. Choose CLI + Skills or MCP mode. Target a specific agent with `--cursor`, `--claude`, or `--opencode`.
  - Manual MCP instead: server URL `https://mcp.context7.com/mcp`, pass your API key via the `Authorization: Bearer YOUR_API_KEY` header. Free API key at context7.com/dashboard for higher rate limits.
  - Remove later with `npx ctx7 remove`.
- **Use it in prompts:** add `use context7` to any request, e.g. "Create a Next.js proxy that checks for a valid JWT in cookies and redirects unauthenticated users to /login. use context7"
- **Tips from the README:**
  - Use a library ID to skip matching: "Implement basic authentication with Supabase. use library /supabase/supabase for API and docs."
  - Specify the version in the prompt: "How do I set up a Next.js 16 proxy? use context7"
  - Add a standing rule (Cursor Settings > Rules, or CLAUDE.md): "Always use Context7 when I need library/API documentation, code generation, setup or configuration steps without me having to explicitly ask."

## 3. Supabase — your real backend, not a mock

- **What it is:** connects your AI coding agent directly to your Supabase database/platform, so the agent works with your real backend — manage migrations, execute SQL functions, etc. — instead of a fake/mock one.
- **Why:** a mock backend means the agent's code never touches reality; with the plugin it builds against the real thing.
- **Get it:** Supabase's "AI Tools" page ("Connect your AI coding agent to Supabase") → "Pick your agent" → choose the **Antigravity card (labelled "PLUGIN + MCP")**. Other cards shown: Claude Code (PLUGIN + MCP), Cursor, Devin Desktop, Gemini CLI.
- **Key mechanic from the reel:** a plugin bundles the MCP server, Skills, Hooks, Agents and slash commands — "Bundling the MCP server and agent skills into a single plugin means you can set up both in one step."
- **Manual setup (verified from Supabase's official MCP docs, supabase.com/docs/guides/ai-tools/mcp):** the hosted server is `https://mcp.supabase.com/mcp` — nothing to install, no token to copy; your client opens a browser sign-in to Supabase (OAuth). Scope it with URL parameters, combinable: `https://mcp.supabase.com/mcp?project_ref=YOUR_PROJECT_REF&read_only=true`. In Antigravity, add it under `serverUrl` in the MCP config (IDE: "…" → MCP Servers → Manage MCP Servers → View raw config; Antigravity 2.x central file `~/.gemini/config/mcp_config.json`). Supabase also offers a "Plugin for AI Coding Agents" that installs the MCP server plus its agent skills in one step.
- **Safety note from the docs:** this connects an AI model to a real database — start with `read_only=true` and one `project_ref` until you trust the setup.

## Order of setup

1. Context7 first (docs stop the hallucinations — every other step depends on correct APIs).
2. Supabase next (real backend before building features on top of it).
3. Mobbin last (design references once the app has real screens to build).

## Honest limits

- The reel shows no install commands for Mobbin or Supabase and no links at all — links come only from commenting "plugins" for a DM. The setup steps in this skill come from the vendors' official docs (linked above), not from the reel — do not present them as "from the reel".
- Do not confuse this reel's three with the creator's separate 27 Nov 2026 carousel "You're only using 1% of Antigravity", which lists a different set of five: Context7, Ralph Loop, CodeRabbit, Conductor, Mobbin.
- The "1%" claim is the creator's hook, not a measured figure.
