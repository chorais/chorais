# D-REAL-LAT-4 — Conformance Position

**Deliverable:** D-REAL-LAT-4
**Commission:** AUTHORITY-REAL-LAT-01-COMMISSION-01
**Programme:** REGISTRY-ARCHITECTURE
**Realisation:** REAL-LAT-01 (Identity And Addressability Realisation)
**Repository:** `/Users/calum.shaw-mackay/dev/lattice`, uncommitted working-tree diff (509 files, +2660/−574)
**Register revision:** 12

This document states the conformance position of PL-1 and PL-2 against the commission's acceptance criteria (AC-RLAT-1..6), the remaining exclusions, and the open item. Evidence cites are real paths and symbols verified in the working tree; validation commands and their results are recorded in D-REAL-LAT-3.

---

## 1. Acceptance-criteria mapping

### AC-RLAT-1 — Identity triple — **MET**

The ADR-0151 identity triple `{namespace, name, version}` is derived, fail-closed, and not a storage key.

| Requirement aspect | Evidence |
|---|---|
| Derivation via registergen | `IdentityNamespaceOf` / `IdentityNameOf` (`internal/registergen/model.go` ~L319/L329; L-27 family-prefix rule); emitted per class by `emitRegistryEntry` (`internal/registergen/generate.go` ~L1341); generated surface `IdentityOf(classID, revision) (RecordIdentity, bool)` with `Canonical()` → `namespace/name@version` (`internal/contract/gen/latticecontracts_gen.go` ~L1621). |
| Fail-closed | Unknown class or unsupported revision yields `ok=false`, never an invented identity; tested in `TestIdentityVersionIsTheRecordVersionContract` (`tests/identity_test.go`) against `{0, -1, 99, rev+1}` and `NOT-A-REGISTER-CLASS`. |
| Not a storage key | Records remain keyed by contract class + ULID (revision-12 register note, `contracts/register.yaml`); `TestIdentityIndependentOfStorage` (`tests/identity_test.go` ~L191) asserts the triple and the storage key are distinct surfaces. |
| Version is the record's version contract | Version is deliberately not class data (`classContract` carries `Namespace`/`Name` only, `latticecontracts_gen.go` ~L801); `TestIdentityVersionIsTheRecordVersionContract` shows the version component tracks the record's declared revision. |

### AC-RLAT-2 — Addressability layers — **MET**

`RecordReference` gains optional additive `locator {scheme, address}` and `designation {class, symbolic_identifier}` layers.

| Requirement aspect | Evidence |
|---|---|
| Layer types | `RecordLocator`, `RecordDesignation` (`internal/contract/gen/latticecontracts_gen.go` ~L49–72), fields `Locator *RecordLocator \`yaml:"locator,omitempty"\`` and `Designation *RecordDesignation \`yaml:"designation,omitempty"\`` on `RecordReference` (~L46–68). |
| Additive / omitempty | Reference identity remains `{target_class, identifier}`; explicit null ≡ absent; allowed-key map widened only to the two named layers (`validateReference` ~L1891); violations reuse `RuleRefTyping`/`RuleEnumMembership` — no new failure classes (G-3). |
| Validation | `validateReferenceLocator` (~L1950: exactly `{scheme, address}`, non-empty) and `validateReferenceDesignation` (~L1996: exactly `{class, symbolic_identifier}`, class ∈ register-declared closed set). |
| Register-owned vocabulary | `enumeration_authority.closed_sets` entry `authority-designation` (`contracts/register.yaml` ~L150–171), values transcribed to generated `designationVocabulary` / `DesignationVocabulary()` via `Register.DesignationSet()` (`internal/registergen/model.go` ~L41–83, fail-closed on absence). |
| Exercised | Generated fixture controls `*-positive-ref-layers.yaml` (accepted), `*-ref-locator-malformed.yaml` (E-REF-TYPING), `*-ref-designation-vocabulary.yaml` (E-ENUM-MEMBERSHIP), indexed in `tests/fixtures/generated/index_gen.yaml` (+152 lines). |

### AC-RLAT-3 — Designation grants nothing — **MET**

Enforced by `TestDesignationGrantsNothing` (`tests/addressability_test.go` ~L190): two references identical except for designation class (or one with no designation at all) are indistinguishable in every semantic the contract layer carries — the C4 invariant. Supporting posture: designation is a declarative naming surface with an opaque `symbolic_identifier` (C5); it participates in no authority, enforcement, or gate semantics (C3); the register authority text for the set states "designation references authority; it never confers it" (`contracts/register.yaml` ~L155–171). The closed set is separately amendment-gated from the FB-GOVERNANCE-RECORDS Authority Class field (C1/C2).

