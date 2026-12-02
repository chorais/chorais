# ADR-CONVERGENCE-CROSSWALK-01

**Programme:** ECOS (ECOS-ecosystem-expansion) — Architecture Convergence ADR Programme
**Commission:** AUTHORITY-ADR-CONVERGENCE-01
**Classification:** Programme Deliverable — Legacy ↔ Convergence Mapping
**Date:** 2026-12-02
**Companion deliverables:** ADR-CONVERGENCE-d1..d6; ADR-CONVERGENCE-HYGIENE-REPORT-01

---

## 1. Purpose

This crosswalk maps the legacy ADR corpus and the accepted ECOS-F:12 determination estate onto the six convergence ADRs (ADR-0145..ADR-0150). It is the retrieval-side contract: for every subject area, it names the preferred convergence target and records which legacy sources are superseded-in-part, reconciled or consumed. Legacy records are **never** deleted or rewritten; this crosswalk is additive and pointer-only.

Convergence ADR status is **Ratified — AUTHORITY-ADR-CONVERGENCE-REVIEW-01** (AD-CONV-4..AD-CONV-9, 2026-12-02); they were published Proposed under AUTHORITY-ADR-CONVERGENCE-01 and ratified by the convergence review. All "governs" statements below are therefore in force.

## 2. F:12 Work Unit → Convergence ADR

| F:12 Work Unit | Review Act Accepting Estate | Convergence ADR | Promoted Determination Sets |
|---|---|---|---|
| :12:1 Topology | AUTHORITY-ECOS-F-12-1-REVIEW-01 | **ADR-0145** (CONV-01) | DT-1, DT-2, DT-6, N-1, N-2, N-5 |
| :12:2 Sub-Lattice | AUTHORITY-ECOS-F-12-2-REVIEW-01 | **ADR-0145** (CONV-01) | TD-7R (restricted sense), SL-1/SL-2 posture, AC-2 negative |
| :12:3 Addressing & Discovery | AUTHORITY-ECOS-F-12-3-REVIEW-01 | **ADR-0146** (CONV-02) | AM-1..AM-8, VG-1..VG-5, DM-1..DM-10, AA-1..AA-6, AKS-1..AKS-6 |
| :12:4 Registry Architecture | AUTHORITY-ECOS-F-12-4-REVIEW-01 | **ADR-0147** (CONV-03) | REG-1..REG-18, AD-12-4-R3 (Exercise Point), C-4/C-5/C-9 dispositions |
| :12:5 Collaboration Boundary | AUTHORITY-ECOS-F-12-5-REVIEW-01 | **ADR-0148** (CONV-04) | CB-1..CB-7 (I-1..I-8), AB-1..AB-5 (L/R/N inventories), XE-1..XE-5, AKS non-elevation (AD-12-5-R2..R4) |
| :12:6 Federation | AUTHORITY-ECOS-F-12-6-REVIEW-01 | **ADR-0148** (CONV-04) | FD-1..FD-4, FP-1..FP-5, FE-1..FE-4, FT-1..FT-4, M-1..M-4, AD-12-6-R1/R2 |
| :12:7 Mesh | AUTHORITY-ECOS-F-12-7-REVIEW-01 | **ADR-0149** (CONV-05) | MD-1..MD-5, MA-1..MA-4, MF-1..MF-4, MT-1..MT-4; C-3, TR-1, TR-2 dispositions |
| :12:8 Lattice 1.0 Completeness | AUTHORITY-ECOS-F-12-8-REVIEW-01 | **ADR-0150** (CONV-06) | LD-1..LD-3, CA-1..CA-3, D-1..D-5 (D-1 EMPTY), FE-1..FE-4, CX-1 (C-12), F12-RFC-REG-01 closure |
| F:12 Closure Review | AUTHORITY-ECOS-F-12-CLOSURE-REVIEW-01 | **ADR-0150** (CONV-06) | ECOS-F:12 COMPLETE · CLOSED · ARCHIVE READY; Lattice 1.0 ARCHITECTURALLY COMPLETE |

## 3. Legacy Corpus → Convergence Target

