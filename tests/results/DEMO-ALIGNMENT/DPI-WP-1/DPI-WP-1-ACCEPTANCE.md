# DPI-WP-1 — Acceptance Record

**Programme:** DEMO-ALIGNMENT
**Work Package:** DPI-WP-1 — Demonstration Provenance Integrity
**Authority Basis:** DPI-WP-1-COMMISSION-01 (§9 FM-M7 delegated acceptance)
**Date:** 2026-11-24

---

## Acceptance Evaluation

Each criterion from DPI-WP-1-COMMISSION-01 §7 is evaluated explicitly.

| Criterion | Status | Evidence |
|---|---|---|
| **DPI-AC-1** Governance Surface Exists | **PASS** | `GET /api/governance/index` / `records` / `records/{id}` locate and display approved governance records verbatim; proven against the real `.fugue` corpus and hermetically (`TestGovernanceSurface`). `DPI-IMPLEMENTATION-EVIDENCE.md` §1. |
| **DPI-AC-2** Trace Surface Exists | **PASS** | `GET /api/provenance/traces` + `traces/{id}` locate and display recorded artefacts; 129/129 real records indexed; verbatim detail rendering (`TestProvenanceSurface`). |
| **DPI-AC-3** Evidence Chains Are Demonstrable | **PASS** | Six chains (≥5 required) served as data at `GET /api/governance/evidence-map`; every authority leg `resolved` against the live corpus; first chain navigable end-to-end through `GET /api/governance/records/{record_id}` (`TestEvidenceChains`; `DPI-EVIDENCE-MAP.md`). |
| **DPI-AC-4** Unknown Is Truthful | **PASS** | Missing record/trace → structured 404 (`record_not_found`/`trace_not_found`), never fabricated success; empty recorded hash → `Unavailable`; recorded `verified: null` rendered verbatim with no added interpretation (`TestTruthfulAbsence`). |
| **DPI-AC-5** Read-Only Guarantees Verified | **PASS** | GET-only routes (no mutating method on any DPI route); module declares no write capability (structural source assertion); unauthenticated access 401; traversal/absolute/backslash/symlink-escape rejected at the resolver boundary; corpus byte digests unchanged by serving (`TestReadOnlyAndTraversal`, `TestHistoricalIntegrity`). |
| **DPI-AC-6** Historical Integrity Preserved | **PASS** | No pre-existing `.fugue/history/**` file modified or deleted (git status survey); suite-asserted corpus digest stability. |
| **DPI-AC-7** Narrative Wording Reconciled | **PASS** | `/personas` tagline aligned to evidence: trace hash claimed (always-present determinism evidence per ratified delegation contract); governance evidence claimed only as rendered-when-carried. Capability not inflated. Presence build regenerated and disclosed. |
| **DPI-AC-8** Authority Boundaries Preserved | **PASS** | Every DPI response carries `surface_class: "visibility_only"` and `authority_actions: []`; surface issues no authority action and cannot be confused with an authority engine (`TestAuthorityBoundary`). |
| **DPI-AC-9** Demonstration Provenance Integrity Established | **PASS** | Reviewer path verified by test: index → authority record (verbatim, real WS-3 closure determination) → evidence chain (DPI-C-01) with evidence/artefact references; a reviewer can independently trace a demonstrated claim to supporting evidence through the implemented surface. |

## Non-Scope Compliance

Per commission §4, the implementation did NOT: introduce synthetic
governance records; fabricate provenance chains; infer missing authority
decisions; expose unrestricted filesystem access (allow-listed traversal
only); modify historical records; create certification capability; or
implement AL:4 recovery work.

## Exception Review

No exception trigger fired: no new capability scope beyond the
commission; truthfulness maintained (T-1..T-5 asserted by test);
governance boundaries preserved; no write capability introduced.

## Verdict

Under the FM-M7 delegated completion authority of
DPI-WP-1-COMMISSION-01 §9:

```text
DPI-AC-1  PASS
DPI-AC-2  PASS
DPI-AC-3  PASS
DPI-AC-4  PASS
DPI-AC-5  PASS
DPI-AC-6  PASS
DPI-AC-7  PASS
DPI-AC-8  PASS
DPI-AC-9  PASS

DPI-WP-1  =  COMPLETE
```

---

**END OF ACCEPTANCE RECORD**
