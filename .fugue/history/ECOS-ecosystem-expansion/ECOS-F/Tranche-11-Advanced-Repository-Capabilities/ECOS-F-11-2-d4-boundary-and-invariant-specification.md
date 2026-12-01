# ECOS-F:11:2 — D-4: Boundary and Invariant Specification

> Work unit: ECOS-F:11:2 — Repository Capability Specification, executed
> under **AUTHORITY-ECOS-F-11-2-COMMISSION-01** (EFFECTUAL UPON ISSUE).
> Deliverable: D-4 Boundary and Invariant Specification.
> Programme: ECOS (ECOS-ecosystem-expansion) · Tranche: ECOS-F:11 —
> Advanced Repository Capabilities · Executed 2026-12-01.
> Status: specification-only. PROVISIONAL pending Authority review at
> AUTHORITY-ECOS-F-11-2-REVIEW-01.

## 1. Scope and Mandate

This deliverable consolidates the boundary conditions, invariants,
allowed/refused behaviour and failure posture of the complete F:11
specification estate (D-1..D-3), addresses every risk of the governing
register (F11-R-1..F11-R-8) with an explicit mitigate/constrain/route
disposition, and restates the act §6 exclusions as normative boundaries.

## 2. Constitutional Boundaries (act §8)

| Boundary | Normative content | Traceability |
|---|---|---|
| CB-1 | The certified Store seam is consumed, not redefined: F:11 operations extend the seam additively (SSI-1); certified semantics are unchanged | CC-11-1; D-CON-1; SSI-1 |
| CB-2 | CR-5 provenance monotonicity: chains extend, never rewrite — binding on update (UPS-4), delete (DEL-1/DEL-5), indexing (IDX-6), registry mode (RM-6) | CC-11-1; INV-8-7/INV-9-L7 lineage |
| CB-3 | CR-8 versioned contract change only: every structural change enters via owning-record amendment → register amendment → regeneration; no unversioned contract change; no in-place semantic swap | CC-11-1; SSI-2; IDX-4; RM-8 |
| CB-4 | SI-1 single-node preserved: no distributed execution, federation, cross-estate topology, execution topology, replay recomputation or runtime drift | CC-11-3; IDX-10; AUP-7; GE-13 |
| CB-5 | CP4-C1..CP4-C8 continuity: F:11 certification extends the CP4 floor; no new certification family | CC-11-2; CP4 lineage (F:8 opening act §9; ECOS-F:9-6 CP4 extension precedent) |
| CB-6 | Cornerstones preserved: PB-2 secrets never create trust; PB-3 authentication ≠ identity; PB-4 administrative access never invalidates governance; PB-5 no certified-surface bypass | CC-11-2; IDX-3; AUP-3 |
| CB-7 | Register Revision 14 unchanged by this specification; the register is mutated only through the recorded register-maintenance pathway (CR-8) | CC-11-1; RM-12; act §11 |

## 3. Exclusion Boundaries (act §6 — normative restatement)

The following are **excluded from specification activity**; no
specification has been produced for them, and no F:11 requirement may
be read to cover them:

| Exclusion | Class | Boundary enforcement |
|---|---|---|
| OP-6, OP-12 | Deferred Repository Candidates | No semantics specified; any future inclusion requires explicit Authority commission (AD-11-3 posture) |
| OP-13, OP-14 | Record-Envelope Coupled | No record-envelope semantics specified; pending the record-envelope programme (F11-R-8) |
| OP-15, OP-16 | Future Capability Candidates | No collection/relationship semantics specified; PCSA A→C→D sequencing places this class last (F11-R-4) |
| OP-7 (concurrency) | F:12-routed — Concurrency Architecture (IA-01 pause) | No concurrency semantics specified; UPS-5/UPS-8 total-order requirements are single-writer posture, not concurrency control |
| OP-8, OP-9 (snapshot/preservation) | F:12-routed — Snapshot Runtime (ADR-0137 pause) | No snapshot/backup semantics specified |
| OP-10 (replication) | F:12-routed — Sub-Lattice/Mesh (Fabric-era posture; Mesh Capability ≠ Distributed Execution) | No replication semantics specified |
| OP-11 (sharding) | F:12-routed — Sharding (TA-01 D-7 pause) | No sharding semantics specified |
| Identity Architecture | F:12 territory (F:10 ISR SRF-7; BC-11-3) | No identity semantics anywhere in the estate |
| Distributed Execution / Federation / Cross-Estate Topology | Outside F:11 authority (ISR SRF-8; SI-1; BC-11-3) | CB-4 |
| Physical purge/erasure | Routed to lifecycle governance (DEL-6) | No purge semantics specified |
| Query evaluation | Evaluation-layer responsibility (GE-12) | No query semantics specified |

