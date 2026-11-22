# ECOS-F:5:R-01 Charter Redraft — D-2
# Requirement Crosswalk (R-1..R-7)

## Status

Pre-opening charter deliverable, produced under the ECOS-F:5:R-01
Charter Redraft commission. Documentation only.

---

| Requirement | Charter Section(s) Implementing It | How |
|---|---|---|
| **R-1** Tranche identity: Behaviour & Invariants; Layer-1/Layer-2 relationship | Charter Classification; Layer Architecture; Scope Included | ECOS-F:5 defined as Behaviour & Invariants; ADR-0140 D-5 quoted verbatim establishing layer-1 (structural schema validation) vs layer-2 (semantic validation, owned by semantic services/ADRs); semantic-enforcement-only framing explicitly rejected |
| **R-2** M-3 formally defined | Milestone M-3 (achievement criteria, success conditions, M-2 relationship) | M-3 core adopted verbatim from P-01 D-6; criteria measurable; entry state = achieved M-2 |
| **R-3** Certification boundary | Acceptance Boundary CP-2 (C-1..C-8); CP-2 evidence expectations | CP-2 named per ratified roadmap; components, acceptance evidence and certification expectations defined explicitly; boundary not implied |
| **R-4** Routed obligations explicit | Routed Obligations Register; Scope Included (Layer-2 Engine); Analysis Register RA-4 | OBS-4:3-C, OBS-4:4-C, TemporalInstant enforcement, OBS-V-01-D each carried with source, treatment and scope relationship; nothing silently inherited |
| **R-5** X-12 explicit disposition proposal | X-12 Disposition Proposal | Inclusion proposed with dependency, sequencing and required design review; final disposition reserved to the Authority |
| **R-6** Work-unit structure | Work-Unit Structure (ECOS-F:5:0..5:5); Dependency Sequencing; Milestone Flow | Six units with scope, inputs, dependencies, deliverables and per-unit acceptance boundaries; executable under serial commissioning |
| **R-7** Measurable acceptance boundaries | Per-Unit Acceptance Boundaries; Acceptance Boundary CP-2 | Behavioural evaluation, semantic evaluation, certification evidence, persistence implications, provider implications and runtime-governance evidence all expressed as verifiable measures for future acceptance acts |

## Required Analyses Crosswalk (RA-1..RA-5)

| Analysis | Charter Section | Disposition Class |
|---|---|---|
| RA-1 OBS-V-01-A graph separation | Analysis Register | CONSTRAINT — behaviour work must not assume cross-family typed traversal; 4-component graph and untyped FB bridges recorded as design input |
| RA-2 OBS-V-01-B untyped references | Analysis Register; Routed Obligations (via SI-3 posture) | SCOPE INPUT — untyped reference surfaces define part of layer-2 semantic-governance relevance; Derivation Authority Review destination preserved; no register change |
| RA-3 OBS-V-01-C multiplicity semantics | Analysis Register | ASSUMPTION — effective multiplicity of `RecordReference` (0..1 by type shape) and the list form `RecordReferenceSet` carried as recorded; engine respects generated multiplicity |
| RA-4 WBS gate G-7 | Opening-Gate Preconditions; Constraints | PROCESS GATE — authority act discharging G-7 required before B-1 (ECOS-F:5:1) and before any behaviour implementation |
| RA-5 ADR-0140 D-5 | Layer Architecture; Constraints | BOUNDARY — four-layer validation model quoted verbatim; ECOS-F:5 operates in the Semantic Validation layer; no semantic/governance/runtime authority created in the schema layer |

## Authority-Basis Crosswalk

| Adopted Finding / Source | Charter Treatment |
|---|---|
| Opening Readiness Review — Outcome B, conditions C-1..C-4 | C-1 → R-3/CP-2 (discharged by this redraft's definition); C-2 → Routed Obligations Register; C-3 → X-12 Disposition Proposal; C-4 → Analysis Register RA-1/RA-2 |
| Charter Evaluation — findings CE-F-1..CE-F-6 | Each addressed in the sections above; scope-definition finding discharged by R-1 implementation |
| Charter Evaluation Disposition Act — R-1..R-7 | This crosswalk; charter sections per table |
| ECOS-F:4 Closure Determination | Realised model preserved as untouchable input; CP-1 posture inherited |
| ECOS-F:4:V-01 Validation Review | Baselines inherited (composition, reference, persistence, equivalence); observations RA-1..RA-3 |
| SUCCESSOR_INPUTS.md SI-1..SI-6 | D-3 reconciliation |

## End Of D-2
