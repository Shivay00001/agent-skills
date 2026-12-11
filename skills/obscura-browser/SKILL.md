# Obscura Browser
Rust headless browser for AI agents (h4ckf0r0day/obscura, Apache-2.0). ~30MB RAM/instance vs 200MB+ headless Chrome, ~70MB binary, V8 JS, CDP-compatible (Puppeteer/Playwright drop-in), built-in MCP server (12 browser tools), stealth mode (source build --features stealth; not in Docker image).
Use: VQ Agent Core / Oracle A1 pe lightweight browser backend, parallel agent browsing kam RAM me. Speed claim hype hai (reel test: Chrome barabar/tez), RAM + AI/MCP sach.
Install: docker run -d --name obscura -p 127.0.0.1:9222:9222 h4ckf0r0day/obscura ; MCP: docker run --rm -i h4ckf0r0day/obscura mcp
Library: ~/workspace/repo-library/obscura-2026-12-12.zip (20MB)
Limit: WebGL missing, CDP flags detectable — stealth perfect nahi; login/OTP wale kaam real Chrome hi.