| Legacy source | Relationship | Convergence target |
|---|---|---|
| 0001 Runtime Registry Hub Architecture | Superseded-in-part (legacy registry doctrine) → ADR-0147 | CONV-03 |
| 0002 Canonical Registry Contract | Superseded-in-part → ADR-0147 | CONV-03 |
| 0003 Registry Metadata Model | Superseded-in-part → ADR-0147 | CONV-03 |
| 0004 Registry Precedence Model | Superseded-in-part → ADR-0147 | CONV-03 |
| 0005 Registry Provenance Model | Superseded-in-part → ADR-0147 | CONV-03 |
| 0006 Registry Version Compatibility Model | Superseded-in-part → ADR-0147 | CONV-03 |
| 0007 Registry Security Model | Superseded-in-part → ADR-0147 | CONV-03 |
| 0008 Federation Readiness Contract | **Superseded** (federation-readiness doctrine) → ADR-0148; registry pointers → ADR-0147 | CONV-04 (+CONV-03) |
| 0009 Shim Boundary & Migration Contract | Superseded-in-part → ADR-0147 | CONV-03 |
| 0014 Registry Version Compatibility Model (archive duplicate of 0006) | Superseded-in-part → ADR-0147 (archive copy) | CONV-03 |
| 0046 Federation Readiness Contract (archive copy of 0008 doctrine) | **Superseded** → ADR-0148 | CONV-04 |
| 0047–0052 federation/scena band | Partial — federation-adjacent vocabulary predating FD doctrine → ADR-0148 | CONV-04 |
| 0095–0099 semantic-resolution foundation | Reconciled (resolution/registry vocabulary predating AM/DM/REG estates) → ADR-0146 / ADR-0147 | CONV-02, CONV-03 |
| 0105 Provenance, Trust & Integrity | Reconciled — trust-vocabulary alignment (TR-6 → M-1..M-4) → ADR-0148 | CONV-04 |
| 0106 Chord Query Surfaces & Collection Semantics | Partial → ADR-0146 | CONV-02 |
| 0112 Memory Space Topology | Interpretation constraint only (word "topology" read through DT-1) → ADR-0145 | CONV-01 |
| 0124 Governance Stewardship Model | Consumed unchanged — governance instruments authority → ADR-0148 | CONV-04 |
| 0125 Collection Model | Consumed — AKS composition inputs (AKS-1..6) → ADR-0146 | CONV-02 |
| 0126 Discovery Model | **Major overlap** — DM-1..DM-10 governing chain → ADR-0146 | CONV-02 |
| 0127 Discovery Context Model | **Major overlap** → ADR-0146 | CONV-02 |
| 0128 Discovery Ranking Strategy Model | **Major overlap** → ADR-0146 | CONV-02 |
| 0129 Distributed Discovery Model | **Major overlap** → ADR-0146 (+CONV-04 for FD/FP/FE) | CONV-02, CONV-04 |
| 0130 Federated Discovery Exchange Model | **Major overlap** — cross-boundary instruments → ADR-0148 | CONV-04 |
| 0132 Mesh Re-Evaluation and Contradiction Model | **Major overlap** — mesh plane (MD-1..MD-3, MA) → ADR-0149 | CONV-05 |
| 0133 Visibility Model | **Major overlap** — visibility governs discovery (DM estate) → ADR-0146 | CONV-02 |
| 0134 Federation Trust and Governance Alignment Model | **Major overlap** — FT/M-1..M-4 → ADR-0148 | CONV-04 |
| 0135 Bridge Lattice Pattern | **Major overlap** — cross-estate (XE-1..XE-5) → ADR-0148 | CONV-04 |
| 0140 Canonical Lattice Object Schema | Consumed — REG estate inputs → ADR-0147 | CONV-03 |
| 0141 Governance Framework Implementation Form | Consumed → ADR-0147 | CONV-03 |
| 0142 Distributed Fabric Foundations | **Major overlap** — fabric/node/authority vocabulary read through DT-1/DT-2; TD-7R plane discipline → ADR-0145 (+CONV-05) | CONV-01, CONV-05 |
| 0143 Node and Mesh Membership Model | **Major overlap** — Node = Authority Domain (DT-2); participant classes → ADR-0145, ADR-0149 | CONV-01, CONV-05 |
| 0144 Placement Policy Framework | **Major overlap (conflict-flagged — see H-1)** — mesh-plane placement boundary, nil authority → ADR-0149; records correction note routes F10-OQ3..OQ6 to resolved-at-ratified-plane | CONV-05 |
| 0151 Registry Identity Model | Consumed — L1/L2 layers, REG-1 surface → ADR-0146 / ADR-0147 | CONV-02, CONV-03 |
| 0152 Registry Addressability Model | **Major overlap** — AM four-layer model governs scheme/authority discipline → ADR-0146 | CONV-02 |
| 0153 Registry Resolution Model | **Major overlap** — locator plane, DM chain terminus → ADR-0146, ADR-0147 | CONV-02, CONV-03 |
| 0154 Resolution Overlay Reconciliation | Consumed → ADR-0147 | CONV-03 |
| 0155 Federation Architecture Model | **Major overlap** — FD-1..FD-4 governing doctrine, FED-4 admission test → ADR-0148 | CONV-04 |
| 0156 Registry Discovery Model | **Major overlap** → ADR-0146, ADR-0147 | CONV-02, CONV-03 |
| 0157 Registry Trust and Provenance Model | **Major overlap** — trust-object mapping → ADR-0148 | CONV-04 |
| 0158 Registry Family Governance Model | **Major overlap** — REG-6/REG-7/REG-8 → ADR-0147 | CONV-03 |
| 0159 Registry Family Federation Model | **Major overlap** — structural-only participation → ADR-0147, ADR-0148 | CONV-03, CONV-04 |
| Memory family (0107–0111, 0113–0114) | None — no F:12 determination touches their doctrine | — |
| Relationship storage (0120, 0139) | None | — |
| Engram / Understanding cores (0122, 0123) | Context only (mesh re-evaluation consumers) → ADR-0149 | CONV-05 |
| Preservation (0137), Lifecycle (0136), Operational governance (0138) | None / partial (Lattice 1.0 includes them as realised substance, LD-1) → ADR-0150 | CONV-06 |
| CAND-0146 (unpromoted candidate) | None — distinct namespace per AD-NR-4; governed by DA-FC-18 (AD-NR-5) | — |
| CAND-0160/0161 | Partial — realisation inputs consumed by REG estate → ADR-0147 | CONV-03 |

