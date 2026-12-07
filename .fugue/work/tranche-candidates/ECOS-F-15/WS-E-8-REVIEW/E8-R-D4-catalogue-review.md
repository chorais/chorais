# E8-R-D4 — Catalogue Review (Section G)

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-8-REVIEW-01 (REVIEW EXECUTION AUTHORISED) §3 Section G, §4 checklist D7 -->
<!-- Review executor session; no authority act is created by this pack. The disposition remains the Authority's alone. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-8 Discovery Behaviour · **Review area:** Section G — Discovery Catalogue (WS-E-8-D7)
- **Status:** CANDIDATE — review evidence attached, awaiting Authority disposition
- **Realisation reviewed:** `lattice/internal/stimulus/behaviour/discovery.go` (`DiscoveryCatalogue`, `DiscoveryCategoryDetermination`, `commissionedDiscoveryCategory`); pack WS-E-8-D7; test battery 35/35 PASS (fresh run 2026-12-07)

---

## 1. Section G — Discovery Catalogue (WS-E-8-D7): checklist

- **Catalogue complete? — YES.** `DiscoveryCatalogue()` returns the six doctrine determinations of record — DC-1 Relationship (Permitted, F-4), DC-2 Corroboration (Permitted, F-2), DC-3 Anomaly (Permitted, F-4), DC-4 Conflict (Permitted, F-2+F-4), DC-5 Trend (**NotPermitted**, F-1), DC-6 Replay (**NotPermitted**, F-8) — computed once from `family.AdoptedRegistry()` and carried verbatim in every audit and verification report (`TestWSER8DiscoveryModel`, PASS — order, names, statuses, routings; `TestRATE8G6AuditReconstructsCandidate`, PASS — the audit report carries the full six-category catalogue).
- **No uncommissioned categories? — YES.** The vocabulary is closed over exactly DC-1..DC-6 (commission §5): an unknown category (`DC-9`) refuses at production (`WS-E8-T1`, `TestWSER8GuardUnknownCategoryRefused`, PASS — zero candidates recorded) and at replay (`TestRATE8F6ReplayFabricatesDiscovery`, PASS). The implementation proposes no additional categories.
- **No self-authorised categories? — YES.** Determinations are doctrine-derived, never runtime-derived: a deployment's custom registry cannot re-authorise a category, re-route a basis type, or undershoot a doctrine permission — both drift directions refuse with architecture defects surfaced by every audit and verification run (`TestWSER8DriftRoutingReauthorisationRefused`, PASS; `TestWSER8DriftPermissionUndershootRefused`, PASS). The registry amendment remains the Authority's act alone.
- **Closure verified? — YES.** Closure is enforced at three layers — the production gate (`commissionedDiscoveryCategory` returns a determination only for a commissioned Permitted category matching the delivered signal type), the nomination validator (basis-type mismatch refuses `WS-E8-T1`), and the replay fabrication battery (unknown/NotPermitted categories refuse at replay). The closure is additionally carried as a `VerifyDiscovery` scope disclosure (subject `Category Closure`, rule `WS-E8-T1`) — visible in every verification report, not merely asserted.
- **Family routing verified? — YES.** Every basis routes to its family of record: DC-1 single-family (F-4) and DC-4 dual-family (F-2 + F-4) routings are explicitly asserted (`TestWSER8DiscoveryModel`, PASS); the F-2 route is exercised end-to-end (`TestRATE8G2CorroborationDiscoveryProducesCandidate`, PASS); and the cross-family refusal proves a NotPermitted determination cannot ride a lawful delivery on a different family (`TestRATE8I7ReplayDiscoveryCrossFamily`, PASS — a DC-6 nomination over an F-4-served delivery refuses `WS-E8-P1`, nothing recorded).

Required evidence: `TestWSER8DiscoveryModel` (PASS), `TestRATE8G6AuditReconstructsCandidate` (PASS), `TestRATE8I7ReplayDiscoveryCrossFamily` (PASS). All present, all executable.

## 2. Findings

| # | Finding | Class |
|---|---|---|
| — | No defect of any commissioned class identified in Section G | — |

**No DISCOVERY, REPLAY, AUDIT, GOVERNANCE, CONFORMANCE or DOCUMENTATION DEFECT identified in Section G.** Every checklist item is evidenced by the named tests, all PASS.

*End of E8-R-D4.*
