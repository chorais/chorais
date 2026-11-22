# Prior Tranche — ECOS-F:3 (Register Completion & Knowledge Model Derivation)

> Authoritative inter-tranche reference, created at lifecycle
> transition (ACTIVE → PRIOR) execution 2026-11-19 under closure
> authority `ECOS-F-3-tranche-closure-determination.md`, following the
> composite authority disposition that accepted ECOS-F:3:7
> (`ECOS-F-3-7-acceptance-determination.md`) and discharged IC-1
> (`ECOS-F-3-IC1-disposition-determination.md`). This file and
> `.fugue/state/ecos/tranche-map.md` are the only programme-continuity
> state in `.fugue/state/ecos/`; all ECOS-F:3 tranche-local
> working-state artefacts were retired after their verbatim preservation
> at
> `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/state/tranche-3/`.
>
> Supersession note (2026-11-19): this file previously recorded ECOS-F:2
> (Persistence Portability & Provider Validation — CLOSED — SUCCESSFUL
> 2026-11-19, M-01 ACHIEVED). The superseded ECOS-F:2 inter-tranche
> reference is preserved losslessly at
> `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/state/prior-tranche-`
> `ECOS-F-2-superseded.md`; ECOS-F:2's durable closure records remain at
> `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-2-Persistence-`
> `Portability-Provider-Validation/` and `ECOS-F/state/tranche-2/`. This
> replacement follows the Batch-O/Batch-P → ECOS-A → … → ECOS-E →
> ECOS-F:1 → ECOS-F:2 closure precedent (each closure replaces the
> prior-tranche reference).

## Tranche Identifier

ECOS-F:3 — Register Completion & Knowledge Model Derivation
(branch: ECOS; programme: ECOS-ecosystem-expansion; DECOR anchor
DECOR-ECOS.9 — ECOS-F:3 Activation; opened 2026-11-19 under its Tranche
Opening Determination with preconditions 8/8 MET, confidence 50 MEDIUM).
Work units use canonical FM-M2 identifiers ECOS-F:3:1..ECOS-F:3:7.
Charter-of-record:
`Tranche-3-Register-Completion-Knowledge-Model-Derivation/ECOS-F-3-charter.md`
(TIER-3 provenance, recorded verbatim with the opening determination).

## Tranche Name

ECOS-F:3 — Register Completion & Knowledge Model Derivation: convert
the staged register surface CCR-STAGE-1..42 from class-level staged
definitions into fully-derived field models; discharge IC-1. Boundary:
Knowledge Platform, not Knowledge Corpus. The tranche was
Contract-Capable, Model-Defining, NON-IMPLEMENTATION — every derivation
commission explicitly prohibited implementation, and the boundary was
verified against repository truth at ECOS-F:3:7.

## Closure Date

2026-11-19

## Closure Authority

`Tranche-3-Register-Completion-Knowledge-Model-Derivation/ECOS-F-3-`
`tranche-closure-determination.md` — recorded verbatim 2026-11-19:
ECOS-F:3 **COMPLETE, ACCEPTED & CLOSED**. Grounded in the composite
authority disposition of 2026-11-19, which recorded ECOS-F:3:7 as
**ACCEPTED & CLOSED** (`ECOS-F-3-7-acceptance-determination.md`) and
**IC-1 DISCHARGED, effective immediately**
(`ECOS-F-3-IC1-disposition-determination.md`). All seven work units
ECOS-F:3:1..3:7 hold recorded acceptance determinations; Refresh 37 was
accepted as the reconciliation of record (ECOS-F:3:4 D-7) with 0
contradictions, 0 silent lapses and all observations destinationed.
Lifecycle transition executed 2026-11-19 under closure authority,
following the ECOS-F:1 TA-10 and ECOS-F:2 closure precedent.

## Closure Record Location

`.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-3-Register-`
`Completion-Knowledge-Model-Derivation/` — `ECOS-F-3-charter.md`,
`DECOR.md`, `session-log.md`, the three verbatim authority acts
(3:7 acceptance, IC-1 disposition, tranche closure),
`closure-record.md` (historical closure record),
`TRANCHE_CLOSE_SUMMARY.md` (executive close summary, informational),
`TRANCHE_CLOSURE_REPORT.md` (final closure verification), commissions,
execution records, derivation reports and acceptance determinations for
ECOS-F:3:1..3:7, and IC-5 machine-measured results artefacts under
`results/`. Preserved working state at `../state/tranche-3/`
(active-tranche.md, tranche-decor.md, tranche-open-report.md).

## Successor-Input Location

Full derivation: `Tranche-3-Register-Completion-Knowledge-Model-`
`Derivation/SUCCESSOR_INPUTS.md` (S-1..S-9 + Not Carried Forward —
every routed/deferred item with source, explanation, destination,
rationale; successor work must not rediscover known information).

Inheritance position at closure:

```text
IC-1  CCR-STAGE-1..42   DISCHARGED — by authority act 2026-11-19,
                        effective immediately, after ECOS-F:3:7
                        register-to-type verification established
                        repository truth. Residual implementation
                        concerns are governed through risk and
                        future-tranche mechanisms and shall NOT be
                        reintroduced through IC-1.
IC-2  Naming flags      CARRY — OBS-2 (FF-/FABRIC prefix collision)
                        and related observations routed to IC-2
                        review; not silently resolved.
IC-3  CC-5 alignment    CARRY — tracked into successor charter.
IC-4  AQ-2 envelope     CARRY — future contract work via the
      evolution         contract-amendment path only.
IC-5  Results Capture   BINDING — verified compliant across every
      Discipline        ECOS-F:3 work unit; remains mandatory for
                        all successor work units.
```

