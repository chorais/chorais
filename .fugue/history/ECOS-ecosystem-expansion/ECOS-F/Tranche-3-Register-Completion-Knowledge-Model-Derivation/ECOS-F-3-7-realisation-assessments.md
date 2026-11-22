# ECOS-F:3
# ECOS-F:3:7
# Realisation Assessments
# Deliverables D-3 (Knowledge Model), D-4 (Contracts), D-5 (Tests)

## Status

Execution Evidence — Commissioned Work Unit ECOS-F:3:7

## Basis

Complete repository inspection of `github.com/chorais/lattice`. Per AC-6 (no architectural substitution) and AC-7 (no test inflation), each concept is graded against exactly four states:

```text
Executable Type      — concrete Go type exists
Executable Behaviour — concrete Go behaviour exists and is exercised
Schema Only          — recorded as register/contract data, no Go type
Documentation Only   — markdown / governance artefacts alone
```

---

# D-3 Knowledge Model Realisation Assessment

| Accepted Concept | State | Evidence |
|---|---|---|
| Records | Executable Type + Behaviour — **for FA-ASSERTION only** | Generated `Assertion` struct; admission/retrieval/supersession via `internal/assertion/path.go`; persistence via 3 providers. The 41 derived record classes have no Go type (schema only, `contracts/families/*.yaml`) |
| Fields | Executable Type (FA-ASSERTION); Schema Only (41 classes) | `fieldContract` metadata + struct fields for FA-ASSERTION; full field surfaces recorded as register YAML data for the 41 |
| Field metadata | Executable Type (FA-ASSERTION) | `fieldContract` in `internal/contract/gen/latticecontracts_gen.go` (required/optional, type, cardinality, enum membership) |
| Provenance | Contract-data Only | Provenance exists as contract fields and generated provenance strings (registergen `generate.go`: 1 implemented / 41 derived / 1 determined); no runtime provenance tracking type or behaviour |
| Determinations | Register Data Only | e.g. FABRIC-FF-A no-derivation-owed determination recorded in `contracts/families/post-ratification-fabric.yaml`; no executable representation |
| Evidence | Register Data Only | Contract-source citations (`derivation_source`, `owning_determination`) recorded per class in register YAML; no evidence-object type |
| Revision tracking | Executable Type + Behaviour | `supportedRevisions [1..6]` in generated validator; `Envelope.Revision`; provider schema-version handling; revision compatibility tested (`TestUnitSchemaVersion` in sqlite/postgres suites) |
| Relationships (typed references) | Executable Type (FA-ASSERTION); Schema Only (others) | `RecordReference{TargetClass,Identifier}` with IR-3/IR-4 ref-typing enforced in validator and tested; typed-reference surfaces for the 41 derived classes are register data (e.g. FF cohort's 14 typed reference fields / 23 typed targets) |
| Constraints | Executable Behaviour (structural, FA-ASSERTION); Documented Only (semantic) | Layer-1 validator enforces structural constraints (required, cardinality, enum, ref-typing, value shape); the INV-* invariant set of every class is documented in register YAML and **is not runtime-evaluated anywhere** — layer-1 never evaluates meaning (recorded design posture, ADR-0140 D-5) |
| Validation rules | Executable Type + Behaviour | 9 `E-*` closed rule constants; `ValidateLatticeDocument`; violations carry rule identity; exercised by 11 fixtures and dark tests |
| Envelope | Executable Type + Behaviour | `Envelope`, `ParseEnvelope` (shape extraction only); canonical rendering byte-equality tested |
| Identity | Executable Behaviour (validation only) | `IsULID` admission gate; issuance explicitly out of scope (IA-01 §15) |
| Collections / Discovery / Understanding / Governance / Trust / Bridge / Lifecycle / Preservation / Observation / Health / Evolution / Maturity / Dissonance semantics | Schema Only | Recorded as ratified field-level contracts in register YAML; no executable representation (generation deferred, recorded) |
| Knowledge corpus content | Not Present | No corpus content constructs anywhere in the repository (excluded by ECOS-F:3:5 commission) |

### D-3 Summary

```text
Executable Type + Behaviour   6   (Records[FA-ASSERTION], Fields[FA-ASSERTION],
                                   Field metadata, Revision tracking, Validation rules,
                                   Envelope)
Executable Type only          1   (Relationships / typed references)
Executable Behaviour only     2   (Constraints — structural layer-1 subset; Identity — validation)
Contract/Register Data Only   6   (Provenance, Determinations, Evidence, invariant semantics
                                   [documented not evaluated], the 41 class semantic surfaces)
Not Present                   1   (Knowledge corpus content)
```

---

# D-4 Contract Realisation Assessment

| Contract Surface | Realised As | Scope | Evidence |
|---|---|---|---|
| Runtime contracts | `Store` interface seam (`Capabilities`, `Persist`, `Retrieve`, `Exists`) — executable | FA-ASSERTION population only | `internal/store/store.go`; every provider implements it |
| Persistence contracts | 3 concrete providers — executable | FA-ASSERTION only | `internal/store/fs/fs.go` (temp+rename atomic, `records/<class>/<Id>.yaml`, duplicate → ET-1); `internal/store/sqlite/sqlite.go` (schema-versioned); `internal/store/postgres/postgres.go` (provider-owned certification DB provisioning) |
| Validation contracts | `ValidateLatticeDocument` layer-1 validator + 9 `E-*` rules — executable | FA-ASSERTION only | `internal/contract/gen/latticecontracts_gen.go`; drift gate proves provider verdicts match validator verdicts |
| Repository contracts | **Narrow**: Persist / Retrieve / Exists only — executable | FA-ASSERTION only | No Update, Delete, Query, Indexing, Pagination, Transactions, or Concurrency surfaces exist; all `Capabilities()` declare false with recorded rationale (TA-01 D-7 sharding pause; ADR-0137 snapshot pause; optimistic-concurrency deferral). Declared absence, not hidden stubs |
| Serialisation contracts | Canonical envelope render/decode with byte-identical output — executable | FA-ASSERTION only | `internal/assertion/path.go` (`envelopeDocument`, canonical order `revision, type, object`); byte-equality between path rendering and provider-typed path tested (`TestPathRenderingMatchesProviderTypedPath`); golden fixtures require byte identity |
| Supersession contracts | `Path.Supersede` — executable | FA-ASSERTION only | AQ-3 immutability + Supersedes reference chain; four dedicated tests |
| Restart contracts | Two-phase OS-process restart chain — executable | FA-ASSERTION only | `internal/restart/restart.go`; `cmd/restartcheck`; CA-1 chain honoured as evidence fact |
| Conformance contracts | Provider-neutral harness + cross-provider `Agree` — executable | FA-ASSERTION only | `internal/harness/`; `cmd/conformance` (filesystem / sqlite / postgres + equivalence modes) |
| Contracts of the 41 derived classes | Register contract data (complete field-level YAML definitions) — schema only | Whole-register | `contracts/families/*.yaml`; loaded by `internal/registergen/model.go` (`LoadContractSource`); no Go types, validators, persistence, or tests |

### D-4 Summary

Every contract surface that exists in code exists **for exactly one register class: FA-ASSERTION**. The 41 derived classes exist as complete ratified contract *data* — executable register representation — but not as executable per-class contracts. This distinction is recorded rather than blurred: register-as-data loading is not class realisation.

---

# D-5 Test Realisation Assessment

## Test Suite Inventory (repository truth: 9 test files, 83 test functions)

| Test File | Functions | Classes Exercised |
|---|---|---|
| `internal/assertion/path_test.go` | 14 | FA-ASSERTION lifecycle |
| `internal/store/fs/fs_test.go` | 9 | FA-ASSERTION persistence (filesystem) |
| `internal/store/sqlite/sqlite_test.go` | 16 | FA-ASSERTION persistence (sqlite) |
| `internal/store/postgres/postgres_test.go` | 17 | FA-ASSERTION persistence (postgres) |
| `internal/harness/harness_test.go` | 10 | Harness / corpus / agreement |
| `internal/restart/restart_test.go` | 8 | CA-1 restart chain |
| `internal/certify/certify_test.go` | 3 | Certification matrix |
| `internal/identity/ulid_test.go` | 2 | Identity gate |
| `tests/contracts_test.go` | 4 | Regeneration gate, fixtures, assertion decode |

## Test Classes Exercised (per test file)

| Test Kind | Evidence | Count (approx.) |
|---|---|---|
| Unit | `TestUnit*` in sqlite/postgres/fs suites; `TestIsULID*`; `TestNewRejects*`; `TestManifestRoundTrip`; `TestScratchRootIsFreshPerRun` | ~30 |
| Integration | `TestIntegrationPersistRetrieveValidateRestart` (sqlite + postgres); `TestPersistRetrieveRoundTrip`; `TestPersistRetrieveTypedRoundTrip` | ~6 |
| Golden | `TestGoldenFixtureOutcomes` (sqlite + postgres); positive/negative fixture acceptance in `tests/contracts_test.go`; 11-fixture corpus in conformance/certification | ~5 |
| Dark | `TestDarkCorruptStoredRecord`; `TestDarkTamperedIdentityRow`; `TestDarkInsertInvalidDocumentDirectly` (sqlite + postgres); `TestDarkCorruptRecordAfterRestart`; `TestDarkMissingRecordET2AfterRestart`; `TestRetrieveCorruptStoredRecordFailsClosed`; `TestRetrieveCorruptRecordFailsClosed` | ~10 |
| Regression | `TestRegenerationGate` (empty-diff regeneration); drift gate in certification matrix | 2 |
| Conformance | `TestConformanceFullCorpus` (sqlite + postgres + equivalence); harness corpus rejection tests (`TestRunCorpus*`) | ~9 |
| Equivalence | `TestEquivalenceFilesystemBaseline` (sqlite); `TestEquivalenceCertifiedBaselines` (postgres); `TestCrossProviderRestartEquivalence`; `TestAgree*` | ~7 |
| Provider conformance CLI | `go run ./cmd/conformance -provider filesystem` executed at submission: `SUMMARY: total=11 ... failed=0` — CONFORMANCE: PASS | corpus-level |

## Realisation Determination per Artefact Class

| Artefact | Implemented & Executed | Implemented but Incomplete | Absent |
|---|---|---|---|
| FA-ASSERTION type + validator | Yes — 83 test functions, all passing | — | — |
| FA-ASSERTION persistence (3 providers) | Yes — unit/golden/dark/conformance/equivalence/restart | — | — |
| FA-ASSERTION lifecycle (admission/supersession) | Yes — 14 path tests incl. 4 supersession tests | — | — |
| Register tooling (registergen, certify, harness, restart) | Yes — dedicated suites | — | — |
| 41 derived register classes | — | — | **Absent — nothing exists to test.** No test is claimed, planned, or conceptualised on their behalf (AC-7) |
| Runtime invariant evaluation (any class) | — | — | Absent — no runtime evaluates INV-* semantics (recorded design posture) |
| `cmd/lattice` binary | — | — | Absent — 6-line placeholder, untested (flagged D-8) |

## Gate Results at Submission (executed this session)

```text
go build ./...                          PASS
go vet ./...                            PASS
go test ./...                           PASS (all test packages ok)
go run ./cmd/registergen -verify        PASS (empty diff)
go run ./cmd/certify                    PASS (11/11 fixtures; PATH, DRIFT, FIXTURES all PASS)
go run ./cmd/conformance -provider filesystem
                                        PASS (total=11, failed=0)
```

## End Of Deliverables D-3, D-4, D-5
