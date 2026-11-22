# ECOS-F:3
# ECOS-F:3:7
# Type Inventory
# Deliverable D-2

## Status

Execution Evidence — Commissioned Work Unit ECOS-F:3:7

## Purpose

Complete inventory of all domain-level Go constructs in the Lattice repository (`github.com/chorais/lattice`, go 1.26.0), each identified by package, purpose and associated register concepts. Per AC-1 this inventory covers every package; nothing is sampled.

## Package Map

```text
internal/contract/gen   generated contract types + layer-1 validator
internal/store          provider seam, error taxonomy, envelope
internal/store/fs       filesystem persistence provider
internal/store/sqlite   sqlite persistence provider
internal/store/postgres postgres persistence provider
internal/assertion      assertion lifecycle path
internal/identity       ULID identity gate
internal/harness        provider-neutral conformance harness
internal/restart        CA-1 two-phase restart validation
internal/registergen    register-as-data models + artefact generator
internal/certify        certification matrix
internal/record         EMPTY — contains no Go files
cmd/certify             WP-07 certification CLI (101 lines)
cmd/conformance         provider conformance harness CLI (256 lines)
cmd/lattice             placeholder entry point (6 lines, empty main)
cmd/registergen         WP-04 regeneration CLI (35 lines, -verify gate)
cmd/restartcheck        CA-1 restart validation CLI (243 lines)
```

---

# 1. internal/contract/gen — `latticecontracts_gen.go` (381 lines, generated; DO NOT EDIT header; registergen v1.0.0; revision 6 provenance)

| Construct | Kind | Purpose | Register Concepts |
|---|---|---|---|
| `Assertion` | struct (15 fields) | The single implemented register class: Identity, Context, Derived From, Contradictions (`RecordReference` typed fields), Fact fields, metadata, lifecycle | FA-ASSERTION |
| `RecordReference` | struct (`TargetClass`, `Identifier`) | Typed reference surface (IR-3/IR-4 ref-typing) | FA-ASSERTION; reference-surface concept used by 41 derived classes |
| `ValidationViolation` | struct | Validator diagnostic carrying rule identity | Error taxonomy (ET-1); rule identity |
| `E-IDENTITY`, `E-VERSION`, `E-UNKNOWN-FIELD`, `E-CARDINALITY`, `E-REF-UNTYPED`, `E-REF-WRONG-TYPE`, `E-REF-EMBEDDING`, `E-ENUM`, `E-MALFORMED-VALUE` | 9 string constants | Closed rule vocabulary for layer-1 rejection | FA-ASSERTION invariants; rule identity (E2-R1) |
| `fieldContract` | struct | Field metadata: required/optional, type, cardinality, enum membership | Field metadata concept |
| `classContract` | struct | Class-level contract: revision bounds, field contracts, typed-reference mapping | Contract model |
| `classRegistry` | map | Contains exactly one entry: `FA-ASSERTION` | FA-ASSERTION only — the 41 derived classes have no registry entry |
| `supportedRevisions` | slice [1..6] | Register revision compatibility surface (Revisions 1–6) | Revision tracking |
| `ValidateLatticeDocument` | func | Layer-1 validation: YAML profile anchors/aliases/tags, envelope shape, revision, unknown fields, missing-required, cardinality, ref-typing (IR-3/IR-4), enum membership, value shape | Validation contract; FA-ASSERTION invariants (structural subset) |

## 2. internal/store — `store.go` (156 lines), `envelope.go` (93 lines)

| Construct | Kind | Purpose | Register Concepts |
|---|---|---|---|
| `ErrorClass` | type | Classified error values (ET-1 contract violation, ET-2 absent) | Error taxonomy |
| `Error` + `ET1` / `ET2` sentinels, `IsET1` / `IsET2`, `ViolationRule` | types/funcs | Fail-closed error classification with recorded rule identity | ET-1, ET-2 |
| `Capabilities` | struct (10 bools) | Declared capability surface — **all fields declared false** by every provider, each with recorded rationale (TA-01 D-7 sharding pause; ADR-0137 snapshot pause; optimistic-concurrency deferral) | Provider capability posture |
| `RecordRef` | struct (`Class`, `ID`) | Class-qualified record handle | Record identity |
| `Store` | interface (`Capabilities`, `Persist`, `Retrieve`, `Exists`) | Provider-neutral persistence seam | Persistence contract; repository contract (narrow: no update/delete/query) |
| `Envelope` | struct (`Revision`, `Type`, `ObjectID`) | Record envelope: revision, class type, object identity | Record Envelope (IA-01); revision tracking |
| `ParseEnvelope` | func | Shape extraction only — layer-1 does not evaluate meaning | Envelope contract |
| `objectIdentity` | type (scalar `Id`) | Single canonical identity (IR-1) | Identity model |

## 3. internal/store/fs / sqlite / postgres — provider adapters

| Construct | Kind | Purpose | Register Concepts |
|---|---|---|---|
| filesystem `Store` | concrete type (10 KB) | temp+rename atomic writes; `records/<class>/<Id>.yaml` layout; duplicate persist → ET-1 | Persistence contract; FA-ASSERTION admission |
| sqlite `Store` | concrete type (10 KB) | schema-versioned relational persistence; byte-identity round-trip; dark-failure probes | Persistence contract |
| postgres `Store` | concrete type (15 KB) | provider-owned certification database provisioning (`BaseDSN`); same conformance surface | Persistence contract |
| all three `Capabilities()` | method | Return all-false capability declaration with rationale | Declared absence — honesty posture, not stubs |