**Routing ≠ lift.** All F:12 routings above identify review domains;
no standing pause is lifted and no F:12 authority is exercised by this
estate or its future realisation (act §11; BC-11-2).

## 4. Invariants (INV-11-*)

| Inv | Invariant | Scope | Enforcement posture |
|---|---|---|---|
| INV-11-1 | Single-current: at most one record per record identity is in the current state at any observed store state | Update (UPS-5) | Structural; verified per realisation via fixture corpus + dark tests (VO-11) |
| INV-11-2 | Total-order supersession: each record supersedes ≤ 1 predecessor and is superseded by ≤ 1 successor; competing successors are structurally impossible | Update (UPS-8) | Fail-closed ET-1 |
| INV-11-3 | Terminal retirement: at most one tombstone per identity; retirement closes the update chain | Delete (DEL-2, DEL-3, DEL-8) | Fail-closed ET-1/ET-2 typing |
| INV-11-4 | Index non-authoritativeness: no consumption path may use a divergent index as truth; store truth always resolves | Indexing (IDX-1, IDX-2) | Fail-closed ET-1; dark-verified |
| INV-11-5 | Atomic refusal: a refused operation (ET-1/ET-2) leaves the estate byte-identical to its prior state — no partial effects | All mutation (RM-1, UPS-2) | Structural; verified per realisation |
| INV-11-6 | History completeness: update and delete never erase, reorder or rewrite admitted records; admitted bytes remain retrievable | Update/Delete (UPS-6, DEL-1, DEL-4) | CR-5 alignment; fixture-verifiable |
| INV-11-7 | Provider equivalence: for identical stored populations and inputs, every specified operation yields identical outcomes across P-1/P-2/P-3 | All operations | Equivalence-standard verification (D-5) |
| INV-11-8 | Declared-capability honesty: capability posture is declared, never implied; undeclared capabilities are explicit ET-2, never success-shaped behaviour | All operations (OC-0, AUP-8) | Dark-verified |
| INV-11-9 | Deterministic read paths: enumeration, pagination and current-view resolution are pure functions of stored population + declared posture | OC-2 (GE-2, PAG-3, UPS-7) | Fixture-verifiable |
| INV-11-10 | Non-assessment separation: operational records generated by repository operations never become assessment input without a detectable typed violation | AUP-5 | SP-4 precedent pattern; dark-verified per realisation |

## 5. Allowed / Refused Behaviour (estate-wide matrix)

| # | Behaviour | Posture |
|---|---|---|
| AR-1 | Validated admission (existing `Persist`) | Allowed — unchanged certified semantics |
| AR-2 | Supersession update of a declared class with a conformant successor | Allowed (UPS-*) |
| AR-3 | Retirement (tombstone) of a declared class record | Allowed (DEL-*) |
| AR-4 | Class-agnostic or per-class read-only enumeration, canonical order | Allowed (GE-*) |
| AR-5 | Cursor pagination over the canonical order | Allowed (PAG-*) |
| AR-6 | Derived index maintenance and consumption under IDX-* | Allowed |
| AR-7 | Registry-mode revision/class conformance gating | Allowed (RM-*) |
| AR-8 | In-place mutation of any admitted record | **Refused** ET-1 (CB-2, UPS-1) |
| AR-9 | Physical purge/erasure | **Refused** — not specified (DEL-6) |
| AR-10 | Unspecified operation on the repository surface | **Refused** ET-1 (OC-0, AUP-8) |
| AR-11 | Index-as-truth consumption | **Refused** ET-1 (INV-11-4) |
| AR-12 | Registry-driven empowerment (admission/resolution/trust grants) | **Refused** (RM-5) |
| AR-13 | Concurrency, snapshot, replication, sharding, identity, federation, distributed semantics | **Refused** — excluded (§3; CC-11-3) |
| AR-14 | Register mutation from any store operation | **Refused** — no such operation exists (RM-12) |

