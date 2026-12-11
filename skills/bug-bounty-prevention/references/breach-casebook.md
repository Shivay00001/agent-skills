# Breach & Bounty Casebook — Learn from What Already Got Others Hacked

Use: (1) when reviewing, ask "does my system contain this root cause?"; (2) when designing, add the control up front. Facts are summarized from public reporting; **verify specifics (dates, counts, CVE IDs) before quoting externally.**

## A. Major incidents → root cause → control
| Incident | Root cause | Control to build in |
|---|---|---|
| **Equifax 2017** | Unpatched Apache Struts (CVE-2017-5638); expired cert on traffic-inspection tool; flat network | asset inventory + patch SLA (Critical ≤72h), SCA/SBOM, segmentation, cert-expiry alerts, egress monitoring |
| **Capital One 2019** | SSRF via misconfigured WAF → cloud metadata creds → over-privileged role → S3 data | SSRF controls, IMDSv2/hop-limit 1, least-privilege IAM, bucket access logging, anomaly alerts |
| **Log4Shell 2021** | Log message lookups (JNDI) = RCE from any logged string | SBOM to find deps fast, never assume logs are inert, egress filtering, WAF virtual patch, rapid patch process |
| **Heartbleed 2014 / Cloudbleed 2017** | Memory over-read in TLS lib / HTML parser leaking other users' data | dependency inventory, rotate keys/secrets post-disclosure, no sensitive data in shared memory paths where avoidable, no-store caching |
| **Target 2013** | Third-party HVAC vendor credentials → flat network → POS | vendor access isolation, MFA, segmentation, monitoring of vendor accounts |
| **Uber 2016** | AWS keys in (private) GitHub repo; dev account without MFA; breach concealed | no creds in repos, MFA, IAM scoping, disclosure process |
| **Uber 2022** | Contractor creds bought + MFA push fatigue; **hardcoded admin creds in a script on internal share** → PAM takeover | phishing-resistant MFA/number-matching, no creds in scripts, vault, session anomaly detection |
| **Toyota T-Connect 2022** | Access key hardcoded in public GitHub repo for years | secret scanning, key rotation, repo audits incl. contractors/subsidiaries |
| **Microsoft AI SAS-token exposure 2023** | Overly broad, long-lived SAS URL published in repo exposing huge storage | scoped, short-lived signed URLs; inventory/monitor tokens |
| **Optus 2022** | Unauthenticated API endpoint + enumerable customer IDs | authN on all endpoints (incl. old/test), non-sequential IDs, API inventory, enumeration alerts |
| **USPS Informed Visibility 2018** | Authenticated users could query others' data; wildcard search | object-level authz, no wildcard search across tenants, field-level limits |
| **Twitter 2022 lookup flaw** | API let attackers resolve email/phone → account; later mass-scraped | no enumeration oracles, rate limits, abuse monitoring, privacy-preserving lookup |
| **Facebook 2021 (533M scrape)** | Contact-import feature abused at scale | limit & monitor bulk lookup features, anti-scraping, per-account quotas |
| **Facebook 2018 token theft** | "View As" bug leaked access tokens | token scoping/binding, short TTL, revoke on anomaly |
| **Facebook 2019 plaintext passwords in logs** | Passwords logged internally | never log secrets, log scrubbing, secret-detection in logging pipeline |
| **Parler 2021** | Sequential IDs + weak API access controls enabled mass scraping | random IDs, authN/authZ, rate limits, delete really deletes |
| **Venmo public-by-default scrape** | Privacy default = public | secure/private by default, minimize data exposure in APIs |
| **T-Mobile 2023 API abuse** | API abused to pull ~37M customer records, noticed late | API gateway monitoring, volume anomaly detection, per-key quotas |
| **LinkedIn 2012 / Adobe 2013** | Unsalted SHA-1; 3DES-ECB with hints | argon2id/bcrypt, never reversible/ECB, no password hints |
| **British Airways 2018 (Magecart)** | Malicious JS injected on payment page | CSP, SRI, minimize third-party JS, hosted payment fields, script monitoring (PCI v4 6.4.3/11.6.1) |
| **Colonial Pipeline 2021 / Change Healthcare 2024** | Legacy VPN / Citrix portal without MFA; stolen password | MFA on every remote access path, kill dormant accounts, exposure scanning |
| **Snowflake customer thefts 2024** | Infostealer-stolen creds; no MFA; no network allow-list; old creds never rotated | enforce MFA, network policies, rotate creds, infostealer monitoring, least-priv service users |
| **MOVEit 2023 (CVE-2023-34362)** | SQL injection → web shell → mass exfil | parameterized queries still matter; patch fast; file-transfer systems isolated; exfil detection |
| **SolarWinds 2020** | Build system compromised; trojanized signed update | isolated/hardened build, SLSA provenance, reproducible builds, update verification, network egress control |
| **Codecov 2021** | Tampered bash uploader script exfiltrated CI env vars | don't `curl | bash` unpinned; verify checksums; short-lived CI secrets; secret rotation |
| **tj-actions/changed-files 2025** | Compromised GitHub Action printed secrets to logs | pin Actions to commit SHA, least-priv `permissions`, OIDC instead of long-lived secrets |
| **XZ Utils backdoor 2024** | Long-con maintainer takeover; malicious build-time code | minimize/understand critical deps, provenance, reproducible builds, distro-level checks, don't auto-adopt brand-new releases |
| **npm maintainer phishing + self-spreading worm (Sept 2025)** | Phished maintainer tokens → malicious versions; worm stole more tokens | phishing-resistant 2FA, trusted publishing, `--ignore-scripts`, version cooldown (≥14d), lockfile integrity, token scoping |
| **Salesloft Drift OAuth tokens (2025)** | Stolen third-party OAuth tokens used against many customers' CRMs | inventory 3P integrations, minimal scopes, short-lived tokens, IP restrictions, revoke/rotate on vendor incident, alerting on bulk exports |
| **Okta support-case HAR files 2023** | Session tokens inside uploaded HAR files reused | sanitize HAR/logs before sharing, short sessions, token binding, IP/device checks |
| **Cloudflare 2023 (post-Okta)** | Creds not rotated after upstream breach, reused by attacker | rotate everything after any provider breach; inventory service-account creds |
| **LastPass 2022** | Dev environment/DevOps engineer compromise → source + vault backups | segment dev from prod/backups, harden DevOps workstations, strong KDF iterations, limit backup access |
| **Next.js middleware auth bypass (CVE-2025-29927)** | Internal header let attacker skip middleware auth | auth in handlers too, strip internal headers at edge, patch frameworks fast |
| **React2Shell 2025 (CVE-2025-55182)** | Unsafe deserialization in RSC server-function endpoint → unauthenticated RCE; exploited in the wild (CISA KEV) | patch within hours, rebuild/redeploy, WAF virtual patch, rotate env secrets, non-root + egress-restricted containers |
| **CrowdStrike outage 2024** (not an attack) | Faulty content update deployed everywhere at once | staged/canary rollouts, validation, kill switch, rollback plan |