### AC-RLAT-4 — Register-generation gates valid — **MET**

Both generation gates pass on the final working tree (captured in D-REAL-LAT-3 §1):

- `go run ./cmd/registergen -verify` → `REGENERATION GATE: PASS (empty diff)`
- `go run ./cmd/behaviourgen -verify` → `BEHAVIOURAL CORPUS GATE: PASS (empty diff, 0 orphans)`

The register revision was advanced 11→12 with full regeneration (CR-8: `internal/registergen/generate.go` +350, `internal/registergen/model.go` +63, `internal/contract/gen/latticecontracts_gen.go` +307, complete generated fixture population), and the prescribed downstream ripple is in place (`internal/query/query.go` `RegisterRevision = 12`; `internal/query/query_test.go` revision-header assertion 11→12).

### AC-RLAT-5 — No doctrine modified — **MET**

The diff is confined to the register contract, the register generator, generated output, generated and seed fixtures, estate tests, and revision-pin ripples. Verified:

- `contracts/families/*.yaml`: **empty diff** — no family-level field contract changed.
- No class added or field reshaped; the revision-12 register note records "Nothing existing narrows".
- The FB-GOVERNANCE-RECORDS Authority Class field and its ratified set are unchanged; the designation vocabulary is a distinct, separately amendment-gated declaration (`contracts/register.yaml` ~L155–171, explicit in the authority text).
- No authority record, determination, or charter content was modified by the implementation diff.

### AC-RLAT-6 — PL-1 and PL-2 complete — **MET**

PL-1 (Identity Schema) and PL-2 (Addressability Layers) are both implemented, gate-verified, and test-exercised as mapped above. Both are complete per the commission; the only non-complete element within PL-2's nominal scope is fabric-scope designation, which was excluded by design (below).

---

## 2. Remaining exclusions

| Exclusion | Status | Basis |
|---|---|---|
| M-L3 | Excluded — unchanged | Outside REAL-LAT-01 scope; no M-L3 content appears in the diff. |
| M-L4 | Excluded — unchanged | Outside REAL-LAT-01 scope; no M-L4 content appears in the diff. |
| M-L5 | Excluded — unchanged | Outside REAL-LAT-01 scope; no M-L5 content appears in the diff. |
| M-L7 | Excluded — unchanged | Outside REAL-LAT-01 scope; no M-L7 content appears in the diff. |
| Fabric-scope designation | **Not implemented** — deferred as an addressability-class concern | No fabric-class ref-layer fixtures were generated (the ref-layer fixture population covers fa/fb-bridge/fc/fd/fe/ff classes only); the designation machinery is exercised at record-reference scope, not fabric scope. |

---

## 3. Open item — designation-vocabulary substrate reading

**OPEN — awaiting Authority confirmation at Submission Review.**

The designation vocabulary was **seeded** with the six ADR-0124 Authority Class values (`Acceptance, Review, Approval, Escalation, Replay, Evolution`), transcribed verbatim per the accepted V-L1 substrate verdict and recorded as such in the register's authority text for the set. This is an executor substrate reading, not an Authority-ratified vocabulary: the conservative alternative — an empty initial vocabulary, with values entering only via register amendment (C2) — was available and was not taken.

The implementation makes the reading cheap to revisit if Authority directs otherwise: the vocabulary is declared in exactly one place (`contracts/register.yaml`, `enumeration_authority.closed_sets: authority-designation`), is emitted into generated data by the fail-closed `DesignationSet()` path, and is inspectable via `DesignationVocabulary()`; amending the declaration regenerates the surface without any other change. Separately amendment-gated from the Authority Class field (C2), the seed cannot narrow or alter any ratified set.

Nothing else about PL-2's conformance depends on this reading: the C4 invariant (`TestDesignationGrantsNothing`), the closed-set validation (E-ENUM-MEMBERSHIP), and the amendment gate hold for any vocabulary content.

---

## 4. Position statement

PL-1 and PL-2 are complete against AC-RLAT-1..6, with both generation gates green on the final working tree and all new tests passing. The remaining exclusions (M-L3, M-L4, M-L5, M-L7, fabric-scope designation) are unchanged from the commission's exclusion posture. One open item (designation-vocabulary seed reading) is carried to Submission Review for Authority confirmation. Deviations and the environmental test note are recorded in D-REAL-LAT-3; the per-area change inventory is in D-REAL-LAT-2; the design record is in D-REAL-LAT-1.
