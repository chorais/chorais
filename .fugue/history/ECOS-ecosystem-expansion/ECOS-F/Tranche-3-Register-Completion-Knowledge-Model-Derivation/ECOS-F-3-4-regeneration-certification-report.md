# ECOS-F:3:4
# D-6 — Regeneration & Certification Report

## Status

Execution Deliverable — Verification Evidence

## Work Unit

```text
ECOS-F:3:4
F-B Governance, Trust, Bridge & FABRIC Cohort Derivation
```

## Regeneration

Command sequence (from the lattice repository root):

```text
go run ./cmd/registergen            GENERATION: OK
go run ./cmd/registergen -verify    REGENERATION GATE: PASS (empty diff)
go build ./...                      PASS
go vet ./...                        PASS
go test ./...                       PASS — all packages
go run ./cmd/certify                CERTIFICATION: PASS
```

All generated artefacts were produced by the generator; none were
hand-edited:

```text
lattice/internal/contract/gen/latticecontracts_gen.go
lattice/docs/contracts/generated/*
lattice/tests/fixtures/generated/*
```

## Generated Prose Truthfulness

The derivation-status prose reports the register's actual state after
amendment (generator extended with the fourth status):

```text
1 class(es)   field-level implemented (generated Go types, validator, fixtures)
25 class(es)  field-level derived (generation deferred, tracked via CCR-STAGE-*)
16 class(es)  class-level staged (generation deferred, tracked via CCR-STAGE-*; CC-4 discipline)
1 class(es)   determined as owing no field-level derivation
              (explicit recorded determination, tracked via CCR-STAGE-*)

Total: 43 classes — 1 + 25 + 16 + 1 = 43 ✓
```

## Certification Output

```text
REGISTER: revision 4 — 43 classes declared across 7 families
REGISTER LINKAGE: PASS — revision 4, class FA-ASSERTION declared in Register
INDEX: 11 entries — PASS — 11 entries complete, no orphans
REGENERATION: PASS — regenerated artefacts diff empty against the repository
ERROR TAXONOMY: PASS — ET-1 fail closed and ET-2 explicit degradation are
                type-distinguishable across absent, invalid, duplicate and
                corrupt probes
PATH: PASS — admission, retrieval, supersession and preservation certified
DRIFT: PASS — no information outside the Register: regeneration empty,
              provider verdicts match validator verdicts, index rules
              contracted
FIXTURES: 11/11 PASS — positive full record accepted; ten negative fixtures
          fail closed for their expected rule identities
CERTIFICATION: PASS
```

## Verification Matrix Against Acceptance Criteria

```text
AC22  generation succeeds                    PASS (GENERATION: OK)
AC23  regeneration gate passes               PASS (empty diff)
AC24  build passes                           PASS
AC25  vet passes                             PASS
AC26  tests pass                             PASS (all packages)
AC27  certification passes                   PASS (CERTIFICATION: PASS)
AC19  register updates internally consistent PASS (linkage, index, drift)
AC21  crosswalk artefacts synchronised       PASS (regenerated, gate empty)
```

## Drift Position

```text
Repository drift after execution: none reported.
Generated artefacts match the register source exactly (empty verify diff).
Provider verdicts continue to match validator verdicts.
The certified persistence and restart-validation posture is preserved at
register revision 4 (supported revisions 1-4).
```

---

## End Of Regeneration & Certification Report
