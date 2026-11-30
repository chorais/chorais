# ECOS-F:9:2 — D-3: Outcome Model (Valid and Prohibited Re-evaluation Outcomes)

> Deliverable of ECOS-F:9:2 (commission §5 D-3; specification only).
> Executor: Fugue agent · Date: 2026-11-27. Commission questions served:
> Q3, Q4 (AC-9-2-3).
>
> **Status: SPECIFICATION CANDIDATE** — PROPOSED, not ratified.

## 1. Valid outcome classes (RO-1 .. RO-5)

### RO-1 — Re-evaluation Proposal

A governed proposal that an existing determination, assessment, execution
outcome or lifecycle state be **reconsidered**. Fields: targeted
object(s) (typed references, RI-3/RI-2/RI-1 classes), evaluation basis
(the pinned input set), proposal rationale record, provenance carriage,
replay context, governance routing record. **The proposal changes
nothing** — it is an input to a governance act (SR-1/NSR-1).

### RO-2 — Re-evaluation Record

The append-only record of the re-evaluation itself: request identity,
consumed inputs (A-5 binding), evaluation basis, outcome class reached,
governance routing destination, CR-5 lineage, replay context. Every
REVAL request produces exactly one RO-2 regardless of outcome class
(M7-4/M7-8 auditability).

### RO-3 — No-Reconsideration Finding

The deterministic negative outcome: the evaluated scope does not require
reconsideration. Recorded as an RO-2 with outcome class
no-reconsideration. This class makes the engine's "no action" path
explicit, auditable and replayable — silence is never an outcome.

### RO-4 — Lifecycle Routing Recommendation

A non-granting recommendation that a lifecycle transition be considered
by governance — e.g. that a review be scheduled (LC-2/LC-4), that a
projection surface be regenerated (LC-5), that a state progression be
examined (LC-6). Routed through the certified path; effects nothing by
itself (AD-7 lifecycle-internal orchestration IN; SR-1).

### RO-5 — Input Deficiency Report (typed failure)

The fail-closed outcome: the request could not be evaluated because one
or more inputs failed admissibility (A-1..A-7), the evaluation was
underspecified, or a condition outside the valid outcome space was
reached. Typed, provenance-carrying, replay-safe; **never** defaults to
a granting, constructing or state-changing behaviour (REQ-9-10).

## 2. Prohibited outcomes (PO-1 .. PO-10)

| # | Prohibition | Binding basis |
|---|---|---|
| PO-1 | Elevation, status change, determination, or any governance decision effectuated by RE-EVALUATE or any lifecycle surface | SR-1/NSR-1; Assessment Never Grants (Tranche-7 closure L115–117) |
| PO-2 | Construction, modification or governance of Understanding artefacts or Engrams by re-evaluation | BX-9-8; SR-5/NSR-5; B-1..B-5; M7-2 is consumption-only |
| PO-3 | Trust verdicts persisted, cached, propagated or converted into provenance by any request, outcome or lifecycle record | BX-9-7; SR-3/NSR-3; M7-5 |
| PO-4 | Rewriting, deletion or truncation of existing provenance | SR-4/NSR-4; CR-5 AppendOnlyLineage |
| PO-5 | Autonomous execution of a reconsidered decision — re-evaluation outcomes executing themselves | SR-1/NSR-1; REQ-9-04; M7-8 (governed progression) |
| PO-6 | Distributed execution outputs; mesh propagation; any output assuming or requiring distributed machinery | BX-9-1 (clarified AD-4); SR-6/NSR-6; M7-9 |
| PO-7 | Registry Architecture, ADR or D-CON modification via any outcome | BX-9-5; frozen corpus |
| PO-8 | Pause-state changes; consumption of paused capability content | BX-9-6; A-7 |
| PO-9 | Provider onboarding or provider governance acts | BX-9-4; provider contact limited to consuming M6-9 equivalence |
| PO-10 | Platform-surface or repository-operation side effects (auth/secrets/operational exposure; advanced repository operations) | BX-9-2/BX-9-3; NSR-2 |

**Completeness rule.** The valid outcome space is closed: any result not
expressible as RO-1..RO-4 SHALL be emitted as RO-5 (typed failure), and
any behaviour reaching for a PO-1..PO-10 effect is a specification and
implementation defect (challengeable at :9:6/:9:V-01).

## 3. Relationship to the governance path

Every RO-1..RO-4 outcome terminates in a recorded routing to the
certified governance path (REQ-9-04). Governance alone decides:

- whether to reconsider (LC-3),
- whether to elevate, change status or redetermine (:7:2 estate),
- whether to progress lifecycle state (LC-6).

Re-evaluation's contribution ends at the routing record. This is the
architectural realisation of SR-1 (Q5): the engine's output boundary is
the governance input boundary; there is no shared write surface.

## 4. Finding

**F-9-2-D3-1.** Five valid outcome classes and ten prohibitions fully
answer Q3/Q4. The model is fail-closed by construction (RO-5 +
completeness rule), audit-complete (RO-2 always produced), and contains
no grant path (PO-1/PO-5 close the only routes by which an outcome could
effect change). No outcome class conflicts with BX-9 or SR requirements
(AC-9-2-7). AC-9-2-3 is served at candidate grade.

*End of D-3.*
