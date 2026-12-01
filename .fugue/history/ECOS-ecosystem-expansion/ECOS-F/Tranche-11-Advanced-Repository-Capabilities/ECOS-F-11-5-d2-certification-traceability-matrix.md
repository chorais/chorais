# ECOS-F:11:5 — D-2: Certification Traceability Matrix

Programme: ECOS (ECOS-ecosystem-expansion) · Tranche: ECOS-F:11 — Advanced Repository Capabilities
Work Unit: ECOS-F:11:5 · Deliverable: D-2
Executor: Fugue · Executed 2026-12-01 against lattice `56e0536`, tree clean, Register Revision 14.

## 1. Specification → verification → evidence traceability

Every specification element traces to a verification target (VT),
verification obligation (VO) and accepted evidence location. **No orphan
element exists; no unclaimed corpus exists.**

| Specification element | Verification target | Obligation | Evidence location (:11:4 D-2..D-5) | Status |
|---|---|---|---|---|
| OC-0 exhaustive surface | VT-11-8 (non-assessment separation), INV-11-8 | VO-11-2, VO-11-9, VO-11-10 | D-3 dark typing; D-4 structural-absence disposition (AD-11-4-R4) | PASS |
| OC-1 Mutation (Update OP-1) | VT-11-1 | VO-11-1, VO-11-6 | D-2 §2 supersession tests; D-2 §3 dark update scenarios | PASS |
| OC-1 Mutation (Delete OP-2) | VT-11-2 | VO-11-1, VO-11-6 | D-2 §2 tombstone tests; D-2 §3 dark retire scenarios | PASS |
| OC-2 Read (General Enumeration OP-3) | VT-11-3 | VO-11-7 | D-2 §2 `TestGeneralEnumeration`; positive corpus enumerate scenarios | PASS |
| OC-3 Derived (Indexing OP-4) | VT-11-5 | VO-11-8 | D-2 §2 `TestRepositoryIndex`; D-2 §3 `rep-dark-index-divergence` (INV-11-4 fail-closed) | PASS |
| OC-4 Registry (Registry Mode) | VT-11-6 | VO-11-1 | D-2 §2 registry tests; D-2 §3 `rep-dark-registry-*` (RM-5/RM-6) | PASS |
| OC-2 Read (Pagination OP-5) | VT-11-4 | VO-11-7 | D-2 §2 pagination tests; D-2 §3 dark page scenarios | PASS |
| UPS-1..UPS-10 supersession model | VT-11-1 (+ VT-11-11 seam) | VO-11-1, VO-11-6 | D-2 §2 `TestUpdateSupersessionChain` / `TestUpdateRefusals` / `TestUpdateTerminalRefusal`; `rep-pos-update-*` scenarios | PASS |
| DEL-1..DEL-10 tombstone model | VT-11-2 | VO-11-1, VO-11-6 | D-2 §2 `TestRetireTombstoneModel` / `TestRetireRefusals`; `rep-pos-retire-*` scenarios | PASS |
| GE-1..GE-14 enumeration | VT-11-3 | VO-11-1, VO-11-7 | D-2 §2 `TestGeneralEnumeration`; `rep-pos-enumerate-*` scenarios | PASS |
| IDX-1..IDX-10 index discipline | VT-11-5 | VO-11-8 | D-2 §2 `TestRepositoryIndex`; `rep-pos-index-consume`; dark divergence | PASS |
| PAG-1..PAG-10 cursor model | VT-11-4 | VO-11-1, VO-11-7 | D-2 §2 `TestPagination` / `TestPaginationScopeRefusals`; `rep-pos-page-walk`; dark page set | PASS |
| RM-1..RM-12 registry mode | VT-11-6 | VO-11-1 | D-2 §2 `TestRegistryModeGates` / `TestNewRefusesInventedRegisterRevision`; dark registry set | PASS |
| CB-1..CB-7 constitutional boundaries | VT-11-10 (cornerstone), VT-11-11 (Store seam) | VO-11-5, VO-11-8 | D-2 §1 gate lineage; D-3/D-5 boundary demonstrations | PASS |
| INV-11-1..INV-11-10 invariants | VT-11-1..VT-11-8 (distributed) | VO-11-2, VO-11-6, VO-11-7 | D-3 dark corpus 17/17; D-5 atomicity 68/68; D-5 equivalence | PASS |
| AR-1..AR-14 behaviour disposition | VT-11-1..VT-11-6 refusal classes | VO-11-2 | D-3 dark corpus — every refused behaviour ET-typed (F11-* rule identity) | PASS |
| FP-1..FP-5 failure posture | VT-11-1..VT-11-6, VT-11-8 | VO-11-2, VO-11-6 | D-3 fail-closed determinations; D-5 atomic-refusal evidence (INV-11-5) | PASS |
| Provider equivalence (P-1/P-2/P-3) | VT-11-7 | VO-11-3 | D-5 cross-provider equivalence PASS (fs/sqlite/postgres live); `TestCrossProviderEstateEquivalence` | PASS |
| Restart obligation RC-11-1..3 | VT-11-9 posture; M11-11 | VO-11-4 | D-2 §4 restart discharge by recorded reference (AD-11-3-R1; SHA-256 digests); no Store-semantics change since | DISCHARGED |
| Repository truth | VT-11-12 | VO-11-8 | D-2 §1 REGENERATION GATE PASS; re-executed at :11:5 (execution record §2) | PASS |
| CR-5 provenance monotonicity | VT-11-10 | VO-11-5 | Supersession/retirement models (INV-11-6 history completeness); D-2 §2 chains | PASS |
| CR-8 versioned contract change | VT-11-10, VT-11-11 | VO-11-5 | Capability-declaration posture (AD-11-3-R4); additive extension; register unchanged at Revision 14 | PASS |
| SI-1 single-node posture | VT-11-9 | — | No topology/federation/sharding introduced (RF-11-3-7) | PASS |
| PB-2..PB-5 cornerstones | VT-11-10 | — | RF-11-3-8; carried through :11:4 review (RF-11-4-2); re-observed at :11:5 gates | PASS |

## 2. Verification-target completeness

VT-11-1..VT-11-12 (12 PASS, AD-11-4-R2) and VO-11-1..VO-11-10
(10 DISCHARGED, AD-11-4-R3) are each consumed above. No accepted
verification determination is re-opened or re-interpreted; certification
consumes them as recorded conclusions (CO-11-3).

## 3. Checklist traceability

| Checklist item | Trace |
|---|---|
| CC-11-A Evidence completeness | §1 table — all spec elements claimed; EV-11-B/X/I/O all populated (:11:4 D-2); no orphan |
| CC-11-B Evidence traceability | §1 table — evidence bound to named tests, scenarios, digests and recorded reviews |
| CC-11-C Verification reproducibility | :11:5 re-verification run (execution record §2) — all gates PASS at certification grade |
| CC-11-D Cross-provider consistency | VT-11-7 / VO-11-3; D-5 equivalence; postgres live leg re-executed at :11:5 |
| CC-11-E Constitutional preservation | CR-5/CR-8/SI-1/PB-2..PB-5 rows; D-3 §3 |
| CC-11-F Invariant preservation | INV-11-1..10 rows; dark corpus + atomicity 68/68 evidence |
| CC-11-G Review-chain consistency | D-3 §5 review-chain audit |
| CC-11-H Certification readiness | D-4 sufficiency determination; D-5 §2 readiness conclusion |

*End of D-2.*
