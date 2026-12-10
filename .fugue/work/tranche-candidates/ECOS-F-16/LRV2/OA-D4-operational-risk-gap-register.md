# OA-D4 — Operational Risk & Gap Register

**Programme:** ECOS-F:16 — Operationalisation, Applications & Successor Validation (Tranche-16)
**Workstream:** T16-W2 — LRV2, Operational Understanding Validation
**Commission of record:** AUTHORITY-ECOS-F-16-LRV2-ASSESSMENT-01 (§4, OA-D4)
**Status: CANDIDATE — awaiting Authority disposition. Executor deliverable; never self-ACCEPTED.**
**Date:** 2026-12-10

---

## 1. Purpose

Register every operational risk, implementation gap and validation gap
observed across the accepted OUV corpus, plus all hand-off inputs to WS-G
and WS-S. Classification vocabulary (Assessment-01 §4): **Operational
Risks · Implementation Gaps · Validation Gaps · WS-G Inputs · WS-S
Inputs.** No uncategorised item is permitted (TD-OA-4/TD-OA-5 = 0).

## 2. Register

| ID | Item | Class | Disposition / Destination |
|---|---|---|---|
| OA-R1 | Accepted-with-disclosed-defects fidelity findings: provider outputs admitted with declared Elided/Substituted quote defects (e.g. OUV-6 pv-a01 Elided=2 Substituted=4; OUV-3 Provider A) | Operational Risk | Explained risk — declared, never hidden; carried forward; receiver-side governance gates demonstrated catching worst cases (OUV-4 M2/M3). Monitor under future LRV2. |
| OA-R2 | Provider divergence begins at the Understanding Result stage — different providers produce different understanding content from identical descriptor stages | Operational Risk | Explained (OUV-3 headline finding); 5-conclusion common set, PV-3 = 0; governance boundary byte-identical, 0 drifts. Class discipline (PV-1..4) carries forward. |
| OA-G1 | EV-5 lookup double-listing artifact (OUV-2), disclosed in run evidence and OUV-6 scorecard | Implementation Gap | Disclosed; destination: future LRV2 implementation pass (no run evidence invalidated). |
| OA-G2 | fa-assertion:// AM-4 seam finding (OUV-1): descriptor seam surface only partially realised; local-only | Implementation Gap | Disclosed; destination: future LRV2 / fabric implementation pass. |
| OA-V1 | OUV-6 run-01 executed A/B provider legs only — Provider C (`gpt-oss:latest`) and approved fourth-provider legs not exercised in the governed-runtime journey | Validation Gap | Disclosed in OUV-6 scorecard; destination: future LRV2 run extension (OUV-3 provider matrix of record remains A/B/C/D). |
| OA-V2 | Model-1 Exchange Fabric boundary: no live service cooperation, discovery, RPC, mesh routing, federation or consensus | Validation Gap | By commission design (OUV-4 ADDENDUM-01 §1/§3 — Exchange not Conversation); destination: Future LRV2 / fabric evolution. |
| OA-V3 | Evolution lifecycle foundation-trigger-only; full lifecycle (beyond trigger events) not exercised | Validation Gap | Honesty boundary of record (OUV-2); destination: ECOS-F:9 lifecycle scope / Future LRV2. |
| OA-V4 | B-7 content-withheld governance records: some governance records record decisions with withheld content by honesty design | Validation Gap | Disclosed boundary (OUV-2); destination: record to Authority for future-LRV2 disclosure policy confirmation. |
| OA-V5 | Dangling typed references disclosed in run evidence | Validation Gap | Disclosed; destination: future LRV2 hygiene pass. |
| OA-V6 | Acceptance-criteria numbering overlap: OUV-6 act re-issued AC-LRV2-81..95, overlapping AC-LRV2-81..88 first issued by OUV-5 ADDENDUM-03 (provider-failure scope) | Validation Gap (record-keeping) | Both sets assessed in their own scopes of record (OUV-5 R4-scoped; OUV-6 runtime-behaviour scope); destination: Authority adjudication of canonical numbering at assessment ratification. |
| OA-H1 | Operator / developer / user-facing stewardship surfaces — none exist (all seven stewardship services lack production surfaces) | WS-G Input | OA-D5 readiness assessment; destination WS-G (T16-W4) under AC-WSG-1..6; `lrv` coexistence constraint binds. |
| OA-H2 | Production runtime surfaces (operational CLI, service APIs, import/export/query, engram operations, operational replay/governance/recovery interfaces) | WS-G Input | ADDENDUM-02 production-surface authorisation (AC-LRV2-43..47) defines the trace requirements WS-G must satisfy; destination WS-G. |
| OA-H3 | Identity, authentication, authorisation, RBAC, trust fabric, secrets, keys, cryptography, federated trust — none exist; steward attribution is operational provenance, explicitly not security | WS-S Input | OUV-4 ADDENDUM-02 §11 + GOVERNANCE-REALIGNMENT-01; OA-D6 readiness assessment; destination WS-S (Phase 3, R-16-4, not started). |

## 3. Closure Arithmetic (CANDIDATE)

- Items registered: 13. Uncategorised: **0** (TD-OA-4 posture).
- Workstream hand-offs: every item in WS-G/WS-S classes carries an explicit
  destination; uncategorised hand-offs: **0** (TD-OA-5 posture).
- Every gap destinationed: **13/13** (TD-OA-3 posture).
- No item is hidden: each originates from accepted run evidence, a
  disclosed scorecard consideration, or a boundary of record.

## 4. Register Boundary

This register classifies posture only; it closes nothing and accepts
nothing. Disposition of each item belongs to its destination workstream or
to the Authority.
