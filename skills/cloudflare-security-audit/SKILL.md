# Cloudflare Security Audit Skill (verified 2026-12-12)

Source: cloudflare/security-audit-skill — MIT, 85,802★ (GitHub API 2026-12-12), pushed 2026-12-09. Reel Dg1_LHCKLTn (@newswithharjot) claim sach.

## What
Coding-agent skill turning agent into security auditor: 6 phases — reconnaissance (architecture/trust boundaries), coverage-led hunting (isolated hunter agents), candidate validation (fresh verifier tries to disprove), structured findings.json, independent record verification, target-neutral REPORT.md. Seed of Cloudflare's fleet vulnerability harness.

## Install
`npx skills add https://github.com/cloudflare/security-audit-skill --skill security-audit`
Needs agent with tool use + parallel sub-agents, Node 18+, git. Validators zero-dependency Node.

## VQ use
- Pre-launch audit of own code: wacrm, client portal worker, VQ Forms, GST API worker, Kekiz endpoints — authorized own-code only, never third-party targets without written scope.
- Client service angle: security audit add-on with founding agent build; report format attack path / impact / fix.
- Complements existing code-audit, claude-bughunter, api-security skills — this is the multi-agent adversarial-verification layer.

## Gates
- Sandbox: run audits with networking off / disposable container, no prod credentials/customer data inside; audited repo = untrusted input.
- Cost honest: full audit medium repo ~1-2.5h and model cost ($17-51 at medium per README mirror) — skill free, model not. Use free lanes (Groq/GLM night) for small repos, scope effort.
- Findings only after independent verifier fails to disprove; needs_validation bucket stays honest, no inflated severity.
