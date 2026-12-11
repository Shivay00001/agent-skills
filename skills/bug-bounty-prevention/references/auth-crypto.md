# Authentication, Sessions, OAuth, MFA, Cryptography

## Passwords
- Hash: **argon2id** (m≥19MiB,t≥2,p=1 baseline) or bcrypt cost ≥12 / scrypt; unique salt (built in); optional server-side pepper in KMS. Never MD5/SHA-1/SHA-256 plain, never reversible encryption.
- Policy: min 8–12 chars (NIST: length over complexity), allow long/passphrases & paste, no forced periodic rotation, check against breached lists (HIBP k-anonymity), block common/contextual passwords.
- Constant-time compare; rehash on login when params upgrade.
- Credential stuffing defense: per-account + per-IP + per-device rate limits, progressive delays, CAPTCHA/Turnstile after failures, MFA, breached-credential detection, alert on new-device login.
- Don't lock accounts permanently (DoS) → temporary throttling + notify.

## Registration / Login / Reset / Recovery
- Uniform responses & timing (no user enumeration) for login, signup ("check your email"), reset.
- Email verify before trust; tokens ≥128-bit random, single-use, 15–60 min expiry, stored hashed, invalidated on use/password change/new request.
- Reset link built from configured base URL (no Host header trust); no token in Referer (`Referrer-Policy`); don't auto-login on reset without re-auth for sensitive accounts; notify user of reset/changes; kill other sessions after password change.
- Change email/phone/password requires current password or step-up; confirm via both old & new email for email change.
- Recovery codes: hashed, one-time, rate-limited. Avoid security questions & SMS-only recovery for high-value accounts.
- Account linking/merging: verify ownership of both identities; **never auto-link on unverified email from OAuth provider** (pre-ATO).
- Username/email canonicalization: NFKC, lowercase, trim; unique index on canonical form.

## MFA / OTP
- Prefer WebAuthn/passkeys > TOTP > push (with number matching) > SMS (last resort).
- OTP: CSPRNG, 6–8 digits, ≤5–10 attempts, 5-min expiry, single-use, bound to user+action+session, rate-limit send & verify per account/IP/phone; don't return OTP in response; no OTP reuse across flows.
- Prevent MFA bypass: enforce on **every** auth path (API, mobile, SSO fallback, "remember device", password reset, OAuth), not just web login; verify 2FA state server-side (don't trust a client flag/response manipulation); rate limit backup codes.
- MFA fatigue → number matching, rate-limit pushes, alert.
- SMS pumping/toll fraud → country allow-list, per-number/IP caps, CAPTCHA before send, cost alerts.

## Sessions
- Opaque random IDs ≥128-bit (framework CSPRNG) **or** short-lived JWT access + rotating refresh.
- Cookies: `HttpOnly; Secure; SameSite=Lax|Strict; Path=/; __Host-` prefix when possible; scope narrowly.
- Regenerate session ID on login, privilege change, MFA; invalidate server-side on logout/password change; idle (15–30m sensitive, longer else) + absolute timeouts; concurrent-session listing/revocation; bind refresh tokens to client & detect reuse (revoke family).
- Never put session IDs in URLs; avoid long-lived "remember me" without rotation; store remember tokens hashed.

## JWT
- Pin algorithm (`RS256/ES256/EdDSA` or HS256 with ≥256-bit secret); **reject `none`**; never let token header choose key/alg (alg confusion RS→HS); validate `iss`, `aud`, `exp`, `nbf`, `iat`, `sub`; `kid` from allow-list only (no path/SQL injection via `kid`); JWKS from trusted URL (no `jku`/`x5u` user-controlled).
- Short access TTL (5–15 min); refresh token rotation + reuse detection; revocation list or short TTL for logout; keep claims minimal; no secrets/PII in payload (it's only base64); don't trust role claims without server check where changes matter.
- Store in HttpOnly cookie (with CSRF defense) rather than localStorage when XSS risk matters.

## OAuth 2.0 / OIDC
- Use Authorization Code + **PKCE** for all public & confidential clients; no implicit/ROPC flows.
- Exact-match redirect URIs (no wildcards/open redirects/subdomain patterns); `state` (CSRF) bound to session; `nonce` for OIDC; verify ID token signature + `aud` + `iss` + `nonce`; validate `email_verified`.
- Don't use access token as proof of identity (token substitution); scope minimization; short-lived codes (single-use, ≤60s); refresh rotation; client secrets in backend only; mobile/SPAs no embedded secrets.
- Consent screens clickjacking-protected; revoke endpoint; token introspection for opaque tokens; `iss` mix-up defense with multiple IdPs (RFC 9207).
- Common bug chain: open redirect + loose redirect_uri = code/token theft → ATO.

## SAML / SSO
- Validate signatures on the **assertion** (and response) with pinned IdP cert; defend against XML signature wrapping (use maintained libs, strict schema), XXE off, check `Audience`, `Recipient`, `NotOnOrAfter`, `InResponseTo`, replay cache; no comment-injection NameID issues (patched libs); IdP-initiated flows risk → prefer SP-initiated.
- SCIM/JIT provisioning: map roles from trusted claims only.

## Authorization models
- RBAC/ABAC/ReBAC (Zanzibar-style); centralized policy-as-code; test matrices; tenant isolation (row-level security, tenant ID from token not request); admin impersonation audited & scoped; service accounts least-privilege; separate admin plane/domain with stronger MFA/IP allow-list.

## Cryptography
- **TLS**: 1.2+ (prefer 1.3), strong ciphers (AEAD, forward secrecy), valid certs, auto-renew, OCSP stapling, HSTS; disable SSLv3/TLS1.0/1.1, RC4, 3DES, export; verify certs in clients (never `rejectUnauthorized:false` / `verify=False` / `InsecureSkipVerify`).
- **Symmetric**: AES-256-GCM or ChaCha20-Poly1305 (AEAD); unique nonce per key (never reuse); no ECB; no unauthenticated CBC (padding oracle) — use encrypt-then-MAC if CBC.
- **Asymmetric**: RSA ≥2048 (OAEP/PSS), ECDSA P-256/Ed25519/X25519; no PKCS#1 v1.5 encryption.
- **Hashing/MAC**: SHA-256/512, SHA-3, BLAKE2/3; HMAC-SHA256 for signatures; constant-time comparison; never roll your own crypto; KDF (HKDF/PBKDF2/argon2) for keys from secrets.
- **Randomness**: `crypto.randomBytes`, `secrets`, `SecureRandom`, `/dev/urandom` — never `Math.random`, `rand()`, timestamps/UUIDv1 for tokens.
- **Key management**: KMS/HSM/Vault; envelope encryption; rotate regularly & on compromise; separate keys per purpose/env/tenant; never in code/config repo; least-privilege decrypt; audit key use; backup keys safely.
- **At rest**: full-disk + DB/field encryption for sensitive data (PII, tokens, API secrets); encrypted backups; tokenization for card data.
- **In transit internal**: mTLS between services; encrypt DB connections; VPN/private networking.
- Certificate pinning (mobile) with backup pins; certificate transparency monitoring for own domains.
- Common crypto bugs to hunt: hardcoded keys/IVs, static salt, reused nonce, weak PRNG, predictable reset tokens (timestamp/sequential/UUIDv1), signature verification skipped on error path, timing leaks, ECB penguin, padding oracles, MD5 for integrity, JWT secret = "secret", unsalted hashes, custom crypto, home-made "encryption" with XOR/base64.
- Post-quantum: inventory crypto (crypto-agility); plan hybrid PQ (ML-KEM) for long-lived confidentiality.
