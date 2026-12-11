# Matching & Beating Competitors' Security (Trust Parity)

Customers (esp. B2B, fintech, edtech, health) choose partly on security posture. Goal: **match table-stakes, exceed on differentiators, and be able to prove it.**

## Legal/ethical boundary (strict)
Benchmark competitors using **public, passive information only**: their website/docs/trust center/status page/pricing/changelog/security page/SOC2 badge, public tools that analyze headers/TLS/DNS (securityheaders.com, SSL Labs, Mozilla Observatory, DMARC checkers), job posts, public bug-bounty scopes, public disclosures/CVEs. **Never** scan, probe, fuzz, log into, or exploit a competitor's systems or apps without written authorization — that's illegal (IT Act §43/66, CFAA) regardless of intent. Test **your own** systems against the same bar.

## Benchmark process
1. Pick 3–5 competitors/market leaders (local + global; e.g., for SaaS/EdTech/fintech/AI agents).
2. Fill the matrix below from public signals. Mark ✅ yes / ⚠️ partial / ❌ none / ❓ unknown.
3. Grade yourself honestly with evidence (link/screenshot/test result), not intention.
4. Gap list → prioritize by (customer-visible × deal-blocking × effort). Table-stakes first.
5. Publish what you can (Trust page) — proof beats claims. Re-run quarterly.

## Security feature parity matrix
| Area | Table stakes | Differentiator |
|---|---|---|
| Transport | HTTPS, TLS1.2+, HSTS, A/A+ on SSL Labs | HSTS preload, TLS1.3 only, CAA, CT monitoring |
| Headers | CSP, nosniff, frame-ancestors, referrer-policy | A+ Observatory, strict nonce-CSP, COOP/CORP, Trusted Types |
| Email auth | SPF + DKIM + DMARC (≥quarantine) | DMARC reject, MTA-STS, BIMI |
| Authentication | strong passwords, breached check, rate limit, email verify | **MFA (TOTP/WebAuthn/passkeys)**, SSO (Google/Microsoft), SAML/OIDC SSO for enterprise, SCIM provisioning, device/session management |
| Authorization | RBAC, tenant isolation | fine-grained roles/ABAC, audit of permission changes, custom roles |
| Data protection | encryption at rest/in transit, backups | field-level encryption, BYOK/CMK, data residency (India region), retention controls, export/delete self-serve |
| Audit & visibility | basic logs | **customer-facing audit logs**, log export/SIEM/webhooks, login history, anomaly alerts |
| Admin controls | invite/remove users | IP allow-listing, session timeout policy, enforce-MFA toggle, domain verification |
| API | API keys, rate limits | scoped keys, key rotation UI, OAuth, webhook signing, public changelog/versioning, sandbox |
| Compliance | privacy policy, ToS, DPDP-ready, DPA available | **SOC 2 Type II, ISO 27001**, PCI (if payments), HIPAA/GDPR attestations, annual pentest summary |
| Vulnerability mgmt | patching, dependency scanning | public **VDP/bug bounty**, `security.txt`, published remediation SLAs, CVE/advisory page, SBOM on request |
| Reliability | status page, backups | public SLA/SLO, uptime history, RPO/RTO published, DR tests, multi-AZ |
| Incident response | internal plan | breach-notification commitments (72h/DPDP), post-incident reports, security contact 24×7 |
| Privacy | cookie consent, privacy policy | sub-processor list, data-flow diagram, DPIA, no training on customer data (AI) guarantee, children's data safeguards |
| AI features (if any) | basic prompt safety | published AI security/safety practices, opt-out of training, tenant-isolated retrieval, audit of tool actions |
| Supply chain | lockfiles, SCA | signed releases, provenance, SLSA level, reproducible builds |
| Trust UX | security page | **Trust Center** (Vanta/Drata/SafeBase-style or self-built page) with docs under NDA, questionnaire answers (CAIQ/SIG-lite) pre-filled |

## Quick self-grade (do on YOUR domain; takes 15 min)
- SSL Labs ≥ A; securityheaders.com ≥ A; Observatory ≥ B+; DMARC policy not `none`; `/.well-known/security.txt` present; no `.git/.env` reachable; MFA offered; cookies flags set; rate-limit 429 observed on login; dependency audit clean of High; secret scan clean; public status page; privacy/DPDP page with grievance officer; DPA template ready.

## Positioning for an SMB/startup (cost-aware)
- Cheap high-impact wins first: MFA + SSO, headers A+, DMARC reject, security.txt, trust page, audit logs, backup/restore proof, pentest by a reputable freelancer/firm with summary letter, written policies (use templates), vendor DPAs, incident runbook.
- Compliance staging: policies + controls now → SOC 2 Type I → Type II (6–12 mo observation) → ISO 27001 when enterprise/government demand it. Use automation platforms only when audit is imminent (cost).
- For Indian SMB/gov/edu buyers: DPDP readiness statement, data localization stance, CERT-In incident contact, Aadhaar-handling policy, VAPT report from CERT-In empanelled auditor when required by tender.
- Differentiate honestly: "no customer data used for AI training", "per-tenant isolation", "audit logs included in all plans", "India-hosted option". Never overclaim ("military-grade", "unhackable", "100% secure") — it's a legal and reputational liability.

## Deliverable template
```
BENCHMARK: <product> vs <competitors>
Table-stakes gaps (fix before launch): ...
Parity achieved: ...
Differentiators we can credibly claim (with evidence): ...
Claims to remove/soften (can't prove): ...
90-day plan: <top 5 actions with owner/effort>
```
