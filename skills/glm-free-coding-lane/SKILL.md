---
name: glm-free-coding-lane
description: Use Z.ai GLM models free/cheap for coding — ZCode nightly 300M GLM-5.3-Flash tokens, GLM-5.2 MIT open weights, Coding Plan/API pricing. Use when Shivay needs zero-cost coding capacity or a sovereign-model option for clients.
---

# GLM Free Coding Lane (verified 2026-12-12)
Source reel: @neurobyte96 De4JVNdJQ1H — claim aadha sach, neeche correction.

## Sach kya hai
- GLM-5.2 real hai: Z.ai (Zhipu), 744B MoE (~40B active), 1M context, MIT open weights (huggingface.co/zai-org/GLM-5.2). Commercial use/self-host allowed.
- "300M free tokens daily" GLM-5.2 ke NAHI hain — ye ZCode (Z.ai ka desktop coding IDE) ka nightly GLOBAL BUILD card hai: 300M GLM-5.3-Flash tokens/weekday (weekend 500M), claim 19:00 Beijing (16:30 IST), use window 23:00–09:00 Beijing = 20:30–06:30 IST. In-app claim + channel "Global Building/Start Plan" + model GLM-5.3-Flash select karna mandatory, warna paid quota katega.
- Tokens sirf ZCode client ke andar chalte hain — API key me export nahi hote, Cursor/Claude Code me nahi lagenge. Campaign page public nahi hai, kabhi bhi band/bad sakta hai — client delivery ispe depend mat karo.
- New-user trial: 5 din, roz 3M GLM-5.3 + 5M Flash (sources me 2M–5M variation), no card.
- Paid routes: GLM Coding Plan Lite ~$18/mo (Claude Code/Cline/OpenCode compatible, Anthropic+OpenAI format endpoints api.z.ai); API GLM-5.2 ~$1.40/M input, $4.40/M output, $0.26 cached — frontier se ~5-6x sasta.
- Benchmark "Opus se 0.1 peeche" reel ka number unverified hai; Z.ai ke self-reported scores me coding me few points peeche, HLE me bada gap (40.5 vs Opus 4.8 ka 49.8). Independent eval pending rakho.
- Self-host sapna abhi nahi: 744B weights ~1.5TB BF16, 2-bit quant bhi ~200GB+ RAM class hardware maangta hai. Oracle free A1 pe nahi chalega.

## VQ use
- Raat ko bulk coding (tools, blogs code, refactors) ZCode nightly lane me queue karo — ₹0, subah review. Shivay ka Z.ai login tap lagega pehli baar (Google OAuth rule).
- Client pitch me: "MIT open-weight model, vendor lock-in nahi" sovereign angle; delivery API/Coding Plan se, cost client ka (founding terms).
- VQ Agent Core ka brain candidate: GLM API sasta + 1M context, Groq free ke baad fallback lane. Pehle Hindi/Hinglish quality test, phir wire karo.
- Free lane band ho jaye to fallback: Groq free tier + Coding Plan Lite $18 (pehle client ke baad hi).

## CLI test VM pe (2026-12-12, khud chalaya)
- Install workspace-local (global nahi): `mkdir ~/workspace/zcode-cli-test && cd ~/workspace/zcode-cli-test && npm init -y && npm install zcode-app-cli@latest` → 4.2.0-53 (unofficial, MIT, kingsword09/zcode-cli), runtime 0.18.4, Node v24.22.1 pe chala, 8 packages 20s.
- `./node_modules/.bin/zcode --help` OK: commands login [zai|bigmodel], doctor, tui, `-p/--prompt` headless, `--model provider/model`, `--no-browser`.
- `./node_modules/.bin/zcode doctor --json` OK: config ok:true, setting.json loaded, MCP enabled 0 servers.
- Bina login prompt: `zcode -p 'Reply with exactly: ok'` → "Model access is not configured. Run /login or /setup... No model request was sent." (koi fake success nahi)
- Headless VM pe login pehle credential store maangta hai: "System credential storage is unavailable... Secret Service, ZCODE_CREDENTIAL_SECRET, or ZCODE_CREDENTIAL_SECRET_FILE (32–4096 bytes)". Secret env set karke `zcode login zai --no-browser` (TTY me) → "Open this URL to sign in: https://chat.z.ai/..." OAuth URL diya. Login complete NAHI kiya — Shivay ka Google OAuth tap lagega; secret file 0600 workspace ke bahar safe jagah rakho, repo me kabhi nahi.
- **Free nightly lane CLI se chal sakti hai (docs evidence):** package docs CONFIGURATION.md — Start Plan (nightly free card wala plan) same ZCode OAuth login use karta hai, model `account:zai-start-plan/<model>` `--model` se select hota hai, requests paid Coding Plan pe fallback NAHI karte. Server hi grants/quota decide karta hai, isliye final proof login ke baad ek raat-window prompt + `/quota` card se milega.
- Login ke baad test command: `zcode --model account:zai-start-plan/GLM-5.3-Flash -p 'Reply with exactly: ok'` raat 20:30–06:30 IST window me, phir `/quota` balance check.
