# Web Application Vulnerabilities & Prevention

## Contents
A. OWASP Top 10:2021 · B. Injection family · C. Client-side · D. Server-side request/file/parsing · E. HTTP-layer · F. Misc/advanced

Format: **Issue** — what goes wrong → **Prevent**.

> Note: OWASP Top 10:**2025** is current (A03 Supply Chain Failures, A10 Mishandling of Exceptional Conditions; SSRF merged into A01). The 2021 list below remains a useful taxonomy; see `2025-2026-updates.md` for the mapping and A10 controls.

## A. OWASP Top 10:2021
**A01 Broken Access Control** (IDOR/BOLA, BFLA, forced browsing, privilege escalation, CORS misconfig, metadata tampering, path-based bypass `/admin/..;/`, HTTP-method bypass, JWT role tampering)
→ Deny by default; central authz layer; owner/tenant in every query; server-side role checks; test every method; disable directory listing; log denials; rate-limit enumeration; unguessable IDs as defense-in-depth only.

**A02 Cryptographic Failures** (HTTP, weak TLS, MD5/SHA1 passwords, ECB, hardcoded keys, no encryption at rest, predictable tokens, leaking PII in URLs)
→ TLS 1.2+/HSTS; argon2id/bcrypt/scrypt; AES-GCM/ChaCha20; CSPRNG; KMS/HSM; classify data; no sensitive data in URLs/logs/cache; see `auth-crypto.md`.

**A03 Injection** → section B.

**A04 Insecure Design** (missing threat model, no rate limits, trust in client, unsafe workflows)
→ Threat model; abuse cases; secure design patterns; limits per user/resource; reference architectures; unit tests for abuse cases.

**A05 Security Misconfiguration** (default creds, debug on, verbose errors, open cloud storage, unneeded services/ports, missing headers, XXE-enabled parsers, permissive CORS)
→ Hardened repeatable builds; remove defaults; minimal install; config as code reviewed; separate envs; automated config scanning.

**A06 Vulnerable & Outdated Components** (known CVEs, abandoned libs, unpinned deps, typosquats)
→ SBOM; SCA in CI; patch SLAs; remove unused deps; pin + lockfile; verify provenance; monitor advisories.

**A07 Identification & Authentication Failures** (credential stuffing, weak passwords, no MFA, session fixation, exposed session IDs, bad reset flows)
→ MFA; breached-password check; rate limit/lockout; rotate session on login; secure reset; see `auth-crypto.md`.

**A08 Software & Data Integrity Failures** (insecure deserialization, unsigned updates, CI/CD tampering, CDN scripts without SRI, auto-update without verification)
→ Sign artifacts; SRI on third-party scripts; no native deserialization of untrusted data (use JSON+schema); protect pipelines; dependency review.

**A09 Logging & Monitoring Failures** (no audit trail, logs not monitored, injection into logs, secrets in logs)
→ Log auth events, authz failures, input validation failures, admin actions; central immutable logs; alerts; sanitize newlines; no secrets/PII.

**A10 SSRF** → section D.

## B. Injection Family
- **SQLi** (classic, blind boolean/time, error-based, UNION, second-order, stacked) → parameterized queries/ORM; allow-list for identifiers (column/table/ORDER BY); least-privilege DB user; no dynamic SQL from input; stored procs with params.
- **NoSQL injection** (`{"$ne":null}`, `$where`, JS eval in Mongo) → cast types, reject operator keys (`express-mongo-sanitize`), disable server-side JS, schema validation.
- **OS command injection** → avoid shell; use exec APIs with argument arrays (`execFile`, `subprocess.run([..], shell=False)`); allow-list args; drop privileges.
- **LDAP/XPath/XQuery injection** → escape per context; parameterized XPath; allow-list.
- **SSTI** (Jinja2, Twig, Freemarker, Velocity, Handlebars, Pug) → never render user input as template; sandboxed engines; logic-less templates.
- **Expression Language / OGNL / SpEL injection** → no user-controlled expressions; upgrade frameworks; disable dynamic eval.
- **XXE** → disable DTD/external entities (`defusedxml`, `XMLConstants.FEATURE_SECURE_PROCESSING`, libxml `no_network`/`noent` off); prefer JSON; patch SOAP/SVG/DOCX/XLSX parsers.
- **CRLF / HTTP header injection / response splitting** → strip `\r\n` from header values; framework header APIs; validate redirects.
- **Email header injection** → validate/strip newlines in To/Subject/From; use library APIs not raw SMTP strings.
- **Log injection / log forging** → encode newlines; structured JSON logging.
- **CSV/Formula injection** → prefix cells starting with `= + - @ \t \r` with `'` on export.
- **Code injection / eval / dynamic import / `Function()`/`vm`** → remove; use safe parsers (JSON.parse, ast.literal_eval).
- **ReDoS** → avoid nested quantifiers; use RE2/linear-time engines; input length limits; timeouts.
- **ORM injection / operator injection / HQL / GraphQL injection** → same: params + allow-lists; no raw fragments from client.
- **Prompt injection** → `ai-llm-agents.md`.
- **Formula/Template in PDF/HTML-to-PDF (SSRF/LFI via wkhtmltopdf/headless Chrome)** → sanitize HTML, disable JS/file:// in renderer, network-isolate.
- **Host header / Template path injection** → static allow-list of hosts.

