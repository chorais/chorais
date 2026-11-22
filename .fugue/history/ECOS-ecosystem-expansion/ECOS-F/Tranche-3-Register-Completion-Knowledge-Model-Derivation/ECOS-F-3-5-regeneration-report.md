# ECOS-F:3:5
# D-4 — Regeneration Report

## Status

Execution Deliverable — Regeneration Evidence

## Work Unit

```text
ECOS-F:3:5
F-D Discovery & Exchange + F-E Observation & Health Cohort Derivation
```

---

# Generator Assessment

Before execution, the generator was assessed for amendment requirements:

```text
lattice/internal/registergen/generate.go
    Derivation prose in the generated manifest and crosswalk is computed
    from live register counts via derivationCounts() — no hardcoded
    cohort summaries exist for the surfaces this cohort advances.

    Assessment: NO GENERATOR AMENDMENT REQUIRED.

    Rationale: the generator must never hardcode a summary the register
    has moved past (ECOS-F:3:2 discipline). The distribution this cohort
    produces (1 implemented / 34 derived / 7 staged / 1 determined) is
    reported by the existing live-count logic without change.
```

---

# Regeneration Execution

```text
Command:    go run ./cmd/registergen
Result:     GENERATION: OK

Command:    go run ./cmd/registergen -verify
Result:     REGENERATION GATE: PASS (empty diff)

Determinism corroboration:
    A checksum over all 15 generated artefacts (docs/contracts/generated
    and tests/fixtures/generated) was taken, the generator re-run, and
    the checksum retaken:

        before:  2115b54c46b41a6db85bec7d74e3cc98
        after:   2115b54c46b41a6db85bec7d74e3cc98

    Byte-stable determinism confirmed (WP-02 §4; WP-04 A-9 posture).
```

---

# Regenerated Artefacts

```text
lattice/internal/contract/gen/latticecontracts_gen.go   regenerated
docs/contracts/generated/FA-ASSERTION.md                regenerated
docs/contracts/generated/crosswalk.md                   regenerated
docs/contracts/generated/manifest.md                    regenerated
tests/fixtures/generated/*                              regenerated (15 files)
```

All regenerated artefacts carry provenance for revision 5. No generated
artefact was hand-edited.

---

# Post-Regeneration Distribution (from generated manifest)

```text
1   field-level implemented  (FA-ASSERTION)
34  field-level derived
7   class-level staged       (FF family)
1   determined               (FABRIC-FF-A, No-Derivation-Owed)
    total                    43 classes
```

The generated derivation prose updated to the live counts without
generator amendment, confirming the assessment above.

---

## End Of Regeneration Report
