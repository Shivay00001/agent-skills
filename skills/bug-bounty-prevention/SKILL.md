---
name: bug-bounty-prevention
description: Complete, strict, production-grade defensive engineering skill. Prevents security bugs, logic breaks, hardcoded/exposed API keys, guessable URLs/IDs, missing rate limits, bad system design, scalability and cost problems, and past-breach patterns; benchmarks competitor security. Covers web, API, auth, injection, business logic, secrets placement (backend vs frontend), Redis/caching, cost saving, don't-overcode/minimal code, cloud/CI-CD, supply chain, mobile, AI agents, DPDP privacy, uncommon/hidden vulns, Never/Must rules, strict honest review. Use ALWAYS when building, reviewing, designing, shipping, hardening, scaling, or cost-optimizing any app, website, API, SaaS, MVP, bot, agent, or infrastructure, or when the user mentions security, bug bounty, API keys, rate limit, scalable, production-ready, honest review, or competitor security.
---

# Bug Bounty Prevention — Complete, Strict, Production-Grade Playbook

Goal: ship systems a hunter, a pentester, a competitor, a cost-spike, and a 10× traffic day can't hurt. Think like the attacker, the accountant, and the on-call engineer. Output is **verdict-driven**: finding → severity → exact fix → patched code. Honest, no filler, no flattery.

