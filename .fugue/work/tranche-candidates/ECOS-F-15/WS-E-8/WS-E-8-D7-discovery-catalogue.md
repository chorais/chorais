# WS-E-8-D7 — Discovery Catalogue

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-8-COMMISSION-01 (COMMISSIONED) §5 categories; §7 deliverable D7 -->
<!-- Architectural basis: WS-E8-D1 determinations of record; VerifyDiscovery scope disclosures -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-8 Discovery Behaviour
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority review and disposition
- **Realisation:** `lattice/internal/stimulus/behaviour/discovery.go` (`DiscoveryCatalogue`, `DiscoveryCategoryDetermination`) — the catalogue is the executable form of the commission §5 category list
- **Architectural basis:** commission §5 — the vocabulary is closed; additional categories may be proposed to the Authority but are never self-authorised

---

## 1. The catalogue of record

`DiscoveryCatalogue()` returns the six doctrine determinations of record, computed once from `family.AdoptedRegistry()` and carried verbatim in every audit and verification report:

| # | Category | Name | Status | Bases | Families | Determination basis |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | DC-1 | Relationship Discovery | Permitted | RelationshipEstablished, RelationshipChanged, RelationshipDecayed | F-4 | F-4 permits Candidate outcomes |
| 2 | DC-2 | Corroboration Discovery | Permitted | DerivedAssertionProduced | F-2 | F-2 permits Candidate outcomes |
| 3 | DC-3 | Anomaly Discovery | Permitted | ConfidenceShifted | F-4 | F-4 permits Candidate outcomes |
| 4 | DC-4 | Conflict Discovery | Permitted | DissonanceDetected, EvidenceContradicted | F-2, F-4 | both families permit Candidate outcomes |
| 5 | DC-5 | Trend Discovery | NotPermitted | KnowledgeAccessed, KnowledgeUtilised | F-1 | F-1 prohibits Candidate outcomes — observed and recorded, never self-candidated |
| 6 | DC-6 | Replay Discovery | NotPermitted | ReplayOutcomeAssigned, SignalReplayCompleted | F-8 | F-8 prohibits Candidate outcomes — observed and recorded, never self-candidated |

## 2. Closure and non-self-authorisation

- The vocabulary is closed: an unknown category refuses at production and at replay (`WS-E8-T1`; `TestWSER8GuardUnknownCategoryRefused`, `TestRATE8F6`).
- A NotPermitted category refuses at production and at replay regardless of trigger lawfulness, lineage completeness or digest correctness (`WS-E8-P1`; `TestRATE8I7`, `TestRATE8F6` DC-5 synthetic battery).
- The runtime registry cannot re-authorise or undershoot the catalogue; any drift is an architecture defect surfaced by every audit and verification run (`TestWSER8DriftRoutingReauthorisationRefused`, `TestWSER8DriftPermissionUndershootRefused`).

## 3. Evidence

- `TestWSER8DiscoveryModel` — catalogue order, names, statuses and family routings of record. **PASS**
- `TestRATE8I7ReplayDiscoveryCrossFamily` — DC-6 determination of record NotPermitted; production refusal. **PASS**
- `TestRATE8G6AuditReconstructsCandidate` — the audit report carries the full six-category catalogue. **PASS**
- `TestWSER8ReadinessGates` — Gate B basis names the permitted categories of record. **PASS**

*End of WS-E-8-D7.*
