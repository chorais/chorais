# D-REAL-LAT-1 — Implementation Design (PL-1 Identity Schema, PL-2 Addressability Layers)

**Deliverable:** D-REAL-LAT-1
**Commission:** AUTHORITY-REAL-LAT-01-COMMISSION-01
**Programme:** REGISTRY-ARCHITECTURE
**Realisation:** REAL-LAT-01 (Identity And Addressability Realisation)
**Repository:** `/Users/calum.shaw-mackay/dev/lattice` (uncommitted working-tree diff at time of writing: 509 files changed, +2660/−574)
**Register revision:** 12 (`contracts/register.yaml`, `register.revision`)

This document describes the design of PL-1 and PL-2 as implemented. Every claim below was verified against the working tree and the generation gates (`cmd/registergen -verify`, `cmd/behaviourgen -verify` — both PASS at time of writing).

---

## 1. PL-1 — Identity triple derivation (registergen-derived, fail-closed, not a storage key)

### 1.1 Design approach

The ADR-0151 identity triple `{namespace, name, version}` is **derived, not declared and not stored**. The derivation is machinery implemented in the register generator (`internal/registergen`) and emitted as generated contract data in `internal/contract/gen/latticecontracts_gen.go`.

- **Namespace and name derive mechanically from the contract class identifier**, by the established family-prefix rule (L-27, shared with `GoTypeName`): the segment before the first hyphen is the namespace; the remainder is the name. `FA-ASSERTION` derives `{FA, ASSERTION}`; `FABRIC-FF-B` derives `{FABRIC, FF-B}`.
  - Generator functions: `IdentityNamespaceOf(classID string) string` and `IdentityNameOf(classID string) string` in `internal/registergen/model.go` (~L319–L334).
  - Degenerate case (a class label with no family qualifier): both components degrade to the whole label rather than inventing structure — exercised in `TestIdentityDerivationHelpers` (`internal/registergen/identity_designation_test.go`).
- **Version is deliberately not class data.** It is the record's declared document revision — the record's version contract (WP-02 §6.1). A class entry therefore carries only `Namespace` and `Name` (`classContract` struct, `latticecontracts_gen.go` ~L801–811); the version component is resolved per record at derivation time.
- **Per-class registration:** `emitRegistryEntry` (`internal/registergen/generate.go` ~L1341) stamps `Namespace` and `Name` into every generated class-registry entry, so the identity surface is total over the register.

### 1.2 Public surface and fail-closed posture

The generated package exposes:

- `IdentityOf(classID string, revision int) (RecordIdentity, bool)` (`latticecontracts_gen.go` ~L1621) — resolves the class entry and returns the triple. **Fail-closed:** an unknown class or an unsupported revision yields `ok=false`, never an invented identity (`!ok || !revisionSupported(revision)` guard).
- `RecordIdentity.Canonical() string` — renders the canonical form `namespace/name@version` (e.g. `FA/ASSERTION@12`).
- The `classID`/`revision` input space is the entire derivation surface: no storage read, no lookup key, no side channel.

Fail-closed behaviour is tested in `TestIdentityVersionIsTheRecordVersionContract` (`tests/identity_test.go`): revisions `0, -1, 99, rev+1` and an unknown class `NOT-A-REGISTER-CLASS` must all return `ok=false`.

### 1.3 Identity is not a storage key

Records remain keyed by contract class + ULID identifier. The identity triple is a separate derivation surface over that keying:

- The register revision note added at `contracts/register.yaml` (revision-12 entry) states explicitly: "Nothing existing narrows; records remain keyed by contract class + ULID."
- `TestIdentityIndependentOfStorage` (`tests/identity_test.go` ~L191) asserts the identity triple and the storage key are distinct surfaces — the same record's key is unchanged whether or not identity is derived for it.
- `TestIdentityVersionIsTheRecordVersionContract` also confirms the version component follows the record's declared revision (different at revision 12 vs revision 11), i.e. version is record-scoped, not class-scoped.

## 2. PL-2 — Addressability layers on `RecordReference` (additive, `omitempty`)

### 2.1 Layering model

