# ECOS-F:12:A — D-4: Lattice 1.0 Gap Analysis

**Tranche:** ECOS-F:12 — Topology and Knowledge-System Architecture
**Work unit:** ECOS-F:12:A — Deferred Concern and Future-Scope Analysis
**Commissioned by:** AUTHORITY-ECOS-F-12-ANALYSIS-COMMISSION-01 (AD-12-A-1)
**Deliverable:** D-4 of D-1..D-6 (commission §4)
**Date:** 2026-12-01
**Classification:** Recommendation-grade discovery artefact — NOT doctrine, NOT architecture approval, NOT a tranche charter (commission §7 restrictions observed)

---

## 0. Purpose and Method

Commission §3.D directs identification of the architectural, governance,
capability and boundary gaps — and unknowns — required for a **credible
Lattice 1.0**. Each gap is labelled with its gap class, its evidence basis
(what exists vs what does not), and its interaction with the constitutional
estate. Lattice `56e0536` clean; Register Revision 14; thirteen pauses
UNLIFTED. Gaps are facts about absence, not approvals of future capability.

---

## 1. Gap register

### GA-1 — Identity architecture absence — **Capability / Architectural gap**

- **Exists:** packaging provenance bound to gate result + Register Revision
  (RT-4..RT-5); PS-6 admitting-but-not-presuming posture (HN-1).
- **Absent:** any identity component — no principals, no signing identity,
  no identity aliases (IA-01 pause adjacent; POST-7-RESTART restrictions
  explicitly forbade identity architecture).
- **1.0 relevance:** any multi-estate or delegated-authority future implies
  identity questions. A credible 1.0 need not *solve* identity, but should
  state where identity would attach (HN-1 shows the estate already admits
  it without redesign).
- **Constitutional interaction:** PB-3 preserved throughout; IA-01 pause
  UNLIFTED.

### GA-2 — Snapshot runtime absence — **Capability gap**

- **Exists:** deterministic packaging, gate-bound provenance, digest
  invariance through the platform path; reproducibility discipline
  preserves the option (HN-3).
- **Absent:** snapshot runtime, snapshot distribution, scale controls
  (F12-C posture — "not presently assumed foundational"; ADR-0137 snapshot
  pause adjacent).
- **1.0 relevance:** low for a single-node 1.0; high for any 2.0 trajectory
  (L2-R-1 dependency risk recorded in the mandate revision).

### GA-3 — Sub-Lattice realisation absence — **Capability gap**

- **Exists:** a mandate-level sub-lattice *definition* (mandate revision
  §5) with explicit non-scope (Distributed Execution, Agent Coordination,
  Workflow Orchestration, Chorais); F:10 formats that do not assume a
  singleton estate (HN-2).
- **Absent:** any sub-lattice realisation, discovery, consumption, lineage
  or replay capability (F12-B).
- **1.0 relevance:** **high.** AD-12-OPEN-3's hypothesis and the mandate's
  F12-B group both position sub-lattice semantics as the foundation on
  which mesh reasoning would be explained. A credible 1.0 posture requires
  at minimum a review-grade determination of whether sub-lattice semantics
  belong in 1.0 or are deferred.

### GA-4 — Registry federation absence — **Boundary / Architectural gap**

- **Exists:** single Canonical Contract Register at Revision 14; Registry
  Mode with conformance, revision awareness, class awareness, gated
  admission (RM-1..RM-12); doctrine RM-5 (registry posture never grants
  authority), RM-6 (record truth resolves register divergence), RM-12 (no
  repository operation mutates the register).
- **Absent:** everything F12-RFC-REG-01 records — federation, families,
  taxonomy architecture, cross-registry discovery, cross-estate
  relationships, authority delegation, Lattice ↔ Chorais registry
  interoperability.
- **1.0 relevance:** **high.** The Register is the certified backbone of
  the whole capability estate; its single-estate shape is a defining 1.0
  boundary. F:12's review should make this boundary *explicit and
  determined* rather than merely current.

### GA-5 — Observability structural-absence posture — **Governance gap (with binding obligation)**

- **Exists:** nothing emits operational records; SP-4 non-assessment
  pattern satisfied through structural absence (AD-11-4-R4).
- **Absent:** any observability or operational-record surface.
- **1.0 relevance:** **medium-high.** FL-11-1's standing obligation binds
  any future record-emitting surface to the SP-4 pattern. A credible 1.0
  claim of "manageable" (M-11 achieved) currently rests on structural
  absence — the D-6 recommendation should surface whether 1.0 requires a
  populated, SP-4-conformant surface or whether the structural posture is
  a determined 1.0 characteristic.

### GA-6 — Addressing scheme absence — **Architectural gap**

