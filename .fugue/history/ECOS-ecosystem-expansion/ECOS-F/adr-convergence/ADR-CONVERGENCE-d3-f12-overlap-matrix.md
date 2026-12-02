# ADR-CONVERGENCE-d3 — F:12 Overlap Matrix

**Deliverable:** D-3 of 6 · Analysis-only.
**Consumes:** D-1/D-2; accepted F:12 estate — :12:1 Topology (DT-1/DT-2/DT-6), :12:2 Sub-Lattice (TD-7R, AC-2 negative), :12:3 Addressing & Discovery (AM-1..AM-8, DM-1..DM-10, AKS-1..AKS-6, AA-1..AA-6), :12:4 Registry Architecture (REG-1..REG-18), :12:5 Collaboration Boundary (CB-1..CB-7, AB-1..AB-5, XE-1..XE-5), :12:6 Federation (FD-1..FD-4, FP-1..FP-5, FE-1..FE-4, FT-1..FT-4, M-1..M-4), :12:7 Mesh (MD-1..MD-5, MA-1..MA-4), :12:8 Completeness (LD-1..LD-3, CRC, D-1..D-5, F12-RFC-REG-01 closed).

## 1. Overlap Grades

| Grade | Meaning |
|---|---|
| None | No subject-matter contact with F:12 |
| Partial | Shares a plane or vocabulary with F:12 but F:12 does not determine its subject |
| Major | F:12 determines the governing doctrine of the subject; the ADR must be read through F:12 |
| Superseded | F:12 (or F:12-consumed ratified doctrine) has replaced the record's governing content |

Terminology discipline: "topology" below means the authority-boundary sense (DT-1); Addressable Knowledge Space is used per AKS except under TD-7R scoping.

---

## 2. Candidate Mains ↔ F:12 Work Units