`RecordReference` (generated type in `internal/contract/gen/latticecontracts_gen.go` ~L46–68; template source in the registergen engine template, `internal/registergen/generate.go`) gains two optional additive layers:

- **Locator** — `Locator *RecordLocator` with yaml tag `locator,omitempty`. `RecordLocator` is exactly `{scheme, address}`, both non-empty scalars. Semantics: where/how the referenced record may *currently* be reached — operational, mutable by nature, carrying no semantic standing, never participating in identity (ADR-0151), never persisted where deterministic references are required. Implementation-neutral (ADR-0152 D-K): the shape is an implementation-layer rendering, not adopted grammar.
- **Designation** — `Designation *RecordDesignation` with yaml tag `designation,omitempty`. `RecordDesignation` is exactly `{class, symbolic_identifier}`, both non-empty scalars, with `class` validated against the register-declared closed set (§3). Semantics: declarative naming that **references** authority without conferring it (C4).

Both layers are strictly additive:

- Reference identity remains exactly `{target_class, identifier}`. The layers never change what a reference identifies.
- `omitempty` on both fields, and an explicit null is treated as an absent optional layer ("omitting the layer and nulling it are the same conformance state" — `validateReference`, `latticecontracts_gen.go` ~L1913).
- The allowed-key map in `validateReference` widens from `{target_class, identifier}` to include `locator` and `designation`; any *other* key is still a prohibited-embedding violation (IR-3), so the additive change introduces no new permissive surface beyond the two named layers.
- Violations reuse the existing `RuleRefTyping` rule (and `RuleEnumMembership` for designation vocabulary membership) — **no new failure classes** (G-3).

Validation is implemented in `validateReferenceLocator` and `validateReferenceDesignation` (`latticecontracts_gen.go` ~L1950–2041), invoked from `validateReference`.

### 2.2 Fabric scope

Fabric-scope designation is **not implemented** in this realisation. It is deferred as an addressability-class concern. Consistent with this, no fabric-class ref-layer fixtures were generated (the generated ref-layer fixture population covers fa/fb-bridge/fc/fd/fe/ff classes; no `fabric-ff-*` ref-layer fixtures exist in `tests/fixtures/generated/`).

## 3. Designation substrate choice

### 3.1 Register-declared closed set

The designation vocabulary is a **register-level closed set** declared at `contracts/register.yaml` under `enumeration_authority.closed_sets`, set name `authority-designation` (register ~L150–171). This is a new machinery-level declaration category: register-level closed sets are value vocabularies consumed by generated constructs that are not class fields; per-field closed/open sets remain declared in class entries, unchanged.

Generator-side plumbing: `ClosedSetDeclaration`, `EnumerationAuthority`, `Register.DesignationSet()` (fail-closed when the register does not declare the set), and `DesignationSetName = "authority-designation"` in `internal/registergen/model.go` (~L41–83). The generator substitutes the declared values into the emitted `designationVocabulary` (engine-template `@@DESIGNATION@@` slot); absence of the declaration fails the generation rather than emitting an empty or invented vocabulary.

### 3.2 Substrate: ADR-0124 Authority Class values, transcribed verbatim

The initial vocabulary is the six ADR-0124 Authority Class values, transcribed verbatim:

```
Acceptance, Review, Approval, Escalation, Replay, Evolution
```

Per the register's own authority note for the set, this follows the accepted V-L1 substrate verdict: the ADR-0124 closed authority-class set (F:7.9) is consumed through the same closed-set machinery and validation pattern (E-ENUM-MEMBERSHIP) as every ratified closed set. It is a **distinct, separately amendment-gated declaration**: the FB-GOVERNANCE-RECORDS "Authority Class" field and its ratified set are unchanged, and new designation values enter only via register amendment of *this* vocabulary.

> **OPEN ITEM (flagged for Submission Review):** seeding the vocabulary with the six Authority Class values is a **substrate reading** recorded by the executor, not a value ratified by Authority. The conservative alternative — an empty initial vocabulary, with values entering only by amendment — was available and was not taken. The register's authority text records the rationale (traceability to ADR-0124, identical machinery), but whether Authority confirms this reading at Submission Review is an open question. `DesignationVocabulary()` (`latticecontracts_gen.go` ~L1645) and `TestDesignationVocabularyMembership` make the seeded values easy to inspect and re-baseline if Authority directs otherwise.

