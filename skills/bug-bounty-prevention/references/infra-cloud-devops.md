# Infrastructure, Cloud, DevOps, Supply Chain, Monitoring

## Contents
1 Server/OS · 2 Network · 3 Web server & headers · 4 DNS/Email · 5 Databases/data stores · 6 Cloud · 7 Containers/K8s · 8 IaC · 9 CI/CD · 10 Supply chain · 11 Secrets mgmt · 12 Logging/monitoring · 13 DoS/availability · 14 Backups/DR

## 1. Server / OS
- Patch OS + packages (unattended security updates); minimal install; remove unused services/users; no root SSH; key-only SSH (no passwords), non-default users, fail2ban/rate-limit, MFA bastion/SSM instead of open 22.
- Run apps as non-root, dedicated user; read-only FS where possible; file perms 600/640 for secrets; `umask` sane; disable core dumps with secrets.
- Host firewall (ufw/nftables) default deny; AppArmor/SELinux/seccomp; auditd; CIS Benchmark.
- Don't store secrets in `.bash_history`, crontabs, process args (visible in `ps`), shell scripts.

## 2. Network
- Default deny security groups; expose only 80/443 (via LB/CDN); DB/Redis/Elastic/Mongo/queues/admin ports (3306, 5432, 6379, 27017, 9200, 11211, 2375, 5601, 8080 consoles) **never** public (frequent critical bounty: open Redis/Mongo/Elasticsearch/Docker API/Kibana/Jenkins/phpMyAdmin).
- Private subnets for data tier; bastion/VPN/zero-trust access; egress filtering; segmentation between envs/tenants; WAF + CDN (Cloudflare/CloudFront) with origin lock (origin only accepts CDN IPs/mTLS) so attackers can't bypass via origin IP.
- Disable unused protocols (Telnet, FTP, SMBv1, SNMP v1/v2 default communities); monitor port exposure (Shodan/own scans of own IPs).
- IPv6 parity with IPv4 rules.

## 3. Web Server & Security Headers
Nginx/Apache/Caddy: `server_tokens off`; disable directory listing; block dotfiles/backup/VCS paths; limit request size/timeouts; HTTP→HTTPS redirect; deny TRACE; set proper `client_max_body_size`; rate-limit zones.
Headers:
```
Strict-Transport-Security: max-age=31536000; includeSubDomains; preload
Content-Security-Policy: default-src 'self'; script-src 'self' 'nonce-…'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'; form-action 'self'; upgrade-insecure-requests
X-Content-Type-Options: nosniff
Referrer-Policy: strict-origin-when-cross-origin
Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=()
Cross-Origin-Opener-Policy: same-origin
Cross-Origin-Resource-Policy: same-origin
Cross-Origin-Embedder-Policy: require-corp   (only if needed/isolation)
Cache-Control: no-store   (authenticated/sensitive responses)
```
Netlify: `_headers` / `netlify.toml [[headers]]`; Vercel: `vercel.json headers`; Next.js: `headers()` in config. Test at securityheaders.com / Observatory.

## 4. DNS & Email
- Subdomain takeover: audit CNAME/A to deprovisioned S3/GitHub Pages/Heroku/Azure/Netlify/Shopify; remove stale records; verify domain ownership in SaaS.
- DNSSEC where feasible; registrar lock + MFA + registrar account hardening (domain hijack = total compromise); CAA records; monitor CT logs.
- Email: SPF (`-all`), DKIM (2048-bit), DMARC (`p=quarantine→reject`), MTA-STS, BIMI optional; separate sending domains; prevent spoofing of your brand; no open relays.
- Wildcard certs & wildcard DNS carefully; avoid exposing internal hostnames publicly.

