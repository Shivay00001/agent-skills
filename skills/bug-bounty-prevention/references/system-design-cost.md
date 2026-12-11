# System Design: Efficient, Scalable, Sustainable, Cheap (and Secure)

Principle: **design for the 10× load and the 10× bill.** Every design decision gets 5 questions: How does it fail? How does it scale? What does it cost at 10×/100×? How is it abused? How do we operate/debug it at 3 AM?

## 1. Sizing & requirements first
- Write: users, requests/sec (avg+peak), data growth/month, read:write ratio, latency SLO (p95/p99), availability SLO (e.g. 99.9% = 43 min/mo), RPO/RTO, budget/month, compliance. Back-of-envelope before choosing tech.
- Start simple: **modular monolith + managed Postgres + one cache + one queue** beats premature microservices for small teams. Split only on clear pressure (team, scaling, isolation, blast radius).
- Prefer boring, managed, widely-supported tech; every new component = more attack surface, cost, on-call burden.

## 2. Design anti-patterns → fix
| Anti-pattern | Why bad | Fix |
|---|---|---|
| N+1 queries / queries in loops | latency + DB cost explode | joins/`IN`/batch/DataLoader; `EXPLAIN`; query-count tests |
| Missing/wrong indexes; `SELECT *`; unbounded `find({})` | full scans, memory, data leaks | indexes for WHERE/JOIN/ORDER; select needed columns; pagination (keyset) |
| No pagination / giant payloads | OOM, slow, scraping | cursor pagination, max limit, compression, field selection |
| Sync heavy work in request (email, PDF, AI, image, report) | timeouts, DoS | queue + worker, status polling/webhook, idempotent jobs |
| Polling every second | wasted compute/bandwidth | webhooks/SSE/WebSocket, backoff, ETag/304 |
| Chatty microservices / distributed monolith | latency, cascading failure | merge services, coarse APIs, async events |
| Single point of failure (one DB/VM/region/person) | outage | managed HA, replicas, health checks, runbooks, bus-factor ≥2 |
| Shared mutable global state / in-memory sessions | breaks horizontal scale | stateless app + external store (Redis/DB) |
| No timeouts/retries/backoff/circuit breakers | hangs, retry storms, cascades | timeouts everywhere, exponential backoff + jitter, circuit breaker, bulkheads, budgets |
| Retry without idempotency | double charge/send | idempotency keys; at-least-once + dedupe |
| Unbounded queues/caches/logs/uploads | disk/memory/cost blowup | TTLs, max sizes, DLQ, retention, lifecycle rules |
| Hot keys/partitions, thundering herd | cache stampede, DB meltdown | request coalescing/singleflight, jittered TTL, stale-while-revalidate, sharding keys |
| Big-bang migrations/schema locks | downtime | expand→migrate→contract; online migrations; feature flags |
| Storing blobs in DB; no CDN | DB bloat, egress cost | object storage + CDN + signed URLs |
| Everything in one region/AZ | outage | multi-AZ minimum; multi-region only if SLO demands |
| Logging everything at debug | cost + PII leak | levels, sampling, retention tiers |
| Manual deploys/snowflake servers | drift, risk | IaC, CI/CD, immutable builds, rollback |
| No observability | blind ops | metrics + logs + traces + SLO alerts |
| Vendor/LLM lock-in without abstraction | cost/outage risk | thin provider interface, fallback model, caching |
| Time bombs (cert expiry, token expiry, disk full, int overflow, DNS) | surprise outage | alerts on expiry/disk/quotas; BIGINT ids; auto-renew |

## 3. Redis / caching (save money + speed) — and secure it
**Use for:** read-through cache of hot reads, rate limiting counters, session store, short-lived tokens/OTP with TTL, job queues (BullMQ/Sidekiq/RQ), distributed locks (carefully), pub/sub, leaderboards, idempotency keys, LLM response caching.
- Patterns: cache-aside (default), write-through, write-behind (risky), **stale-while-revalidate**, negative caching (cache "not found" briefly), request coalescing.
- Keys: namespaced + versioned (`v2:user:{id}:profile`), include tenant/user/role/locale if response varies; **never cache personalized data under shared key** (cross-user leak).
- TTLs everywhere + jitter; eviction `allkeys-lru`/`volatile-ttl`; `maxmemory` set; monitor hit-rate (target >90% for hot paths), memory, evictions.
- Invalidate on write (delete key / versioned keys / tags); don't rely only on TTL for permission-sensitive data.
- Stampede protection: lock/singleflight on miss, early refresh.
- Don't store secrets/PII unencrypted long-term; Redis is **not** a durable DB unless configured (AOF) — treat as cache; rebuildable.
- **Redis security**: never public; `requirepass`/ACL users per app; TLS; bind private; rename/disable `CONFIG, FLUSHALL, KEYS, DEBUG, EVAL` for app user; protected-mode on; separate DB/instance per env; firewall to app only; patch (Lua sandbox escape CVEs); managed service with VPC; alert on `INFO clients` spikes.
- Beyond Redis: HTTP caching (`Cache-Control`, ETag), CDN caching for static/public API, DB query cache/materialized views, memoization, precomputation, browser caching of immutable assets (hashed filenames + `immutable`).

