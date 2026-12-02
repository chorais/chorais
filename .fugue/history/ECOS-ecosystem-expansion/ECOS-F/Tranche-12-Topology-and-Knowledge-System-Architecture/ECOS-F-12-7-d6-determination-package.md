# ECOS-F-12-7-d6 — Determination Package

**Work Unit:** ECOS-F:12:7 — Mesh Determination
**Record class:** Architectural determination package (review-ready; ineffective until AUTHORITY-ECOS-F-12-7-REVIEW-01 accepts — charter §5.3).
**Consumes:** d1..d5 of this work unit; the full estate listed in the ECOS-F-12-7-d1 header.
**Decision principles (commission §7):** compliance recorded in §7 below.
**Terminology (Annex D v2):** bare "topology" qualified throughout.
**Closure discipline:** under AD-12-0-R2 all dispositions are RECOMMENDATIONS; effect only on review acceptance.

---

## 1. Consolidated Determination Register

```text
MESH-DEFINITION ESTATE (d1):
  MD-1   Mesh = the operational coordination context of a single
         logical fabric instance; intra-fabric; below the
         authority boundary and below the trust boundary; nil
         authority.                              [answers MQ-1, MQ-2]
  MD-2   Eleven negations (MD-2.1..MD-2.11): not an authority,
         not an authority surface, not a topology node
         (authority-boundary sense), not a federation
         participant, not a trust surface, not a membership
         scope, not a fabric class, not governance, not a
         transfer mechanism, not first-class, not a deployment
         doctrine.                          [MQ-3, MQ-5, MQ-9, MQ-11]
  MD-3   Mesh-scope boundary (FED-4 mirror): mesh doctrine
         governs wherever NO authority boundary is crossed;
         federation doctrine wherever one is. Jointly exhaustive
         with FD-3; completes TR-2's content boundary. [MQ-2, MQ-6]
  MD-4   Elevation test run and failed on all three questions —
         Mesh NOT a first-class construct; designation over the
         ratified DF-cluster constructs.               [MQ-12]
  MD-5   Vocabulary discipline: mesh = MD-1 sense;
         "mesh-authoritative" = responsibility-plane reading
         (MA-2); "mesh trust" is not estate vocabulary. [MQ-7]

MESH-AUTHORITY ESTATE (d2):
  MA-1   Four-part authority-axis statement for the mesh layer:
         authority does not live there; lives in Authority
         Domains (DT-2); nothing exercised; every conferral/
         transfer/acceptance/gating act prohibited. [MQ-8, MQ-10,
         MQ-11]
  MA-2   C-3 resolution: three-plane separation — State
         (IA-01, records authoritative for state), Responsibility
         (mesh-authoritative = stewardship duty), Authority
         (Authority Domains only). Not vocabulary-only; rests on
         ratified negative doctrine + six accepted determinations.
  MA-3   Complete mesh-layer holdings inventory — membership,
         advertisement, discovery, lease indicators,
         stewardship responsibilities, re-evaluation: all
         behaviour/standing grade, none authority-bearing.
  MA-4   Positive-attribution inventory completed at the final
         architectural plane; TR-10 mesh-layer component
         determined; architectural layer of TR-10 closed.

FEDERATION-MESH ESTATE (d3):
  MF-1   Plane comparison: mesh intra-fabric / federation
         cross-boundary; seam confirmed from both sides
         (MD-3 + FD-3).                               [MQ-6]
  MF-2   Participant comparison: standing-and-lifecycle model vs
         Authority-Domain-only three-gate admission; no
         conversion path; meshes are implementation-class shapes
         (ADR-0155).
  MF-3   Registries participate in mesh as artefacts, never
         authority sources; IA-09 §3.3 meaning-authority
         preserved; FE-2 unchanged.
  MF-4   Null crossing inventory: nothing crosses via the mesh;
         all cross-boundary movement is federation/exchange
         doctrine. MQ-9 answered YES.

TRUST-MESH ESTATE (d4):
  MT-1   No trust posture at the mesh layer; one-way membership →
         trust candidate-evidence contract (ADR-0143 D-7). [MQ-7]
  MT-2   M-1..M-4 applied at the mesh layer; mesh-layer trust
         vocabulary = Vocabulary A (fabric plane, ADR-0134);
         TR-6 chain completed at its final plane.
  MT-3   Cross-mesh: local reassessment only, never verdict
         import (ADR-0132 D-8); coordination without
         adjudication.
  MT-4   Four-part authority-axis statement for the trust
         dimension of the mesh layer.

DISPOSITIONS (d5 — RECOMMENDATION-GRADE, AD-12-0-R2):
  C-3    RESOLVED-BY-PLANE-SEPARATION (MA-2).
  TR-1   RESOLVED-NEGATIVE / DISPROVEN (three grounds).  [MQ-4: NO]
  TR-2   RESOLVED (content boundary = MD-3).
  TR-10  REMAINS OPEN — architectural component determined;
         residual routed to GOV (assignments, mandates,
         AUTH-HOLD-01, TEN-03).
  AC-1   DISCHARGED — AD-12-1-R2 satisfied in full.
  AC-5   SATISFIED at the architectural layer (GOV residual
         shares TR-10 route).
  F12-RFC-REG-01   unchanged; final closure at :12:8.
```