- **Exists:** estate-agnostic record formats (no singleton-estate
  assumptions, HN-2); provider-neutral repository operations across
  filesystem/SQLite/PostgreSQL.
- **Absent:** any naming/addressing scheme for estates, sub-lattices or
  cross-estate references.
- **1.0 relevance:** **high.** Addressing is the load-bearing prerequisite
  identified in D-3's dependency sketch: sub-lattice discovery, federation
  and cross-lattice communication all presuppose it. Digest-depth
  boundary (FL-C-1, D-1 DC-3) must be stated explicitly by any addressing
  proposal.

### GA-7 — Knowledge-system collaboration boundary — **Boundary gap**

- **Exists:** mandate revision §5 places Chorais outside sub-lattice
  non-scope; opening act §1 notes increasing Lattice ↔ Chorais alignment
  requirements.
- **Absent:** any defined collaboration boundary, contract or interop
  posture between the two knowledge systems.
- **1.0 relevance:** **medium.** The opening act names alignment as a
  review theme; whether 1.0 completeness requires a defined interop
  boundary is precisely the kind of determination F:12 exists to make.

### GA-8 — Trust and authority-delegation model — **Governance gap**

- **Exists:** authority is programme-local; RM-5 forbids registry-granted
  authority; six-peer-root pause adjacent; all grant propagation to date is
  zero-grant (F:10 M8-11).
- **Absent:** any model for delegated trust across estates or registries.
- **1.0 relevance:** **high for the federation trajectory; low for a
  single-estate 1.0.** Analysis finding: a 1.0 that never crosses estate
  boundaries may defensibly carry a *recorded* non-delegation posture
  rather than a delegation model.

### GA-9 — Topology model absence — **Architectural gap (foundational)**

- **Exists:** scattered ingredients — sub-lattice definition, estate
  formats, single-node refusals (GE-13), RM doctrine — but no unified
  topology model of the lattice/estate space.
- **Absent:** the model itself.
- **1.0 relevance:** **highest.** This is the gap the opening act's §4
  theme list leads with and the hypothesis (AD-12-OPEN-3) presupposes work
  on. D-3's dependency sketch places it first.

### GA-10 — Unknowns register — **Unknown class**

Items the analysis could not determine from the estate (recorded as
unknowns, per commission §3.D):

- **U-1:** Whether mesh semantics are genuinely reducible to sub-lattice
  concerns lifted across trust boundaries (AD-12-OPEN-3 hypothesis) —
  unproven in either direction.
- **U-2:** Whether F12-C capabilities (concurrency, sharding, snapshot
  distribution, scale controls) are required for 1.0 or are exclusively
  2.0 scope (mandate says "not presently assumed foundational"; L2-R risks
  recorded).
- **U-3:** The intended meaning of "complete 1.0 knowledge platform" as an
  acceptance object — no milestone model for a "Lattice 1.0" determination
  exists in the estate (M-9 belongs to F:13 per PATH-01/CP-F lineage; a
  1.0 completeness determination would need its own acceptance model).
- **U-4:** Whether Chorais-side architecture changes are in ECOS scope at
  all, or belong to a separate programme/estate boundary (mandate §5 and
  the F:11 realisation estate both treat Chorais as external).

---

## 2. Gap-vs-1.0 posture summary

| Gap | Class | 1.0 materiality (analysis grade) |
|---|---|---|
| GA-9 topology model | Architectural | Highest — frames everything else |
| GA-6 addressing scheme | Architectural | High — prerequisite of the spine |
| GA-3 sub-lattice realisation | Capability | High — determine in-or-out for 1.0 |
| GA-4 registry federation boundary | Boundary/Architectural | High — make the single-estate boundary explicit and determined |
| GA-8 trust/authority delegation | Governance | High if federation; low if single-estate 1.0 |
| GA-5 observability posture | Governance | Medium-high — SP-4 obligation binds any change |
| GA-7 Lattice ↔ Chorais boundary | Boundary | Medium — determination needed, capability optional |
| GA-1 identity | Capability | Low for 1.0 core; stated attachment point advisable |
| GA-2 snapshot runtime | Capability | Low for 1.0; 2.0 trajectory item |
| U-1..U-4 | Unknowns | Must be dispositioned by the Authority to make 1.0 credible |

---

## 3. Completeness statement

Gap classes per commission §3.D — architectural (GA-1, GA-2, GA-3, GA-4,
GA-6, GA-9), governance (GA-5, GA-8), capability (GA-1, GA-2, GA-3),
boundary (GA-4, GA-7), unknowns (U-1..U-4) — are all represented. Each gap
rests on verified estate facts; none assumes a capability that any pause,
restriction or routing forbids proposing.

*End of ECOS-F-12-A-d4-lattice-1.0-gap-analysis.md — recommendation-grade; awaiting Authority review per SD-12-A-1.*
