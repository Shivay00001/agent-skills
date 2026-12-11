# Credentials & Secrets: Hardcoding, Frontend Exposure, What MUST Live in Backend

## Golden rule
**Anything that reaches a browser, mobile binary, desktop app, extension, or public repo is public.** "Obfuscated", "base64", "split in parts", "in env var of the frontend build", "behind a login screen" = still public. Secrets live only in server-side runtime, fetched from a secret manager, and are used by backend code on behalf of an *authenticated, authorized, rate-limited* user.

## Classification
| Class | Examples | Where allowed |
|---|---|---|
| **Secret (never client)** | DB URLs/passwords, JWT/HMAC secrets, Stripe/Razorpay *secret* keys, Supabase `service_role`, Firebase Admin/service-account JSON, AWS/GCP/Azure keys, OpenAI/Anthropic/Gemini/any LLM keys, Twilio/SendGrid/Resend/Mailgun/WhatsApp tokens, GitHub/GitLab tokens, webhook secrets, OAuth client secrets, encryption keys, SMTP creds, n8n/Zapier/Make webhook URLs w/ tokens, CRM/ERP API keys, Maps *server* keys, internal service tokens | backend only |
| **Public-by-design but must be restricted** | Firebase web config, Supabase `anon` key (only safe with RLS), Stripe publishable key, Razorpay key_id, Google Maps/Places browser key, Sentry DSN, analytics IDs, reCAPTCHA site key | client OK **only with** domain/app restrictions, quotas, RLS/rules, abuse monitoring |
| **Config (non-secret)** | feature flags, API base URL, region | client OK |

## Typical hardcoding sins (hunt for these)
- LLM/API key in `fetch()` from frontend, `.env` with `NEXT_PUBLIC_/VITE_/REACT_APP_/EXPO_PUBLIC_` prefix, `window.__CONFIG__`, `config.js`, HTML inline script.
- Keys in mobile apps (`strings.xml`, `BuildConfig`, `Info.plist`, JS bundle, Flutter/Dart consts), Electron bundles, browser extensions, WordPress theme/plugin JS, Chrome Extension manifest.
- Keys in git history, issues/PRs/gists, Docker image layers, CI logs, `docker-compose.yml`, Postman collections/exports, Jupyter notebooks, screenshots, Swagger examples, README, `.ipynb`, HAR files, Sentry events, support tickets, Slack, Notion, Google Docs/Drive "public link".
- Admin/internal endpoints "secured" by a static header/token embedded in the client; hardcoded default admin/admin; backdoor passwords; hardcoded JWT secret `secret`/`changeme`; test credentials in prod.
- Hardcoded creds in scripts (PowerShell/bash/Python), cron, IaC, Terraform vars, Ansible, Kubernetes manifests, Helm values, n8n workflow JSON exports, Make/Zapier scenario exports.
- Third-party "client-side" SDK keys that are actually secret (some SaaS "API keys" are full-power).

## Pattern: Backend-for-Frontend (BFF) / proxy
Client → **your backend** (authN session, authZ, validation, rate limit, quota, logging) → third-party API with secret key.
```js
// Express: LLM proxy. Key never leaves server.
app.post('/api/ai/chat', requireAuth, rateLimitPerUser(20,'1m'), budgetGuard, async (req,res)=>{
  const {message} = ChatSchema.parse(req.body);          // length cap, schema
  const r = await fetch(PROVIDER_URL,{method:'POST',signal:AbortSignal.timeout(30000),
    headers:{Authorization:`Bearer ${process.env.PROVIDER_KEY}`,'Content-Type':'application/json'},
    body:JSON.stringify({model:ALLOWED_MODEL,max_tokens:800,messages:[{role:'user',content:message}]})});  // model + limits chosen by server, not client
  recordUsage(req.user.id, await r.clone().json());       // cost tracking
  res.status(r.status).json(sanitizeProviderResponse(await r.json())); // don't pass through headers/raw errors
});
```
Rules for the proxy: allow-list model/params, cap tokens & input size, per-user & global budget, no open pass-through (`/proxy?url=` = SSRF/abuse), strip upstream error details, timeouts, circuit breaker, log usage not secrets.
- Uploads to S3/GCS from browser → **pre-signed URLs** (short TTL, size/type constrained, key path scoped to user), not shared keys.
- Maps/geocoding/payments → server-side calls for anything keyed secret; browser keys restricted by HTTP referrer/bundle ID/API list.
- OAuth → code flow with backend token exchange; PKCE; refresh tokens only server-side (or rotating in HttpOnly cookie).
- Webhooks inbound → verify signature; outbound third-party calls from server only.
- Mobile → short-lived tokens from your backend (after login/attestation); never embed provider secrets; App Check/Play Integrity as extra.
- Scheduled/automation tools (n8n/Zapier/Make) → credentials in their encrypted credential store, instance behind auth, webhook URLs treated as secrets + signed/verified.

## Secure retrieval & handling
- Runtime injection from Vault/AWS SM/GCP SM/Azure KV/Doppler/SOPS; **separate secrets per env/service/tenant**; least-privilege scopes (read-only keys when possible); IP-restrict keys to server egress IPs where provider allows.
- Short-lived creds: OIDC federation from CI to cloud, IAM roles, DB IAM auth, Vault dynamic secrets.
- Rotation: schedule (90d typical) + on staff change + on suspected exposure; design for **dual-key rollover** (accept old+new during window).
- Never log/echo secrets; scrub in error trackers; mask in CI; no secrets in URLs/query strings (they end up in logs/Referer/history).
- Config validation at boot: fail fast if secret missing or equals a known default/placeholder.
- Secret scanning: pre-commit (gitleaks), CI, GitHub push protection, history scan, container image scan, bundle scan (`grep` built `dist/`), mobile APK/IPA scan; honeytokens (canary keys) to detect theft.
- Provider-side controls: usage caps/budgets & alerts, key restrictions, separate "dev" keys with tiny quota.

## If a secret leaked (order matters)
1. Revoke/rotate NOW (assume used). 2. Check provider usage logs for abuse window. 3. Replace in secret manager, redeploy. 4. Clean git history (filter-repo) + invalidate caches/forks/CI logs — *cleanup without rotation is useless*. 5. Add detection + postmortem; look for how it got there (process fix).

## Backend-only checklist (things that must NEVER be decided in client)
price/total, discount eligibility, role/permission, tenant ID, payment success, KYC/verification status, rate-limit counters, quota/entitlement, file ACLs, signature creation, token minting, email/SMS sending, LLM calls with your key, admin actions, data export scope, feature access for paid tiers, any "secret" comparison (OTP check).
