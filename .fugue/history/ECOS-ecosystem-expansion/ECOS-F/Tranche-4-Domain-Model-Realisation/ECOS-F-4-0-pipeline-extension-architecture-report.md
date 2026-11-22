# ECOS-F:4:0 — D-1 Pipeline Extension & Architecture Report

Status: Execution Deliverable (D-1)
Work Unit: ECOS-F:4:0 Pipeline Extension & Regeneration Hardening
Tranche: ECOS-F:4 Domain Model Realisation
Codebase: lattice (module `github.com/chorais/lattice`)

---

## 1. Purpose

Record the architecture of the extended generation pipeline delivered under ECOS-F:4:0 activity A-1, extending the FA-ASSERTION-only generation pathway into a generalised multi-class pipeline while preserving the certified WP-04 posture byte-for-byte.

## 2. Change Surface

Repository code touched (no register mutation, no runtime-code change, no generated-output change):

| File | Change |
|---|---|
| `internal/registergen/model.go` | Multi-class registration API; identifier derivation; enumeration-posture model; family provenance |
| `internal/registergen/generate.go` | Generalised template and emitters; register validation; adaptive fixture engine |
| `internal/registergen/generate_test.go` | NEW — generator-level test suite (11 tests) |
| `tests/revision_envelope_test.go` | NEW — envelope integration tests |

Generated artefacts (`internal/contract/gen/latticecontracts_gen.go`, `docs/contracts/generated/*`, `tests/fixtures/generated/*`) were regenerated and verified byte-identical to the pre-extension WP-04 baseline: 16/16 artefacts identical.

## 3. Model Layer (`internal/registergen/model.go`)

### 3.1 Multi-class registration (A-1)

`ImplementedClasses() []Class` resolves every register class with
`status: field-level-implemented` **and** `generation: active`, in family-file
order. The legacy single-class accessor `ImplementedClass()` is retained for
compatibility. At Register Revision 6 the resolved population is exactly
`[FA-ASSERTION]` — asserted by `TestImplementedClassesMultiClassCapable`.

The generation population is therefore register-driven, not hard-coded: adding
a second implemented class to the register extends generation without
generator-code change.

### 3.2 Identifier derivation (A-6)

- `GoFieldName(name)` — derives Go struct field names; each whitespace-separated part passes through `sanitiseIdentifierPart`, which strips every rune outside `[A-Za-z0-9_]` (parentheses, commas, hyphens inside a part), then title-cases. `trust posture (S9, S10, S11) record` → `TrustPostureS9S10S11Record`. Derivation is deterministic (AC-20).
- `GoTypeName(classID)` — derives the generated struct type name. The leading family qualifier (segment before the first hyphen) is namespace, not type name. Segments of one or two characters are treated as acronyms and carried uppercased (`FABRIC-FF-B` → `FFB`); longer segments are capitalised (`FA-ASSERTION` → `Assertion`, `FF-EVOLUTION-STATE` → `EvolutionState`). The acronym rule is load-bearing: a naive first-char-uppercase rule produced `ASSERTION`, breaking both byte-identity and the `internal/assertion` and `internal/store/fs` consumers of `gen.Assertion`.

### 3.3 Enumeration posture model (A-4)

`EnumerationPosture` with five ratified postures:

| Posture | Meaning |
|---|---|
| `closed-verbatim` | D-6 closed set transcribed value-carrying; membership enforced (E-ENUM-MEMBERSHIP) |
| `closed-derived` | closed set derived from structural reading, disclosed in `enum_authority`; membership enforced |
| `reference-carrying` | owning determination named as value source; membership never enumerated (Registry Owns Meaning) |
| `recorded-not-enumerated` | value surface recorded in `value_rule` prose, deliberately not enumerated |
| `open` | no ratified posture; surface open |

`EnumerationPostureOf(f Field)` classifies mechanically from register data
alone: inline `enum` → closed (derived iff `enum_authority` discloses
derivation); `carriage: reference-carrying` → reference-carrying;
`value_rule` containing `recorded-not-enumerated` → recorded-not-enumerated;
otherwise open.

