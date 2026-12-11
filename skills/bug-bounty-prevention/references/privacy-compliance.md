# Privacy, Data Protection & Compliance

## India — DPDP Act 2023 (+ Rules) essentials
- **Roles**: Data Fiduciary (you decide purpose/means), Data Processor, Data Principal (the user), Significant Data Fiduciary (extra duties: DPO, audits, DPIA).
- **Consent**: free, specific, informed, unconditional, unambiguous, clear affirmative action; itemized notice in plain language (English + Scheduled languages); easy withdrawal as easy as giving; keep consent records; legitimate-use exceptions exist (e.g., voluntary provision, state functions, employment, emergencies).
- **Duties**: purpose limitation, data minimization, accuracy, storage limitation (erase when purpose done/consent withdrawn unless law requires), **reasonable security safeguards** (encryption/obfuscation/masking, access control, logs, backups, monitoring), **breach notification** to Data Protection Board and each affected Data Principal, grievance redressal officer & timelines, verifiable parental consent for under-18 (no tracking/behavioral ads targeting children).
- **Rights**: access/summary, correction/erasure, grievance redressal, nominate representative.
- **Cross-border**: allowed except countries notified as restricted; sectoral rules (RBI/SEBI/IRDAI) may require localization (e.g., RBI payment-data storage in India).
- Penalties up to ₹250 crore per violation category (e.g., failure of security safeguards) → security is a legal requirement, not optional.
- Also: **CERT-In directions (2022)**: report listed cyber incidents within 6 hours, keep logs 180 days in India, sync clocks to NTP (NIC/NPL); IT Act 2000 §43A/§72A; Aadhaar (UIDAI) rules — don't store Aadhaar numbers unless authorized (mask, use Virtual ID/tokenization).

## GDPR (if EU users)
Lawful basis, DPIA for high-risk, DPO when required, data-subject rights (access, rectify, erase, portability, object), Art. 32 security, **72-hour breach notice** to authority, SCCs for transfers, records of processing, privacy by design/default, cookie consent (ePrivacy).

## PCI-DSS (cards)
- Avoid scope: use hosted payment pages/fields/tokenization (SAQ A). Never store CVV/full track; PAN only if essential (encrypt, truncate/mask `XXXX-1234`); TLS; MFA for admin; segmentation; vulnerability scans (ASV) & pentest per requirements; logging; policy docs. PCI-DSS v4.0 mandates script inventory/integrity on payment pages (CSP/SRI).

## SOC 2 / ISO 27001 (customer trust for B2B)
Policies, access reviews, change management, vendor management, asset inventory, risk register, background checks, security training, incident response plan, BCP/DR tests, evidence collection (Vanta/Drata/Secureframe optional), pentest report, ISMS scope & internal audit (ISO), Type II observation period (SOC 2).

## Practical Privacy Engineering
- Data inventory & classification (public/internal/confidential/restricted); map data flows incl. third parties/processors/LLM vendors.
- Minimize: collect only needed fields; avoid sensitive attributes unless necessary; short retention with automated deletion; pseudonymize/anonymize analytics.
- Protect PII: field-level encryption for high-sensitivity (Aadhaar/PAN/health/financial), masking in UI/logs, access on need-to-know with audit trails, separate PII store from analytics, no PII in URLs/error trackers/analytics events.
- User controls: export, delete (cascade incl. backups policy, logs, search indexes, vector DBs, caches, third parties), consent preferences, withdrawal flow.
- Vendors: DPAs, security review, subprocessors list, breach clauses; disable vendor training on your data (LLM APIs/analytics) where possible.
- Children's data: age gating, parental consent, no profiling/ads; education platforms (student apps) need extra care.
- Cookies/trackers: consent banner, categories, no tracking before consent where required.
- Policies to publish: Privacy Policy, Terms, Cookie Policy, Grievance Officer contact, Data Retention, Security contact (`security.txt`).
- Breach readiness: playbook, who notifies whom & within what time, templates, forensic log retention.