## 4. internal/assertion — `path.go` (244 lines)

| Construct | Kind | Purpose | Register Concepts |
|---|---|---|---|
| `Path` | type over `store.Store` | Assertion lifecycle: Persist (AQ-1 ULID identity policy + contract gate + duplicate fail-closed), Retrieve (ET-2 absent), Exists, Supersede (AQ-3: admitted assertions immutable; successor must reference prior via Supersedes; prior must exist) | FA-ASSERTION lifecycle invariants |
| `checkIdentity` | func | ULID admission gate | Identity policy |
| `normalise` | func | nil → empty normalisation | Value-shape discipline |
| `envelopeDocument` | func | Canonical envelope rendering; deliberate non-introduction of IA-01 envelope extension (TA-05 AQ-2) | Envelope; serialisation contract |
| render/decode helpers | funcs | Canonical field order `revision, type, object`; byte-identical rendering verified against provider-typed path | Serialisation contract; determinism |

## 5. internal/identity — `ulid.go` (47 lines)

| Construct | Kind | Purpose | Register Concepts |
|---|---|---|---|
| `IsULID` | func | 26-char Crockford Base32 uppercase; first char ≤ 7. Identity **issuance** is explicitly out of scope (IA-01 §15 non-goal) | Identity validation surface |

## 6. internal/harness — `harness.go` (315 lines), `equivalence.go` (87 lines)

| Construct | Kind | Purpose | Register Concepts |
|---|---|---|---|
| `Opener` | interface seam | Provider opening abstraction for conformance runs | Provider neutrality |
| `Corpus` | type | Generated fixture corpus | Golden corpus |
| `Outcome` / `FixtureResult` | types | Per-fixture verdicts with **byte-identical requirement** | Conformance; determinism |
| `RunResult` | type | Machine-readable run summary | E2-R1 evidence |
| `Agree` | func | Cross-provider equivalence comparison | Cross-provider equivalence |

## 7. internal/restart — `restart.go` (608 lines)

| Construct | Kind | Purpose | Register Concepts |
|---|---|---|---|
| `Manifest` / `PersistedPositive` | types | Phase-1 artefacts (persist positives, close provider) | CA-1 restart chain |
| `Report` / `PositiveVerification` / `NegativeRetry` | types | Phase-2 re-read, revalidate, report; negative retry discipline | Restart validation |
| two-phase chain | funcs | Each invocation a separate OS process — Terminate Process step honoured as evidence fact | CA-1; ECOS-F:2:5 AC25 |

## 8. internal/registergen — `model.go` (223 lines), `generate.go` (1,073 lines)

| Construct | Kind | Purpose | Register Concepts |
|---|---|---|---|
| `Register`, `Family`, `Class`, `Field`, `Invariant`, `ContractSource` | structs | Register-as-data executable models — **all 7 families and all 43 classes load through these models** | Whole-register representation as data |
| `LoadContractSource` | func | Loads and validates declared field/invariant/enum counts against register YAML | Register integrity |
| `GoType`, `GoFieldName` | funcs | Type-mapping rules (exercised for the one implemented class) | Generation |
| generator | funcs | Generates types/validator (implemented class only), 11 fixtures, docs (`FA-ASSERTION.md`, `crosswalk.md`, `manifest.md`), regen gate; provenance strings record 1 implemented / 41 derived / 1 determined | Regeneration gate; provenance |

## 9. internal/certify — `certify.go` (710 lines)

| Construct | Kind | Purpose | Register Concepts |
|---|---|---|---|
| certification matrix | funcs | Linkage, index (11 entries), regeneration, ET-1/ET-2 error-taxonomy probes, path, drift, fixtures | Certification discipline |

## 10. cmd/ — executable entry points

| Construct | Kind | Purpose | Register Concepts |
|---|---|---|---|
| `cmd/certify` | CLI (101 lines) | Executes certification matrix; optional machine-readable report | Certification |
| `cmd/conformance` | CLI (256 lines) | Full fixture corpus against one provider; `-against` equivalence mode | Conformance; E2-R1 |
| `cmd/registergen` | CLI (35 lines) | `go run ./cmd/registergen -verify` regeneration gate | Regeneration |
| `cmd/restartcheck` | CLI (243 lines) | Two-phase restart via separate processes; `-phase compare` cross-provider equivalence | CA-1 |
| `cmd/lattice` | CLI (6 lines) | **Placeholder** — empty `main()`, exists to prove the module toolchain (WP-03); explicitly documented as superseded-later | None — flagged in D-8 |

## 11. internal/record — empty directory

```text
No Go files. No types. Present in package map only.
Recorded because AC-1 requires completeness: the directory exists
but contains nothing; it is not evidence of any realisation.
```

## Inventory Totals

```text
Non-test Go files        15
Test Go files             9  (83 test functions)
Domain structs/types    ~45 distinct constructs
Interfaces                3  (Store, Opener, plus provider-open seams)
Implemented class types   1  (FA-ASSERTION population only)
Register-as-data models   6  (Register/Family/Class/Field/Invariant/ContractSource — cover all 43 classes as data, not as types)
```

## End Of Deliverable D-2
