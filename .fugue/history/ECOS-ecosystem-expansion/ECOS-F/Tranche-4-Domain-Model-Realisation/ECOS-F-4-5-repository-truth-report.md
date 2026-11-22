# ECOS-F:4:5 — D-7 Repository Truth Report

## Status

Submitted for Authority Acceptance Review.

## 1. Method

Full (non-sampled) inspection of the working tree against a pre-execution snapshot of 429 files (`/tmp/ecos-f-4-5-baseline`, taken before any register edit). Tree diff via recursive byte comparison; per-file diffs inspected by line; searches executed across all source and generated surfaces. Documentation is never counted as implementation.

## 2. Change Surface (complete inventory)

| Category | Count | Character |
|----------|-------|-----------|
| Register files | 2 | `register.yaml` (revision/provenance-comment/supported_revisions only) + FF family file (7 status/generation pairs, line-exact) |
| Generated Go | 1 | `internal/contract/gen/latticecontracts_gen.go` — 1549 → 1756 lines; 3 replaced header lines + additive-only |
| Generator source | 1 | `internal/registergen/generate.go` — exactly 3 added lines (OBS-4:5-A TemporalInterval correction) |
| Fixtures — new | 68 | 7 positive + 61 negative FF fixtures, all `revision: 11` |
| Fixtures — changed | 298 | revision-line-only (10 → 11) |
| Fixtures — unchanged | 35 | version-violation negatives, byte-identical (revision 99 by design) |
| Fixture index | 1 | 333 → 401 entries |
| Docs — new | 7 | FF class pages |
| Docs — changed | 35 | revision-line-only class pages |
| Crosswalk / manifest | 2 | content-updated as detailed in D-3 |
| Deleted | 0 | — |

Every pre-existing generated type block, fixture body (outside the revision line), engine test and store implementation is byte-identical to baseline.

## 3. Implementation-Location Evidence

All FF executable surfaces live exclusively in `internal/contract/gen/latticecontracts_gen.go` (types, registry, validator) — generated, DO-NOT-EDIT provenance, traceable to the Register. No FF implementation exists anywhere else.

### 3.1 Source-code diff

`diff` against baseline across `internal/`, `cmd/`, `tests/`: exactly two files differ —

1. `internal/registergen/generate.go` — the three-line TemporalInterval correction (OBS-4:5-A): scalar-shape case list, scalar mutation-type table, positive-fixture scalar value.
2. `internal/contract/gen/latticecontracts_gen.go` — generated output.

`cmd/` and `tests/` sources: byte-identical. All other `internal/` packages: byte-identical. Zero test edits.

## 4. FABRIC-FF-A Absence (guard re-verified)

- `FABRIC-FF-A` occurrences in the gen file: **0**; no `FabricFFA`/`FFA` type exists.
- Unqualified `FF-A`/`FF-B`/`FF-C` machine references in the gen file: **0** (qualified-label discipline; IC2-1).
- `FABRIC-FF-A` occurrences in any fixture: **0** (verified per-file across all 402 fixture files).
- Crosswalk/documentation mention only the determined-class row and staging list (deferred, CCR-STAGE-40) — prose posture, byte-identical to baseline.

## 5. Shadow-Implementation Search

Searches across `internal/`, `cmd/`, `tests/` (excluding the generated file) for FF type names, class IDs and staging refs:

- Hits outside `internal/registergen/`: **0**.
- Hits inside `internal/registergen/`: pre-existing only — the qualified-label engine comment (`generate.go:1209`, legitimate FF- family prefix) and the generator self-test table (`generate_test.go:155/225`) — all byte-identical to baseline, none FF-cohort-specific implementation.
- Documentation (`docs/`, WP handoffs) is prose, not counted as implementation.

**Shadow search: CLEAN.**

## 6. Fidelity Spot-Profiles (from the full inspection)

- FF family diff: 28 diff lines = 7 pairs × 2 lines; every other line of the family file byte-identical — including all owning-determination, derivation-source, classification, field and invariant prose, the OBS-FF-1 ownership disclosure and the OBS-FF-2 singular-grant disclosure.
- Six other family files and all of `contracts/register.yaml`'s derivation content: byte-identical.
- Generated FF doc pages reproduce owning determinations and open value rules verbatim (e.g. `Change Type` records "No closed enumeration is ratified … recorded-not-enumerated"; the Evolution Candidate page carries the OBS-FF-2 disclosure).

## 7. Observation Register & Carried Items

| Observation | Disposition |
|-------------|-------------|
| OBS-4:5-A — first realised `TemporalInterval`; three-touch-point engine correction in `internal/registergen/generate.go` (scalar-shape validation, scalar mutation types, fixture value). Registered type vocabulary since revision 1; never exercised by a realised class until FF. Corrected in generator source and regenerated; never hand-edited in output. | **Recorded** — disclosed in D-1 §2/§8, D-6 §2, D-8 §8 |
| OBS-4:5-B — stale FF family-header prose ("Generation: all classes deferred …") now contradicts the register's implemented status; derivation content was not mutated. | **Recorded** — routed to Derivation Authority Review (mirrors OBS-4:4-D) |
| OBS-4:5-C — ref-null negatives return: FF singular references are exactly-one by register authority (unlike FD/FE per OBS-4:4-B); 7 ref-null negatives are contracted, not fabricated. | **Recorded** — classification refinement, disclosed in D-4 §2 |
| Carried — OBS-4:3-C sequence-of-ClosedEnumValue element membership (→ ECOS-F:5); TemporalInstant bare-shape check (→ ECOS-F:5); sqlite persist parent-directory prerequisite (cosmetic; pre-created this unit per recorded behaviour, not re-probed) | **Carried forward unchanged** — destinations recorded |

Every observation has an explicit disposition or destination. Nothing lapsed silently.

## 8. Truth Statement

The realised FF cohort exists as executable artefacts in exactly one place; every claim in this package is checkable against the working tree; the inspection was complete, not sampled; documentation was not counted as implementation; no architectural substitution occurred.
