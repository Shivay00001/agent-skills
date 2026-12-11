# Uncommon, Hidden & Unknown Vulnerabilities — and How to Defend Against the Unknown

## Part 1 — Hidden attack surface (what you forgot you run)
Inventory continuously; attackers find what you forgot.
- Forgotten hosts/subdomains (dev., staging., old-api., test.), parked/old domains, expired-then-reregistered domains, dangling DNS/CNAMEs, wildcard DNS, CT-log-revealed names.
- Old API versions (`/v1`), mobile-only endpoints, internal/admin APIs on public IPs, debug/health/metrics endpoints (`/metrics`, `/actuator`, `/__debug__`, `/healthz` with details), GraphQL/Swagger/Redoc docs, source maps, `.git`, backups, sample/demo apps, test accounts, default creds.
- Shadow IT: SaaS tools with company data, personal GitHub forks, Notion/Drive/Trello public links, Postman public workspaces, paste sites, Slack Connect, no-code automations (n8n/Zapier/Make) holding creds.
- Third-party scripts, plugins, browser extensions, SDKs, OAuth apps with broad scopes, CI/CD apps, bots with tokens, vendor VPN/SSH access, support tooling (HAR/screenshot uploads), contractor accounts, former-employee access, service accounts.
- Data: logs with PII/tokens, analytics warehouses, search indexes, vector DBs, caches, backups/snapshots, staging DB copies with prod data, CSV exports on shared drives, S3 "temp" buckets.
- Cloud: orphaned IPs/volumes/snapshots/AMIs, public AMIs/snapshots, forgotten test clusters, unused IAM users/keys, stale OAuth grants.
- Methods: asset discovery tools on **your own** scope (subfinder/amass/nmap/masscan, cloud inventory (Config/Asset Inventory), `git secrets`, DNS zone export, CT monitoring, GitHub org search for your domain/keys, Shodan/Censys on your IPs, SaaS discovery via SSO logs), quarterly attack-surface review, ownership tag on every asset, auto-expiry for temporary resources.

