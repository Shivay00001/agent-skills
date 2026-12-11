# Methodology — How to Prevent Systematically

## Contents
1 Secure SDLC · 2 Threat modeling · 3 Standards · 4 Testing techniques · 5 Code-review method · 6 Tooling · 7 Triage/CVSS · 8 Incident response · 9 VDP · 10 Regression & CI gates

## 1. Secure SDLC (shift-left)
- **Requirements**: define security/abuse cases ("as attacker I want to…"), data classification, compliance needs.
- **Design**: threat model, trust boundaries, auth model, least privilege, secure-by-default config, fail closed.
- **Build**: secure coding standard, linters, pre-commit secret scan, typed validation, safe-by-construction libraries.
- **Test**: SAST + SCA + secrets + DAST + authz tests + fuzz + manual pentest on critical flows.
- **Release**: signed builds, protected branches, required reviews, no secrets in artifacts, change log.
- **Operate**: monitoring, alerting, patch SLAs (Critical 24-72h, High 7d, Medium 30d), backups, incident runbook.
- **Retire**: revoke keys, delete data, remove DNS (subdomain takeover), decommission shadow APIs.

## 2. Threat Modeling
- **Method**: (1) draw DFD: actors, processes, data stores, flows, trust boundaries; (2) enumerate threats per element; (3) rate; (4) mitigate/accept/transfer/avoid; (5) verify with tests.
- **STRIDE** per element: Spoofing (authn) · Tampering (integrity) · Repudiation (logging/non-repudiation) · Information disclosure (confidentiality) · Denial of service (availability) · Elevation of privilege (authz).
- **PASTA** (risk-centric, 7 stages): objectives → technical scope → decomposition → threat analysis → vulnerability analysis → attack modeling → risk/impact.
- **Attack trees**: root = attacker goal ("read other user's data"); branches = ways; leaves = concrete steps; mark cheapest path, defend it first.
- **LINDDUN** for privacy threats (linkability, identifiability, non-repudiation, detectability, disclosure, unawareness, non-compliance).
- **Abuse/misuse cases**: for every feature write the evil twin ("export" → bulk scrape; "invite" → spam; "refund" → fraud).
- Rate with **DREAD** (damage, reproducibility, exploitability, affected users, discoverability) or CVSS/EPSS-based.
- Re-model on: new integration, new data type, new trust boundary, auth change, post-incident.

## 3. Standards & Frameworks (use as checklists)
- **OWASP Top 10:2021**, **API Top 10:2023**, **LLM Top 10:2025**, **Mobile Top 10 / MASVS**, **ASVS 4.0.3/5.0** (L1 baseline all apps; L2 apps with sensitive data/payments; L3 high-assurance), **Proactive Controls**, **Cheat Sheet Series**.
- **CWE Top 25**, **SANS/MITRE**, **MITRE ATT&CK** (detection mapping), **CAPEC** (attack patterns).
- **NIST SSDF (SP 800-218)**, **OWASP SAMM** (maturity), **BSIMM**, **NIST CSF**, **CIS Benchmarks** (OS/cloud/K8s hardening), **SLSA** (supply-chain levels), **OpenSSF Scorecard**.
- **ISO 27001 / SOC 2 / PCI-DSS / DPDP / GDPR** for compliance.

## 4. Testing Techniques
| Technique | What it finds | When |
|---|---|---|
| Manual code review | logic/authz flaws scanners miss | every PR on auth/payment/upload |
| SAST (semgrep, CodeQL, Bandit, ESLint-security, SonarQube) | injection, unsafe sinks, secrets | every commit/CI |
| SCA (npm audit, pip-audit, osv-scanner, Dependabot, Snyk, Trivy) | vulnerable deps, licenses | every commit + daily |
| Secret scanning (gitleaks, trufflehog, GitHub secret scanning) | keys in code/history | pre-commit + CI + history |
| DAST (OWASP ZAP, Burp, Nuclei on **own** assets) | runtime misconfig, XSS, headers | staging nightly |
| IAST/RASP | runtime tainted flows | staging/prod optional |
| Fuzzing (AFL++, libFuzzer, Jazzer, Atheris, schemathesis/RESTler for APIs) | parser crashes, API edge cases | parsers, file handlers, APIs |
| Authz testing (two-account matrix, Autorize-style) | IDOR/BOLA/BFLA | every release |
| IaC scanning (checkov, tfsec, kics) | cloud misconfig | CI |
| Container scan (trivy, grype) + Dockerfile lint (hadolint) | vulnerable images | CI |
| Pentest (internal/external, grey-box) | chained issues | pre-launch + yearly |
| Red/purple team | detection & response gaps | mature orgs |
| Threat-model review | design flaws | design phase |
| Chaos/DoS testing | resilience, rate limits | staging |
| Bug bounty / VDP | long-tail issues | post-launch |

