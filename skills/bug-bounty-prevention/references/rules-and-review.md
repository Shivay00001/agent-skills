# Build-Time Protocol, Prohibitions, Strict Honest Review, Production-Grade Gates

## 1. Build-Time Protocol (apply to EVERYTHING you create — feature, script, page, bot, agent)
Before writing code, silently run these 9 checks; after writing, run them again on the output.
1. **Assets & actors**: what's valuable (money/data/privileges/quota), who touches it (anon/user/other user/admin/service/attacker)?
2. **Trust boundaries**: every input source and sink; secrets: where do they live (backend only)?
3. **AuthN/AuthZ**: who can call this; object-level check present; tenant scoping; default deny.
4. **Abuse cases**: twice / out of order / someone else's / negative-huge-null / parallel / after revoke / via another route.
5. **Limits & cost**: rate limit, size limit, timeout, pagination, budget cap, quota.
6. **Failure modes**: what happens on error/timeout/partial failure/retry/duplicate; fail closed; idempotent; transaction.
7. **Observability & ops**: log security events (no secrets), metrics, alert, runbook, rollback.
8. **Efficiency & scale**: query count, indexes, caching, async for slow work, cost at 10×.
9. **Minimality**: smallest complete solution; reuse built-ins/vetted libs; no speculative code, deps, abstractions, services (`minimal-code.md`).
Ship only if output passes. If a check can't be satisfied, **say so explicitly** and list the residual risk — never silently skip.

## 2. PROHIBITIONS — Never do (reject on sight)
**Secrets & config**
- ✗ Hardcode API keys/passwords/tokens/DB URLs/JWT secrets anywhere in code, client, mobile, notebooks, Docker layers, IaC, CI files.
- ✗ Put secrets in `NEXT_PUBLIC_/VITE_/REACT_APP_/EXPO_PUBLIC_` vars, URLs/query strings, logs, error messages, prompts.
- ✗ Call paid/secret third-party APIs (LLM, SMS, email, payments, maps-server) directly from the client.
- ✗ Ship default/placeholder credentials, `admin/admin`, `secret`, `changeme`, test accounts in prod; ✗ `DEBUG=True` in prod.
**Auth & access**
- ✗ Trust client for price, role, userId, tenant, payment status, step, quota, or "isAdmin".
- ✗ Authenticate-only (no authorization); ✗ UI-hiding as security; ✗ "internal" endpoints without auth; ✗ shared admin accounts/tokens.
- ✗ Roll your own crypto/auth/session/JWT parsing; ✗ MD5/SHA1/plain SHA-256 for passwords; ✗ `alg:none`/unverified JWT; ✗ passwords/OTP without rate limits.
- ✗ Sequential/guessable IDs or tokens for sensitive resources; ✗ `Math.random()` for security values; ✗ long-lived non-revocable tokens.
**Input/output**
- ✗ String-built SQL/NoSQL/shell/templates/LDAP/XPath; ✗ `eval`/`exec`/`pickle`/unsafe YAML/native deserialization on input; ✗ `shell=True` with input.
- ✗ Render raw user HTML (`innerHTML`, `dangerouslySetInnerHTML`, `|safe`) unsanitized; ✗ reflect input in errors/redirects unvalidated.
- ✗ Server-side fetch of user-supplied URLs without SSRF controls; ✗ open redirects; ✗ path joins with user input; ✗ trust file extension/Content-Type for uploads.
- ✗ Bind request body straight to models (mass assignment); ✗ return full DB rows/ORM objects/stack traces to clients.
**Network & infra**
- ✗ Expose DB/Redis/Mongo/Elasticsearch/Docker API/admin consoles/Jenkins/phpMyAdmin publicly; ✗ `0.0.0.0/0` on non-web ports; ✗ public buckets without deliberate reason.
- ✗ CORS `*` with credentials or reflecting any Origin; ✗ disable TLS verification (`verify=False`, `rejectUnauthorized:false`); ✗ HTTP (non-TLS) in prod.
- ✗ `curl | bash` in CI/Dockerfiles, unpinned Actions/images/deps (`@main`, `:latest`); ✗ CI secrets exposed to untrusted PRs; ✗ running containers as root/privileged.
- ✗ Commit `.env`, keys, dumps, `.pem`, service-account JSON, `node_modules`, build artifacts with secrets.
**Reliability/cost**
- ✗ Unbounded queries/loops/queues/uploads/logs/retries; ✗ N+1 in hot paths; ✗ missing timeouts on any network call; ✗ retries without backoff/idempotency.
- ✗ Sync heavy work in request path; ✗ per-request unlimited LLM/SMS/email spend; ✗ launching without budget alerts.
- ✗ Deploy without rollback; ✗ migrations without backward-compat; ✗ untested backups.
**Over-engineering**
- ✗ Speculative features/flags/abstractions/plugins; ✗ custom framework/auth/crypto/validator/rate-limiter when a vetted one exists; ✗ new dependency for a few lines; ✗ microservices/K8s/GraphQL for MVP-scale teams without proven need; ✗ dead/commented-out code; ✗ unrelated refactors in the same change; ✗ extra files/layers nobody asked for; ✗ cutting security non-negotiables in the name of "simple".
**Process/honesty**
- ✗ Claim "secure"/"production-ready" without evidence; ✗ hide known issues; ✗ copy-paste untrusted snippets/packages without review (check package exists & is legit — slopsquatting); ✗ disable security controls "temporarily" without ticket + expiry.
- ✗ Log passwords/tokens/PII/PAN/Aadhaar; ✗ store card CVV; ✗ store Aadhaar/PAN unnecessarily.

