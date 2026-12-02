# ECOS-F:12:A — D-2: Routed Concern Catalogue

**Tranche:** ECOS-F:12 — Topology and Knowledge-System Architecture
**Work unit:** ECOS-F:12:A — Deferred Concern and Future-Scope Analysis
**Commissioned by:** AUTHORITY-ECOS-F-12-ANALYSIS-COMMISSION-01 (AD-12-A-1)
**Deliverable:** D-2 of D-1..D-6 (commission §4)
**Date:** 2026-12-01
**Classification:** Recommendation-grade discovery artefact — NOT doctrine, NOT architecture approval, NOT a tranche charter (commission §7 restrictions observed)

---

## 0. Purpose and Method

This catalogue reviews all concerns **routed** into the F:12 review domain
from prior tranches, pause reviews, authority reviews, validation findings
and certification findings, per commission §3.B. Routing ≠ lift: no routed
concern carries authority; a routed concern is a review obligation that
F:12 must consider, not a capability F:12 may realise. Thirteen standing
pauses remain UNLIFTED (verified — none names F:12); Register Revision 14;
lattice untouched at `56e0536`.

---

## 1. Routing inventory by source

### 1.1 From AUTHORITY-ECOS-F-12-MANDATE-REVISION-01 (primary mandate)

The mandate revision (filed at the ECOS-F programme-record root) re-frames
F:12 as the **Foundational Completion Review Domain** and routes three
capability groups and one boundary item:

| Routing | Content | Recorded source |
|---|---|---|
| **F12-A** | Identity, Snapshot Runtime, Sub-Lattice Realisation, B-13 | AUTHORITY-ECOS-F-12-MANDATE-REVISION-01 (group structure) |
| **F12-B** | Sub-Lattice Discovery, Trust Boundaries, Consumption, Lineage, Replay | same |
| **F12-C** | Concurrency, Sharding, Snapshot Distribution, Runtime Scale Controls — "not presently assumed foundational" | same |
| **§5 Sub-Lattice definition** | Explicit non-scope: Distributed Execution, Agent Coordination, Workflow Orchestration, Chorais | same, §5 |
| **§6 Governing Distinction** | Mesh Capability ≠ Distributed Execution — "the ability to reason about multiple lattices does not imply the ability to execute across multiple lattices. Future reviews shall preserve this distinction." | same, §6 (verified verbatim L226–246) |
| **Risks L2-R-1..R-4** | Lattice 2.0 dependency; abandonment risk; ineffective scaling; lock-in | same |

### 1.2 From F:11

