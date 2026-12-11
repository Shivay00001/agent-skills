# Rate Limiting, Abuse Throttling & URL / Identifier Guessing

## Part A — Rate limiting done properly
**Rule: every endpoint that is public, expensive, costs money, or touches auth/identity has a limit. Default-on at the gateway/middleware, tuned per route.**

### Where & what to limit by
- Layers: CDN/WAF (volumetric) → API gateway/reverse proxy (per IP/key) → app middleware (per user/tenant/route) → business rule (per target: per phone, per email, per account, per coupon).
- Keys: IP (use real client IP: configure `trust proxy`/`X-Forwarded-For` correctly — spoofable otherwise; IPv6 → limit by /64), user ID, API key, tenant, device fingerprint, target identifier (phone/email), session. **Combine** (IP + account + target) — IP-only is bypassed by rotation, account-only by many accounts.
- Algorithms: token bucket/leaky bucket (smooth bursts), sliding window (accurate), fixed window (simple, edge-burst flaw). Store in Redis (atomic Lua/INCR+EXPIRE) not in-process (breaks with multiple instances). Fail mode: for auth endpoints fail **closed** or degrade to strict local limit; for read-only content fail open.
- Response: `429 Too Many Requests` + `Retry-After` + `RateLimit-*` headers; no detail leaks; same response for exist/non-exist.

### Suggested starting limits (tune with data)
| Endpoint | Limit idea |
|---|---|
| Login | 5–10/15 min per account + 20–50/15 min per IP; exponential backoff; CAPTCHA after 3–5 fails; alert on spikes |
| OTP send | 3/10 min & 10/day per number; 5/hr per IP; cooldown 30–60s; country allow-list |
| OTP verify | 5 attempts per code then invalidate; 10/hr per account |
| Password reset / email verify | 3–5/hr per account/email, 10/hr per IP |
| Signup | 3–10/hr per IP; disposable-email block; CAPTCHA/Turnstile |
| Search/autocomplete | 30–60/min per user; min query length; debounce client-side |
| Export/report/PDF/AI | 1–5 concurrent per user; N/day; queue |
| File upload | size cap, 10/min, total quota |
| Public read API | 60–600/min per key/IP (tiered plans) |
| Webhooks inbound | verify signature first, then high limit; protect heavy handlers |
| Admin | strict + IP allow-list + MFA |
| LLM endpoints | request + token budgets per user/day, global spend cap |

### Gotchas that get bounties
- Rate limit **bypass**: `X-Forwarded-For`/`X-Real-IP` spoof, rotating IPs, adding `?x=1`/trailing slash/case change/`//` to path, different HTTP method, HTTP/2 multiplexing/single-packet race, switching API version/mobile endpoint, GraphQL aliases/batching, null byte, Unicode path variants, different Host/subdomain, hitting origin IP directly bypassing CDN/WAF, parallel requests beating non-atomic counter, resetting counter by logging in/out or sending `Cookie` change. → Normalize route keys; atomic counters; limit at multiple layers; lock origin to CDN; limit per-target & per-account too; count failures *before* verification logic.
- Limit applied after expensive work (limit first, validate cheap, then execute).
- Lockout DoS (attacker locks victims) → throttle + notify rather than hard lock; CAPTCHA step-up.
- Missing limits on "forgotten" endpoints: `/api/v1` old versions, `/graphql`, `/internal`, health/metrics, websocket messages, password-change, change-email, invite, contact forms, comment/like, resend-verification, image-proxy, QR/PDF generators, email-to-user features (spam relay).
- Per-request cost variance: limit by **cost units** (query depth, page size, file size, tokens) not just count.
- Test: automate burst tests (k6/ab/hey) in staging; assert 429 appears.

### Layered defenses beyond limits
Bot management (Turnstile/hCaptcha), device fingerprinting, velocity rules, IP reputation, honeypot fields, proof-of-work for anonymous, behavioral anomaly alerts, auto-ban with expiry, allow-list for partners, quotas/billing plans per key.

## Part B — URL & identifier issues (guessing, enumeration, manipulation)