## 6. Failure Posture (estate-wide)

| # | Posture | Content |
|---|---|---|
| FP-1 | ET-1 fail closed | Structural non-conformance, unsafe arguments, undeclared operations, invariant-violating requests, divergent-index consumption, registry-conformance failure. Fail closed; no partial state (INV-11-5). |
| FP-2 | ET-2 explicit degradation | Absence, undeclared-capability encounter, retirement-state encounters where the operation's contract promises state visibility. Never success-shaped (INV-11-8). |
| FP-3 | Deterministic outcomes | Empty results, exhausted pages and absent records are legitimate deterministic outcomes, uniformly typed across providers (GE-7, PAG-5). |
| FP-4 | Uniform typing | All operations classify through the uniform ET-1/ET-2 doctrine (SSI-5); no third failure shape exists. |
| FP-5 | Recovery | The recovery path for derived-artefact integrity failure is deterministic rebuild from store truth (IDX-7); the store itself has no specified self-repair semantics. |

## 7. Risk Addressing (act §9 — full register)

| Risk | Disposition | Mechanism |
|---|---|---|
| F11-R-1 Scope Concentration | **Constrain** | Operative baseline closed at AD-11-1; OC-0 exhaustive posture + AUP-2 forbid silent absorption; scope reassessment obligation carried (D-5 SC-11-5 lineage) for readiness reviews |
| F11-R-2 Store-Seam Contract Drift | **Mitigate** | CB-1/CB-3; SSI-1/SSI-2 (additive; CR-8 only); RM-8 (no envelope change); IDX-4 (versioned index structures) |
| F11-R-3 Pause-Boundary Erosion | **Constrain** | §3 exclusions normative; AR-13 refusal matrix; routing ≠ lift restated; SI-1 posture (CB-4) |
| F11-R-4 IC-1 Reintroduction | **Constrain** | OP-15/OP-16 excluded (§3); no collection/relationship semantics anywhere (GE-11/GE-12 reference-level posture); non-reintroduction obligation carried |
| F11-R-5 Packaging-Truth Divergence | **Mitigate** | IDX-1/IDX-2/IDX-7 (store-truth-first, fail-closed divergence, rebuildable); RM-3/RM-11 (register posture explicit); realisation-phase packaging obligations bound into D-5/D-6 evidence |
| F11-R-6 Observability-to-Assessment Drift | **Constrain** | AUP-5 + INV-11-10 (SP-4 precedent pattern); D-5 dark-evidence obligations verify separation per realisation |
| F11-R-7 Premature Milestone Ratification | **Constrain** | D-6 acceptance model is candidate-grade; M-11 achievement requires the full verification → certification → validation pattern; ratification is an Authority act (AD-11-11 lineage) |
| F11-R-8 Record-Envelope Coupling | **Constrain** | OP-13/OP-14 excluded (§3); no record-envelope semantics specified; F11-R-8 disposition carried to readiness review (D-7) |

## 8. Traceability

| Specification element | Source |
|---|---|
| Operative baseline | AUTHORITY-ECOS-F-11-REVIEW-01 AD-11-1..AD-11-3; AUTHORITY-ECOS-F-11-2-COMMISSION-01 §5 |
| Store-seam facts | Lattice `internal/store/store.go`, `enumeration.go`, `envelope.go`, `admission/`; `docs/providers/persistence-capability-inventory.md`; `outstanding-persistence-capabilities.md` |
| D-CON-1 | POST-7-RESTART/TRANCHE-REFORMULATION-01 §3.4 |
| CP4 floor | ECOS-F:7 charter (CP4-C1..C8); ECOS-F:9-6 CP4 extension precedent; ECOS-F:8 opening act §9 (extend, never new family) |
| Cornerstones / SP precedents | AUTHORITY-ECOS-F-10-ISR-01 (precedent only, BC-11-1) |
| Restart obligation | P-01 D-6 M-11 line; POST-7-RESTART RESTART-BASELINE-01 (SD-1 chain); formalised in D-6 RC-11-* |

---
*End of D-4. PROVISIONAL pending AUTHORITY-ECOS-F-11-2-REVIEW-01.*
