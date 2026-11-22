# ECOS-F:2
# ECOS-F:2:1
# Provider Conformance Harness & Equivalence Specification — Execution Record

## Status

Executed — Awaiting Authority Disposition

## Date

2026-11-19

## Authority Basis

Executed under the ECOS-F:2:1 commission (recorded verbatim at
`ECOS-F-2-1-provider-conformance-harness-equivalence-specification-commission.md`)
within:

```text
ECOS-F:2
Persistence Portability & Provider Validation
```

---

# Summary

ECOS-F:2:1 delivered the provider-neutral conformance harness, the written
equivalence specification implementing E2-R1, provider parameterisation of
the ECOS-F:1 certification framework, the filesystem baseline corpus
certification through the harness, dedicated IC-5 results artefacts, and the
SQLite provider handoff package.

No contract artefacts were modified. No provider other than filesystem was
implemented. The regeneration gate remains passing.

---

# Implementation Evidence

## Lattice repository artefacts

| Artefact | Path | Deliverable |
|----------|------|-------------|
| Conformance harness | `internal/harness/harness.go` | D-1 |
| Harness test suite | `internal/harness/harness_test.go` | D-1 (verification) |
| Certification framework parameterisation | `internal/certify/certify.go` (`Config.ProviderOpen`, default filesystem adapter) | D-3 |
| Conformance CLI | `cmd/conformance/main.go` | D-1 (execution surface) |
| Equivalence Specification | `docs/providers/equivalence-specification.md` | D-2 |
| SQLite Handoff Package | `docs/providers/ECOS-F-2-2-HANDOFF.md` | D-6 |

## Results artefacts (IC-5, D-4/D-5)

| Artefact | Path |
|----------|------|
| Filesystem baseline conformance RunResult | `results/ECOS-F-2-1-filesystem-baseline-conformance.yaml` |
| ECOS-F:1 certification report (supporting) | `results/ECOS-F-2-1-certification-report.yaml` |

Both captured 2026-11-19 under the tranche results root, per IC-5 dedicated
results-artefact discipline and E2-R2 closure requirements.

---

# Activities Disposition

| Activity | Disposition | Evidence |
|----------|-------------|----------|
| A-1 Review generated fixture corpus | Complete | Corpus of 11 fixtures (1 positive, 10 negative) consumed from `tests/fixtures/generated` + `index_gen.yaml` |
| A-2 Review provider interaction surfaces | Complete | Harness consumes `store.Store` only (`Capabilities`, `Persist`, `Retrieve`, `Exists`) via `Opener` seam |
| A-3 Define provider-independent execution semantics | Complete | `harness.RunCorpus`: fresh scratch root per run, validator surface then provider surface per fixture |
| A-4 Implement conformance harness execution | Complete | `internal/harness` + tests; fake-store breach detection (permissive, misclassified, misrule, corrupt) all correctly fail |
| A-5 Implement provider parameterisation | Complete | `certify.Config.ProviderOpen` (nil → filesystem default adapter); `cmd/conformance` provider registry |
| A-6 Define equivalence-report output structure | Complete | `RunResult`/`FixtureResult`/`Outcome` YAML-schema reporting; `-report` artefact captured |
| A-7 Define rule-identity comparison requirements | Complete | `harness.Agree` compares provider rule identity per fixture corpus-wide |
| A-8 Define ET-1/ET-2 comparison requirements | Complete | `Agree` compares provider error class; harness requires ET-1 fail-closed and class preservation |
| A-9 Execute harness against filesystem provider | Complete | `go run ./cmd/conformance` — 11/11 PASS (`pass: true`) |
| A-10 Produce baseline certification evidence | Complete | Results artefacts above; `go run ./cmd/certify` remains PASS |

---

# Acceptance Criteria Disposition