## Part 2 — Uncommon vulnerability classes (quick defender's catalog)
| Class | One-liner | Defense |
|---|---|---|
| HTTP request smuggling / desync | proxy & backend disagree on request boundaries | HTTP/2 end-to-end, strict parsers, patch |
| Web cache deception/poisoning | cache stores private data or attacker-influenced response | key on all inputs, `private/no-store`, ignore unkeyed headers |
| Host-header / `X-Forwarded-*` abuse | wrong host used for links, routing, authz | static allow-listed host, strip untrusted headers |
| Parser differentials (URL, JSON dup keys, email addr, path, multipart, XML) | two components parse same input differently → bypass | one canonical parser, reject ambiguity/duplicates, normalize once |
| Email address parsing tricks (`"a@evil"@x.com`, encoded-words, unicode) | domain-based allow-lists bypassed | parse with standard lib, verify by sending a link, avoid domain-trust shortcuts |
| Unicode/IDN/homograph/normalization | lookalike usernames/domains; case-mapping collisions (`İ`) | NFKC + casefold; restrict scripts; punycode display |
| Dangling markup / CSS injection / mXSS | data exfil w/o JS via unclosed tags/CSS selectors | strict CSP (`style-src`, `img-src`, `form-action`), sanitizer updates |
| XS-Leaks / side channels | cross-site info leaks via timing, frame counts, cache probing | `SameSite`, COOP/CORP/COEP, `Cross-Origin-Resource-Policy`, Fetch-Metadata checks (`Sec-Fetch-Site`) |
| Cookie tossing/bombing, subdomain cookie scope | sibling subdomain sets cookies to override/DoS | `__Host-` prefix, narrow Domain, isolate user-content domains |
| Subdomain XSS → parent session theft; user-content on same origin | | separate registrable domain (e.g., `usercontent-example.net`) for uploads/pages |
| DNS rebinding | bypasses SSRF/same-origin for internal services | validate Host header on internal services, auth everywhere, resolve-and-pin |
| Second-order injection | payload stored safely, executed later in another context (admin panel, report, export, log viewer) | encode at every output; treat DB content as untrusted |
| Blind XSS in internal tools | payload fires in support/admin dashboard | sanitize+CSP in admin UIs, isolate admin origin, HttpOnly |
| Prototype pollution → RCE/authz bypass (Node) | polluted `Object.prototype` flips flags/gadget → exec | block keys, freeze, patch, `--disable-proto=delete` |
| Deserialization gadget chains | native object graphs run code | no native deserialization of untrusted input |
| SSTI sandbox escapes | template engines reach OS | no user templates; strict sandbox |
| Zip slip / symlink / tar bomb / decompression bomb | extraction writes outside dir / exhausts disk | canonical-path check, no symlinks, size/ratio limits |
| Image/PDF/media processing bugs (ImageMagick, ghostscript, ffmpeg) | file → RCE/SSRF/LFI | sandbox converters, policy.xml restrict, patch, no network |
| Type juggling / loose comparison (PHP `==`, JS `==`, magic hashes `0e…`) | auth bypass via coercion | strict `===`/`hash_equals`, typed schemas |
| JSON/YAML/XML quirks (dup keys, big numbers, `__proto__`, anchors/aliases bombs) | validation vs use mismatch | strict parse, safe loaders, size/depth caps |
| Mass assignment via nested/dotted keys & array params | `user[role]=admin` | DTO allow-list, flatten-protect |
| HTTP parameter pollution | duplicate params resolved differently by layers | reject duplicates for sensitive params |
| GraphQL batching/alias/deep recursion/fragment cycles | brute force & DoS in one request | depth/cost limits, disable batching, persisted queries |
| WebSocket / SSE hijack & missing authz per message | CSWSH, subscribe to others' channels | Origin check, token auth, per-message authz |
| OAuth edge cases (mix-up, redirect_uri parser tricks, scope upgrade, token substitution, pre-account takeover, `email_verified` ignored) | ATO through IdP quirks | RFC 9700 BCP, exact URIs, PKCE, `iss` check, verified-email binding |
| SAML signature wrapping/XXE/comment injection | forged assertion | maintained libs, strict schema, signed assertion check, XML hardening |
| JWT/JWK edge cases (`kid` injection, `jku` SSRF, alg confusion, embedded `jwk`) | forged token | pinned algs, fixed key set, ignore header-supplied keys |
| TOCTOU / race on filesystem & DB | check then act windows | atomic ops, `O_NOFOLLOW`, locks, constraints |
| Integer/float/precision/time (Y2038, leap, DST, overflow, rounding drift) | money/logic errors | BIGINT, Decimal, UTC, boundary tests |
| ReDoS / algorithmic complexity (hash collisions, XML bombs, sorting) | CPU DoS from small input | RE2, input caps, timeouts, randomized hashing |
| Timing & oracle attacks (padding oracle, user-enum, password compare, token compare) | secret leakage via differences | constant-time compare, AEAD, uniform errors |
| Business-logic via feature interplay | rule combos nobody modeled | invariants + reconciliation (`logic-breaks.md`) |
| Clickjacking/cursorjacking/drag-drop & permission prompts | trick user into actions | frame-ancestors, confirmations, re-auth |
| Open redirect → OAuth/SSO token theft | | exact allow-lists |
| Supply chain: dependency confusion, typosquat, slopsquatting (LLM-hallucinated packages), build-script abuse, lockfile injection, CI cache poisoning, Action injection | | pin/verify, review new deps, internal registry scoping, SHA-pinned Actions |
| Container escapes / K8s misconfig / exposed kubelet/docker.sock | | restricted PSS, non-root, seccomp, patch runtimes |
| Speculative-execution / cache side channels / noisy neighbor (multi-tenant) | | dedicated tenancy for crown jewels, patched hypervisors, avoid secrets in shared compute where feasible |
| Backups/snapshots/logs as data leaks | | encrypt, ACL, retention, test access |
| Insider threat/helpdesk social engineering | | least-priv, JIT access, approval workflows, recorded sessions, caller verification |
| Mobile: intent redirection, content-provider traversal, task hijack (StrandHogg), tapjacking | | exported=false, `taskAffinity`, `FLAG_IMMUTABLE` |
| Physical/IoT/firmware: debug ports, hardcoded keys, unsigned OTA | | secure boot, signed updates, unique per-device keys |
| AI: indirect prompt injection, tool poisoning, memory poisoning, model theft | | `ai-llm-agents.md` |

## Part 3 — Defending against **unknown** unknowns (assume what you don't know exists)
1. **Assume breach**: design so one compromise ≠ total loss → segmentation, least privilege, short-lived creds, per-tenant isolation, separate blast radii (admin domain, build system, backups, prod vs dev).
2. **Defense in depth**: every critical control has a second layer (authz in app *and* DB RLS; WAF *and* input validation; CSP *and* output encoding; network ACL *and* auth).
3. **Secure defaults & fail closed**: new feature = private, off, limited, logged until explicitly widened.
4. **Reduce attack surface**: delete unused endpoints/features/deps/accounts/ports/data; fewer parts = fewer unknown bugs. Collect less data (can't leak what you don't store).
5. **Detect**: audit logs on auth/authz/admin/data export, anomaly alerts (volume, geo, time, new device, privilege change), canary tokens/honey records/fake admin endpoints, egress monitoring, WAF logs reviewed. Time-to-detect matters more than perfect prevention.
6. **Contain & recover**: kill switches, key rotation runbooks (practiced), immutable backups, tested restore, feature flags, rate-limit emergency lever, incident contacts.
7. **Continuously test**: SAST/SCA/DAST in CI; fuzzing parsers & APIs; property-based tests of invariants; chaos/game days; pentest annually + after major change; bug bounty/VDP; purple-team detection tests.
8. **Review differently**: pre-mortem ("it's 6 months later and we got breached — how?"); differential review of every PR touching auth/money/infra; second pair of eyes on security-critical code; "evil user story" per feature.
9. **Stay current**: subscribe to CISA KEV, vendor advisories, GitHub advisories (Dependabot), OWASP/PortSwigger research, CVE feeds for your stack; patch SLAs enforced; EOL tracking.
10. **Humility rule**: no system is "secure"; state residual risk, monitoring plan, and what was **not** tested.