| Candidate (promoted ADR) | :12:1 Topology | :12:2 Sub-Lattice | :12:3 Addr/Disc | :12:4 Registry | :12:5 Collab | :12:6 Fed | :12:7 Mesh | :12:8 1.0 | Grade | F:12 units responsible |
|---|---|---|---|---|---|---|---|---|---|---|
| CAND-0107..0110 → ADR-0107..0110 (memory separation/boundaries) | – | – | – | – | – | – | – | – | None | — |
| CAND-0111 → ADR-0111 (identity carriage) | Partial (identity vs L1 Identity) | – | Partial | – | – | – | – | – | Partial | :12:3 (AM-1 L1 layer only) |
| CAND-0112 → ADR-0112 (memory space topology) | Partial (word "topology"; DT-1 discipline applies to interpretation) | – | – | – | – | – | – | – | Partial | :12:1 (DT-1 vocabulary rule) |
| CAND-0113/0114 → ADR-0113/0114 (memory lifecycle/provider capability) | – | – | – | – | – | – | – | – | None | — |
| CAND-0115 → ADR-0115 (ontology stewardship) | – | – | – | Partial (meaning plane context) | – | – | – | Partial (1.0 includes knowledge system) | Partial | :12:4 (REG-14 layering), :12:8 (LD-1) |
| CAND-0116..0119 → ADR-0116..0119 (assertion/fact/relationship/vocabulary) | – | – | – | Partial | – | – | – | Partial | Partial | :12:4, :12:8 |
| CAND-0120/0121 → ADR-0120/0139 (relationship storage/aggregates) | – | – | – | – | – | – | – | – | None | — |
| CAND-0122 → ADR-0121 (perspective/lens registry model) | – | – | – | Partial (registry-plane vocabulary) | – | – | – | – | Partial | :12:4 |
| CAND-0123/0124 → ADR-0122/0123 (engram/understanding) | – | – | – | – | – | – | Partial (mesh re-evaluation consumers) | – | Partial | :12:7 (MD-1 context only) |
| CAND-0126 → ADR-0124 (governance stewardship) | Partial (authority vocabulary) | – | – | Partial | Partial (governance instruments) | – | – | Partial | Partial | :12:1, :12:4, :12:5 |
| CAND-0128 → ADR-0125 (collection model) | – | – | Partial (AKS composition inputs) | Partial (collections vs registries, CQ-4 of :12:4) | Partial | – | – | Partial | Partial | :12:3 (AKS), :12:4, :12:8 |
| CAND-0130 → ADR-0126 (discovery model) | – | – | **Major** | Partial | – | Partial | – | Partial | **Major** | :12:3 (DM-1..DM-10 governing chain) |
| CAND-0131/0132 → ADR-0127/0128 (discovery context/ranking) | – | – | **Major** | – | – | – | – | – | **Major** | :12:3 |
| CAND-0134 → ADR-0129 (distributed discovery) | – | – | **Major** | – | Partial | **Major** | – | Partial | **Major** | :12:3, :12:6 (FD/FP/FE) |
| CAND-0135 → ADR-0130 (federated discovery exchange) | Partial (XB-6 authority boundary) | – | Partial | – | **Major** (cross-boundary instruments) | **Major** | – | Partial | **Major** | :12:5 (AB/XE), :12:6 |
| CAND-0136 → ADR-0131 (discovery analytics) | – | – | Partial | – | – | – | – | – | Partial | :12:3 |
| CAND-0137 → ADR-0132 (mesh re-evaluation) | – | – | Partial | – | – | Partial (cross-mesh) | **Major** | Partial | **Major** | :12:7 (MD-1..MD-3, MA) |
| CAND-0139 → ADR-0133 (visibility model) | – | – | **Major** (visibility governs discovery) | – | Partial | – | – | Partial | **Major** | :12:3 (DM estate) |
| CAND-0140 → ADR-0134 (federation trust/governance alignment) | – | – | – | – | **Major** | **Major** | Partial | Partial | **Major** | :12:5, :12:6 (FT/M-1..M-4) |
| CAND-0141 → ADR-0135 (bridge lattice pattern) | Partial | – | – | – | **Major** (cross-estate) | **Major** | – | Partial | **Major** | :12:5 (XE-1..XE-5), :12:6 |
| CAND-0143 → ADR-0136 (lifecycle/tiering) | – | – | – | – | – | – | – | Partial | Partial | :12:8 |
| CAND-0144 → ADR-0137 (preservation) | – | – | – | – | – | – | – | – | None | — |
| CAND-0145 → ADR-0138 (operational governance) | – | – | – | – | – | – | – | Partial | Partial | :12:8 (realisation-plane) |
| CAND-0149 → ADR-0141 (governance framework form) | Partial | – | – | Partial | – | – | – | Partial | Partial | :12:1, :12:4 |
| CAND-0150 → ADR-0140 (canonical object schema) | – | – | – | Partial | – | – | – | Partial | Partial | :12:4, :12:8 |
| DF-A → ADR-0142 (distributed fabric foundations) | **Major** (fabric/node/authority vocabulary must be read through DT-1/DT-2) | **Major** (TD-7R plane discipline) | Partial | – | Partial | Partial | **Major** | Partial | **Major** | :12:1, :12:2, :12:7 |
| DF-B → ADR-0143 (node/mesh membership) | **Major** (Node = Authority Domain, DT-2) | – | – | – | Partial | **Major** (participant classes) | **Major** | Partial | **Major** | :12:1, :12:6, :12:7 |
| DF-C → ADR-0144 (placement policy) | Partial | – | – | – | – | – | **Major** (mesh-plane placement boundary; nil authority confirmed) | Partial | Major (with conflict — §4) | :12:7 |
| CAND-0146 (unpromoted) | – | – | – | – | – | – | – | – | None | — |
| CAND-0160/0161 | – | – | – | Partial (realisation inputs) | – | – | – | – | Partial | :12:4 (REG estate consumed) |

### 2.1 CAND-0151..0159 packages → promoted ADR-0151..0159

