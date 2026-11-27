# ECOS-F:8 Work Package Definition

> Phase C — Work Package Definition, commissioned by
> **AUTHORITY-ECOS-F-8-OPEN-01** §8. Tranche: ECOS-F:8 — Understanding
> Services on the Certified Registry Architecture. Date: 2026-11-27.
>
> **STATUS: PROPOSED.** The determination is explicit: *"No work unit is
> opened by this determination."* Every work unit below is a candidate
> awaiting authority work-unit commissioning within the active tranche
> (FM-M2 canonical identifiers). Nothing here opens, sequences as
> authority, or grants execution.

---

## 1. Identification convention

Work units follow the FM-M2 canonical pattern used by ECOS-F:7
(`ECOS-F:7:0..N` + `ECOS-F:7:V-01` independent validation): identifiers
`ECOS-F:8:0` .. `ECOS-F:8:N`, with `ECOS-F:8:V-01` reserved for
independent validation. All commissions trace to D-CON-1 stage discipline
and contract-versioning requirements (BC-7).

## 2. Proposed work-unit chain

| Proposed ID | Title | Candidate scope | Consumes (certified surfaces) | Evidence anchors |
|---|---|---|---|---|
| ECOS-F:8:0 | Charter-Baseline Mobilisation & Class Boundary | Mobilise the approved charter into the active tranche; establish the Understanding Artefact **class boundary** and governing behaviour per DI-C (exactly one class); record interpretation posture for ACA-09 / shared-understanding surfaces; stage contract versioning under CR-8 | Approved charter; TRANCHE-REFORMULATION-01 §3.1; ECOS-CON-ADM/DIS/TRUST-01 (BC-1..BC-3) | DI-C; Understanding Boundary Clause; BC-7; D-CON-1 CR-8 |
| ECOS-F:8:1 | Understanding Artefact Class Definition | Define the artefact class as **deterministic, grant-free, provenance-carried, admission-governed, seam-resolved, certification-traceable** (charter approval §6); schema/field structure is work-unit scope (DI-C); trace to ACA-09 D-1/D-2 (Understanding ≠ Engram construction) and D-6 (canonical schema authority) | :8:0 boundary; ADR-0151 identity (namespace/name@version); ADR-0152 addressability | M6-1; M6-3; DI-C; ACA-09 D-1/D-2/D-6 |
| ECOS-F:8:2 | Discovery Candidate-Set Consumption | Produce understanding inputs exclusively from certified discovery **candidate sets** (ADR-0156 layer semantics as certified; R-2/R-3 moot posture); no discovery runtime, no grammar, no persisted discovery expressions as references; candidate sets never interpreted into decisions | ADR-0156; ECOS-CON-DIS-01; ECOS-F:6 query/discovery surfaces as certified | M6-6; GC-12/GC-13; BC-2; ADR-0156 prohibitions |
| ECOS-F:8:3 | Admission Integration (Mapped Surface) | Admit Understanding Artefacts through the named admission pipeline **as mapped by ECOS-CON-ADM-01** (Construct → Ingest → Validate → Arbitrate → Coerce); classify every admission delta through CR-9; fail-closed behaviour preserved unchanged | ADR-0154 named pipeline; ECOS-CON-ADM-01 mapping; :7 Store-seam admission detail | M6-5; BC-1; GC-4; CR-9; D-CON fail-closed |
| ECOS-F:8:4 | Provenance Carriage | Carry PR-1..PR-6 provenance on every Understanding Artefact; enforce CR-5 monotonicity (chains extend, never rewrite) | ADR-0157 provenance; D-CON-1 CR-5 | M6-4; BC-7 |
| ECOS-F:8:5 | Deterministic Replay | Demonstrate Deterministic Replay of understanding production (same inputs → same artefact); closure-critical (BRIEF) | Certified replay machinery; :7 estate | M6-2; M6-10 |
| ECOS-F:8:6 | Engram Boundaries | Demonstrate Engram Boundaries: understanding work never constructs Engrams directly (ACA-09 D-1/D-2); no Understanding Artefact exercises artefact authority reserved by D-3..D-5; closure-critical (BRIEF) | ACA-09 D-1..D-5; engram-model (interpretation aid only) | M6-10; M6-3 |
| ECOS-F:8:7 | Registry Seam Resolution & Trust Consumption | Resolve exclusively through the Registry Seam (M6-7); trust consumed Layer-B only — evaluated at use, never cached, never propagated (M6-8) | ADR-0152 addressability; Registry Seam; ADR-0157 Layer A/B; ECOS-CON-TRUST-01 | M6-7; M6-8; BC-3; GC-8 |
| ECOS-F:8:8 | Certification-Extension Evidence Assembly | Assemble the ECOS-F:8 certification package: CP4-C1..CP4-C8 floor re-demonstration + Understanding Capability Extension component; three-provider equivalence preserved (M6-9); no new certification family/boundary | DI-A model; CP-4 certified estate; validation machinery | DI-A; M6-9; M6-1..M6-10 aggregate |
| ECOS-F:8:V-01 | Independent Validation | Independent validation of the tranche claims and certification package, per the ECOS-F:7 precedent | :7 validation precedent | Charter F-3 closure criteria |

## 3. Dependency structure (proposed)

```text
:8:0 (boundary)
  └─ :8:1 (class definition)
       ├─ :8:2 (discovery consumption)  ─┐
       ├─ :8:3 (admission integration)  ─┤
       ├─ :8:4 (provenance carriage)    ─┼─→ :8:8 (certification evidence) → :8:V-01
       ├─ :8:7 (seam + trust)           ─┘
       ├─ :8:5 (deterministic replay)   ──→ :8:8 (closure-critical)
       └─ :8:6 (engram boundaries)      ──→ :8:8 (closure-critical)
```

External dependencies: ECOS-F:7 closed baseline; POST-7-RESTART records;
Lattice estate at preservation commit 68f3ae61; corpus ADR-0151..0159 +
D-CON-1/2/3 frozen. Successor dependency: ECOS-F:9 consumes understanding
outputs (TRANCHE-REFORMULATION-01 §3.1 dependency graph).

## 4. Mandatory attention items (determination §8)

The determination requires particular attention to:

1. **Understanding Artefact definition** — :8:0/:8:1; DI-C one-class rule;
   Understanding Boundary Clause.
2. **Deterministic Replay obligations** — :8:5; M6-2/M6-10.
3. **Engram Boundary obligations** — :8:6; M6-10; ACA-09 D-1/D-2.
4. **Admission consumption** — :8:3; ECOS-CON-ADM-01 mapping; CR-9.
5. **Discovery consumption** — :8:2; ECOS-CON-DIS-01; candidate sets only.
6. **Provenance carriage** — :8:4; PR-1..PR-6; CR-5.

## 5. Explicit non-objectives carried into the chain

No work unit may: construct a discovery runtime or grammar (GC-12/13);
construct federation runtime (GC-14); propagate or cache trust (GC-8);
onboard providers (GC-11/BC-5); implement RE-EVALUATE (BC-6; routed to
ECOS-F:9); perform runtime/lifecycle, platform-surface or
repository-operations work (EX-2..EX-4); exercise governance authority in
any form (Understanding Boundary Clause); amend doctrine, ADRs or the
corpus (GC-9/GC-10); lift any standing pause (GC-7/BC-8).

*End of ECOS-F:8 Work Package Definition — all work units PROPOSED, none
opened.*
