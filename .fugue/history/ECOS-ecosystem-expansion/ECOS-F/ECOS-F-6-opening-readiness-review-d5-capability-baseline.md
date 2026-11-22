# ECOS-F:6:R-01 Opening Readiness Review — D-5
# Capability Baseline Assessment (RR-5)

## Status

Inter-tranche review deliverable, produced under the ECOS-F:6:R-01
Opening Readiness Review commission. Assessment only: no tranche
opened, no charter approved, no scope invented, no pause lifted.
Evidence-backed only. ECOS-F:5 closure findings remain authoritative
(commission constraint C-6); this assessment inherits rather than
re-certifies.

---

## Material Reviewed

```text
Tranche-5-Behaviour-Invariants/ECOS-F-5-5-acceptance-determination-authority-act.md
  (CP-2 C-1..C-8 PASS; M3-1..M3-5 ACHIEVED; verification battery)
Tranche-5-Behaviour-Invariants/ECOS-F-5-V-01-acceptance-determination-authority-act.md
  (adversarial validation — behaviour reality census; governance
  boundary searches; provider/restart reproduction on fresh roots)
Tranche-5-Behaviour-Invariants/SUCCESSOR_INPUTS.md (SI-1..SI-3, SI-6)
Tranche-5-Behaviour-Invariants/closure-record.md §Capability Summary
state/ecos/prior-tranche.md §Capability Summary
Tranche-5-Behaviour-Invariants/TRANCHE_CLOSURE_REPORT.md (working-tree
  pin and verification posture)
```

## Findings

### CB-1 Layer-2 Evaluation (B-1) — PRODUCTION PROVEN

The layer-2 semantic-invariant evaluation engine (`cmd/semantic-matrix`)
executes 259 invariants across 43 classes over Register Revision 11
(43 classes, 426 fields, 259 invariants). Independently reproduced at
ECOS-F:5:V-01 through a validation path distinct from the tranche
certification evidence. Register Revision 11 unchanged throughout
ECOS-F:5 (CP-2 C-1; registergen/behaviourgen empty diffs).

### CB-2 Family Behaviours (B-2..B-5) — EXECUTABLE, TESTED, CERTIFIED

Fact-status ladder (challenge/review/promotion/demotion), relationship
lifecycle (two machines, twelve-rule inventory, governance partition),
collection behaviour (six actions, twenty-nine-rule inventory) and
F-C lifecycle state machines exist as executable runtime code with
executable tests, certified at CP-2 C-1/C-2 and validated adversarially
(dispatch-table census: no unreachable handler, no dead behaviour).

### CB-3 Trust Behaviour (B-6) — EXECUTABLE; DOCTRINE VERIFIED

Trust evaluation with status-gated, confidence-threshold, direction,
lineage-gated, resolution and inheritance surfaces; fail-closed;
symmetric and transitive trust inference explicitly prohibited.
Trust Never Cached verified by executable no-cache tests, including
runtime state changes between evaluations.

### CB-4 Visibility Behaviour (B-7) — EXECUTABLE; DOCTRINE VERIFIED

Access evaluation, visibility determination, propagation, boundary
evaluation, ambiguity handling (VIS-CLASS-AMBIGUITY — executable,
tested, reachable), fail-closed posture. Visibility Evaluated At
Access and no-visibility-path-caching verified by executable tests.

### CB-5 X-12 Consumption — EXECUTABLE

Estate vitality, retention and decay policy consumption with
basis-presence requirements, unresolved-surface recording and
event-bound evaluation posture (ECOS-F:5:3; X-12 routed obligation
fulfilled). B-12 non-mutation boundary included in the certified
behaviour inventory (9/9 entries implemented — CP-2 C-1).

### CB-6 Provider & Restart Equivalence — VERIFIED (THREE-WAY, FRESH)

401-fixture conformance corpus across Filesystem, SQLite and
PostgreSQL: 42 accepted / 359 rejected / 0 failed per provider; three-
way provider equivalence and SD-1 three-way restart equivalence,
reproduced independently at ECOS-F:5:V-01 using fresh storage roots
and fresh processes rather than inherited certification artefacts.
SD-1 remains BINDING with the R-1 PostgreSQL-availability standing
verification precondition (SI-3).

### CB-7 CP-2 Estate — ACHIEVED AND RE-RUNNABLE

CP-2 executed in full (C-1..C-8 PASS) with a fresh verification
battery (1,019 total test executions, 239 PASS, 0 SKIP, 0 FAIL;
116/116 behaviour tests; CP-1 certification battery re-executed and
held PASS — no CP-1 regression). The behavioural corpus (29 fixtures,
22 runtime-declared, class-complete, kind-partial per SI-2) with index
integrity, 0 orphans, determinism and the rule → code → test →
fixture → outcome traceability matrix is the regression baseline
successor work must preserve (SI-6).

### CB-8 Baseline caveat (inherited, recorded)

The behaviours CB-2..CB-5 currently derive operational execution
through tests and the corpus runtime gate; their production invocation
surface is not wired (`cmd/lattice` declared placeholder) — OBS-V01-A
/ SI-1. This is explicitly non-blocking under the ratified ECOS-F:5
posture and is a defining inheritance for ECOS-F:6, whose candidate
scope includes runtime consumption "where authorised": successor work
must account for the invocation-surface gap before designing runtime
consumption (see D-7 R-2, D-8 condition C-2).

### CB-9 Sufficiency determination

The baseline is sufficient for ECOS-F:6 execution: the discovery
surface's behavioural substrate (relationships, collections, trust,
visibility, knowledge model, registry) exists as certified executable
capability; the certification estate (CP-1 floor + CP-2 corpus and
traceability) is re-runnable and defines the regression boundary; and
provider/restart equivalence is evidenced on fresh infrastructure.
No missing substrate was identified. The two planning dependencies
carried into D-7 are the invocation-surface gap (SI-1) and the
enumeration dependency (SR-3/D-7 R-1) — both recorded-destination
items, neither a baseline defect.

## Determination

```text
RR-5 Capability Baseline — SUFFICIENT
  B-1 Production Proven; B-2..B-7, B-12, X-12 executable, tested,
  certified (CP-2) and adversarially validated; provider/restart
  equivalence verified three-way on fresh roots and processes; CP-2
  estate re-runnable as the regression baseline; Register Revision 11
  unchanged; one inherited caveat (SI-1 invocation surface) correctly
  positioned as successor planning input.
```

## End Of D-5
