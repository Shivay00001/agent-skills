---
name: davinci-resolve-mcp
description: Control DaVinci Resolve with AI via MCP — DavinciClaude official panel + remote MCP (44 tools, OAuth, credits), and two open-source local servers (samuelgursky/davinci-resolve-mcp 37/390 tools, barckley75/resolve-claude-mcp 48 tools). Use whenever Shivay mentions DaVinci Resolve, DavinciClaude, Resolve MCP, AI video editing in Resolve, captions/transcription in Resolve, or color/Fusion automation. Covers install on his PC (Mac/Windows), Resolve settings, MCP client config, which route to pick, and honest limits (Resolve GUI runs on his PC only, credits cost money).
---

# DaVinci Resolve MCP — three routes

Verified 2026-12-11. All editing happens on Shivay's PC with Resolve open.
This Linux VM cannot run Resolve GUI — never claim a Resolve edit happened here.

## Route A — DavinciClaude (official, panel + remote MCP)
- Site/install: https://davinciclaude.com/install.md — Resolve panel plugin for
  macOS/Windows (installer download) + npx route per install page.
- Remote MCP server: `https://mcp.premierecopilot.com/mcp` (44 editing tools),
  OAuth browser sign-in. Verified live 2026-12-11: 401 unauthenticated,
  protected-resource metadata resource=`https://mcp.premierecopilot.com/mcp`,
  authorization server same domain (/authorize, /token, /register dynamic
  client registration, PKCE S256). Docs: https://docs.premierecopilot.com/integrations/mcp
- Transcription/captions consume **credits = paid**. Ask Shivay before any
  credit-spending tool. Never burn credits for a test.
- Panel flow: install panel → open Resolve → Workflow Integrations panel →
  sign in → chat/edit inside Resolve.

## Route B — samuelgursky/davinci-resolve-mcp (open-source, recommended local)
- https://github.com/samuelgursky/davinci-resolve-mcp · MIT · 4,711 stars
  (2026-12-11), actively pushed same day. Zip in repo library:
  `~/workspace/repo-library/video-editing/davinci-resolve-mcp-2026-12-11.zip`
- 37 MCP tools (390 in full mode) + 18 offline advanced tools, claims 100%
  Resolve Scripting API coverage, local browser control panel.
- Needs: DaVinci Resolve Studio 18.5+, Python 3.10+. Free edition: external
  scripting is Studio-gated; in-app bridge works on free ≤21.0.x
  (`python scripts/install_resolve_bridge.py`, then Workspace > Scripts >
  resolve_bridge). Free 21.1 moved Python scripting to Studio — bridge
  unconfirmed there.
- Install (his PC): `npx davinci-resolve-mcp setup` — installer detects
  Resolve paths and can configure Claude Desktop, Claude Code, Cursor,
  VS Code, Windsurf, Zed, Cline, Codex, JetBrains. Source: `git clone` +
  `python install.py`. Claude Code plugin:
  `claude plugin marketplace add samuelgursky/davinci-resolve-mcp` then
  `claude plugin install davinci-resolve-mcp@davinci-resolve-mcp`.
- Resolve setting first: Preferences > General > External scripting using =
  **Local**, Resolve open with a project loaded.

## Route C — barckley75/resolve-claude-mcp (open-source, simpler)
- https://github.com/barckley75/resolve-claude-mcp · MIT · 409 stars,
  last push 2026-05-14. Zip: `~/workspace/repo-library/video-editing/resolve-claude-mcp-2026-12-11.zip`
- 48 core Resolve tools (edit, color nodes/LUT/CDL, Fusion, Neural Engine:
  Magic Mask, Smart Reframe, scene cut, subtitles, voice isolation),
  `execute_resolve_code` arbitrary Python. FastMCP, direct scripting API,
  no in-Resolve addon.
- Needs: Resolve Studio 18.0+, Python 3.10+, uv. Tested only macOS Apple
  Silicon; transcription (mlx-whisper) + screenshot tools macOS-only.
  Author warns: testing/experimentation, not production, back up projects.
- Install: `git clone https://github.com/barckley75/resolve-claude-mcp.git`,
  `uv sync`, then add to Claude Desktop `claude_desktop_config.json`
  (macOS `~/Library/Application Support/Claude/`, Windows `%APPDATA%\Claude\`):
  mcpServers.resolve = command `uv`, args `--directory <abs path> run resolve-claude-mcp`.

## Which to use when
- Fastest start / captions with polish, willing to pay credits → Route A panel.
- Free, deepest control, Windows or Mac, Claude Code/Cursor → Route B.
- Simple Claude Desktop setup on Mac, local Whisper transcription free → Route C.
- Muse (this agent) remote MCP: Route A server is OAuth-MCP and can be
  registered as a custom connector (resource + authorize/token/register on
  mcp.premierecopilot.com) — but tools act on the Resolve instance linked to
  his PremiereCopilot account/panel, so panel must be installed + Resolve
  open on his PC for edits to land.

## Hard limits / safety
- Resolve must be open on his PC; no PC = no edit. VM cannot substitute.
- AI tools can modify/delete project data — duplicate timeline/project first.
- Credits (Route A) and Studio licence are money steps = Shivay's tap.
- External scripting = Local only; never expose Resolve scripting to network.