| AC | Statement | Disposition | Evidence |
|----|-----------|-------------|----------|
| AC1 | Provider-neutral conformance harness exists | MET | `internal/harness/harness.go` |
| AC2 | Harness executes full generated fixture corpus | MET | 11/11 fixtures executed in baseline run |
| AC3 | Harness consumes generated fixtures directly | MET | Fixtures + `index_gen.yaml` are the sole inputs; no hand-authored expectations |
| AC4 | No provider-specific contract logic in harness | MET | Contract expectations solely from generated artefacts; provider via `store.Store` only |
| AC5 | Written equivalence specification exists | MET | `docs/providers/equivalence-specification.md` |
| AC6 | Specification implements E2-R1 | MET | Spec §2 measured surfaces, §4 C-2; `harness.Agree` |
| AC7 | Certification framework provider-parameterised | MET | `certify.Config.ProviderOpen`; filesystem remains default baseline |
| AC8 | Filesystem execution succeeds through harness | MET | Baseline run PASS |
| AC9 | All positive fixtures pass using harness | MET | 1/1 accepted (positive_accepted=1) |
| AC10 | All negative fixtures fail using harness | MET | 10/10 rejected (negative_rejected=10) |
| AC11 | ET-1 classifications preserved | MET | All 10 negative rejections class=ET-1 in baseline report |
| AC12 | ET-2 classifications preserved | MET | ET-1/ET-2 distinction carried in `Outcome.Class` and `Agree`; ET-2 remain explicitly identifiable (certification ERROR TAXONOMY PASS) |
| AC13 | Rule identity reporting implemented | MET | Per-fixture rule identity in report; `Provider.Rule` == `Validator.Rule` enforced |
| AC14 | Dedicated results artefacts per IC-5 | MET | Two artefacts under tranche `results/` |
| AC15 | Regeneration gate remains passing | MET | `cmd/certify` REGENERATION: PASS |
| AC16 | Build verification passes | MET | `go build ./...` clean |
| AC17 | Vet verification passes | MET | `go vet ./...` clean |
| AC18 | Test verification passes | MET | `go test ./...` all packages ok, incl. `internal/harness` |
| AC19 | No contract amendments occur | MET | Contracts, Register, generated artefacts untouched; regeneration empty diff |
| AC20 | ECOS-F:2:2 may commence without redefining equivalence criteria | MET | Handoff package supplied against stable specification |

**Result: 20/20 MET**

---

# Tranche Ruling Posture

| Ruling | Posture |
|--------|---------|
| E2-R1 Equivalence standard | Implemented and mechanically testable (`harness.Agree`, equivalence spec §2/§4) |
| E2-R2 Serial discipline | Honoured — ECOS-F:2:1 executed alone; execution record + passing verification + dedicated results artefact supplied |
| E2-R3 Contract freeze | Honoured — zero contract artefact changes; regeneration empty diff |
| E2-R4 Scope boundary | Honoured — SQLite/PostgreSQL not implemented (clean not-implemented resolution in CLI); excluded domains untouched |

---

# Deliverables Checklist

| Deliverable | Status |
|-------------|--------|
| Conformance Harness (D-1) | ☑ |
| Equivalence Specification (D-2) | ☑ |
| Provider Parameterisation (D-3) | ☑ |
| Baseline Certification Results (D-4) | ☑ |
| Results Artefacts (D-5) | ☑ |
| SQLite Handoff Package (D-6) | ☑ |
| Build Verification | ☑ PASS |
| Vet Verification | ☑ PASS |
| Test Verification | ☑ PASS |
| Execution Record | ☑ (this record) |

---

# Completion Statement

```text
Provider equivalence is
defined, measurable and
repeatable independently
of any specific provider
implementation.
```

This statement is demonstrably true: the equivalence standard is written
(D-2), measured mechanically through the harness against the generated corpus
with rule-identity and error-class comparison (`harness.Agree`), and
demonstrated against the certified filesystem baseline with zero divergence.

---

# Handoff

The ECOS-F:2:2 SQLite Persistence Provider may be commissioned against the
handoff package at lattice `docs/providers/ECOS-F-2-2-HANDOFF.md` and the
equivalence specification at `docs/providers/equivalence-specification.md`.

Commissioning of ECOS-F:2:2 requires separate Authority direction (E2-R2
serial discipline; no auto-commencement).

---

# IC Disposition Within This Work Unit

| Item | Disposition |
|------|-------------|
| IC-1 CCR-STAGE-1..42 | Untouched — DEFERRED per charter §9; not resolvable within ECOS-F:2:1 |
| IC-2 CC-4 naming flags | No new observations surfaced; CARRY |
| IC-3 CC-5 / C-R7 / OC-5 | Untouched — CARRY |
| IC-4 AQ-2 envelope evolution | Untouched — CARRY (contract freeze; no envelope change made) |
| IC-5 Results capture discipline | IMPLEMENTED — dedicated results artefacts captured from first execution |

## End Of Execution Record