## C. Client-Side
- **XSS** reflected/stored/DOM/mutation(mXSS)/blind: encode per context (HTML, attribute, JS, URL, CSS); avoid `innerHTML`, `document.write`, `eval`, `dangerouslySetInnerHTML`, `v-html`, `[innerHTML]`; DOMPurify for rich text (keep updated); Trusted Types; strict CSP (nonce/hash, `object-src 'none'`, `base-uri 'none'`, no `unsafe-inline`); `HttpOnly` cookies; validate URL schemes (`javascript:`, `data:`); sanitize SVG/Markdown/HTML uploads; framework auto-escaping on.
- **CSRF** → SameSite=Lax/Strict, anti-CSRF tokens (double-submit/synchronizer), check Origin/Referer, custom header for APIs, no state change on GET, re-auth for sensitive actions.
- **CORS misconfig** (reflecting Origin, `null`, wildcard + credentials, regex bypass `evil-example.com`) → exact allow-list, no `*` with credentials, `Vary: Origin`.
- **Clickjacking / UI redress** → `Content-Security-Policy: frame-ancestors 'none'|'self'` (+ `X-Frame-Options`).
- **Open redirect** → allow-list targets or relative paths only; parse URL properly; no user-controlled `Location`.
- **DOM clobbering** → avoid relying on `window.x`/`document.x` named access; sanitize `id`/`name` attributes in user HTML.
- **postMessage abuse** → check `event.origin` exactly; validate data; specify targetOrigin (never `*` for sensitive).
- **Prototype pollution** (`__proto__`, `constructor.prototype` in merge/clone/qs) → `Object.create(null)`, block `__proto__/constructor/prototype` keys, patched libs (lodash ≥4.17.21), `Object.freeze(Object.prototype)`, schema validation.
- **Reverse tabnabbing** → `rel="noopener noreferrer"` on `target=_blank`.
- **Client-side storage leaks** (tokens in localStorage, sensitive data in IndexedDB/Cache) → HttpOnly cookies or memory; clear on logout; no secrets in front-end.
- **Source maps / debug in prod exposing code & keys** → disable/upload privately; no secrets in bundle (anything in browser is public).
- **Third-party script risk (Magecart, analytics)** → SRI, CSP allow-list, minimize third-party JS, sandbox iframes (`sandbox`, `allow` attrs), self-host critical libs.
- **Tapjacking/Drag-drop/clipboard hijack, cache of sensitive pages** → `Cache-Control: no-store` on authed/sensitive pages; `autocomplete=off` on sensitive fields.
- **Service worker abuse** → scope tightly, serve only over HTTPS, review caching of authed content.
- **WebSocket CSWSH** → verify Origin on handshake, authenticate token on connect, authz per message, rate-limit, size limits.
- **Content sniffing / MIME confusion** → `X-Content-Type-Options: nosniff`, correct Content-Type, `Content-Disposition: attachment` for user files.

## D. Server-Side Request / File / Parsing
- **SSRF** (cloud metadata, internal admin, Redis/Gopher, DNS rebinding, redirects, URL parser confusion, IPv6/decimal/octal IP tricks) → allow-list domains; resolve DNS then validate IP is public; pin resolved IP for the request; block private/loopback/link-local/metadata ranges; disable redirects or re-validate each; only http/https; separate egress proxy; IMDSv2 + hop limit 1; network policies; timeouts/size caps; don't return raw response to user.
- **Path traversal / LFI / RFI / Zip Slip** → never join user input to paths; `realpath` + prefix check; use IDs mapping to server-side files; reject `..`, `%2e%2e`, null bytes, absolute paths; extract archives with path checks; disable remote includes (`allow_url_include=Off`).
- **Unrestricted file upload** → allow-list extension + magic-byte type check; re-encode images; random names; store outside webroot/in private bucket; size/dimension limits; AV scan; no exec perms; serve from separate cookieless domain with `nosniff` + `Content-Disposition`; block SVG/HTML/polyglots or sanitize; limit decompression (zip bombs); strip EXIF/metadata.
- **Insecure deserialization** (Java ObjectInputStream, Python pickle/yaml.load, PHP unserialize, .NET BinaryFormatter, Node `node-serialize`, Ruby Marshal) → don't deserialize untrusted native formats; JSON + schema; signed/encrypted tokens; class allow-lists; patched libs; `yaml.safe_load`.
- **XXE / XML bombs (billion laughs)** → see B; entity expansion limits.
- **Archive/image/PDF parser bugs (ImageTragick, ghostscript, ffmpeg SSRF)** → sandbox converters, patched versions, restricted policies, run as unprivileged in container with no network.
- **Server-side includes / template engines** → disable SSI; static asset serving only.
- **Mail / webhook / URL preview / import-from-URL / PDF generator / avatar-fetch features** = SSRF surfaces → apply SSRF controls to each.