### 3.4 Family provenance

`Family.FileName` is set by `LoadContractSource` and emitted into the
generated provenance header: the family line lists `contracts/families/<file>`
for every family contributing implemented classes.

## 4. Generator Layer (`internal/registergen/generate.go`)

### 4.1 Generalised template

The engine template previously inlined the FA comment and `Assertion` struct.
It now carries three substitution points:

- `@@FAMILIES@@` — contributing family files (provenance header);
- `@@TYPES@@` — one `emitTypeBlock` per implemented class, joined `"\n\n"`;
- existing tokens (`@@REGISTRY@@`, `@@REVISIONS@@`, `@@DERIVATION@@`, …) unchanged.

`emitTypeBlock` emits the legacy three-line FA comment (preserved verbatim via
`legacyTypeComments`), the struct header via `GoTypeName`, and field lines
aligned by per-class `maxNameLen`/`maxTypeLen` padding with
`` `yaml:"<name>"` `` tags — reproducing the WP-04 byte layout exactly. Classes
without a legacy comment receive `defaultTypeComment(class)`; FA's six-bullet
deferral block is preserved verbatim via `legacyDeferrals`, other classes
receive their `deferral_note` as a single bullet.

### 4.2 Register validation (fail-loud, pre-generation)

`validateRegister(src)` runs before any artefact is emitted and enforces:

1. **Revision envelope** — `supported_revisions` non-empty, floor of 1, strictly ascending, containing the register revision (A-2; D-2).
2. **Qualified-label discipline** (IC2-1, ECOS-F:4:G-2) — class IDs of the form `FF-<single-segment-character>` (the FF-A/FF-B/FF-C fabric-label form) are rejected; F-F family classes (`FF-EVOLUTION-STATE` and peers) legitimately retain the `FF-` prefix and are not affected (A-5; D-5).
3. **Determined-no-derivation generation guard** — any class with `status: determined-no-derivation` and `generation: active` is rejected (FABRIC-FF-A guard; A-5; D-5).
4. **Typed-target resolution** — every `typed_targets` entry on every field of every class must resolve to a known register class ID (A-3; D-3).

### 4.3 Adaptive fixture engine

`buildFixtures(class, revision)` is generalised via a `fixtureAnchors` profile
per class (`fixtureAnchorsFor`): the FA legacy profile is reproduced verbatim;
the mechanical default profile emits the negative kinds only where their
anchor resolves on the class surface (unknown-field always; missing-required,
cardinality, ref-untyped/wrong-type/embedding, enum-violation,
malformed-value, yaml-profile-alias conditionally). The version-violation
negative (E-VERSION) is always emitted, rendered at revision 99 — outside any
ratified envelope — rather than at the register revision. Fixture documents
remain fully generated (WP-04 Negative Fixture Principle).

### 4.4 Artefact assembly

`generateArtefacts()` order: `LoadContractSource` → `validateRegister` →
`ImplementedClasses()` (error if empty) → `emitGeneratedGo` → per-class
contract doc + fixtures (specs accumulated) → manifest + fixture index last →
artefacts sorted by path. Crosswalk, manifest, doc and index emitters are
generalised over the class population.

## 5. Constraints Held

- No new domain class generated (AC-32): Register Revision 6 has exactly one implemented class; the extension proves multi-class capability structurally, not by fabricating a second class.
- No cohort realisation, no runtime semantics, no provider change, no register mutation (AC-33..AC-36).
- Existing FA-ASSERTION behaviour preserved: 16/16 generated artefacts byte-identical to the pre-extension baseline (AC-3, AC-4).

## 6. Verification Summary

Build PASS · Vet PASS · Test PASS (all packages, incl. 11 new generator tests
and 3 new envelope integration tests) · Regeneration gate PASS (empty diff) ·
Repeat-run determinism PASS · Certification PASS (11/11 fixtures) · SD-1
filesystem restart validation PASS. Full outputs in the Evidence Pack (D-7).