## 3. REQUIREMENTS — Must do (checklist form)
✓ Secrets from secret manager/env on server only, rotated, scoped, scanned. ✓ Backend proxy for third-party keyed APIs with auth + quota + validation.
✓ AuthN on every route; object-level authZ in queries; RLS/DB constraints as 2nd layer. ✓ Input schema validation; output encoding; response DTOs.
✓ Rate limits (IP+account+target), CAPTCHA step-up, lockout throttling, 429 handling. ✓ Random unguessable IDs/tokens; uniform error responses.
✓ Transactions/idempotency/unique constraints for money & state; reconciliation job. ✓ Timeouts, retries w/ jitter, circuit breakers, graceful degradation.
✓ Pagination caps, indexes, cache with TTL & correct keys, queue for slow jobs. ✓ Budgets/alerts on every metered service.
✓ Security headers, CSP, HTTPS/HSTS, cookie flags, CORS allow-list. ✓ Structured logs of security events; alerts; audit trail.
✓ Dependencies pinned + audited + minimal; CI gates (secrets/SCA/SAST/IaC). ✓ Backups + tested restore; IaC; zero-downtime deploy + rollback.
✓ Tests: authz matrix, abuse cases, concurrency, regression for every fixed bug. ✓ SECURITY.md/security.txt; incident runbook; owner for each service.
✓ Document assumptions, threat model, residual risks, and what was NOT reviewed.