| Routing | Content | Recorded source | Posture |
|---|---|---|---|
| **OP-7..OP-11** | F:12-routed review concerns (identified in the F:11 definition estate's OP enumeration; excluded from F:11 specification, realisation, verification and certification by commission and review acts) | AUTHORITY-ECOS-F-11-COMMISSION-01 / AUTHORITY-ECOS-F-11-2-COMMISSION-01 §6 / AUTHORITY-ECOS-F-11-3-REVIEW-01 RF-11-3-3 | Identification only — Routing ≠ Lift (RG-3 posture preserved) |
| **F12-RFC-REG-01** | Federated Registry Architecture — see D-1 DC-1 | AD-11-3-R7; AD-M11-7; AD-CLOSE-1; SD-CLOSE-2 | IDENTIFIED · DEFERRED · NON-BLOCKING; routed INTO the opened F:12 review domain |
| **RC-11-1..RC-11-3** | Restart-chain re-execution obligation on every Store-semantics change (M11-11 binding) | AD-11-3-R1; ratified AD-11-2-R3 | In force — inherited by any F:12 realisation |
| **FL-11-1** | SP-4 non-assessment pattern obligation on any future observability/operational-record capability | AD-11-4-R4 | Standing design obligation |
| **SIF-1 clarification** | Schema-level retirement-marker standardisation requires CR-8 governance | AD-11-3-R2 | Routing obligation (CR-8), not an F:12 defect |
| **GE-13 / RM-12 / DEL-6 refusals** | Single-node refusal (enumeration); no repository operation mutates the register; purge routing (delete records retirement, never physical erasure) | F:11 specification estate (OC/GE/RM/DEL families, AD-11-2-R6) | Governing constraints F:12 inherits |
| **RM-5 / RM-6** | Registry posture never grants authority; record truth resolves register divergence | F:11:2 review RF-11-2-10 | Governing doctrine for any Registry Mode evolution |

### 1.3 From F:10

| Routing | Content | Recorded source | Posture |
|---|---|---|---|
| **HN-1** | Identity (F12-A): packaging/distribution may later need signed-artefact provenance; PS-6 admits it without foreclosing design | `ECOS-F-10-0-d8-authority-recommendation-package.md` §6; refreshed against realised surfaces in `ECOS-F-10-4-d7-certification-package.md` §3 | Identification-only (FL-4) |
| **HN-2** | Sub-Lattice (F12-B): distribution integrity records may later need estate-scoped naming; PS-5/PS-6 must not assume a singleton estate | same sources | Identification-only (FL-4) |
| **HN-3** | Snapshot Runtime (F12-A): artefact reproducibility discipline preserves the future snapshot-runtime option without prejudging semantics | same sources | Identification-only (FL-4) |
| **VF-1, VF-2** | Validation findings routed to **RC Lifecycle Assurance** | F:10 :10:V-01 review | NOT F:12-routed — recorded for completeness; outside F:12 scope |
| **VF-3** | POST-1.0 routing | same | NOT F:12-routed |
| **VF-4** | GOV clarification | same | NOT F:12-routed |
| **FL-1..FL-5** | F:10 limitations (digest-depth FL-1/FL-C-1; M8-10 posture FL-2; harness disclosure FL-3; HN identification-only FL-4; registration decision FL-5/DP-1) | `ECOS-F-10-5-d5-findings-and-limitations-register.md` §2 | Carried; FL-5/DP-1 dispositioned via DP-V-4 (D-1 DC-2) |
| **ISR-01 SRF-1..SRF-15** | Standing positions from the F:10 Interim Standing Review (`AUTHORITY-ECOS-F-10-ISR-01.md` + ISR-REVIEW-01) — precedent-only posture per F:11 act BC-11-1 | F:10 estate | Precedent-only; consulted, not binding |
| **Mandate §8** | F:10 may identify F:12 interactions but may not realise them | consumed by F:10 act §8 (F:10 DECOR routed-items table) | Satisfied; identification lineage HN-1..HN-3 |

### 1.4 From pause reviews — thirteen standing pauses

The canonical thirteen-pause list (carried through POST-7-RESTART and every
subsequent tranche): ADR-RX-01; cluster execution/activation ungranted;
xm8 freeze; HITL-3 sentinel; O-R10; certified-surface (AD-ECOS-D-5-CS-01);
byte-identity; six-peer-root; protected areas; SD-1 PostgreSQL; TA-01 D-7
sharding; ADR-0137 snapshot; IA-01 concurrency.

**Verified:** none of the thirteen names F:12 as its lift condition. The
F:12 opening act (AD-12-OPEN-4) does not lift any pause; the analysis
commission does not lift any pause. The TA-01 D-7 sharding and IA-01
concurrency pauses are **adjacent** to F12-C concerns (sharding,
concurrency) — the D-6 recommendation must present any F12-C consideration
as pause-gated, never pause-lifting.

### 1.5 From validation and certification findings (F:11)

| Routing | Content | Posture |
|---|---|---|
| VF-V-2, VF-V-3 | Informational verification findings — reviewed, no Authority action (AD-11-4-R4 frame) | Closed; no routing |
| VF-11-6-A/B/C | Informational validation findings — "do not alter validation conclusions and require no routing action" (AD-11-6-R4) | Closed; no routing |
| CC-11-A..H | Certification checklist dispositions — all SATISFIED (AD-11-5-R5) | Closed |
| Review-chain consistency | Definition → Specification → Realisation → Verification → Certification audited consistent (AD-11-5-R7) | Closed — no orphan determination routed to F:12 |

---

## 3. Routing consolidation for F:12 review

Consolidated, the routed estate gives F:12 **four obligation classes**:

1. **Review obligations (must consider):** F12-A/B/C groups; F12-RFC-REG-01
   capability areas; OP-7..OP-11; HN-1..HN-3; L2-R-1..R-4 risks.
2. **Preservation obligations (must respect):** §6 Mesh ≠ Distributed
   Execution distinction; §5 Sub-Lattice non-scope; RM-5/RM-6/RM-12
   registry doctrine; GE-13 single-node posture; SP-4 non-assessment
   pattern (FL-11-1); D-CON-1 cornerstones CR-5/CR-8.
3. **Procedural obligations (must trigger):** RC-11-1..RC-11-3 restart
   chain on any Store-semantics change; CR-8 governance for schema-level
   contract change; pause-gating for all F12-C-adjacent work.
4. **Separable decisions (should not be bundled):** DP-1/DP-V-4 Register
   registration decision (routine Register governance, not architecture).

---

## 4. Catalogue completeness statement

All routing sources nominated by commission §3.B were reviewed: F:10 (full
work-unit estate plus ISR), F:11 (full assurance chain), pause reviews
(thirteen-pause canonical list), authority reviews (mandate revision,
opening act), validation findings (:10:V-01, :11:6) and certification
findings (:10:5, :11:5). No routed concern was found that does not appear
above. Two classes of prior findings (VF-1/VF-2 lifecycle assurance,
VF-3 POST-1.0, VF-4 GOV) were confirmed as routed to domains **other than**
F:12 and are recorded here only to demonstrate completeness.

*End of ECOS-F-12-A-d2-routed-concern-catalogue.md — recommendation-grade; awaiting Authority review per SD-12-A-1.*