## 4. Major-Overlap Records (the 19 must-read-through-F:12 records)

Per ADR-CONVERGENCE-d3 §5: **ADR-0126, 0127, 0128, 0129, 0130, 0132, 0133, 0134, 0135, 0142, 0143, 0144 (conflict-flagged), 0152, 0153, 0155, 0156, 0157, 0158, 0159**. Each is mapped to its convergence target in §3 above and carries no content change; the convergence ADR is the preferred retrieval entry point for their subject areas.

**Completely superseded at corpus level:** 0008/0046 federation-readiness doctrine (by the FD estate) and 0014 (previously retired). H-2 marks 0008.

## 5. Convergence ADR Dependency Chain

`ADR-0145 → ADR-0146 → ADR-0147 → ADR-0148 → ADR-0149 → ADR-0150`

Dependency is architectural, not numerical (AD-NR-3, AD-NR-8): ADR-0146 depends on ADR-0145; ADR-0147 on ADR-0145/0146; ADR-0148 on ADR-0145/0147; ADR-0149 on ADR-0145/0148; ADR-0150 consumes all five as the terminal umbrella and the F:13 entry citation.

## 6. Retrieval Rule (Discovery Contract)

For any subject-area query, the retrieval preference order is:

1. The **convergence ADR** for the subject area (CONV-01..06) — preferred entry point once ratified.
2. The **F:12 deliverable estate** in `.fugue/history/.../Tranche-12-.../` — authoritative determination text, cited by the convergence ADRs.
3. The **legacy ADR** — retained as historical provenance, read through the convergence pointer it carries.

Legacy records remain discoverable through the pointers added under H-2/H-3 and the `docs/adr/README.md` "Governing Doctrine (Convergence)" section (H-4). No convergence ADR introduces new doctrine (AC-CONV-X-3); every promoted determination traces to its originating F:12 deliverable and accepting review act (AC-CONV-X-1), and every superseded source remains discoverable by pointer (AC-CONV-X-2).

## 7. Provenance

- AUTHORITY-ADR-CONVERGENCE-01 (commissioning authority; §12 requires this crosswalk)
- AUTHORITY-ADR-NUMBERING-RECONCILIATION-01 (identifier reservation AD-NR-1..AD-NR-5; governance rules AD-NR-6..AD-NR-8)
- ADR-CONVERGENCE-d1..d6 (the underlying analysis; d3 is the source of the overlap grades and the 19-record verdict)
- ADR-0145..ADR-0150 (the mapped convergence estate, docs/adr/)
- RECORDS-CORRECTION-DF-C-ADR-0144-01 (the H-1 conflict-flag resolution mapped here at §3, ADR-0144 row)
