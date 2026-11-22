# ECOS-F:3
# ECOS-F:3:6
# Regeneration & Certification Report

## Status

Deliverable D-6 — Execution Evidence (submitted for authority review; no self-acceptance)

---

# Purpose

Record the regeneration, verification, build, test and certification
outcomes for the ECOS-F:3:6 register amendments.

All commands executed from the lattice repository root
(`/Users/calum.shaw-mackay/dev/lattice`) on 2026-11-19.

---

# Verification Gate Battery

## Regeneration

```text
Command:  go run ./cmd/registergen
Result:   GENERATION: OK
```

## Regeneration Gate (drift check)

```text
Command:  go run ./cmd/registergen -verify
Result:   REGENERATION GATE: PASS (empty diff)
```

No drift remains: the generated artefacts diff empty against the repository.

## Build

```text
Command:  go build ./...
Result:   PASS
```

## Vet

```text
Command:  go vet ./...
Result:   PASS
```

## Tests

```text
Command:  go test ./...
Result:   PASS — 9 packages ok
          (assertion, certify, harness, identity, restart,
           store/fs, store/postgres, store/sqlite, tests)
```

## Certification

```text
Command:  go run ./cmd/certify
Result:   CERTIFICATION: PASS

REGISTER: revision 6, 43 classes declared
REGISTER LINKAGE: PASS — revision 6, class FA-ASSERTION declared in Register
INDEX: 11 entries — PASS — 11 entries complete, no orphans
REGENERATION: PASS — regenerated artefacts diff empty
ERROR TAXONOMY: PASS — ET-1 fail closed / ET-2 explicit degradation
                type-distinguishable
PATH: PASS — admission, retrieval, supersession, preservation
DRIFT: PASS — no information outside the Register
FIXTURES: 11/11 PASS (1 positive + 10 negative probes)
```

---

# Register Validation at Revision 6

```text
revision:             6 (declared)
supported_revisions:  [1, 2, 3, 4, 5, 6] (declared)
revision validation:  PASS (fixture execution exercised the revision
                      validation path; certification PASS)
class distribution:   1 implemented, 41 derived, 1 determined,
                      0 staged, 43 total (verified by grep across
                      contracts/families/*.yaml)
```

---

# Determinism Corroboration

The repository is untracked in git, so drift was corroborated by two
machine-measured means rather than VCS diff:

```text
1. Regeneration gate empty-diff result (REGENERATION GATE: PASS).
2. Content hashes recorded for the amended and generated surfaces
   (D-7 verification artefact).
```

---

# Gate Summary

```text
Regeneration Gate:  PASS
Build:              PASS
Vet:                PASS
Tests:              PASS
Certification:      PASS
Drift:              NONE
```

---

# Submission

Submitted as deliverable D-6 of ECOS-F:3:6. Acceptance is an authority act
and is not performed here.

## End Of Regeneration & Certification Report