Residual implementation risk (ECOS-F:3:7 D-10, R-1..R-7 —
implementation opportunities, not IC-1 conditions): 41/43 classes
unrealised in code; single-entry classRegistry; semantic invariants
documented not runtime-evaluated (ADR-0140 D-5); narrow repository
contract; identity validation-only (issuance a recorded non-goal,
IA-01 §15); cmd/lattice placeholder binary; single-class conformance
corpus. Draft successor-planning charter:
`Tranche-3-Register-Completion-Knowledge-Model-Derivation/SUCCESSOR_`
`TRANCHE_CHARTER.md` — ECOS-F:4 candidate, status DRAFT, Authority
NOT APPROVED; opens nothing. **No successor tranche is opened —
ECOS-F:4 is NOT OPENED, not inferred, not commissioned; opening
requires a separate authority act.** ECOS-G, ECOS-H and ECOS-I remain
NOT OPENED.

## Standing Pauses

Tranche-specific pauses: none to retire — ECOS-F:3 created no
tranche-specific pauses. All inherited pauses carried forward UNLIFTED
through every ECOS-F:3 work unit; pauses expire only by their own
recorded authority acts: ADR-RX-01 IN FORCE; post-closure cluster
execution/activation/unfencing authority ungranted; xm8 freeze
discipline; HITL-3 five-fixture reference corpus as parse/IR regression
sentinel; O-R10 consensus-before-arbitration; certified-surface
authority requirement (AD-ECOS-D-5-CS-01); deterministic-path
byte-identity expectation; federated six-peer-root shape and frozen API
surface; protected-area rules (`docs/adr/`, `docs/design/`,
`docs/architecture/` approval-gated).

Standing directives carried forward:

```text
SD-1 (ECOS-F:2:3 disposition D-11) PostgreSQL standing regression and
  certification directive: whenever implementation, maintenance,
  enhancement, defect correction, certification activity or regression
  assessment requires PostgreSQL-backed verification, the PostgreSQL
  server shall be started and made available for test execution.
  Continuous running NOT required; the provider shall remain Testable,
  Reproducible, Re-Certifiable throughout its lifecycle.

TA-01 D-7 (ECOS-F:2:5) sharding/relationships pause — carried unlifted.

ADR-0137 snapshot/preservation pause — carried unlifted; preservation
  and recovery semantics are now field-level derived (ECOS-F:3:3), but
  the runtime pause governs implementation and remains in force.

IA-01 optimistic-concurrency deferral — carried unlifted.
```

## Capability Summary

Classified per the closure capability truth rule — no silent promotion
(closure record §Capability Summary; ECOS-F:3:7 crosswalk):

```text
Implemented + Demonstrated (carried from ECOS-F:1/2, preserved through
  revisions 1–6 and re-verified at ECOS-F:3:7):
  - FA-ASSERTION field-level record contract: generated type, layer-1
    validator, typed references, admission/supersession lifecycle,
    canonical serialisation, ULID identity gate
  - Persistence: three certified providers (filesystem, sqlite,
    postgres) over the Store seam
  - Verification: conformance harness, cross-provider equivalence,
    two-phase restart validation, certification matrix, regeneration
    gate

Established (architectural, by recorded design):
  - Complete authoritative register at Revision 6 — 43/43
    dispositioned-or-better (1 implemented, 41 field-level derived,
    1 determined; 0 staged)
  - Knowledge-model semantics at field level across FA, FB, FC, FD,
    FE, FF and FABRIC families (411 fields, 255 invariants derived
    across the tranche, all with ratified authority lineage)
  - Dependency model, derivation lineage, register-as-data
    executable representation; revision compatibility [1..6]

Not Achieved (routed — implementation opportunities, not IC-1
  conditions, per the IC-1 disposition):
  - Per-class realisation for the 41 derived classes (Go types,
    validators, persistence, tests)
  - Runtime semantic-invariant evaluation (structural layer-1 subset
    only; ADR-0140 D-5)
  - Extended repository surfaces, snapshot/recovery/retention runtime,
    sharding, identity issuance, the lattice binary
```

Verification posture at closure (ECOS-F:3:6, Register Revision 6):
regeneration PASS (empty diff, deterministic repeat-output verified),
verification gate PASS, build PASS, vet PASS, tests PASS, certification
PASS.

## Final Disposition

**COMPLETE, ACCEPTED & CLOSED** (closure determination; composite
disposition 2026-11-19). IC-1 **DISCHARGED** (effective 2026-11-19).
DECOR-ECOS.9 closed with the tranche. The ECOS-F programme is in
inter-tranche state: **AWAITING AUTHORITY DIRECTION**; no active
tranche. The authority's disposition records: "Next Programme State:
Eligible to proceed under ECOS-F:4 charter authority." ECOS-F:4 is
NOT OPENED (candidate charter in DRAFT at the tranche directory,
NOT APPROVED) — opening requires its own authority event under
canonical FM-M2 identifiers. ECOS-G, ECOS-H and ECOS-I remain
NOT OPENED.
