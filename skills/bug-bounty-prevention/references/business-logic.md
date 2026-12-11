# Business Logic, Payments & Abuse Prevention

Scanners can't find these; hunters love them. Rule: **server is the only source of truth for price, quantity, state, identity, and eligibility.**

## Payments & Pricing
- Compute amount server-side from DB price × qty; ignore client `amount/price/discount/currency`.
- Use integer minor units (paise/cents); `Decimal` not float; round once; reject negative/zero/overflow qty; cap max qty.
- Verify payment with provider API/webhook signature (Razorpay/Stripe/PayPal): match `order_id`, `amount`, `currency`, `status`; never trust client success callback/redirect.
- Idempotency keys; unique constraint on provider payment ID (prevents replay/double credit); handle webhook retries/out-of-order events.
- Lock order state machine: `created → paid → fulfilled → refunded`; disallow skipping/regressing; fulfill only on verified `paid`.
- Refunds: authz + amount ≤ captured − refunded; single-use; audit; limits; manual review above threshold.
- Currency/rounding arbitrage, tax/shipping tampering, free-trial reset loops, price cache poisoning → recompute & re-validate at checkout.
- Card testing/carding → rate limit, CAPTCHA, velocity, 3DS, block BIN patterns, device fingerprint.
- Never store full PAN/CVV (use hosted fields/tokenization → PCI SAQ-A).

## Coupons / Referrals / Wallet / Credits
- Single-use/limited-use atomic redemption (`UPDATE … SET used=used+1 WHERE used<limit` + unique(user,coupon)); per-user & global caps; expiry in UTC; eligibility rules server-side; no stacking unless designed; coupon codes non-guessable & rate-limited.
- Referral abuse (self-referral, fake accounts) → device/phone/email/payment fingerprint, delayed reward after real activity, caps.
- Wallet/balance: ledger (double-entry, append-only) not mutable counters; transactions with row locks; non-negative constraints; withdrawal requires verification + cooldown; reconcile daily.
- Gift cards/vouchers: high-entropy codes, rate-limit redemption, monitor brute force.

## Workflow / State Abuse
- Enforce step order server-side (don't trust hidden fields/`step=3` param/skipped verification); signed workflow tokens; re-check preconditions at each step.
- Forced browsing to later steps, re-submitting completed steps, cancelling after fulfillment, editing order after payment → state machine guards.
- Feature-flag/role downgrade/upgrade tampering; subscription tier checks at action time, not just UI.
- Trial abuse, plan downgrade-keep-features, seat-limit bypass → entitlement checks in backend per request.

## Race Conditions / Concurrency
- Limit-overrun (redeem twice, withdraw twice, vote twice, claim same stock) → DB constraints, `SELECT FOR UPDATE`, atomic conditional updates, Redis `SETNX`/Lua, queue serialization, idempotency.
- Test with parallel request bursts (HTTP/2 single-packet style) on: coupons, transfers, OTP verify, invite accept, like/vote, inventory, signup uniqueness, email change.
- Time-of-check vs time-of-use in file/permission checks.

## Identity & Trust
- Never trust client for `userId`, `role`, `tenantId`, `isPaid`, `kycStatus` — derive from session/token.
- KYC/verification bypass: enforce status before sensitive actions; re-verify on changes.
- Email/phone change takeover → step-up auth; notify old contact; delay sensitive actions after change.
- Invite/share links: unguessable, expiring, revocable, role-scoped; check invitee identity if restricted.
- Impersonation/support tools: separate permissions, banner, audit, time-boxed, no password viewing.

## Anti-Abuse / Anti-Automation
- Rate limits & quotas on: signup, login, OTP, reset, search, export, comments, messages, invites, API keys, AI calls, file upload.
- Bot defense: Turnstile/hCaptcha/reCAPTCHA, behavioral signals, device fingerprint, proof-of-work, honeypot fields; velocity & geo anomalies; disposable-email/phone checks.
- Scraping/enumeration (IDs, usernames, phone discovery) → unguessable IDs, pagination caps, auth for bulk data, per-user quotas, watermark/canary data, ToS + detection.
- Spam/phishing via your platform (invites, contact forms, messaging) → throttle, content filters, sender verification, abuse reporting.
- SMS/email bombing → per-target caps, cooldowns, no unauthenticated "send" endpoints.
- Denial-of-wallet (LLM/SMS/storage/egress) → budgets, hard caps, alerts, per-tenant quotas.

## Data Exposure by Design
- Export/report/search features: apply same authz as source data; row-level filters; redact PII; signed expiring links.
- Soft-delete/restore, trash, audit-log endpoints, support dashboards, analytics, and admin search often bypass authz → apply the policy layer everywhere.
- Multi-tenant: tenant_id in every table/index/cache key/queue message/file path; RLS; test cross-tenant on all endpoints + background jobs + webhooks + caches.

## Testing Approach
Write abuse-case tests per feature: "can I do X twice / out of order / as someone else / with negative or huge value / in parallel / after revoke / on expired object?"