### Guessable / enumerable
- **Sequential IDs** (`/invoice/1001`, `/user/42`, order numbers) → scraping + IDOR amplifier. Use UUIDv4/ULID/UUIDv7 or random 128-bit public IDs; keep internal int PKs private; **still authorize** (random ≠ authorized).
- **Guessable secret URLs** (share links, magic links, reset links, unsubscribe, invoice PDFs, report downloads, "private" S3 URLs, admin panels `/admin`, `/dashboard-secret-123`) → ≥128-bit random tokens, expiring, single-use where possible, revocable, bound to user/action, stored hashed; no secrets in URLs that get logged/shared → prefer POST/headers; `Referrer-Policy`.
- **Predictable tokens/IDs** (timestamp, MD5(email), incrementing, short 6-char codes, UUIDv1 leaking MAC/time) → CSPRNG; length ≥ 22 base64url chars for tokens; short codes only with attempt limits.
- **Enumeration oracles**: different status/message/timing/size for "exists vs not" on login, signup, reset, invite, username, phone lookup, `/users/{id}` 403 vs 404 → uniform responses; rate-limit; CAPTCHA; avoid public lookup-by-phone/email APIs (Twitter-style contact-lookup scraping).
- **Directory/file bruteforce exposure**: `/.git`, `/.env`, `/backup.zip`, `/db.sql`, `/admin`, `/api/docs`, `/swagger.json`, `/actuator`, `/debug`, `/phpinfo.php`, `/old/`, `/test/`, `/staging`, `/uploads/` listing, `*.map`, `/server-status`, `/.well-known` leaks, `/robots.txt` revealing secret paths → deploy artifacts only, block patterns, auth on docs/admin, CI test hitting these paths expects 404, no listing, remove old files, don't rely on obscurity.
- **Bucket/object names guessable** (`company-backup`, `company-prod-uploads`) → private buckets, block public access, random prefixes, signed URLs.
- **Subdomain/path enumeration** (dev., staging., admin., api-old.) → inventory, SSO/IP protect non-prod, no wildcard exposure, CT-log monitoring of your own domains.

### URL manipulation & parsing
- **Parameter tampering** (price, id, role, `redirect`, `isAdmin=true`, hidden fields, JSON extra keys) → server-side authority; strict schemas.
- **Open redirect** (`?next=//evil.com`, `https:evil.com`, `\\evil`, `@` tricks, `%0d%0a`, `javascript:`) → allow-list or relative-path-only; parse with a URL parser then compare normalized host; reject backslashes/control chars.
- **SSRF via URL fields** → `web-app.md` D; **URL parser differentials** (validator vs requester disagree: `http://allowed.com@evil.com`, `http://evil.com#@allowed.com`, `allowed.com.evil.com`, IPv6/decimal/octal/hex IPs, `0.0.0.0`, DNS rebinding, redirects) → single parser, resolve+pin IP, block ranges, no redirects.
- **Path normalization bypass** (`/admin/..;/`, `/%2e%2e/`, `//admin`, `/Admin`, trailing dot/slash, double encoding, Unicode, `;jsessionid`, proxy vs app disagree on normalization) → normalize once at edge, authorize on the *canonical* path, deny by default, same normalization in proxy & app.
- **HTTP method/verb & content-type tricks** (GET→POST override, `_method=DELETE`, JSON↔form↔XML switch to bypass filters) → explicit allowed methods/types per route.
- **Query-string secrets/PII** (tokens, emails, phone in URL) leak via logs, Referer, analytics, browser history, shared screenshots → move to body/headers/cookies.
- **Cache key/URL confusion** (`/profile/anything.css` cached publicly) → see cache deception in `web-app.md`.
- **Link/Share features**: "anyone with link" defaults are dangerous → default private; expiry; viewer list; revoke; audit; no indexing (`noindex`, `X-Robots-Tag`) for private pages.
- **Canonical/host issues**: wrong `Host`/`X-Forwarded-Host` used to build links (reset poisoning); mixed HTTP/HTTPS; `www` vs apex cookie scope; trailing-slash duplicates bypassing authz rules → single canonical host, redirects, HSTS.
- **Slug/vanity URL takeover** (recycled usernames/slugs inherit trust or links) → reserve deleted names for a cooldown; reserved-word list (`admin, api, login, static, .well-known, www, support`); case-insensitive uniqueness; Unicode normalization.
- **QR/deep links/payment links**: signed, expiring, bound to amount/user; verify server-side on landing.
- **Email/SMS links**: fixed base URL, short-lived tokens, don't include PII, warn about phishing, domain consistency (reduces phishing success).
- **Robots/sitemaps**: not a security control; never list sensitive paths.