## E. HTTP Layer
- **HTTP request smuggling / desync (CL.TE, TE.CL, H2.CL, H2 downgrade)** → HTTP/2 end-to-end; reject ambiguous requests; keep proxy + backend parsers consistent & patched; disable connection reuse to back-end if unsure; WAF not the fix.
- **Web cache poisoning / deception** → key cache on everything that affects response; ignore unkeyed headers (`X-Forwarded-Host`); `Cache-Control: private/no-store` for personalized pages; don't cache by extension on dynamic paths (`/account/x.css`).
- **Host header injection / password-reset poisoning** → static configured base URL for links; validate Host against allow-list.
- **HTTP Parameter Pollution** → defined behavior for duplicate params; validate on the same parser used for authz.
- **Method override / verb tampering / TRACE** → restrict methods; disable TRACE; ignore `X-HTTP-Method-Override` unless needed + authz'd.
- **HTTP/2 rapid reset & slowloris DoS** → patched servers, rate limits, timeouts, CDN/WAF, connection limits.
- **CORS/TLS/HSTS preload & mixed content** → HTTPS everywhere, HSTS (`max-age≥1y; includeSubDomains; preload` when ready), no mixed content, `upgrade-insecure-requests`.
- **Subdomain takeover / dangling DNS** → inventory DNS; delete records when decommissioning cloud/SaaS resources; monitor CNAMEs; scope cookies to exact host (avoid `Domain=.example.com` broadly).
- **Sensitive file/endpoint exposure** (`.git`, `.env`, backups `*.bak`, `/actuator`, `/debug`, `/phpinfo`, `/server-status`, swagger in prod, `.DS_Store`, source maps) → block at server/CDN; deploy only build artifacts; CI test for these paths; auth on docs/admin endpoints.
- **Verbose errors / stack traces / version banners** → generic error pages; `server_tokens off`; error-id correlation to logs.
- **User enumeration** (login/reset/registration messages, timing, status codes) → uniform messages/timing; rate limit.

## F. Misc / Advanced
- **Race conditions / TOCTOU / double-spend / limit-overrun** → DB transactions with row locks (`SELECT … FOR UPDATE`), unique constraints, atomic increments, idempotency keys, optimistic concurrency versions, single-use token consumption in one atomic statement.
- **Insecure direct object refs in files/exports/invoices/chat attachments** → signed, expiring URLs bound to user; authz on download endpoint.
- **Mass assignment / over-posting / parameter binding** → DTOs/allow-lists; never bind to model with `isAdmin`, `role`, `balance`.
- **Business logic flaws** → `business-logic.md`.
- **Insufficient anti-automation** (credential stuffing, scraping, carding, SMS pumping) → rate limits, bot detection, CAPTCHA/Turnstile, device fingerprint, velocity rules.
- **Dependency confusion / typosquatting** → `infra-cloud-devops.md`.
- **Clickjacking on OAuth consent / one-click actions** → frame-ancestors + confirmation steps.
- **Session fixation / session puzzling / concurrent session abuse** → regenerate ID on auth/priv change; bind to device optionally; list/kill sessions UI.
- **Insecure password hints/security questions** → don't use; use MFA/recovery codes.
- **Clipboard/Referrer leakage of tokens in URLs** → tokens in headers/body/cookies; `Referrer-Policy: strict-origin-when-cross-origin` or `no-referrer`.
- **Unicode/normalization/case-collision attacks** (account takeover via `Admin` vs `admin`, homographs, `ı`/`İ`) → NFKC normalize + casefold usernames/emails before uniqueness checks; restrict charset.
- **Integer overflow/negative values/float rounding** → validate ranges; use integer minor units (paise/cents); decimal types.
- **Time-based issues** (JWT clock skew, expiry without server check, timezone bugs in coupons) → UTC server-side, small skew leeway.
- **Open admin/test/staging environments indexed or publicly reachable** → IP allow-list/VPN/SSO, `robots` is not security, no prod data in staging.
- **Email security** (SPF/DKIM/DMARC missing → spoofing; no TLS) → configure p=reject eventually; MTA-STS, TLS-RPT.