## 5. Databases / Data Stores
- Never public; TLS on connections; strong unique creds; per-app least-privilege users (no `SUPERUSER`, no `FILE`, no `xp_cmdshell`); separate read/write roles; row-level security for multi-tenant.
- Redis: `requirepass`/ACL, bind private, disable `CONFIG/FLUSHALL/DEBUG`, protected-mode; Memcached no UDP/public; Mongo auth on; Elasticsearch/OpenSearch security on + no public; Kibana/Grafana auth; etcd/Consul ACLs; Kafka/RabbitMQ auth + TLS; Postgres `pg_hba.conf` tight.
- Encrypt at rest; encrypted backups; mask/pseudonymize prod data in non-prod; audit logging for sensitive tables; avoid SQL admin UIs on public internet (phpMyAdmin/Adminer/pgAdmin).

## 6. Cloud (AWS/GCP/Azure + generic)
- **IAM**: least privilege, no `*:*`, no long-lived root/user keys, MFA on root/admins, roles + short-lived creds (STS/Workload Identity/OIDC federation), permission boundaries/SCPs, review unused permissions (Access Analyzer), separate accounts/projects per env.
- **Storage**: S3/GCS/Azure Blob private by default, Block Public Access ON at account level, bucket policies reviewed, signed URLs for access, versioning + MFA delete for critical, server-side encryption, access logging; scan for public buckets; avoid listing.
- **Metadata service**: IMDSv2 required (hop-limit 1), block 169.254.169.254 from app containers when not needed; GCP/Azure metadata header requirements; prevents SSRF→credential theft.
- **Serverless**: per-function minimal role, validate event input (event injection), secrets from manager not env in plain, timeouts/concurrency limits (denial-of-wallet), no `/tmp` secret persistence.
- **Exposed keys**: scan repos/CI logs/Docker layers/mobile apps/client bundles for AWS/GCP/Firebase/Stripe/SendGrid/Twilio/GitHub/OpenAI keys; rotate immediately upon exposure; enable cloud-provider key leak alerts.
- **Logging**: CloudTrail/Cloud Audit/Activity Log on all regions, GuardDuty/SCC/Defender, alerts on root login, IAM changes, public bucket, new access keys.
- Cost/abuse alerts (crypto-mining via leaked keys), quotas.
- Firebase/Supabase: see `stack-pitfalls.md`.

## 7. Containers & Kubernetes
- Images: minimal/distroless base, pinned digest, no secrets in layers/ENV/ARG, scan (Trivy/Grype), non-root `USER`, read-only rootfs, drop all capabilities, `no-new-privileges`, no `--privileged`, no docker.sock mount, seccomp/AppArmor profiles, resource limits.
- Registry: private, signed (cosign), admission policy verifies signatures.
- Docker daemon API never exposed on TCP without mTLS (2375 = full host compromise).
- K8s: RBAC least privilege, no cluster-admin to apps, disable automounted SA tokens, NetworkPolicies default-deny, Pod Security Standards `restricted`, secrets via external manager/encrypted etcd, API server not public/private endpoint + authN, kubelet auth, admission controllers (OPA/Kyverno), no hostPath/hostNetwork/hostPID, separate namespaces, dashboard not exposed, audit logs, kube-bench, runtime detection (Falco).
- Helm/Compose: no default passwords, pinned versions, secrets via Docker/K8s secrets or vault.

## 8. IaC (Terraform/CloudFormation/Pulumi/Ansible)
- Scan (checkov/tfsec/kics); no secrets in state/tfvars in git; remote state encrypted + access controlled + locking; policy-as-code (OPA/Sentinel); peer review; drift detection; modules pinned; least-privileged deploy roles.

## 9. CI/CD Pipeline Security
- Protect main branch, required reviews, status checks; CODEOWNERS on workflows/infra.
- **GitHub Actions**: pin actions by commit SHA; least-privilege `permissions:` (`contents: read` default); avoid `pull_request_target` with checkout of untrusted code; never interpolate untrusted input (`${{ github.event.issue.title }}`, branch names, PR body) directly into `run:` (script injection) → pass via env and quote; restrict secrets to protected environments w/ approval; use OIDC to cloud instead of stored keys; ephemeral self-hosted runners (no persistent runners on public repos); don't print secrets (masking isn't foolproof); cache poisoning awareness; artifact attestations.
- Build integrity: reproducible builds, SLSA provenance, sign artifacts (cosign/sigstore), SBOM (Syft/CycloneDX), separate build/deploy permissions, deploy keys read-only, rotate tokens, short-lived creds.
- Jenkins/GitLab/TeamCity/Argo/Harbor/Nexus admin consoles not public; patch aggressively (frequent RCE targets).
- Secrets scanning on pushes + history + PR; ignore-lists reviewed.