## 5. Code-Review Method (30-min pass)
1. Entry points → list routes + middleware chain; any route without auth/authz?
2. Grep sinks: SQL, exec, file paths, HTTP clients, deserializers, template render, redirects, `innerHTML`, crypto calls, `Math.random`, `eval`.
3. For each sink walk backward to source: is it attacker-controlled, validated, encoded?
4. Authz: every DB read/write has owner/tenant condition? Admin functions check role server-side?
5. Secrets/config: env usage, defaults, debug flags, CORS, cookie flags.
6. State changes: CSRF protection, idempotency, race safety, transaction boundaries.
7. Error paths: do they leak, fail open, skip checks?
8. Dependencies: lockfile, outdated/abandoned, install scripts.
9. Third-party callbacks: signature verification, replay protection.
10. Logging: security events logged; secrets/PII not.

## 6. Tooling Cheat List
semgrep · CodeQL · Bandit · gosec · brakeman · njsscan · gitleaks · trufflehog · osv-scanner · npm audit · pip-audit · Trivy · Grype · Syft (SBOM) · Checkov · tfsec · kube-bench · kube-linter · hadolint · ZAP · Burp · Nuclei · testssl.sh · ssllabs · securityheaders.com · Mozilla Observatory · MobSF (mobile) · Frida/objection (own app testing) · schemathesis · garak/promptfoo (LLM red-teaming).

## 7. Triage & CVSS
- Score with CVSS v3.1/4.0 + context: exposure (internet?), auth needed, data sensitivity, exploit maturity (EPSS/KEV).
- Fix order: known-exploited (CISA KEV) > internet-facing Critical > auth bypass/data exposure > rest.
- Duplicate/chained issues: fix root cause, not each symptom (e.g., central authz layer).

## 8. Incident Response (leaked key / breach)
1. **Contain**: revoke/rotate leaked secret immediately (deleting from git ≠ safe; assume compromised). Disable affected accounts/tokens, block IPs, isolate hosts.
2. **Assess**: logs for use of key/account; scope of data accessed; timeline.
3. **Eradicate**: patch root cause, remove persistence/backdoors, rotate adjacent secrets, force logout/password reset if needed.
4. **Recover**: restore from clean backup, monitor closely.
5. **Notify**: legal/regulator/users per law (DPDP: Data Protection Board + affected persons; GDPR: 72h to authority; CERT-In: report cyber incidents within 6 hours for covered entities).
6. **Learn**: blameless postmortem, add detection + regression test + checklist item.
- Prepare ahead: runbook, contact list, log retention ≥ 180 days (CERT-In expects 180d for covered entities), tested backups, key-rotation procedure.

## 9. VDP / Responsible Disclosure
- Publish `SECURITY.md` + `/.well-known/security.txt` (Contact, Expires, Policy, Preferred-Languages).
- Safe-harbor language, scope, out-of-scope list, response SLA (ack 72h, triage 7d), no-legal-threat promise.
- Private channel (email/PGP, HackerOne/Bugcrowd/Intigriti, GitHub private advisories).
- Credit researchers; publish advisories/CVE when applicable.

## 10. Regression & CI Gates
- Every fixed vuln → automated test (e.g., "user B GET /invoices/A-id → 404").
- CI must fail on: new secret, High/Critical SCA finding, semgrep high rule, IaC critical misconfig, container Critical CVE.
- Branch protection: required review, signed commits optional, no force-push to main, CODEOWNERS on auth/payment/infra paths.
- Dependabot/Renovate with auto-merge for patch-level only after tests.
