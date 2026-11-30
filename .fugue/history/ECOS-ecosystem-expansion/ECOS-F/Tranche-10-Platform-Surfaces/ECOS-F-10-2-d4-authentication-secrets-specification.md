# ECOS-F:10:2 — D-4: Authentication & Secrets Specification (PS-3 / PS-4)

> Deliverable of ECOS-F:10:2 — Platform Surface Specification
> (Authority execution directive following AUTHORITY-ECOS-F-10-1-REVIEW-01
> SD-1; specification only — no implementation, no tooling).
> Executor: Fugue agent · Date: 2026-11-30 · Read-only: no lattice writes.
> Sequence position: 4 of 5.
> Cornerstone constraints **PB-2** (secrets never create trust) and
> **PB-3** (authentication ≠ identity) govern this specification in full;
> they receive priority treatment per AUTHORITY-ECOS-F-10-1-REVIEW-01 RF-7.

## 1. Scope

Normative definitions of the **PS-3 Authentication Surface** (the
operational mechanism establishing *who is operating the platform* for
administrative and operational actions) and the **PS-4 Secrets Surface**
(the handling discipline for protective material required for operation).

Governing constraints: **PB-2**, **PB-3** (cornerstones), **PB-4**
(administrative access never invalidates governance), **PB-9** (zero
grant propagation), **PB-10** (fail-closed), **PB-11** (evidence-class
separation), **OC-1**, **OC-4**, **OB-2**, **OB-3**, risks **F10-R-2**
(secret governance leakage), **F10-R-3** (authentication expansion),
**F10-R-7** (provenance pollution by secrets).

## 2. Interaction classification (C/S/X)

| Interaction | Class | Justification |
|---|---|---|
| Role-legitimacy verification for administrative actions (OC-1) | **C** | Read-only verification against the operator plane. |
| Secrets provisioning to the operational plane (A-9) | **S** | Supplies protective material to operation only. |
| Authentication or secret artefacts entering lineage, provenance, evidence, digest or progression records | **X** | Prohibited (X-3, X-7; PB-2). |
| Authentication artefacts treated as trust evidence | **X** | Prohibited (X-7; PB-2, PB-3). |
| Secrets logic performing any admission- or evaluation-like behaviour | **X** | Prohibited (F10-R-2(c); PB-2). |

## 3. Authentication requirements (PS-3)

| ID | Requirement | Anchor |
|---|---|---|
| AUTH-1 | **OC-1 role authentication gate (binding):** every administrative action in the closed catalogue A-1..A-14 requires authenticated role legitimacy (OP-DEPLOY / OP-CONFIG / OP-OPS). Unauthenticated action is impossible, not merely denied. | OC-1; PB-4 |
| AUTH-2 | Authentication establishes **operator legitimacy only**. It answers "is this a legitimate operator?"; it confers no capability authority, creates no trust, and produces no governance effect. | PB-3; PB-4; OB-3 |
| AUTH-3 | Authentication failure is **fail-closed and typed**: refusal names the failure class; no fallback, anonymous or degraded operational mode exists. | PB-10 |
| AUTH-4 | Authentication artefacts (credentials, role assertions, session state) are **never trust inputs and never trust evaluators**. The trust estate is untouched by PS-3. | PB-2; X-7 |
| AUTH-5 | Authentication artefacts are **never persisted** in lineage, provenance, evidence, digest, progression, configuration or audit records (same absence-of-persistence discipline as PS-4, §4). | PB-2; X-3 |
| AUTH-6 | **No identity semantics.** No authentication artefact may be a portable, attested, cross-estate identity. Authentication is platform-plane, instance-scoped role legitimacy. | PB-3; F10-R-3; F:12 F12-A |
| AUTH-7 | **Facet split (F10-R-3 response):** any authentication requirement that cannot be satisfied without identity semantics is **routed to Authority review as a finding (OB-4)** — never implemented, never designed around via a "convenient" identity surrogate. | OB-4; F10-R-3 |
| AUTH-8 | Authentication state (if any session concept exists at :10:3) is operational-plane state (PB-8): it never becomes governance state and never outlives the operator plane instance. | PB-8 |
| AUTH-9 | Every authentication decision (grant or refusal) is audit-recorded (O-1) **without recording credential material** (§4 redaction). | OC-7; PB-2 |