| Promoted ADR | Grade | F:12 units responsible |
|---|---|---|
| ADR-0151 Registry Identity Model | Partial | :12:3 (L1/L2 layers), :12:4 (REG-1 meaning-plane surface) |
| ADR-0152 Registry Addressability Model | **Major** | :12:3 (AM-1..AM-8 four-layer model governs scheme/authority discipline) |
| ADR-0153 Registry Resolution Model | **Major** | :12:3 (locator plane, DM chain terminus) + :12:4 |
| ADR-0154 Resolution Overlay Reconciliation | Partial | :12:3, :12:4 |
| ADR-0155 Federation Architecture Model | **Major** | :12:5 (CB/AB/XE) + :12:6 (FD-1..FD-4 is governing doctrine; FED-4 admission test) |
| ADR-0156 Registry Discovery Model | **Major** | :12:3 (DM chain) + :12:4 |
| ADR-0157 Registry Trust & Provenance Model | **Major** | :12:6 (FT-1..FT-4, M-1..M-4 trust-object mapping) |
| ADR-0158 Registry Family Governance Model | **Major** | :12:4 (REG-6/REG-7 — families own/grant/transfer nothing; REG-8 ownership model) |
| ADR-0159 Registry Family Federation Model | **Major** | :12:4 + :12:6 (structural-only participation) |

---

## 3. Legacy Corpus ↔ F:12 (condensed)

| Corpus band | Grade | Responsible units | Note |
|---|---|---|---|
| 0001–0009 registry core | **Major** (conflicting doctrine — see D-5) | :12:4 | Legacy registry doctrine largely *Proposed*-status; redefined by REG-1..REG-18 |
| 0008/0046 federation-readiness | **Superseded** | :12:6 | 0046 already `# Superseded ADR` (FED-1); 0008 same title, superseded by adopted federation doctrine and now by FD estate |
| 0047–0052 federation/scena band | Partial | :12:6 | Federation-adjacent vocabulary predating FD doctrine |
| 0095–0099 semantic-resolution foundation | **Major** | :12:3, :12:4 | Resolution/registry doctrine predating AM/DM/REG estates |
| 0105–0106 provenance-trust / chord query surfaces | Partial | :12:3, :12:6 | Trust vocabulary alignment (TR-6 → M-1..M-4) applies |

---

## 4. Special Entries

**DF-C / ADR-0144 (Major, with conflict):** Overlaps :12:7 (mesh-plane placement; placement exercises no authority — consistent with MA-1..MA-4). **Conflict:** :12:8-d3 and :12:7-d6 account F10-OQ3 (and DF-C itself) as deferred/unassigned/uncommissioned although ADR-0144 (Ratified 2026-11-13, pre-dating both reviews) resolved F10-OQ3..OQ6. Doctrinally compatible; records-hygiene conflict per D-2 §5. Cited under both :12:7 and :12:8 in the matrix above with the conflict flag.

**AKS-family constructs (collections/discovery/visibility candidates):** :12:3 determined Addressable Knowledge Space remains a composition (AKS-1..AKS-6; AD-12-5-R2). No candidate proposed elevation, so no candidate is superseded *by* the elevation rejection; the composition posture constrains interpretation of ADR-0125/0126/0133 jointly.

**Unoverlapping families:** memory (0107–0114 minus 0111/0112 partials), relationship storage (0120/0139), engram/understanding cores, preservation (0137) — Lattice 1.0 includes them as realised knowledge-system substance (LD-1) but F:12 determines nothing about them.

---

## 5. Matrix Verdict

- **Completely superseded at corpus level:** 0008/0046 federation-readiness doctrine (by FD estate / FED-1), 0014 (already retired).
- **Major overlap (must be read through F:12):** ADR-0126, 0127, 0128, 0129, 0130, 0132, 0133, 0134, 0135, 0142, 0143, 0144 (conflict-flagged), 0152, 0153, 0155, 0156, 0157, 0158, 0159 — 19 records.
- **Partial overlap:** 15 records. **No overlap:** ~18 records plus CAND-0146.
- No promoted record's *ratified content* is invalidated by F:12; the overlap is interpretive (F:12 supplies governing authority/visibility/discovery discipline), except the legacy federation-readiness pair and the legacy registry core, where doctrine conflict is real (D-5).