## 4. Database efficiency & scale
- Right engine: relational by default; document/KV for access-pattern fit; search engine for search; columnar for analytics; don't use one DB for OLTP+heavy analytics (replica/warehouse).
- Indexing: composite order matches queries; partial/covering indexes; drop unused; `EXPLAIN ANALYZE` on top queries; slow-query log; connection pooling (PgBouncer/pooler; serverless needs pooling or you exhaust connections).
- Schema: normalized core, constraints (NOT NULL/UNIQUE/CHECK/FK), BIGINT/UUIDv7 keys, soft-delete with partial indexes, timestamps UTC, row-level tenant ID indexed first.
- Scale ladder: optimize queries → cache → read replicas → partition/archive old data → shard last. Archive/TTL old logs/events/sessions.
- Transactions: short; avoid long locks; consistent lock ordering (deadlocks); isolation level chosen deliberately; outbox pattern for DB+queue consistency.
- Backups + PITR, tested restores; migration tooling with rollback.

## 5. Scalability & resilience checklist
Stateless services · horizontal autoscale with min/max caps · health/readiness probes · graceful shutdown (drain, finish jobs) · queues with DLQ + retries + backoff · rate limits & load shedding (return 429/503 early under overload) · bulkheads (separate pools for critical vs batch) · timeouts < upstream timeouts · caching tiers · CDN · async by default for slow work · feature flags/kill switches · canary/blue-green deploys + rollback · chaos/game-day tests · capacity & load tests (k6/Locust) before launch, soak test for leaks · multi-AZ · dependency fallbacks (degrade gracefully: serve cached/read-only mode).

## 6. Sustainability / maintainability
- Clear module boundaries, ADRs (decision records), README/runbooks, consistent conventions, typed code, linters, small PRs, CODEOWNERS.
- Tests: unit (logic), integration (DB/API contracts), e2e (critical flows), security/authz tests, load tests; coverage on money/auth paths first. Flaky tests fixed or removed.
- Dependency hygiene: fewer deps, scheduled upgrades, deprecation tracking, LTS runtimes, EOL monitoring.
- Tech-debt register with owners; delete dead code/flags/endpoints/tables; versioned APIs with sunset dates.
- Bus factor/documentation; onboarding in <1 day; reproducible local env (docker compose/devcontainer).
- Green/efficient: right-size instances, scale-to-zero for idle, efficient algorithms/data formats, compress, avoid redundant processing, schedule batch in off-peak/greener regions.

## 7. Cost optimization (paise bachao) — with guardrails
**Always set budgets + alerts + hard caps first** (cloud budget alarms, per-API-key quotas, per-user limits). Cost abuse = security issue (denial-of-wallet).
- **Compute**: right-size from metrics; autoscale down; spot/preemptible for stateless/batch; reserved/savings plans for steady base; ARM/Graviton; serverless for spiky, containers/VM for steady; stop dev/staging at night; one small VPS can serve many early-stage apps — don't overbuild.
- **Storage**: lifecycle rules (hot→IA→archive→delete), compress, dedupe, delete orphan uploads/snapshots/old images/logs, avoid versioning bloat without expiry, thumbnail/resize once.
- **Network/egress (often the surprise)**: CDN, compression (brotli/gzip), image formats (WebP/AVIF), cache headers, keep traffic in-region/AZ, avoid cross-cloud chatter, private endpoints/NAT cost awareness, limit hotlinking.
- **Database**: right-size, replicas only if needed, archive cold data, avoid over-provisioned IOPS, pooling, cache.
- **Observability**: sample traces, log levels, retention tiers, drop high-cardinality metrics, avoid logging payloads.
- **LLM/AI costs**: cheapest adequate model per task (router: small model default, large on escalation), prompt caching, response/semantic caching, trim context (RAG top-k, summarize history), max_tokens caps, batch APIs for offline, streaming cancel, per-user budgets, input length limits, dedupe identical requests, structured output to avoid retries, eval before upgrading models.
- **SMS/WhatsApp/email/OTP**: per-number/IP caps, prefer email/TOTP/passkeys over SMS, country allow-list, CAPTCHA before send, cooldowns (SMS pumping = direct money loss).
- **Third-party SaaS**: audit seats/plans quarterly, annual plans where stable, free tiers with caps, self-host only if ops cost < SaaS cost (include your time + security burden).
- **Build/CI**: cache deps, cancel superseded runs, path filters, self-hosted/ARM runners where sensible.
- **FinOps loop**: tag resources by project/env/owner → weekly cost review → top-5 spenders → fix → alert on anomaly (+30% day-over-day).
- Prefer **deleting work** (cache, precompute, remove feature) over scaling it.

## 8. Rate-limit & capacity design → see `rate-limits-urls.md`.

## 9. Production-grade definition (design level)
SLOs defined · dashboards + alerts · runbooks · backup/restore tested · autoscaling caps · cost alerts · rate limits · timeouts/retries/idempotency · graceful degradation · zero-downtime deploy + rollback · load tested to 3–5× expected peak · threat model done · secrets managed · on-call/escalation known.