## 10. Supply Chain
- **Dependency confusion** → scope private packages (`@org/`), configure registries to prefer internal for those names, reserve names publicly, lockfile with integrity hashes.
- **Typosquatting / malicious packages / install scripts** → review new deps (maintainers, downloads, age), `npm ci --ignore-scripts` where feasible, allow-list, `socket.dev`/OpenSSF scorecard, pin exact versions, delay adoption of brand-new releases (≥14 days) except urgent security patches.
- **Compromised maintainer / abandoned package / protestware** → minimize deps, vendor critical ones, monitor advisories, 2FA on your own publisher accounts, provenance (npm provenance, PyPI trusted publishing).
- **Frontend CDNs** → SRI hashes, self-host, CSP.
- **Browser extensions/IDE plugins/GitHub Apps/OAuth apps** → least privilege, review installed, remove unused.
- **Base images/Actions/Terraform modules/Docker Hub** → pin digest, verify publisher.
- **Developer machines**: disk encryption, EDR, no prod creds on laptops, password manager, hardware keys, separate browser profile.

## 11. Secrets Management
- Never in code, git history, images, client bundles, mobile binaries, logs, tickets, chat, screenshots, prompts.
- Use Vault/AWS Secrets Manager/GCP SM/Azure Key Vault/Doppler/SOPS; inject at runtime; per-env, per-service; short-lived dynamic creds where possible; rotation schedule + automatic rotation; audit access.
- `.env` in `.gitignore` + `.env.example` placeholders; pre-commit hook (gitleaks); GitHub push protection.
- If leaked: **rotate first**, then clean history (BFG/filter-repo) — history cleaning alone doesn't help.
- Public-by-design keys (Firebase web config, Stripe publishable, Maps) must be **restricted** (domain/app/API restrictions, quotas) and never be secret keys.

## 12. Logging, Monitoring, Detection
- Log: authN success/fail, MFA, password/email changes, authz denials, admin/privileged actions, data export, config changes, input validation failures, WAF hits, rate-limit hits, outbound anomalies.
- Don't log: passwords, tokens, API keys, full PAN/CVV, session IDs, raw PII (mask/hash); neutralize newlines/CRLF.
- Central, tamper-resistant (append-only/WORM), time-synced (NTP), retention ≥ 180 days (≥1 year for compliance), restricted access.
- Alerts: brute force/credential stuffing, impossible travel, privilege changes, mass downloads, new admin, WAF spikes, 5xx spikes, cloud config changes, secret usage from new IP.
- Tools: Loki/ELK/OpenSearch, Wazuh, Falco, CloudTrail/GuardDuty, Sentry (scrub PII), uptime checks; honeytokens/canary credentials to detect breaches; runbooks per alert.

## 13. DoS / Availability
- CDN + WAF + rate limits; connection/request timeouts; body-size limits; pagination; query cost limits; autoscaling with caps; circuit breakers; queue back-pressure; async heavy jobs; avoid regex/XML/zip bombs; cache expensive reads; separate admin/user traffic; DDoS protection (Cloudflare/Shield); health checks; graceful degradation.
- Application-layer: expensive endpoints (search, export, report, image processing, PDF, LLM) → per-user concurrency limits.

## 14. Backups & Disaster Recovery
- 3-2-1 backups, encrypted, offline/immutable copy (ransomware), access separated from prod creds, **restore tested** regularly; RPO/RTO defined; DR runbook; infrastructure reproducible from code; config & secrets backup via vault (not plain).