## B. Bug-bounty greatest hits (what actually earns payouts) → prevention
| Pattern | Prevention (see files) |
|---|---|
| IDOR/BOLA on invoices, orders, messages, files, exports | owner-scoped queries, authz tests (`web-app.md`, `api-security.md`) |
| Hardcoded keys in JS bundles/APKs/GitHub | `secrets-placement.md`, scan `dist/`, APK, history |
| Account takeover via reset-link poisoning / weak OTP / OAuth redirect / pre-account hijack | `auth-crypto.md`, fixed base URL, OTP limits |
| SSRF in webhook/URL fetch/PDF/image proxy → cloud creds | SSRF controls + IMDSv2 |
| Stored XSS in markdown/profile/support tools/admin panels (blind XSS) | sanitize + CSP; treat admin UIs as high-value |
| Mass assignment → `role=admin`, `isVerified=true`, `balance` | DTO allow-lists |
| Race conditions (coupon, gift card, withdraw, invite, vote) | `logic-breaks.md` |
| Open S3/GCS/Firebase/Supabase RLS-off/Elasticsearch/Mongo/Redis | `infra-cloud-devops.md`, `stack-pitfalls.md` |
| Subdomain takeover | DNS hygiene |
| Rate-limit missing on OTP/login/SMS → ATO, SMS pumping | `rate-limits-urls.md` |
| GraphQL introspection + missing field authz + alias brute force | `api-security.md` |
| JWT `none`/weak secret/alg confusion; unsigned role claims | `auth-crypto.md` |
| Info disclosure: `.git`, `.env`, backups, swagger, debug, source maps, verbose errors | block + CI path test |
| Business-logic: negative qty, price tamper, step skipping, trial reset | `business-logic.md`, `logic-breaks.md` |
| Dependency confusion / vulnerable components / CI secret leakage | `infra-cloud-devops.md` |
| CORS misconfig (reflect origin + credentials), CSRF on sensitive actions, clickjacking | `web-app.md` |
| Prompt injection → data exfiltration/tool misuse in AI features | `ai-llm-agents.md` |
| Cache poisoning/deception, request smuggling, host-header attacks | `web-app.md`, `uncommon-hidden.md` |
| Email security: SPF/DMARC missing (spoofing), email header injection | `infra-cloud-devops.md` |

## C. Root-cause statistics to remember (qualitative)
Most breaches come from: **(1) stolen/weak/reused credentials w/o MFA, (2) unpatched known vulns, (3) misconfiguration/exposed services/buckets, (4) broken access control/APIs, (5) third-party/supply-chain trust, (6) secrets in code/CI, (7) social engineering/helpdesk, (8) slow detection**. Fix those 8 first; they outrank exotic bugs.

## D. Lessons applied to every build
Assume credentials will leak → MFA + short lifetimes + scoping. Assume a dependency will be compromised → pin, minimize, monitor, cooldown. Assume an endpoint will be enumerated → random IDs + authz + rate limits. Assume an attacker is already inside → segmentation, least privilege, audit logs, canaries. Assume you'll be breached → detection + response runbook + tested backups + notification plan.
