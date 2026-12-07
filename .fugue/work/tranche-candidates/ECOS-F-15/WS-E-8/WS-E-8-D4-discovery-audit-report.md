# WS-E-8-D4 — Discovery Audit Report

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-8-COMMISSION-01 (COMMISSIONED) §3 Scope (Discovery Audit); §7 deliverable D4; §7 invariants DI-3 -->
<!-- Architectural basis: WS-E-3 candidateAuditFindings composition (accepted by disposition); WS-E5-A1 audit precedent; WS-E8-A1 -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-8 Discovery Behaviour
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority review and disposition
- **Realisation:** `lattice/internal/stimulus/behaviour/discovery.go` (`AuditDiscovery`, `DiscoveryAuditReport`, `discoveryFindings`, `discoveryDriftFindings`) + `candidate.go` (`candidateAuditFindings` discovery wiring) — rule of record `WS-E8-A1`
- **Architectural basis:** commission §14 review questions — did the runtime discover something, why, can the rationale audit

---

## 1. What the audit covers

`AuditDiscovery(rt)` composes, in deterministic order over the candidate ledger's append order:

1. **Per-candidate discovery conformance** (`discoveryFindings`) — every recorded nomination re-checked against the discovery model of record: doctrine violations and digest failures as conformance defects (`WS-E8-T1`/`WS-E8-P1`/`WS-E8-E1`/`WS-E8-X1`/`WS-E8-R1`); sparse evidence and unresolved conflicting indicators as **declared disclosures**, recorded verbatim and never resolved (RAT-E8-D1/D2).
2. **Doctrine drift** (`discoveryDriftFindings`) — the runtime registry compared against the doctrine determinations for every permitted category basis; routing re-authorisation (`WS-E8-T1`) and permission undershoot (`WS-E8-P1`) are architecture defects.
3. **The category determinations of record** — the full `DiscoveryCatalogue()` carried in the report.

Nil nominations produce no findings — plain WS-E-3 candidacy remains outside the discovery estate.

## 2. Findings classification of record

Every finding carries exactly one kind: `KindConformanceDefect` (doctrine/digest violations — blocking), `KindArchitectureDefect` (registry drift — blocking), or `KindDisclosed` (sparse evidence, conflicting indicators, and the verification scope disclosures — non-blocking). No ambiguous classification exists; `Defects()` and `Disclosures()` are disjoint views of the same deterministic findings.

## 3. Evidence

- `TestRATE8G6AuditReconstructsCandidate` — audit holds 1 candidate, zero defects, 6 category determinations; verification disclosures ≥ 3. **PASS**
- `TestRATE8I4AuditCandidate` — DC-4 candidate audits clean. **PASS**
- `TestRATE8D1SparseEvidence` — single evidence item recorded as disclosure ("sparse discovery evidence", `WS-E8-E1`), never a defect. **PASS**
- `TestRATE8D2ConflictingIndicators` — 1 supporting + 1 conflicting recorded verbatim and unresolved (disclosure, `WS-E8-A1`), never resolved by the runtime. **PASS**
- `TestWSER8DriftRoutingReauthorisationRefused` — drift surfaced as verification architecture defect on subject `DC-1`. **PASS**
- `TestWSER8DriftPermissionUndershootRefused` — permission undershoot blocking. **PASS**

*End of WS-E-8-D4.*