### 3.3 Constraints C1–C5 honoured

| Constraint | How the implementation honours it |
|---|---|
| C1 — vocabulary traces to the Register | Every admissible designation value is a member of the register-declared closed set; the generator emits the vocabulary *from* the register (`DesignationSet()`), fail-closed on absence (RLQ-3 traceability). |
| C2 — separately amendment-gated | The set is declared as its own `closed_sets` entry with its own authority text; the FB-GOVERNANCE-RECORDS Authority Class field and set are untouched. New values require amendment of this declaration specifically. |
| C3 — classification surface, not authority-conferring | The designation layer carries a naming class plus an opaque `symbolic_identifier`; it participates in no authority, enforcement, or gate semantics anywhere in the contract machinery. |
| C4 — designation grants nothing | Enforced by `TestDesignationGrantsNothing` (`tests/addressability_test.go` ~L190): two references identical except for designation class (or one with no designation) are indistinguishable in every semantic the contract layer carries. |
| C5 — symbolic-identifier posture | `validateReferenceDesignation` requires `class` and `symbolic_identifier` as non-empty scalars; the symbolic identifier is an opaque name, not a resolution key. |

## 4. Register revision 11 → 12 with full regeneration (CR-8)

- `contracts/register.yaml`: `register.revision: 11 → 12`, `revised: "2026-11-26"`, `supported_revisions` extended to `[1..12]` (revision 11 remains listed — see §5). A dated revision-12 note records the realisation content, the ADR-0151/ADR-0152 provenance, and the old-revision support posture.
- **Full regeneration** of the generated contract surface (CR-8 generator change): `internal/contract/gen/latticecontracts_gen.go` (+307 lines), `internal/registergen/generate.go` (+350), `internal/registergen/model.go` (+63), and the complete generated fixture population under `tests/fixtures/generated/` (including a +152-line `index_gen.yaml` entry block and three new fixture kinds per reference-carrying class: `*-positive-ref-layers.yaml`, `*-ref-locator-malformed.yaml`, `*-ref-designation-vocabulary.yaml`).
- Downstream revision pins ripples to the new authoritative revision: `internal/query/query.go` `RegisterRevision = 12`, plus doc-comment revision references in `internal/semantic/corpus.go`, `internal/query/query.go`, `internal/determination/doc.go`, `internal/discovery/discovery.go`, `internal/evolution/foundation.go`, `internal/assessment/assessment.go`, and others.
- Regeneration integrity is enforced by the gate: `go run ./cmd/registergen -verify` → `REGENERATION GATE: PASS (empty diff)`.

## 5. Old-revision support retained

Revision 11 remains in `supported_revisions`, and revision-1..11 persisted records stay conformant (certified restart behaviour preserved, per the revision-12 register note). Old-revision handling is exercised by the semantic engine: `internal/semantic/engine_test.go` feeds inline `revision: 11` documents (malformed envelope at ~L326; unknown class at ~L353) and the identity tests derive triples at `rev-1`.

> **Correction to the executor's record (recorded here for accuracy):** the record states that "some seed docs [were] deliberately left at `revision: 11`". No seed document in the working tree declares `revision: 11` — every fixture whose `revision` field was bumped now reads `revision: 12`, and no YAML file in the repo declares revision 11 outside `register.yaml`'s revision-history comments and `supported_revisions`. Old-revision conformance is exercised by inline engine-test documents only, not by retained seed files. Separately, a few discovery fixtures still carry comments saying "Register Revision 11 pinned" (e.g. `tests/fixtures/discovery/dis-positive-single-class.yaml` L2, `tests/fixtures/discovery/seeds/second-assertion.yaml` L4) while their `revision` field is `12` — a stale-comment artefact, not a revision-11 document.

## 6. Design summary

PL-1 and PL-2 are machinery-level realisations: no field contract changed shape, no class was added, no existing semantics narrowed. Identity is a pure derivation over the register; addressability is two optional, semantically inert layers over the existing reference carriage; the designation vocabulary is register-owned and amendment-gated; and the whole surface is regenerated and gate-verified rather than hand-maintained.
