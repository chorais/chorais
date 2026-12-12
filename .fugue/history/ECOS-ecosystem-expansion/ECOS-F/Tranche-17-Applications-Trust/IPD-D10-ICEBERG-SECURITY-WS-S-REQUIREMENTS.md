# IPD-D10 — Iceberg Security and WS-S Requirements

> Commission: AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-DESIGN-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-DESIGN-01-DISPOSITION-01)

## 1. Question of record

What Iceberg Security Requirements (IPD-10) must be produced for WS-S — assessed and reserved, referenced but not realised?

## 2. Ownership boundary of record

Encryption, key management, confidential storage and protected archival belong to WS-S Trust Fabric scope (tranche realignment of record: Trust Fabric, Identity, Authentication, Authorisation, RBAC, Secrets, Keys, Encryption, Federated Trust — PRESERVED · ROUTED · NOT CANCELLED). Iceberg does not own trust or encryption (IPD-D1 §2; DESIGN-03/05 dispositions). This deliverable therefore produces **requirements for WS-S**, and no implementation authority is exercised.

## 3. Iceberg Security Requirements (for WS-S handoff)

### ISR-1 Encryption Requirements

- **Protected archival at rest:** PL-3 Dark Tier material requires confidential storage under WS-S encryption; the requirement is *classified custody* — an adversary with raw storage access obtains nothing readable and nothing re-keyable to readable.
- **Class-differentiated protection:** Classes A/B/C and closed Class D chains require integrity-guaranteed encryption (tamper-evident); Class E under governance hold requires the confidentiality grade WS-S assigns to protected evidence. Class F carries no encryption requirement beyond the estate baseline.
- **Encryption is custody-preserving:** ciphertext must preserve the chain-order and revision-disclosure properties the reconstruction engine depends on; encryption may not restructure history.

### ISR-2 Key Requirements

- Key management is WS-S scope in full (generation, rotation, escrow posture, revocation).
- Iceberg requirement: **key availability must not exceed preservation lifetime.** Perpetual-preservation classes (A/B/C, closed D chains) require a key-lifecycle model that outlives any operational key-rotation window — WS-S must define how perpetual material remains decryptable/verifiable across key generations (including the acceptability posture for material whose keys are lost, which must be a *determined* posture, never a silent one).
- No key material lives in the preservation catalogue; the catalogue records protection *requirements*, never secrets.

### ISR-3 Protected Retention Requirements

- Governance holds (T2) must be enforceable at the storage layer: held material cannot be expired, relocated or downgraded by any retention engine without a lawful de-escalation (IPD-D2 §6).
- Legal-hold and evidence-retention postures require WS-S-verified immutability for their duration.
- Retention windows must be enforceable mechanically: a window's expiry is a recorded trigger (T6), not an operator memory.

### ISR-4 Historical Access Requirements

- Access to PL-2/PL-3 material must be expressible through the trust seams of record: TS-1 Principal (who), TS-2 Authentication (proof), TS-3 Authorisation (entitlement per preservation class/level), TS-4 Audit (every access recorded).
- Pre-WS-S posture: fail-closed reference implementations only (RejectAllAuthenticator / DenyAllAuthorizer); permissive or pass-through defaults are prohibited without exception (programme guidance: *a trust seam that cannot fail closed shall not exist*).
- Post-WS-S: Dark Tier access requires authorised principal + authenticated request + entitlement for the specific preservation level + audited outcome. Reference State (the default read posture) and Restore State (governed act) carry different entitlement grades — WS-S must differentiate them.

### ISR-5 Auditability Requirements

- Every preservation-state transition (PL movement, trigger application, rehydration outcome, denial) is itself a Class A-grade auditable record — preserve forever.
- Denials are audited with the same permanence as grants (fail-closed posture demands denial visibility).
- Rehydration outcomes (REHYDRATED / PARTIAL / DENIED / UNRECOVERABLE / INVALID) must be attributable to a principal once WS-S provides the TS-1 seam; pre-WS-S, outcomes are attributed to the governing act instead.

## 4. What is NOT authorised here

- No encryption implementation, key store, crypto envelope, secret handling, protected-volume realisation, or access-control enforcement.
- No amendment to WS-S ownership, AG-4 gating, or the fail-closed seam doctrine.

## 5. Determination

Five Iceberg Security Requirement families (ISR-1..ISR-5) are produced for the WS-S handoff: encryption, keys, protected retention, historical access and auditability — assessed and reserved, none realised. IPT-9 satisfied (encryption and key-management requirements identified); AC-IPD-9 and AC-IPD-14 satisfied.
