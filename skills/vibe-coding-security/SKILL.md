---
name: vibe-coding-security
description: Pre-deploy security audit for AI/vibe-coded apps — 18-point checklist + ready audit prompt. Use before shipping any AI-built app, client demo with real data, or as a SECURITY lead-magnet/audit offer.
---

# Vibe Coding Security — 18-Point Pre-Deploy Audit

Source reel: @mdimran.py (2026-12-11) "18 vulnerabilities every vibe coder should fix", comment SECURITY funnel.
Verified: direction true — 2026 scans of AI-built apps found ~10% critical, ~31% critical/high; top findings publicly-readable Supabase tables (missing RLS), exposed secrets, unprotected RPC/edge functions (vendor scan data, self-submitted sample — directional, not breach proof).

## The 18 checks (fix before deploy)
1. Secrets in client code / git history (service_role, sb_secret_, OpenAI/Groq keys) — rotate first, then move server-side.
2. Supabase RLS off or permissive policies on any table — owner-tied policies, test signed-out.
3. Auth missing on API routes / edge functions / RPC (security definer callable by anon).
4. Authorization ≠ authentication: IDOR — user A fetching user B's rows by changing ID.
5. Admin routes protected only in UI, not server.
6. Input validation absent (forms, webhooks, file upload type/size).
7. XSS: unsanitized HTML/markdown rendering, dangerouslySetInnerHTML.
8. SQL/NoSQL injection via string-built queries.
9. SSRF: user-supplied URLs fetched server-side without allowlist.
10. CORS wildcard (*) with credentials.
11. Rate limiting absent on login, OTP, AI/chat, form endpoints (cost + abuse).
12. Passwords/OTP handling: plaintext, no expiry, no attempt cap.
13. Payment/webhook signatures not verified (Razorpay/Stripe/Meta).
14. PII in logs, analytics, error messages, public buckets/storage.
15. Dependencies: outdated/vulnerable packages, typosquat installs.
16. Security headers missing (CSP, HSTS, X-Content-Type-Options) + HTTPS everywhere.
17. Error pages/stack traces leaking internals; debug mode in prod.
18. Backups + least-privilege keys: one key = full access, no rotation plan.

## Ready audit prompt (own version, SECURITY magnet)
"Audit this codebase before deployment. Check all 18: client-side secrets, DB row-level security, unauthenticated routes/RPC, IDOR, server-side admin checks, input validation, XSS, injection, SSRF, CORS, rate limits, password/OTP handling, webhook signature verification, PII in logs/public storage, dependency vulnerabilities, security headers/HTTPS, debug/error leakage, backup + key privilege. For each: PASS/FAIL, file:line evidence, severity, exact fix. No theoretical findings without evidence."

## VisionQuantech use
- Gate: run on every client build before delivery (half-payment delivery step) + wacrm/Dograh before public exposure.
- Offer: free SECURITY audit as lead magnet (comment funnel) → paid fix inside founding $99+$25; never test third-party apps without written authorization.
- Existing deeper skills: code-audit, api-security, database-security, claude-bughunter (authorized only).
