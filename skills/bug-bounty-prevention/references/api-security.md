# API Security (REST / GraphQL / gRPC / Webhooks)

## OWASP API Top 10:2023
- **API1 BOLA** (object-level authz missing) → check ownership on every object ID in path/query/body/headers; centralized policy (OPA/Casbin/CASL); automated two-user tests.
- **API2 Broken Authentication** → standard flows (OAuth2/OIDC), short tokens, no creds in URL, rate limit auth, mTLS/signed keys for service-to-service, reject `alg:none`, validate `aud/iss/exp`.
- **API3 Broken Object *Property* Level Authz** (excessive data exposure + mass assignment) → response DTOs allow-list (never return full DB row: password hash, role, internal flags, other users' PII); per-field write permissions; strict request schemas.
- **API4 Unrestricted Resource Consumption** → rate limits (per user/IP/key/endpoint), quotas, pagination max, payload size limits, timeouts, query cost limits, batch limits, upload caps, spend caps for paid third-party calls (SMS/LLM/email).
- **API5 Broken Function Level Authz (BFLA)** → role checks on admin/privileged functions; deny by default; don't rely on hidden URLs; test method switching (GET→PUT/DELETE) and `/api/admin/*`.
- **API6 Unrestricted Access to Sensitive Business Flows** (ticketing, voucher, signup, booking abuse) → flow-specific rate limits, device/identity checks, anti-bot, step-up auth, monitoring for abnormal velocity.
- **API7 SSRF** → see `web-app.md` D (webhook URL, import, avatar, preview fetchers).
- **API8 Security Misconfiguration** → disable debug, CORS allow-list, TLS, hide stack traces, least-privileged service accounts, consistent config across envs, secure headers on API responses (`Cache-Control: no-store`, `X-Content-Type-Options`, `Content-Type` correct).
- **API9 Improper Inventory Management** (shadow/zombie/old versions, exposed dev/staging, undocumented endpoints, third-party API trust) → API gateway inventory, OpenAPI as source of truth, retire old versions, block unknown routes, separate non-prod, treat third-party responses as untrusted.
- **API10 Unsafe Consumption of APIs** → validate/escape data from third parties, TLS verification, timeouts, redirect limits, don't trust upstream auth, sanitize before DB/HTML.

## REST specifics
- Validate `Content-Type`; reject unexpected types; JSON schema `additionalProperties:false`.
- Use `PATCH` field allow-lists; prevent verb tampering; return `404` vs `403` consistently to avoid object existence leaks (choose deliberately).
- Pagination: cursor-based, max page size; no unbounded `limit`; no `?filter=` raw DB syntax.
- Avoid sensitive data in URL/query (logs, referrer, cache). Use POST bodies/headers.
- Idempotency-Key on payment/create endpoints; ETag/If-Match for concurrent updates.
- Version & deprecate; sunset old versions on schedule.
- CORS only for needed origins; don't use cookie auth for cross-site APIs without CSRF protection.
- Error format: stable, generic, with correlation ID.

## GraphQL
- Disable introspection & GraphiQL/Playground in prod (or auth them); disable field suggestions.
- **Depth/complexity/cost limits**, alias/batching limits (brute-force via aliases: many `login` in one request), persisted queries / allow-listed operations, request size + timeout limits.
- Field-level authz in resolvers (not just at the route); avoid N+1 data leaks; DataLoader scoped per-request/user.
- Prevent injection in resolvers (parameterized), CSRF (require `application/json` + custom header, block GET mutations, SameSite).
- Rate limit by query cost; disable batching if unneeded; turn off debug stack traces.
- Subscriptions: authenticate on connection, authz per event, limit concurrent.

## gRPC / SOAP / RPC
- mTLS between services; per-method authz interceptors; reflection off in prod; message size limits; deadline/timeouts; validate protobuf fields; SOAP: disable XXE/DTD, WS-Security validation.

## Webhooks (inbound)
- Verify HMAC signature on **raw body** with constant-time compare; check timestamp tolerance (≤5 min) + event-ID dedupe (replay); verify amounts/IDs against your DB, never trust payload alone; separate secret per provider/env; respond fast & process async; IP allow-list as extra layer only; rotate secrets.
## Webhooks (outbound)
- SSRF-safe delivery (validated public URLs, no redirects), signing, retry caps, per-tenant secrets, no internal metadata in payloads.

## Service-to-service & Microservices
- Zero trust: authenticate every call (mTLS/JWT with audience), authorize at each service, network policies, no shared admin tokens, short-lived credentials, per-service DB users, secrets via vault, don't trust `X-User-Id` headers from clients (strip at the edge, set only by gateway).
- API keys: scoped, hashed at rest, prefix for lookup, revocable, rotated, shown once.

## Pre-release API checklist
OpenAPI complete · authN everywhere · authZ matrix tested · response DTOs · rate/quotas · payload limits · CORS · introspection off · no debug · logs w/o secrets · version/deprecation plan · fuzz with schemathesis.