## 2. Acceptance Criteria Compliance (commission §10)

| AC | Requirement | Status | Grounds |
|---|---|---|---|
| AC-12-7-1 | Mesh determined | SATISFIED | MD-1..MD-5 |
| AC-12-7-2 | Mesh authority posture determined | SATISFIED | MA-1..MA-4, MT-4 |
| AC-12-7-3 | Mesh/federation relationship determined | SATISFIED | MF-1..MF-4, MD-3 |
| AC-12-7-4 | C-3 dispositioned | SATISFIED | d5 §1 (RESOLVED-BY-PLANE-SEPARATION, recommended) |
| AC-12-7-5 | TR-1 dispositioned | SATISFIED | d5 §2 (DISPROVEN, recommended) |
| AC-12-7-6 | TR-2 dispositioned | SATISFIED | d5 §3 (RESOLVED, recommended) |
| AC-12-7-7 | TR-10 dispositioned | SATISFIED | d5 §4 (architectural component determined; OPEN → GOV) |
| AC-12-7-8 | AC-1 answered | SATISFIED | d5 §5 (DISCHARGED, recommended) |
| AC-12-7-9 | AC-5 answered | SATISFIED | d5 §5 (satisfied at architectural layer, recommended) |
| AC-12-7-10 | Authority-axis completeness | SATISFIED | MA-1, MT-4 + statement in every determination section |

## 3. Commission §11 Review-Checklist Answers

```text
□ What is Mesh?                MD-1: the intra-fabric operational
                               coordination context of a single
                               logical fabric instance.
□ Is Mesh a first-class        NO — MD-4; designation over ratified
  construct?                   DF-cluster constructs.
□ Does Mesh introduce          NO — MA-1/MA-3/MT-4; nil authority,
  authority?                   every conferral act prohibited.
□ Does C-3 survive?            NO — resolved by three-plane
                               separation (MA-2), recommended.
□ Does TR-1 survive?           NO — disproven on three grounds (d5 §2).
□ Does TR-2 survive?           NO — resolved by MD-3; jointly
                               exhaustive with FD-3.
□ Does TR-10 survive?          YES, in residual form only — the
                               architectural layer is closed across
                               all seven F:12 planes; the remaining
                               mechanics are GOV-owned (assignments,
                               mandates, AUTH-HOLD-01, TEN-03).
□ What remains for :12:8?      C-12 (sole open contradiction);
                               F12-RFC-REG-01 final closure; Lattice
                               1.0 completeness and terminal-state
                               determination; deferred-concern
                               accounting — including F10-OQ3
                               (re-evaluation deployment model,
                               Deferred/UNASSIGNED — must not be
                               silently claimed), F10-OQ1
                               (RegistryHub), F10-OQ8 (distributed
                               governance integration), and DF-C
                               placement doctrine (bound, not
                               commissioned).
```

