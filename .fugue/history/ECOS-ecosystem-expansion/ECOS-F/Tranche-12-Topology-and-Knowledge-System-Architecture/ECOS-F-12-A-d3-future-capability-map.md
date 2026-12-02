# ECOS-F:12:A — D-3: Future Capability Map

**Tranche:** ECOS-F:12 — Topology and Knowledge-System Architecture
**Work unit:** ECOS-F:12:A — Deferred Concern and Future-Scope Analysis
**Commissioned by:** AUTHORITY-ECOS-F-12-ANALYSIS-COMMISSION-01 (AD-12-A-1)
**Deliverable:** D-3 of D-1..D-6 (commission §4)
**Date:** 2026-12-01
**Classification:** Recommendation-grade discovery artefact — NOT doctrine, NOT architecture approval, NOT a tranche charter (commission §7 restrictions observed)

---

## 0. Purpose and Method

This map catalogues the fifteen candidate future capability areas nominated
by commission §3.C, cross-references each against the existing routing
estate (F12-A/B/C groups from AUTHORITY-ECOS-F-12-MANDATE-REVISION-01,
F12-RFC-REG-01 capability areas, opening act §4 review themes), and
sketches dependency structure. Nothing here approves architecture; the map
organises what F:12 must review. AD-12-OPEN-4 holds: federation, topology,
sub-lattices, mesh execution, registry families and registry federation
remain review subjects.

---

## 1. The fifteen areas, mapped

| # | Area (commission §3.C) | Mandate group | RFC/theme cross-reference | Prior estate contact points | Posture entering review |
|---|---|---|---|---|---|
| 1 | **Topology** | F12-A/B frame | Opening act §4 "Topology" | PATH-01 F:12 line ("Deferred / Pause-Lifted Capabilities"); no topology capability exists (SI-1 preserved everywhere) | Undefined concept — needs first definition |
| 2 | **Knowledge-System Separation** | Opening act §4 | Lattice vs Chorais boundary | Mandate revision §5: Chorais explicitly non-scope of Sub-Lattice | Boundary question — review-only |
| 3 | **Sub-Lattices** | **F12-A** (realisation) + **F12-B** (discovery, consumption, lineage, replay) | Mandate §5 definition exists with explicit non-scope | HN-2 (estate-scoped naming adjacency); F:10 RV-2 carried | Most-developed candidate: a definition exists; no realisation exists |
| 4 | **Addressing** | F12-B adjacency | Estate-scoped naming (HN-2) | F:10 estate-agnostic formats (DST-1..6 without singleton assumptions) | Gap: no addressing scheme exists anywhere in the estate |
| 5 | **Discovery** | F12-B | Mandate group; opening act §4 | F:6 discovery/query tranche delivered single-estate discovery | Prerequisite candidate for federation (see §3 dependency analysis) |
| 6 | **Registry Architecture** | F12-RFC-REG-01 core | Registry Conformance/Revision/Class Awareness exist; families/taxonomy/federation do not | RM-1..RM-12; RM-5/RM-6/RM-12 doctrine | Extends existing Registry Mode — strongest continuity with the certified estate |
| 7 | **Registry Families** | F12-RFC-REG-01 | "Multiple registry families" ambition recorded | Canonical Contract Register (Revision 14) | Requires CR-8-governed Register evolution |
| 8 | **Taxonomy Governance** | F12-RFC-REG-01 | Taxonomy Architecture named in RFC; Taxonomy Governance in opening act §4 | Class Awareness exists (F:11 RM estate) | Governance-layer review subject |
| 9 | **Federation** | F12-RFC-REG-01 | RFC: no cross-registry discovery, no cross-estate relationships | RM-12: no repository operation mutates the register; GE-13 single-node refusal | Most heavily constrained candidate; pause-adjacent (six-peer-root) |
| 10 | **Mesh Participation** | Mandate §6 distinction | AD-12-OPEN-3 hypothesis (review hypothesis, NOT doctrine) | Mesh ≠ Distributed Execution (§6 verbatim) | Constrained by the §6 distinction; likely downstream of discovery/federation |
| 11 | **Cross-Lattice Communication** | F12-B adjacency | Cross-Estate Relationships (RFC) | No cross-estate capability exists | Undefined — dependent on addressing + trust boundaries |
| 12 | **Cross-Lattice Governance** | F12-B adjacency | Registry Authority Delegation (RFC) | Authority always programme-local to date | Governance-gap area (D-4) |
| 13 | **Authority Delegation** | F12-B/RFC | "How is trust delegated?" (RFC authority question) | RM-5: registry posture never grants authority | Constitutional-touching; highest governance sensitivity |
| 14 | **Knowledge-System Discovery** | F12-B + §2 | Knowledge-System Collaboration theme | Single-estate discovery only (F:6) | Lattice ↔ Chorais alignment prerequisite |
| 15 | **Knowledge-System Collaboration / Lattice ↔ Chorais Alignment** | §2 + opening act §1 note | "increasing architectural alignment requirements between Lattice and Chorais" (opening act §1) | Mandate §5: Chorais non-scope of sub-lattices; Chorais is a separate knowledge system | End-state alignment question — likely spans tranches |

