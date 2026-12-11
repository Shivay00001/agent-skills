# Logic Breaks — Finding & Preventing Flaws Scanners Can't See

Logic bugs = code works as written, but the *rules* are wrong or incomplete. Highest payout per bug, lowest scanner coverage. Method: **write invariants, then try to violate them.**

## 1. Invariants first (write these before coding)
Examples — each must hold under ANY sequence, parallelism, retry, role, or input:
- Money: `sum(ledger) == balance`; `refunded ≤ captured`; `paid_amount == server_computed_total`; balance never < 0.
- Identity: every row access has `owner_id == session.user` (or tenant/role rule).
- State: transitions only along allowed edges (`draft→submitted→approved→paid`), never backward/skipping.
- Uniqueness: one account per canonical email/phone; one redemption per coupon per user; one active subscription per plan.
- Quantity: stock ≥ 0; seats ≤ limit; free-tier usage ≤ quota.
- Time: expiry enforced server-side in UTC; tokens can't be used before `nbf`/after `exp`.
Enforce in **DB constraints + transactions**, not only app code (CHECK, UNIQUE, FK, triggers, RLS).

## 2. Logic-break catalog → prevention
| Break | How it happens | Prevent |
|---|---|---|
| Client-trusted values | price/qty/role/discount/userId in body/hidden field/JWT claim | derive server-side; ignore client value; schema `forbid extra` |
| Step skipping | jump to `/checkout/confirm`, `/verify-done` | server state machine; check precondition per step; signed step tokens |
| Replay | reuse OTP, coupon, webhook, payment callback, reset link | single-use atomic consume; nonce/idempotency key; dedupe event IDs |
| Race / double-spend | parallel requests pass the same check | transaction + row lock / atomic conditional UPDATE / unique constraint |
| Negative / zero / huge / float | qty=-1 refunds, 0.0000001, 1e30, NaN, overflow | range validation; integers (minor units); Decimal; reject NaN/Inf |
| Rounding / currency | round per item vs total; currency swap; FX arbitrage | round once, fixed rule; lock currency to order; server rate snapshot |
| Order of operations | discount before/after tax, coupon after payment, cancel after ship | single canonical pricing function with tests; state guards |
| Partial failure | step 1 commits, step 2 fails (money taken, no order) | transactions/sagas/outbox; idempotent retries; reconciliation job |
| Time-of-check/time-of-use | permission or balance checked, then changed before use | check+act in one atomic op; re-validate at commit |
| Authz by UI | button hidden = "protected" | enforce on server per request |
| Role/tier drift | downgraded user keeps premium; removed member keeps token | entitlement check at action time; revoke sessions/tokens on change |
| Soft-delete resurrection | deleted/disabled user/object still accessible via other endpoint/cache/search | central "active" filter; purge caches/indexes; test all read paths |
| Cascade gaps | delete user leaves orphan data/public links/API keys | FK cascades + deletion job + checklist of stores (search, vector DB, S3, backups policy, 3rd parties) |
| Cache logic | cached personalized response served to others; stale permission | key by user/tenant/role; `private`/no-store; invalidate on permission change |
| Pagination/filter bypass | `limit=1e6`, `page=-1`, filter by hidden field `?role=admin` | caps; allow-listed filters/sorts; ignore unknown params |
| Bulk/batch endpoints | per-item authz skipped in batch/import/GraphQL alias | authz per item; cap batch size; same pipeline as single |
| Import/export | CSV import sets `role`, IDs of others; export dumps all tenants | validate rows like API input; scope export by authz |
| Notification logic | email/SMS contains other user's data; link goes to attacker host | build from DB row of recipient; fixed base URL |
| Referral/loyalty loops | self-referral, circular referral, points for refunded orders | fingerprinting; delayed vesting; clawback on refund |
| Trial/limit resets | new email/phone/device = new trial; delete & recreate account | identity signals; cooldown on re-signup; entitlement tied to payment/device/KYC |
| Feature interaction | A+B together break rule enforced separately (coupon + gift card + refund → profit) | pairwise/combinatorial test of money features; global invariants + reconciliation |
| Default / fallback open | `catch → allow`, missing role → default admin, null tenant = all | fail closed; explicit default deny; non-null constraints |
| Error-path bypass | exception skips authz/validation/audit | single enforcement point (middleware/policy); tests for failures |
| Trusting upstream/internal | `X-User-Id`, `X-Forwarded-*`, internal-only endpoint reachable | strip at edge; mTLS/service auth; authz even internally |
| Type/encoding confusion | `"1"`/`1`/`[1]`/`{"$gt":""}`, `0`/`"0"`/`false`, Unicode lookalikes, case, trailing space | strict typing; canonicalize before compare/uniqueness |
| Integer/identifier reuse | recycled IDs/usernames/emails inherit old rights/data | never reuse IDs; tombstone; reverify on email change |
| Idempotency missing on retries | client/network retry doubles orders/emails/credits | idempotency keys server-stored with result |
| Clock/timezone | DST, client time, coupon "midnight", leap | UTC; server clock only; boundary tests |
| Concurrency on "last one" | last seat/stock sold twice | atomic decrement with `WHERE stock>0`; queue |
| Multi-step approvals | approver = requester; edit after approval | separation of duties; lock after approve; re-approve on change |
| Webhook ordering | `refunded` arrives before `paid` | event versioning/state compare; idempotent upserts |
| Search/autocomplete leaks | suggests private names/emails | authz-filtered index; per-tenant indexes |

## 3. How to hunt logic breaks in your own design (30 min per feature)
1. List **actors** (anon, user, other user, admin, service, attacker with 2 accounts) and **assets** (money, data, privileges, quota).
2. Draw the **state machine**; mark every edge allowed and *every edge not drawn*; test the undrawn ones.
3. For each endpoint ask the **10 abuse questions**: Twice? Out of order? Someone else's? Negative/huge/empty/null? In parallel? After revoke/expiry? Via a different route (mobile/API/admin/import)? With stale cache? On a failed step? With a different type/encoding?
4. Grep for client-sourced fields that influence money/permissions.
5. Find every place the same rule is implemented (UI, API, job, import, admin, webhook) — duplicated rules drift; centralize.
6. Write property-based tests (fast-check/Hypothesis) for invariants + concurrency tests (N parallel requests).
7. Add reconciliation jobs (ledger vs payments, stock vs orders, entitlements vs subscriptions) with alerts — logic bugs you missed show as drift.

## 4. Test patterns
- "Two-account" matrix for every object endpoint.
- Parallel burst (e.g., 20 concurrent) on: redeem, withdraw, accept invite, verify OTP, signup, email change.
- Boundary table per field: min-1, min, max, max+1, 0, negative, null, empty, long, Unicode, array/object instead of scalar.
- Sequence fuzzing: random order of valid API calls against a state model; assert invariants after each.
- Mutation testing on authz/pricing code (does a test fail if a check is removed?).