## 4. Authority-Axis Consolidation (whole-estate, post-:12:7)

```text
WHERE AUTHORITY DOES NOT LIVE: not in sub-lattices (:12:2), not in
addresses or locators (:12:3), not in discovery (:12:3), not in
registries as sources (:12:4), not in collections, families or
bridges (:12:2/:12:4), not in collaboration instruments (:12:5),
not in federation mechanisms (:12:6), and — determined here — not
at the mesh layer in any holding, record, event or capability
(MA-1/MA-3).

WHERE AUTHORITY DOES LIVE: in Authority Domains alone (DT-2,
:12:1), role-based with identity-based attribution (ADR-0124),
exercised as Recorded Exercises Of Ratified Authority (ADR-0141),
with meaning authority at the owning registry (REG-15) and trust
authority in competent local governance (FT-3).

WHAT AUTHORITY IS EXERCISED: by Authority Domains and their
governance organs only — at the mesh layer, NOTHING.

WHAT AUTHORITY IS PROHIBITED: at the mesh layer, every conferral,
transfer, acceptance, gating, trust-posture and verdict-import
act (MA-1(iv), MD-2, MF-4, MT-3); programme-wide, every
unattributed instrument (AD-12-5-R1) and every mechanism-to-
authority inference (DP-12-5-1..DP-12-5-4).
```

## 5. Handoffs

- **To :12:8 (Lattice 1.0 Completeness and Terminal-State Determination):** C-12 (sole open contradiction, on acceptance of C-3); F12-RFC-REG-01 final closure; the completed plane-by-plane authority-attribution inventory (§4); deferred-concern accounting obligations (F10-OQ3/F10-OQ1/F10-OQ8, DF-C); the terminology estate (MD-5, TD-7R, Annex D v2).
- **To GOV:** the TR-10 residual (authority assignments, mandates, authorisation instruments — AUTH-HOLD-01; TEN-03 governance workstream); the AC-5 governance-mechanics residual (same route); the TR-5 records-hygiene note (standing).
- **To F:13 (per charter boundary):** implementation-grade realisation of the determined mesh behaviours remains outside F:12; no F:13 authority exercised here.

## 6. Restriction Compliance (commission §12)

Not reopened: topology, addressability, discovery, registry architecture, collaboration boundary, federation — each consumed as binding doctrine; the seam determinations (MD-3, MF-1) define boundaries without re-deciding either side. Not implemented: no mesh capability, no runtime topology, no protocol specification, no record class created. No F:13 authority exercised. Register Revision 14 untouched; the thirteen pauses remain UNLIFTED; protected-concept Topology untouched.

## 7. Decision-Principle Compliance (commission §7)

DT-1/DT-2/DT-6: affirmed at MA-1/MA-2 (authority plane untouched; MD-2.3). AA-1..AA-6 and DM-1..DM-10: extended, not violated (MD-2.2's non-conferral mirrors AA/DM doctrine at the mesh plane). REG-10: preserved (MF-3). CB-3: preserved (MD-2.4, MF-2 — federation participants are Authority Domains). FD-2: preserved (MF-4 — no transfer at the mesh layer). DP-12-5-10: satisfied via the four-part statements in every determination section (MA-1, MT-4 and the per-section authority statements).

## 8. Inputs

As recorded in the ECOS-F-12-7-d1 header; d2..d5 input notes enumerate the clause-grade consumption. No new inputs were introduced after d1.

## 9. TR-13 Digest-Depth Statement

Every determination in this package rests on inputs consumed at full-record grade (two independent full-record digests of ADR-0142, ADR-0143, ADR-0132, IA-09, ADR-0141, the C-3 record and the TR-1/TR-2/TR-10 register entries, cross-checked against the :12:1..:12:6 accepted estates) with candidate-grade material (F:10 model, interview corpus) used for corroboration only. No determination rests on summary-grade consumption of a load-bearing input.
