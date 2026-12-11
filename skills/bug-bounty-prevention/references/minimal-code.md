# Don't Overcode — Minimal, Production-Grade, Maintainable

Principle: **every line of code is a liability** (bug surface, attack surface, review cost, maintenance, cloud cost). Ship the *smallest solution that is still secure, correct, observable, and operable*. "Production-grade" ≠ "big". Minimal ≠ naked: never trade away the security non-negotiables for brevity.

## 1. The Minimality Gate (run before writing, and again on the diff)
1. **Do we need it at all?** Cut the feature/flag/endpoint/config if no user or requirement needs it *now*. (YAGNI)
2. **Does something already do it?** Framework built-in → platform/managed service → vetted library → existing code in repo → *then* custom code. Never hand-roll auth, crypto, sessions, sanitizers, rate limiters, parsers, date/money math, queues.
3. **Could this be 10 lines instead of 100?** Prefer straight-line code over layers. If the explanation is longer than the code, simplify.
4. **Abstraction only on the 3rd real duplicate** (rule of three). Duplication is cheaper than the wrong abstraction.
5. **Would deleting it break a test, a user, or a requirement?** If not, delete.
6. **Smallest diff that solves the problem.** Don't refactor unrelated code in the same change; don't reformat files; don't rename for taste.
7. **One way to do it.** One HTTP client, one validator, one logger, one ORM, one state approach.

## 2. Overcoding smells → fix
| Smell | Why bad | Fix |
|---|---|---|
| Premature abstraction (interfaces/factories/strategy for one implementation), wrappers over wrappers | cognitive load, hides bugs | inline; add abstraction when 2nd/3rd case is real |
| Speculative generality ("we might need…", config for everything, plugin systems, feature flags never flipped) | dead paths = untested attack surface | delete; add when needed |
| Microservices/event-bus/K8s/GraphQL/CQRS for a 2-person team or MVP | ops + security + cost burden | modular monolith, one DB, one queue; split on proven pressure |
| Custom framework/ORM/auth/UI kit | reinvents solved + vulnerable problems | use mainstream, patched, documented tools |
| Dependency sprawl (left-pad syndrome, 3 libs for one job, whole lodash for one fn) | supply-chain risk, bundle bloat, CVEs | use language/platform built-ins; one lib per job; audit `package.json` quarterly; remove unused |
| Deep inheritance / design-pattern cosplay | rigid, hard to test | composition, plain functions, data objects |
| God files / god functions (>300–500 lines / >50 lines) | untestable, merge hell | split by responsibility *only where it clarifies* |
| Over-defensive code (try/catch everywhere, null checks on impossible states, validating internal-trusted data repeatedly) | noise hides real checks; swallowed errors | validate at **boundaries** once, trust typed internals, handle errors where you can act |
| Under-defensive at boundaries (the opposite failure) | breaches | schema validation, authz, limits at every entry point — non-negotiable |
| Over-commenting / narrating obvious code / giant docblocks | stale, noisy | comments explain *why*, not *what* |
| Copy-pasted helpers, utils/ dumping ground | drift | one shared module per concern |
| Dead code, commented-out blocks, unused exports/deps/routes/flags | hidden attack surface, confusion | delete (git remembers) |
| Config explosion (50 env vars, YAML DSLs) | misconfig risk | sane secure defaults, few knobs, validate at boot |
| Premature optimization (custom caching, sharding, async everywhere) | complexity w/o evidence | measure first; index + cache hot path; scale ladder in `system-design-cost.md` |
| Gold-plating UI/features before core is solid | delays, bugs | core flow first, polish later |
| Reinventing platform features (cron in code vs scheduler, file store vs object storage, search via LIKE-loops vs index) | cost + bugs | managed primitives |

## 3. "Minimal but secure" — what you may NEVER cut for brevity
Authn/authz (object-level) · input validation at boundaries · parameterized queries · secrets handling (backend only) · rate limits/quotas/budgets · timeouts · idempotency/transactions for money & state · error handling that fails closed · security logging · dependency pinning/audit · backups. These are the *minimum*, not "extras". If simplicity and security conflict → security wins, then simplify the *implementation*, not the control.

