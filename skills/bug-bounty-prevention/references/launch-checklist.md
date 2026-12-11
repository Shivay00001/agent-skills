# Go-Live Security Checklist

Mark each: ✅ pass / ❌ fail / ➖ n/a. Any ❌ in Auth, Data access, Secrets = DO NOT SHIP.

## Auth & access
- [ ] Every route authenticated unless explicitly public
- [ ] Ownership/tenant check on every object access (tested with 2 accounts)
- [ ] Admin routes separate + role-checked server-side
- [ ] Login/OTP/reset rate-limited; no user enumeration
- [ ] Passwords hashed (argon2/bcrypt); MFA available for admin

## Data & input
- [ ] Schema validation on all inputs; parameterized queries
- [ ] Output encoding / sanitization for user content
- [ ] File uploads validated, private storage, size-limited
- [ ] Outbound fetches allow-listed (SSRF)

## Secrets & config
- [ ] No secrets in repo, history, frontend bundle, mobile app, or logs
- [ ] Prod keys differ from dev; rotated if ever exposed
- [ ] Debug/verbose errors off; default creds removed
- [ ] CORS allow-list; cookies HttpOnly+Secure+SameSite
- [ ] Security headers + HTTPS-only + HSTS
- [ ] DB/Redis/admin panels not exposed to the internet; cloud buckets private

## Payments & logic
- [ ] Price/qty/discount computed server-side
- [ ] Webhook signatures verified + idempotent
- [ ] State machine enforced (can't skip steps / reuse coupons / negative values)

## Ops
- [ ] Dependency audit clean of High/Critical
- [ ] Secret scanning + SAST in CI
- [ ] Logging of auth failures/admin actions; alerting on spikes
- [ ] Backups tested; incident contact defined
- [ ] `SECURITY.md` + `/.well-known/security.txt` with contact for responsible disclosure

## Added gates (logic, secrets, abuse, design, cost, trust)
### Secrets & backend boundary
- [ ] No secret in client bundle/mobile app/repo history (grep built `dist/`, APK/IPA)
- [ ] All keyed 3P calls go through backend proxy with auth + quota + schema + timeout
- [ ] Public-by-design keys restricted (domain/app/API limits, RLS/rules)
- [ ] Leak-response runbook + rotation tested
### Logic
- [ ] Invariants written + enforced in DB constraints/transactions
- [ ] State machine guards; no client-trusted price/role/step/status
- [ ] Concurrency tests (parallel redeem/withdraw/OTP) pass; idempotency on writes/webhooks
- [ ] Reconciliation jobs + alerts (ledger, stock, entitlements)
### Abuse / URLs
- [ ] Rate limits on every public/expensive/auth/costly endpoint (IP+account+target), 429 tested, bypasses (XFF, path variants, old versions) tested
- [ ] Random IDs/tokens; uniform error/timing; no enumeration oracles; sensitive paths 404 (`.git`, `.env`, backups, docs, actuator, source maps)
- [ ] Open redirect / URL parser / path normalization tests pass
### Design / scale / cost
- [ ] Load test ≥3× peak; slow queries/N+1 fixed; pagination caps; indexes; cache keys correct + hit-rate known
- [ ] Heavy work async; timeouts/retries/backoff/circuit breakers; graceful degradation; rollback + canary
- [ ] Budgets + hard caps + anomaly alerts on cloud/LLM/SMS/email; storage lifecycle rules; resources tagged
- [ ] Redis/DB/queues private + authenticated + TLS; eviction/TTL set
### Trust / honesty
- [ ] Self-graded vs competitor matrix; claims on site provable (no "100% secure")
- [ ] Strict review scorecard: no 0–1 in AuthN/AuthZ/Secrets/Input/Logic; unknowns listed

### Simplicity (don't overcode)
- [ ] Every dependency/service/flag/endpoint justified; unused code/deps removed; no reinvented auth/crypto/validation/limits
- [ ] Architecture is the simplest that meets SLO/cost/security for the team size; Pareto-14 controls (`minimal-code.md` §4) all in place
- [ ] AI-generated code reviewed line-by-line; dependencies verified real & maintained
- [ ] Failure paths tested (A10:2025): fail closed, no leaks, cleanup, bounded retries
