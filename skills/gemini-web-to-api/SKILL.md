---
name: gemini-web-to-api
description: ntthanh2603/gemini-web-to-api — cookie-based Gemini web to OpenAI/Claude-compatible API. RESEARCH-ONLY reference, hard risk gates. Use only when user asks about this repo or free Gemini API alternatives; preferred route is official Gemini API key.
---

# Gemini Web to API (documented 2026-12-12, NOT adopted for use)

Source: https://github.com/ntthanh2603/gemini-web-to-api
MIT licence, Go, ~732★/188 forks, active Dec 2026 (verified 2026-12-12).
Shivay order: library me daal, use nahi kar raha. This file is a
reference record only — do not clone, run, or wire it into any VQ
pipeline without a fresh explicit order + risk re-check.

## Kya hai
Turns the Gemini web app into an OpenAI/Claude/Gemini-compatible API
server without an official API key. Auth is the browser session:
the full `Cookie` header from a logged-in gemini.google.com session
is copied into `.env`/Docker config, and the server replays web
requests as API calls (chat completions style endpoints, model
names mapped to web models).

## Setup outline (from README, for reference only)
1. Log in to Gemini in a browser, open devtools network tab.
2. Copy the full Cookie header from a gemini.google.com request.
3. Put it in `.env` (or Docker env) alongside server port/config.
4. Run the Go binary / docker compose; point OpenAI-compatible
   clients at the local base URL with any dummy key.
Cookies expire/rotate, so step 1–3 repeat whenever auth breaks.

## HARD RISK GATES — read before any use
- **Cookie = full Google account access.** The session cookie is not
  scoped to Gemini. Leak = Gmail, YouTube, Drive, GSC, everything on
  that account. It is a password-equivalent secret.
- **ToS violation.** Author's own README: reverse-engineered cookies,
  does not comply with Google ToS, "research/educational only, do not
  use commercially", account action is your responsibility.
- **Ban/restriction risk is real.** Automated web-session replay is
  exactly what Google anti-abuse systems flag. Main accounts already
  carry password/2SV friction — never gamble them on this.
- **Never main accounts, never client accounts.** If ever tested:
  throwaway account only, isolated machine, no other data on it.
- **Never store/share cookies.** Not in git, chat, screenshots,
  backups, shared .env, or client deliverables. Rotate by signing
  out everywhere if exposure is suspected.
- **Research-only.** No client system, no production pipeline, no
  paid deliverable may depend on this. It breaks whenever Google
  changes the web app or cookie policy.
- **Reliability zero.** No SLA, no rate-limit contract, silent
  failures on cookie expiry, model mapping can drift.

## Preferred route (VQ standard)
Official Gemini API key from AI Studio (Google OAuth, one tap):
free tier is legal, key is revocable and scoped, account stays safe.
Until then Groq free + GLM night lane cover free inference.
Client work: client's own official API key, costs on client,
half advance / half on completion — never cookie hacks.