## 4. Highest-ROI minimal security set (Pareto — stops most real-world breaches for least code)
Rank-ordered, cheap first:
1. MFA on all admin/cloud/dev/email accounts; unique passwords + manager.
2. Secrets in secret manager/env; secret scanning in CI; no keys in client.
3. Patch cadence + Dependabot/Renovate + `npm audit`/`pip-audit` in CI (watch CISA KEV).
4. Object-level authorization in every query (`WHERE id=? AND owner=?`) + one authz test per endpoint.
5. Managed auth (Auth0/Clerk/Supabase/Firebase/Keycloak/framework) instead of DIY.
6. Parameterized queries/ORM + schema validation (zod/pydantic) at boundaries.
7. HTTPS + HSTS + secure cookies + helmet/security headers + CORS allow-list (a few lines).
8. Rate limits on login/OTP/reset/signup/expensive/LLM/SMS (one middleware, Redis-backed).
9. Private DB/Redis/buckets; least-privilege IAM; WAF/CDN in front.
10. Budget alerts + hard caps on cloud/LLM/SMS.
11. Backups with a tested restore.
12. Central error handler (generic client message + log with correlation ID).
13. Structured security logs + 5 alerts (login spikes, 5xx spike, new admin, cost spike, WAF spike).
14. `security.txt` + incident runbook (1 page).
Everything else is incremental; do these before exotic controls.

## 5. Before/after patterns (small is better)
```js
// ❌ Overcoded: factory + strategy + abstract class for one provider
class ProviderFactory { static create(t){ return new (registry[t])(new Config(new EnvLoader())) } }
// ✅ One function until a 2nd provider actually exists
async function sendEmail(to, subject, html){ return resend.emails.send({from: FROM, to, subject, html}) }

// ❌ Custom validation framework, 200 lines
// ✅ zod schema at the boundary
const Body = z.object({ email: z.string().email().max(254), qty: z.number().int().min(1).max(10) }).strict();

// ❌ Hand-rolled rate limiter with in-memory Map (breaks on 2 instances, memory leak)
// ✅ express-rate-limit + Redis store (config, not code)

// ❌ Wrapper try/catch swallowing everything
try { await doThing() } catch(e){ console.log(e) }
// ✅ let it throw to the central error handler; catch only where you can recover or translate
```

## 6. AI-generated code discipline (LLMs overcode & mis-secure — review it harder)
Common failure modes in AI-written code: extra layers/abstractions nobody asked for · duplicated helpers · speculative options · verbose comments · unused imports/params · hallucinated or typosquat-prone packages (**verify every dependency exists, is maintained, and is the intended one**) · insecure defaults (CORS `*`, RLS off, `DEBUG=True`, `verify=False`, broad IAM) · secrets placed in client or example code · missing authz (works for happy path only) · string-built SQL · trusting client values · no timeouts/limits · tests that assert nothing.
Review rules: read every line you ship; delete what you didn't ask for; run SAST/SCA/secret scan; test authz and abuse cases manually; prefer small, reviewable diffs; never paste secrets into prompts; pin and review any suggested dependency.
When *Claude* writes code under this skill: deliver the smallest complete working implementation, no scaffolding for hypothetical needs, no extra files unless required, short comments for non-obvious *why*, security non-negotiables included, state assumptions and residual risks in 1–3 lines.

## 7. Complexity budget (set explicit limits)
- Deps: justify each new one (maintenance, downloads, last release, license, install scripts, size). Target: every dependency removable within a day.
- Services: ≤ what the team can operate at 3 AM. 2-person team → 1 app + 1 DB + 1 cache/queue + CDN.
- Config: ≤ ~15 env vars for typical app; all validated at boot.
- Function ≤ ~40–50 lines; file ≤ ~300–400 lines (guideline, not law); nesting ≤ 3 levels.
- New abstraction needs: 3 real call sites **or** a security reason (e.g., central authz/validation/rate-limit layer — these *should* be centralized).
- Tech-debt/delete day each sprint.

## 8. Review checklist (OVERCODING)
- [ ] Every new file/function/dependency/flag/endpoint is justified by a current requirement
- [ ] No reinvention of auth/crypto/validation/rate-limit/queue/date/money
- [ ] No unused code, imports, deps, routes, flags, commented-out blocks
- [ ] No abstraction with <3 uses (except central security layers)
- [ ] Boundaries validated once; internals trusted; errors handled where actionable
- [ ] Diff is minimal and focused; formatting-only changes separate
- [ ] Simplest architecture that meets SLO/cost/security; scale plan is a ladder, not a pre-build
