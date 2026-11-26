# D-REAL-LAT-2 — Implementation Changes (per-area inventory)

**Deliverable:** D-REAL-LAT-2
**Commission:** AUTHORITY-REAL-LAT-01-COMMISSION-01
**Programme:** REGISTRY-ARCHITECTURE
**Realisation:** REAL-LAT-01
**Diff scope at time of writing:** 509 files changed, +2660/−574 (`git --no-pager diff --stat`, lattice working tree, uncommitted)

All paths below are real, verified paths in `/Users/calum.shaw-mackay/dev/lattice`. Line references are to the working tree at inspection time.

---

## 1. Register contract changes — `contracts/register.yaml`

- `register.revision: 11 → 12`; `register.revised: "2026-11-26"`.
- `register.supported_revisions: [1..11] → [1..12]`.
- New dated revision-12 note in the revision-history comment block: records the REGISTRY-ARCHITECTURE realisation provenance (AUTHORITY-REAL-LAT-01, PL-1/PL-2), the ADR-0151 identity derivation rule (family prefix = namespace per L-27; class name = name; version = the record's declared document revision), the ADR-0152 locator/designation layers, the V-L1 substrate verdict, the "nothing existing narrows" / class+ULID keying statement, and revisions-1..11 support.
- New register-level closed set under `enumeration_authority.closed_sets` (previously `closed_sets: []`):
  - `set: authority-designation`
  - `values: [Acceptance, Review, Approval, Escalation, Replay, Evolution]`
  - `authority:` note recording ADR-0152 / PL-2 provenance, the V-L1 substrate verdict (ADR-0124 closed authority-class set F:7.9 transcribed verbatim, consumed through the same closed-set machinery / E-ENUM-MEMBERSHIP pattern), the separately-amendment-gated status relative to the FB-GOVERNANCE-RECORDS Authority Class field, and the C4/C5 no-authority-confer posture.
- Note: the register's `closed_sets` declaration category was previously per-field only ("declared per-field in class entries"); the new register-level category is documented in the added comment ("machinery-level value vocabularies consumed by generated constructs that are not class fields").
- `contracts/families/*.yaml` files were **not modified** (empty diff for the families directory). The addressability layers are structural machinery in the generator and register, not family-level field contracts.

## 2. Generated contract surface — `internal/contract/gen/latticecontracts_gen.go`

(+307 lines relative to baseline; regenerated output of the generator, not hand-edited.)

- `RecordReference` (~L46–68): two new optional fields, `Locator *RecordLocator \`yaml:"locator,omitempty"\`` and `Designation *RecordDesignation \`yaml:"designation,omitempty"\``, with doc comments recording the ADR-0152 D-A additive posture ("presence or absence never changes what the reference identifies").
- New types `RecordLocator` (`{Scheme, Address}`, ~L69–72) and `RecordDesignation` (`{Class, SymbolicIdentifier}`, ~L49–51).
- New generated contract data `designationVocabulary = []string{"Acceptance", "Review", "Approval", "Escalation", "Replay", "Evolution"}` (~L1640) with accessor `DesignationVocabulary()` returning a defensive copy (~L1645).
- New generated identity machinery: `classContract` gains `Namespace`/`Name` fields (~L801–811); `RecordIdentity` type with `Canonical()` rendering `namespace/name@version`; `IdentityOf(classID string, revision int) (RecordIdentity, bool)` (~L1621), fail-closed on unknown class or unsupported revision.
- `validateReference` (~L1891–1948): allowed-key map widened to `{target_class, identifier, locator, designation}`; explicit null on either layer treated as absent; dispatch to the two new validators.
- New `validateReferenceLocator` (~L1950): exactly `{scheme, address}`, both non-empty scalars; unexpected keys rejected; violations under `RuleRefTyping` (no new failure classes, G-3).
- New `validateReferenceDesignation` (~L1996): exactly `{class, symbolic_identifier}`, both non-empty; `class` must be a member of `designationVocabulary` else `RuleEnumMembership` violation ("designation class not in the register-declared closed designation vocabulary").

## 3. Generator changes — `internal/registergen/` (CR-8)

- `internal/registergen/generate.go` (+350 lines):
  - Engine template: `RecordReference`/`RecordLocator`/`RecordDesignation` type templates; `@@DESIGNATION@@` substitution slot for the emitted vocabulary; `RecordIdentity`/`IdentityOf`/`Canonical` templates; `validateReferenceLocator`/`validateReferenceDesignation` templates.
  - Fixture generation (`buildFixtures`) signature extended to `buildFixtures(class Class, revision int, designationValues []string)`. For each reference-carrying class it now emits three additional fixtures (see §4).
  - **Generator defect fixed during the work:** the layered positive fixture initially cloned the base positive's record identifier, colliding with it when both are loaded into the same corpus. The fix assigns the layered fixture its own identifier — the code locates the field typed "Identifier" and writes `kebab(class.ID) + "-layered-001"` (e.g. `Id: fa-relationship-layered-001` in `tests/fixtures/generated/fa-relationship-positive-ref-layers.yaml` vs the base `fa-relationship-001`), with a comment recording why ("it must carry its own record identifier or [it collides]").
- `internal/registergen/model.go` (+63 lines):
  - `Register` gains `EnumerationAuthority EnumerationAuthority \`yaml:"enumeration_authority"\``.
  - New types `ClosedSetDeclaration` (`{set, values, authority}`) and `EnumerationAuthority` (`{note, closed_sets, open_sets}`) — register-level machinery-vocabulary declarations, distinct from per-field sets (RLQ-3 traceability).
  - New `DesignationSetName = "authority-designation"` constant and `Register.DesignationSet()` lookup, failing closed with an error when the register does not declare the required set.
  - New `IdentityNamespaceOf(classID string) string` (~L319) and `IdentityNameOf(classID string) string` (~L329): the L-27 family-prefix derivation, documented alongside `GoTypeName`.

## 4. Generated fixture population — `tests/fixtures/generated/`

The full generated fixture corpus was regenerated at revision 12. Three new fixture kinds were added for every reference-carrying class (files untracked/new):

- `*-positive-ref-layers.yaml` — accepted control with both layers populated, e.g. `tests/fixtures/generated/fa-relationship-positive-ref-layers.yaml` (evidence reference carrying `locator: {scheme: lattice, address: local://fa-relationship}` and `designation: {class: Acceptance, symbolic_identifier: fa-relationship-designation-000}`). Classes covered include `fa-*` (relationship, relationship-aggregate, engram, understanding-event), `fb-bridge-governance-and-lifecycle-records`, `fc-snapshot-manifest`, all `fd-*` record classes, `fe-*` record classes, and `ff-*` (maturity-candidate/evidence, dissonance-candidate/evidence). No `fabric-ff-*` ref-layer fixtures were generated (fabric-scope designation deferred — see D-REAL-LAT-1 §2.2).
- `*-ref-locator-malformed.yaml` — rejected control (e.g. `tests/fixtures/generated/fa-relationship-ref-locator-malformed.yaml`), exercising `E-REF-TYPING`.
- `*-ref-designation-vocabulary.yaml` — rejected control exercising `E-ENUM-MEMBERSHIP` (designation class outside the declared vocabulary).
- `tests/fixtures/generated/index_gen.yaml` (+152 lines): index entries for every new fixture with expected outcome and expected rule (`accepted`; `rejected, expected_rule: E-REF-TYPING`; `rejected, expected_rule: E-ENUM-MEMBERSHIP`).
- All pre-existing generated fixtures were regenerated (revision field `12`), byte-for-byte apart from the intended changes; the FA-ASSERTION legacy fixture population is intentionally excluded from layering (estate-level exercise instead — see generator comment in `buildFixtures`).

## 5. New estate-level tests (3 files, untracked)

- `tests/identity_test.go` (PL-1):
  - `TestIdentityTripleDerivation` — `IdentityOf` is total over `ContractClassIDs()` at the current register revision; spot-checks canonical forms; exercises `Canonical()`.
  - `TestIdentityVersionIsTheRecordVersionContract` — version component differs between current and `rev-1` (record version contract, WP-02 §6.1); fail-closed for revisions `{0, -1, 99, rev+1}` and unknown class `NOT-A-REGISTER-CLASS`.
  - `TestIdentityIndependentOfStorage` — the identity triple and the storage key are distinct surfaces; deriving identity does not alter the record key.
- `tests/addressability_test.go` (PL-2):
  - `TestDesignationVocabularyMembership` — vocabulary surface against the register declaration.
  - `TestDesignationGrantsNothing` (~L190) — the C4 invariant: two references identical except for designation class (or one with no designation) are indistinguishable in every semantic the contract layer carries.
  - Additional addressability-layer tests covering locator shape/malformed controls and designation vocabulary rejection (fixture-driven via the generated index).
- `internal/registergen/identity_designation_test.go` (generator level):
  - `TestIdentityDerivationHelpers` — `IdentityNamespaceOf`/`IdentityNameOf` per class; degenerate unqualified label degrades to the whole label for both components.
  - Designation-set tests: `DesignationSet()` resolution and fail-closed behaviour when the register declaration is absent.

## 6. Seed-fixture revision ripple — `tests/fixtures/`

- Hand-authored seed corpora bumped to the new register revision: `tests/fixtures/query/seeds/*.yaml`, `tests/fixtures/discovery/seeds/*.yaml`, `tests/fixtures/foundation/seeds/*.yaml`, `tests/fixtures/assessment/seeds/*.yaml`, `tests/fixtures/determination/seeds/*.yaml`, and the corpus indices (`tests/fixtures/{query,discovery,foundation,assessment,determination}/index.yaml`), each changing `revision: 11 → 12`.
- Example verified hunk: `tests/fixtures/query/seeds/mesh-assertion.yaml` (`-revision: 11` / `+revision: 12`).

## 7. Downstream executor revision pins (prescribed ripple)

- `internal/query/query.go`: `const RegisterRevision = 11 → 12` (the executor fails closed if the register source moves off this revision).
- `internal/query/query_test.go` (~L536): one hardcoded header-shape assertion updated `h.Content[1].Value != "11"` → `!= "12"` in `TestQueryResultShapes` — the prescribed ripple for the revision advance.
- Doc-comment revision references updated without behaviour change (2-line changes): `internal/semantic/corpus.go` ("Register Revision 11 remains authoritative" → 12; population count line), `internal/determination/doc.go`, `internal/discovery/discovery.go`, `internal/evolution/foundation.go`, `internal/assessment/assessment.go`, `internal/determination/determination.go`, `internal/query/query.go` (comment), `internal/behaviourgen/generate.go`, `internal/semantic/classify.go`.
- Corpus-test revision ripples (+6 lines each): `internal/assessment/corpus_test.go`, `internal/determination/corpus_test.go`, `internal/discovery/corpus_test.go`, `internal/evolution/corpus_test.go`, `internal/query/corpus_test.go`, `internal/determination/determination_test.go`.

## 8. Known deviation carried in the generated output

- `internal/contract/gen/latticecontracts_gen.go` is not gofmt-clean (`gofmt -l` flags the file): a pre-existing formatting artefact in the generated `Assertion` struct field alignment (visible via `gofmt -d`). It was deliberately left untouched: regenerating or reformatting it is out of scope for this realisation and formatting drift in generated output is owned by the generator (CR-8 output), not hand-edited. Recorded in D-REAL-LAT-3 §deviations (f).

## 9. Not modified

- `contracts/families/*.yaml` — no family-level field contract changed (verified: empty diff over the families directory).
- No doctrine, charter, or authority-record content inside the lattice repo was modified by this diff; the changes are confined to the register contract, the generator, generated output, fixtures, estate tests, and revision-pin ripples (see D-REAL-LAT-4 AC-RLAT-5).