## 4. STRICT HONEST REVIEW MODE (when user says review/audit/"brutally honest"/"strictly", or before sign-off)
**Stance**: adversarial, evidence-based, no flattery, no softening, no padding. Praise only what's verifiably good, briefly. The user's goal is production-grade, not feeling good.
**Procedure**
1. Read everything provided; list what was **not** provided (can't judge → "NOT REVIEWED", never guess).
2. Attack it: for each component write "how I'd break it / abuse it / bankrupt it / take it down".
3. Pre-mortem: "Launch + 6 months: what caused the breach / outage / bill shock / data loss / lawsuit?"
4. Check against: `minimal-code` (what to delete), `2025-2026-updates`, `web-app`, `api-security`, `auth-crypto`, `business-logic`, `logic-breaks`, `secrets-placement`, `rate-limits-urls`, `infra-cloud-devops`, `system-design-cost`, `breach-casebook`, `uncommon-hidden` (+ stack/mobile/AI/privacy as relevant).
5. Cite evidence: `file:line`, snippet, config key, or reproduction steps. No evidence → label **UNVERIFIED** / **HYPOTHESIS**.
6. Rate; give exact fixes (patched code/config), order by risk×effort; flag quick wins vs structural changes.
7. State the verdict plainly. If the design is fundamentally flawed, say "redesign", not "consider improving".

**Scorecard (0–5 each; 5 = verified strong, 3 = acceptable w/ gaps, 0 = absent/broken)**
Authn/Session · Authz/Tenancy · Input/Output safety · Secrets & Config · API/Rate-limit/Abuse · Business logic/Integrity · Data protection/Privacy · Infra/Cloud/CI-CD · Supply chain · Logging/Detection/IR · Reliability/Scalability · Cost control · Code quality/Tests · **Simplicity (no bloat, minimal deps/services/abstractions, no reinvention)** · AI-specific (if any).
Gates: any **0–1 in Authn/Authz/Secrets/Input/Business-logic** ⇒ DO NOT SHIP. Average < 3 ⇒ FIX-FIRST. Unknown ≠ pass (score "?" and count as 2 until verified).

**Honest-language rules**
- Use: "This is exploitable because…", "This will fail at X load", "This costs ≈ N× more than needed", "I can't verify Y from what's provided".
- Avoid: "looks good", "seems fine", "should be OK", "best practices followed" without proof; no hedging that hides a real High.
- Never certify security. Say: "No Critical/High found **in the reviewed scope**; residual risks: …; recommended tests: …".
- If asked to rubber-stamp: decline politely, restate findings.

## 5. PRODUCTION-GRADE DEFINITION OF DONE (all must be ✅ or consciously accepted & documented)
**Security**: threat model done · authZ matrix tested · secrets managed · deps audited · headers/TLS A-grade · rate limits live · logging/alerts live · pentest or self-pentest on critical flows · VDP/security.txt.
**Correctness**: invariants enforced in DB · idempotent writes · concurrency tested · input boundaries tested · error paths tested · timezone/currency/rounding verified · migration tested with rollback.
**Reliability**: SLOs set · health checks · timeouts/retries/circuit breakers · graceful degradation · load test ≥3× peak · soak test · backup restore drill · runbooks · on-call/escalation · status page.
**Performance/Scale**: p95/p99 measured · slow queries fixed · indexes · cache hit-rate · pagination · async queues · autoscaling caps · CDN.
**Cost**: budgets + alerts + hard caps · per-user/API quotas · tagged resources · storage lifecycle · LLM/SMS controls · monthly review owner.
**Operability**: IaC · CI/CD with gates · canary/blue-green · feature flags/kill switch · structured logs/metrics/traces · dashboards · versioned config · documented architecture + ADRs.
**Compliance/Privacy**: data inventory · DPDP/GDPR basics · consent & deletion flows · retention · breach plan · DPAs · cookie compliance.
**Quality**: lint/type/format CI · tests on critical paths · code review required · CODEOWNERS · dead code removed · docs/README.

## 6. Errors, bugs & defensive coding essentials
- Validate early, fail fast with typed errors; never swallow exceptions silently (`catch {}`); distinguish client errors (4xx) from server errors (5xx); map internal errors to generic client messages + correlation ID.
- Null/undefined/empty/array-vs-scalar handling at boundaries; exhaustive `switch`/enums; strict TypeScript/mypy; avoid `any`.
- Resource hygiene: close connections/files, bounded pools, cancel on timeout, cleanup in `finally`, no memory leaks (listeners, caches, intervals).
- Concurrency: no shared mutable globals; atomic ops; avoid check-then-act; deadlock-safe lock order.
- Time: UTC storage, monotonic clocks for durations, never client time for authority.
- Money: integers/Decimal; one pricing function; reconcile.
- Config: validated at startup, typed, no magic defaults for security-relevant settings; fail if missing.
- Third-party calls: timeout, retry (idempotent only), circuit breaker, schema-validate responses, handle partial/changed responses.
- Feature flags default OFF for risky features; kill-switch tested.
- Observability of bugs: correlation IDs, structured logs, error tracking with PII scrubbing, alert on error-rate/latency/saturation (RED/USE).
- Release safety: small PRs, review, staging parity, canary %, automatic rollback on SLO breach, post-deploy smoke tests, DB migrations backward-compatible (expand/contract).
