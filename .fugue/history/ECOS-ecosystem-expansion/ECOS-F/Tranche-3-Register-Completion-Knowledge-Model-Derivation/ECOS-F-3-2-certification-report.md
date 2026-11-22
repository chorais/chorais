# ECOS-F:3:2
# D-6 — Certification Report

## Status

Execution Deliverable — Certification Evidence

## Work Unit

```text
ECOS-F:3:2
F-A Knowledge Cohort Derivation
```

## Certification Execution

Command: `go run ./cmd/certify` against the live lattice repository after
regeneration.

## Register Surface

```text
REGISTER: revision 2
Classes:  43 — FA-ASSERTION, FA-COLLECTION, FA-ENGRAM, FA-LENS,
          FA-PERSPECTIVE, FA-RELATIONSHIP, FA-RELATIONSHIP-AGGREGATE,
          FA-UNDERSTANDING-EVENT, FABRIC-FF-A..C, FB-*, FC-*, FD-*, FE-*,
          FF-*
```

## Certification Matrix

| Check | Outcome |
|-------|---------|
| REGISTER LINKAGE | PASS — revision 2, class FA-ASSERTION declared in Register |
| INDEX | PASS — 11 entries complete, no orphans |
| REGENERATION | PASS — regenerated artefacts diff empty against the repository |
| ERROR TAXONOMY | PASS — ET-1 fail closed and ET-2 explicit degradation type-distinguishable across absent, invalid, duplicate and corrupt probes |
| PATH | PASS — admission, retrieval, supersession and preservation certified |
| DRIFT | PASS — no information outside the Register; provider verdicts match validator verdicts; index rules contracted |

## Fixture Matrix (11/11 PASS)

| Fixture | Expected | Validator | Provider | Outcome |
|---------|----------|-----------|----------|---------|
| assertion-positive-full.yaml | accepted | accepted | admitted | PASS |
| negative-unknown-field.yaml | rejected | rejected | rejected | PASS |
| negative-missing-required.yaml | rejected | rejected | rejected | PASS |
| negative-cardinality.yaml | rejected | rejected | rejected | PASS |
| negative-ref-untyped.yaml | rejected | rejected | rejected | PASS |
| negative-ref-wrong-type.yaml | rejected | rejected | rejected | PASS |
| negative-ref-embedding.yaml | rejected | rejected | rejected | PASS |
| negative-enum-violation.yaml | rejected | rejected | rejected | PASS |
| negative-malformed-value.yaml | rejected | rejected | rejected | PASS |
| negative-yaml-profile-alias.yaml | rejected | rejected | rejected | PASS |
| negative-version-violation.yaml | rejected | rejected | rejected | PASS |

```text
CERTIFICATION: PASS
```

## Revision-2 Interchange Note

The positive fixture now carries `revision: 2` and validates against the
register's supported revisions [1, 2]. Revision-1 corruption fixtures remain
supported (persistence compatibility retained); the revision-99
version-violation fixture remains rejected under E-VERSION. This confirms
the ECOS-F:2 certified restart/re-read posture survives the register
revision bump: persisted revision-1 records remain contract-valid.

## Scope Of Certification

Certification remains FA-ASSERTION-based (the single generated class). The
derived classes carry complete field-level derivations but are not yet
generated, so no fixture or validator surface exists for them — this is the
recorded deferral posture (CC-4), not a certification gap. Certification of
derived-class generation belongs to a future commissioned work unit.

## Verification Chain (full)

```text
go run ./cmd/registergen          GENERATION: OK
go run ./cmd/registergen -verify  REGENERATION GATE: PASS (empty diff)
go build ./...                    PASS
go vet ./...                      PASS
go test ./...                     PASS (assertion, certify, harness,
                                       identity, restart, store/fs,
                                       store/postgres, store/sqlite,
                                       tests)
go run ./cmd/certify              CERTIFICATION: PASS
```

## End Of D-6