**Scope justification boundary (F10-R-3):** the argument "deployable
authentication needs portable operator identity" is pre-answered:
portable identity is an F:12 candidate (F12-A), recorded as handoff-note
posture (HN family), not realised here. Classification is not
realisation; routing is not approval.

## 4. Secrets requirements (PS-4)

| ID | Requirement | Anchor |
|---|---|---|
| SEC-1 | **Doctrine anchor (verbatim, binding):** "Secrets protect operation. Secrets do not create trust." | PB-2; opening act F10-R-2 response |
| SEC-2 | Secrets provisioning (A-9, OP-DEPLOY) delivers protective material **to the operational plane only**: credentials enable deployment and operation; they never enter estate state. | PB-2 |
| SEC-3 | Secrets lifecycle (A-10 rotation/revocation) is **operational-plane lifecycle only**: rotation and revocation change operator access; they mutate no governance, capability or evidence state. | PB-4 |
| SEC-4 | **OC-4 absence-of-persistence invariant (binding, evidenced):** secret material is provably absent from lineage, provenance, evidence, replay-digest, progression, configuration, package, distribution and audit records. Absence is a demonstrated corpus (O-3), not a documentation note. | OC-4; M8-3 |
| SEC-5 | **Redaction discipline (F10-R-7 response):** all record formats on the operator plane (audit O-1, provenance O-2, deployment, distribution, operational events O-4) structurally exclude secret material: secret-bearing fields are typed as redacted, and error/diagnostic surfaces never echo secret values. | PB-2; X-3 |
| SEC-6 | Secrets provisioning logic performs **no evaluation**: it admits material to the operational plane; it makes no accept/reject, score or admissibility-like determination about estate behaviour. | PB-2; F10-R-2(c) |
| SEC-7 | Secret **absence of trust semantics** extends to fingerprints: no digest, fingerprint or derivation of secret material is a capability input (digests of secrets are still secret-derived artefacts and are excluded). | PB-2; X-3 |
| SEC-8 | Secret handling requires authenticated **OP-DEPLOY** legitimacy (OC-1); secrets actions are audit-recorded in redacted form (SEC-5). | OC-1, OC-7 |
| SEC-9 | Secret material is **in-memory / ephemeral by default**; any durable storage of protective material outside the operator plane's own credential store is a specification finding routed per OB-4, never a design option. | PB-2; PB-10 |

## 5. Prohibited semantics (Class-X binding)

1. **X-3** — secret/credential content in lineage, provenance, evidence,
   digest or progression records.
2. **X-7** — authentication artefacts treated as trust evidence.
3. **PB-9 / M8-11 / OB-2** — no authentication or secrets path produces
   `executed=true`, `grants=true` or equivalent authority mutation.
4. **PB-3** — no identity semantics in any artefact, record or key.
5. **PB-4 / OB-1** — authenticated operators still cannot mint
   governance-equivalent records; authentication gates *actions*, it does
   not *authorise governance*.

## 6. Verification and evidence linkage

| Obligation | Served by |
|---|---|
| G-4 authentication gate corpus (M8-4) | §3 AUTH-1..AUTH-3 (accept/refuse per role) |
| G-5 secrets provisioning discipline (M8-3) | §4 SEC-2..SEC-6 |
| O-3 absence-of-persistence corpus (M8-3, M8-6) | §4 SEC-4, SEC-5 |
| DX-3 secret content in estate records (M8-3, M8-6) | §4 SEC-4..SEC-7 |
| DX-7 authentication artefacts as trust evidence (M8-4, M8-6) | §3 AUTH-4..AUTH-6 |
| VT-10-3 secrets/trust separation (M8-3, M8-6) | §4 in full |
| VT-10-6 authentication/identity boundary (M8-4) | §3 in full |
| I-4 audit-provenance chain | §3 AUTH-9 + §4 SEC-8 |

## 7. Exclusions

- No credential system, identity provider or key store is implemented
  here (:10:3 work).
- No identity architecture (F:12 F12-A; handoff-note posture only).
- No trust evaluation of any kind (PB-2; trust is use-time only —
  ECOS-CON-TRUST-01 lineage carried unchanged).
- No capability behaviour defined or altered (PB-1).

*End of D-4.*