**F12-C areas not in the §3.C list but routed** (Concurrency, Sharding,
Snapshot Distribution, Runtime Scale Controls): recorded in D-2 §1.1 as
"not presently assumed foundational" — pause-adjacent (TA-01 D-7 sharding,
IA-01 concurrency). This map records them as **review-domain members, not
§3.C scope items**; the D-6 recommendation addresses their placement.

---

## 2. Dependency sketch (recommendation-grade, non-doctrinal)

The reviewed estate suggests the following dependency order — presented as
a hypothesis for Authority review, not as adopted architecture:

```mermaid
graph TD
    A[Topology definition] --> B[Sub-Lattice definition refinement]
    B --> C[Addressing scheme]
    C --> D[Estate-scoped discovery]
    D --> E[Registry architecture evolution]
    E --> F[Registry families / taxonomy]
    F --> G[Federation]
    G --> H[Mesh participation]
    C --> I[Trust boundaries]
    I --> J[Authority delegation / cross-lattice governance]
    D --> K[Knowledge-system discovery]
    K --> L[Lattice-Chorais alignment]
```

Reading: topology → sub-lattices → addressing/discovery → registry
architecture → federation → mesh is the **capability spine**; trust
boundaries, authority delegation and governance form the **governance
spine**; knowledge-system separation, discovery and Lattice ↔ Chorais
alignment form the **collaboration spine**. The three spines converge but
need not be sequenced identically.

---

## 3. Answering the §5 dependency questions (partial — consolidated in D-6)

- **"Can a coherent topology model be identified?"** — The estate contains
  the ingredients (mandate §5 sub-lattice definition; F:10 estate-agnostic
  formats; RM/GE refusals) but no unified topology model exists. The
  D-6 recommendation proposes that producing one — review-grade, not
  doctrinal — is the natural first F:12 charter outcome.
- **"Can mesh concerns be reduced to sub-lattice concerns lifted across
  trust boundaries?"** — This is AD-12-OPEN-3's hypothesis restated. The
  reviewed estate is *consistent* with the reduction (mandate §5 defines
  sub-lattices without mesh semantics; §6 separates mesh reasoning from
  execution) but nothing in the estate proves or disproves it. D-6
  recommends it as the **first review question** of an F:12 charter, not as
  its premise.
- **"Is discovery a prerequisite for federation?"** — Analysis: yes at the
  architecture level. Federation across estates requires discovering what
  exists beyond the local estate; the certified estate has discovery only
  within one (F:6). Recorded as an analysis finding, subject to Authority
  determination.
- **"Is federation a prerequisite for mesh participation?"** — Analysis:
  probably yes for cross-lattice mesh, no for intra-lattice mesh. Mandate
  §6 permits mesh *reasoning* within a single lattice without federation —
  which is exactly the shape of AD-12-OPEN-3's hypothesis. Recorded as an
  analysis finding.
- **"What is required for Lattice ↔ Chorais alignment?"** — See D-4 gaps
  (GA-7 collaboration boundary) and D-6.

---

## 4. Map completeness statement

All fifteen §3.C areas are mapped; the three F12-C areas outside §3.C are
recorded with posture. Cross-references use verified record locators
(D-2 §1). The map introduces no new capability claim.

*End of ECOS-F-12-A-d3-future-capability-map.md — recommendation-grade; awaiting Authority review per SD-12-A-1.*
