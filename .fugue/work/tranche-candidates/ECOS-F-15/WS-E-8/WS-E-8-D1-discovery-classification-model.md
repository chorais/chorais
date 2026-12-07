# WS-E-8-D1 — Discovery Classification Model

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-8-COMMISSION-01 (COMMISSIONED) §3 Scope; §5 Discovery Categories; §7 deliverable D1; §7 invariants DI-1..DI-6 -->
<!-- Architectural basis: WS-E-4/WS-E-5 nomination-carriage precedent (both accepted by disposition); family.AdoptedRegistry doctrine of record; AC-E4-9 posture (no authority leakage) -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-8 Discovery Behaviour
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority review and disposition
- **Realisation:** `lattice/internal/stimulus/behaviour/discovery.go` (`discoveryCategorySpecs`, `buildDiscoveryDeterminations`, `DiscoveryCategoryDetermination`, `DiscoveryCatalogue`, `commissionedDiscoveryCategory`) — rules of record `WS-E8-T1`, `WS-E8-P1`
- **Architectural basis:** commission §2 core principle — the runtime may discover, may propose, may never conclude; §5 closed category vocabulary DC-1..DC-6

---

## 1. Nomination carriage — the architectural posture of record

The adopted F-7 Discovery Family prohibits Candidate outcomes (doctrine of record). Discovery candidacy therefore rides the existing candidacy-permitting families (F-2/F-4) via **nomination carriage** — the WS-E-4/WS-E-5 precedent, both accepted by disposition. The registry amendment remains the Authority's act alone; the runtime observes and records, never self-authorises. This posture is declared as the first scope disclosure of every `VerifyDiscovery` report (subject `Nomination Carriage`, rule `WS-E-1`).

## 2. The six commissioned categories

The category vocabulary is **closed over DC-1..DC-6** (commission §5). The implementation proposes no additional categories and self-authorises none. Basis types of record per category:

| Category | Name | Bases | Doctrine routing |
| --- | --- | --- | --- |
| DC-1 | Relationship Discovery | RelationshipEstablished, RelationshipChanged, RelationshipDecayed | F-4 — Permitted |
| DC-2 | Corroboration Discovery | DerivedAssertionProduced | F-2 — Permitted |
| DC-3 | Anomaly Discovery | ConfidenceShifted | F-4 — Permitted |
| DC-4 | Conflict Discovery | DissonanceDetected (F-2), EvidenceContradicted (F-4) | F-2 and F-4 — Permitted |
| DC-5 | Trend Discovery | KnowledgeAccessed, KnowledgeUtilised | F-1 — NotPermitted |
| DC-6 | Replay Discovery | ReplayOutcomeAssigned, SignalReplayCompleted | F-8 — NotPermitted |

A category is Permitted **only when every basis** routes to a family whose permitted space includes `Candidate` — one prohibited basis makes the whole category NotPermitted (DC-5, DC-6).

## 3. Doctrine-derived, never runtime-derived

`buildDiscoveryDeterminations` computes once from `family.AdoptedRegistry()` — never from a runtime registry. A deployment's custom registry cannot re-authorise a category, re-route a basis type, or undershoot a doctrine permission without producing a verification architecture defect (AC-E4-9 posture).

## 4. The production gate

`commissionedDiscoveryCategory(category, signalType)` is the sole lawful production-gate input: it returns a determination only for a commissioned **Permitted** category whose bases include the delivered signal type. Everything else refuses through `discoveryViolations` in deterministic order:

1. Unknown category → `WS-E8-T1` (closed vocabulary).
2. Known but NotPermitted category → `WS-E8-P1` (doctrine of record; the registry amendment remains the Authority's act).
3. Known Permitted category, mismatched signal type → `WS-E8-T1` (basis routing of record).

Beyond the doctrine check, `validateDiscoveryNomination` additionally verifies the runtime registry routes the delivered type exactly as doctrine does — re-routing drift and permission undershoot both refuse (`WS-E8-T1`/`WS-E8-P1`; production refuses, never silently re-authorises).

## 5. Evidence

- `TestWSER8DiscoveryModel` — catalogue order/names/determinations of record; DC-4 dual-family routing; DC-1 single-family routing. **PASS**
- `TestWSER8GuardUnknownCategoryRefused` — `DC-9` refused at production, `WS-E8-T1`, nothing recorded. **PASS**
- `TestRATE8I7ReplayDiscoveryCrossFamily` — DC-6 proposal over an F-4-served delivery refused (`WS-E8-P1`); DC-6 determination of record confirmed NotPermitted. **PASS**
- `TestWSER8DriftRoutingReauthorisationRefused` — registry re-homing `TypeRelationshipEstablished` F-4→F-2: production refusal `WS-E8-T1` + verification architecture defect on subject `DC-1`. **PASS**
- `TestWSER8DriftPermissionUndershootRefused` — candidacy-prohibiting F-4 registry: registration refused + `WS-E8-P1` architecture defects. **PASS**
- `TestWSER8ReadinessGates` — Gate B (Discovery Candidate Production) READY. **PASS**

*End of WS-E-8-D1.*
