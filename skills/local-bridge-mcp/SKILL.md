# LocalBridge MCP — VS Code workspace ko remote AI agent se jodo (safe config)

Source: Shivay shared 2026-12-12. Repo DarshanGupta17/local-bridge-mcp, verified GitHub API 2026-12-12: 6★, 0 forks, v1.0.5, pushed 2026-12-02, created 2026-09-20. Publisher Darshangupta, ext id Darshangupta.localbridge.
Licence: PROPRIETARY — free personal+commercial use, lekin redistribute/resell/modify/repackage mana hai. Isliye code clone/library me copy nahi; sirf Marketplace se install + use.

## Kya karta hai
VS Code me khula folder = remote MCP server (29 tools): read/write/create/delete files, git status/diff/log (read-only), run_command/start_process, run_tests, diagnostics, localhost http_request, project context. Model Claude/ChatGPT/Gemini me rehta hai, code/terminal machine pe. Koi backend server nahi; localhost listen, optional ngrok/Cloudflare tunnel. Token + ngrok authtoken VS Code SecretStorage me.

## Security sach (risky hai, samajh ke chalao)
- Ye arbitrary local execution exposure hai: jiske paas MCP token hai woh workspace files padh/likh sakta hai aur shell commands chala sakta hai. Token = password. URL query me token history/logs/screenshot me leak hota hai.
- Mitigations built-in: auth default on, workspace boundary + traversal/symlink check, .env/keys sensitive-path rules, destructive ops pe VS Code approval modal, output size-limit + secret redaction, audit log.
- Phir bhi: tunnel ON = internet se tumhari machine reachable. Sirf tab on karo jab remote client (browser Claude/ChatGPT) chahiye; kaam khatm = Stop + tunnel band. Token kabhi share/commit/screenshot nahi. Sirf apna project folder kholo, poora home/drive nahi. Approval modal bina padhe approve mat karo. Chhota repo, 6★ — supply-chain trust kam hai, update ke baad changelog dekho.

## Safe config (Shivay PC)
1. Install: `code --install-extension Darshangupta.localbridge`
2. Project folder kholo → LocalBridge sidebar → Start (auto-start nahi hota).
3. Pehle localhost only try karo (`http://127.0.0.1:<port>/mcp` + Bearer token). Tunnel sirf zarurat pe: ngrok authtoken SecretStorage se (LocalBridge: Configure ngrok), settings me plain mat rakho.
4. Claude/ChatGPT: remote HTTP connector, No OAuth, full URL with token paste. Gemini CLI: Copy MCP Config JSON ~/.gemini/settings.json me.
5. Session end: Stop dabao, token rotate agar kahin paste/screenshot ho gaya ho.

## VQ relevance
- Shivay PC pe Claude/ChatGPT ko seedha VQ repo access — bina code upload kiye agent coding. Client machine pe FDE setup angle: client ke workspace me agent, data client ke paas (sovereign pitch), founding $99+$25, tunnel/token client control me.
- Hamare VM/Muse ke liye nahi — yahan direct file/shell access pehle se hai; ye PC-side tool hai.