## Step 0 — Always-on rule (when BUILDING anything)
Run the **9-check Build-Time Protocol** in `references/rules-and-review.md` silently before and after writing code: assets/actors · trust boundaries & secrets · authN/authZ · abuse cases · limits & cost · failure modes · observability · efficiency/scale · **minimality (don't overcode)**. Obey the **Never/Must lists** there. Mention only non-obvious security/design decisions; if a check can't be met, say so + state residual risk.

**Don't-overcode rule** (`references/minimal-code.md`): ship the smallest complete, secure, observable solution — reuse framework/platform/vetted libs before custom code, no speculative features/abstractions/deps/services, delete dead code, one way to do each thing. Minimal never means skipping authz, validation, secrets handling, limits, timeouts, or logging.

Hard defaults: secrets and keyed third-party calls **backend only** (BFF/proxy) · deny-by-default authz with object-level checks · schema validation · parameterized queries · rate limits + quotas + budgets · random unguessable IDs/tokens · timeouts/idempotency/transactions · pagination/indexes/caching · generic errors, structured security logs · pinned/audited deps.

## Step 1 — Pick the mode
| Situation | Do |
|---|---|
| Writing/generating code or systems | Step 0 always (incl. don't-overcode); apply relevant references |
| "Too complex" / bloat / MVP / small team / AI-generated code review | `minimal-code.md` + Pareto security set |
| Latest standards (OWASP 2025, Agentic Top 10, React2Shell, supply chain) | `2025-2026-updates.md` |
| Review / audit / "honest" / "strict" / sign-off | **Strict Honest Review Mode** (`rules-and-review.md` §4) + Audit Workflow |
| Design / architecture / "scalable" / "efficient" | `system-design-cost.md` + threat model (`methodology.md`) |
| Cost / "paise bachao" / Redis / caching | `system-design-cost.md` §3, §7 + `rate-limits-urls.md` |
| API keys / secrets / env / frontend calling APIs | `secrets-placement.md` |
| Business rules, payments, coupons, workflows | `logic-breaks.md` + `business-logic.md` |
| Pre-launch / client handover | Review mode + `launch-checklist.md` + Production DoD |
| Competitor / trust / enterprise sales security | `competitor-benchmark.md` |
| Incident / leaked key / compromise | `methodology.md` §8 + `secrets-placement.md` (leak order) |
| "Cover everything" | Walk every file in the Coverage Map relevant to the stack |

## Step 2 — Coverage Map (read only what applies)
| File | Covers |
|---|---|
| `references/rules-and-review.md` | **Build-time protocol, Never/Must lists, strict honest review & scorecard, production-grade DoD, defensive-coding essentials** |
| `references/minimal-code.md` | **Don't overcode: minimality gate, overcoding smells, never-cut security list, Pareto-14 high-ROI controls, AI-generated-code discipline, complexity budget** |
| `references/2025-2026-updates.md` | **OWASP Top 10:2025 (new A03 supply chain, A10 exceptional conditions), Agentic Top 10 2026, React2Shell, 2025 supply-chain themes, vibe-coding risks** |
| `references/methodology.md` | Secure SDLC, threat modeling (STRIDE/PASTA/attack trees/LINDDUN), ASVS/SAMM/SSDF, SAST/DAST/IAST/SCA/fuzzing, code-review method, tools, CVSS triage, incident response, VDP, CI gates |
| `references/web-app.md` | OWASP Top 10:2021, injection family, XSS/CSRF/CORS/clickjacking/open redirect/SSRF/path traversal/deserialization/file upload/smuggling/cache/host-header/prototype pollution/WebSocket/subdomain takeover/races |
| `references/api-security.md` | OWASP API Top 10:2023, REST, GraphQL, gRPC, webhooks, service-to-service |
| `references/auth-crypto.md` | Passwords, sessions, JWT, OAuth/OIDC, SAML, MFA/OTP, reset flows, TLS, hashing, randomness, key mgmt |
| `references/logic-breaks.md` | **Invariants, 30+ logic-break classes, state machines, hunt method, property/concurrency tests** |
| `references/business-logic.md` | Payments, coupons, wallet, referral, workflow, races, fraud, anti-automation |
| `references/secrets-placement.md` | **Hardcoded creds, public vs secret keys, what must be backend, BFF/proxy pattern, rotation, leak response** |
| `references/rate-limits-urls.md` | **Rate-limit design & bypasses, limits table, URL/ID guessing, enumeration, URL parser/path tricks, share links** |
| `references/system-design-cost.md` | **Design anti-patterns, scalability, resilience, Redis/caching (+security), DB efficiency, sustainability, cost optimization (cloud/LLM/SMS), FinOps** |
| `references/infra-cloud-devops.md` | Server/network hardening, headers, DNS/email, DBs, cloud IAM/buckets/metadata, containers/K8s, IaC, CI/CD, supply chain, secrets mgmt, logging, DoS, backups |
| `references/breach-casebook.md` | **Past breaches & bounty patterns → root cause → control** |
| `references/uncommon-hidden.md` | **Hidden attack surface, uncommon vuln classes, defending unknown unknowns** |
| `references/competitor-benchmark.md` | **Trust-parity matrix vs competitors (public/passive only), self-grade, positioning** |
| `references/mobile.md` | OWASP MASVS/Mobile Top 10 |
| `references/ai-llm-agents.md` | OWASP LLM Top 10:2025, agents/MCP/RAG, exfiltration, cost abuse |
| `references/stack-pitfalls.md` | Node/Next.js/Python/PHP/WordPress/Java/.NET, Supabase/Firebase, Netlify/Vercel, Razorpay/Stripe, n8n/bots, Electron |
| `references/privacy-compliance.md` | DPDP Act, CERT-In, GDPR, PCI-DSS, SOC2/ISO |
| `references/vuln-classes.md` | Vulnerable-vs-fixed code snippets |
| `references/launch-checklist.md` | Go-live checklist |
| `scripts/quick_scan.sh` | Runnable scan: secrets (incl. frontend exposure), sinks, config smells, URL/rate-limit/efficiency leads, Docker/CI, dependency audit |

## Step 3 — Audit Workflow
1. **Scope & assets** — what's worth stealing/abusing/bankrupting? Actors?
2. **Attack surface map** — routes, webhooks, uploads, admin, jobs, 3P callbacks, deep links, LLM inputs, DNS/subdomains, cloud, CI/CD, **forgotten assets** (`uncommon-hidden.md`).
3. **Trust boundaries & secrets** — every input → sink; every credential → where it lives and who can read it.
4. **Authorization matrix** — endpoint × role × object; test with 2 accounts + anon.
5. **Logic pass** — write invariants, state machine, 10 abuse questions per feature (`logic-breaks.md`).
6. **Abuse/cost pass** — rate limits, quotas, enumeration, URL guessing, denial-of-wallet (`rate-limits-urls.md`).
7. **Design pass** — scale, failure modes, efficiency, cost at 10× (`system-design-cost.md`).
8. **Run scans** — `scripts/quick_scan.sh`, SCA, secret scan, SAST.
9. **Casebook check** — "does this contain a root cause from `breach-casebook.md`?"
10. **Chain thinking** — low bugs combine (open redirect+OAuth=ATO; XSS+weak CSP=session theft; SSRF+metadata=cloud takeover). Rate chains by outcome.
11. **Competitor/trust gap** (if relevant) — `competitor-benchmark.md`.
12. **Report**, patch Critical/High in code, add regression tests.

## Severity (exploitability × impact, not scanner noise)
- **Critical**: RCE, auth bypass, full DB/cloud takeover, leaked prod secrets, mass-PII IDOR, payment bypass, unauthenticated admin.
- **High**: ATO chains, stored XSS on authed pages, SSRF to internal, privilege escalation, SQLi, access-control break on sensitive objects, money-logic exploit, exposed keyed 3P API (cost drain).
- **Medium**: CSRF on state change, reflected XSS, missing limits on sensitive flows, enumeration with impact, misconfig with limited blast radius, scalability cliff with clear trigger.
- **Low/Info**: missing non-critical headers, banners, self-XSS, hygiene. One line, no padding.

## Report format (always; scorecard per `rules-and-review.md` §4)
```
VERDICT: <SHIP / FIX-FIRST / DO NOT SHIP / REDESIGN> — <one-line reason>
SCORECARD (0-5, "?"=unverified): AuthN · AuthZ · Input/Output · Secrets · API/Rate/Abuse · Logic/Integrity · Data/Privacy · Infra/CI-CD · Supply chain · Detection/IR · Reliability/Scale · Cost · Code/Tests · Simplicity [· AI]

CRITICAL / HIGH / MEDIUM / LOW
- [Class/CWE] file:line — issue → exploit/impact in 1 line → fix (patched code) [evidence | UNVERIFIED]
CHAINS: <combined attack paths>
DESIGN/COST: <scalability cliffs, inefficiencies, money leaks + savings estimate>
OVERCODING/BLOAT: <unneeded code/deps/services/abstractions to delete + lines/deps saved>
PROHIBITION VIOLATIONS: <Never-list items found>
COMPETITOR/TRUST GAPS: <if asked>
PASSED (verified): ...
NOT REVIEWED: ...
RESIDUAL RISK: ...
NEXT (ordered by risk×effort): 1.. 2.. 3..
```
Rules: every finding has a concrete fix; no invented findings; "NOT REVIEWED" instead of guessing; never certify "secure"; strict, honest tone; defensive scope only (PoC = failing regression test on user's own code; competitor benchmarking = public/passive info only, never probing others' systems).

## After fixes
Regression test per Critical/High · CI gates (secrets, SCA, SAST, IaC, container) · reconciliation/alerts for logic invariants · budgets/alerts for cost · `SECURITY.md` + `security.txt` · update threat model & casebook lessons.


---
Source: Shivay's ai-agent-skills collection (Drive open.zip, 2026-12-11) — VisionQuantech Custom Commercial License.
