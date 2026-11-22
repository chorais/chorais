# ECOS-F:3
# ECOS-F:3:7
# Register-to-Type Crosswalk
# Deliverable D-1 (+ D-6 Coverage Matrix)

## Status

Execution Evidence — Commissioned Work Unit ECOS-F:3:7

## Purpose

Map every accepted Register Revision 6 item to its concrete code representation within the Lattice repository (`github.com/chorais/lattice`), determining whether each item is:

```text
Realised   — exists as executable Go types, behaviour and tests
Partial    — exists in code but incompletely
Missing    — no executable code representation exists
N/A        — no derivation or implementation owed (determined class)
```

Per commission AC-6 and AC-8: register derivations are not counted as implementation evidence; repository state supersedes all narrative. Documentation is not executable code.

## Inspection Basis

Complete repository inspection (AC-1 — no selective sampling):

```text
Non-test Go files        15
Test Go files             9   (83 test functions)
Generated artefacts       3   (docs/contracts/generated/)
Contract source families  7   (contracts/families/*.yaml)
Module                    github.com/chorais/lattice (go 1.26.0)
```

## Register Population Basis

Register Revision 6 distribution (corroborated against generated provenance strings in `internal/registergen/generate.go` and the register YAML):

```text
1 Implemented   (FA-ASSERTION)
41 Derived      (field-level derived, generation deferred)
1 Determined    (FABRIC-FF-A — no-derivation-owed)
43 Total
```

Staging references were extracted per-class from `contracts/families/*.yaml` (no awk carryover; each class block matched to its own `staging_ref`).

---

# D-1 Register-to-Type Crosswalk

## Legend

```text
Architectural State — status recorded in Register Revision 6
Code Representation — concrete repository artefacts
Status              — Realised / Partial / Missing / N/A (Determined)
```

## Realised Item

| Register Item | Architectural State | Code Representation | File(s) | Status |
|---|---|---|---|---|
| FA-ASSERTION (Assertion) | Implemented (field-level, code-generated) | Generated `Assertion` struct (15 fields), `RecordReference`, `ValidationViolation`, 9 `E-*` rule constants, layer-1 validator `ValidateLatticeDocument`, `fieldContract`/`classContract` metadata, `classRegistry` entry, `supportedRevisions [1..6]`; `Path` admission/retrieval/supersession lifecycle; `Envelope`/`ParseEnvelope` canonical serialisation; ULID identity gate `IsULID`; `Store` interface; 3 provider adapters (filesystem, sqlite, postgres) with declared-absence capabilities; conformance harness; two-phase restart validation; 11 certified fixtures; 83 test functions across 9 suites | `internal/contract/gen/latticecontracts_gen.go`; `internal/store/store.go`; `internal/store/envelope.go`; `internal/assertion/path.go`; `internal/identity/ulid.go`; `internal/store/fs/fs.go`; `internal/store/sqlite/sqlite.go`; `internal/store/postgres/postgres.go`; `internal/harness/harness.go`; `internal/harness/equivalence.go`; `internal/restart/restart.go`; `internal/certify/certify.go`; `docs/contracts/generated/FA-ASSERTION.md`; test files `internal/assertion/path_test.go`, `internal/store/fs/fs_test.go`, `internal/store/sqlite/sqlite_test.go`, `internal/store/postgres/postgres_test.go`, `internal/harness/harness_test.go`, `internal/restart/restart_test.go`, `internal/certify/certify_test.go`, `internal/identity/ulid_test.go`, `tests/contracts_test.go` | **Realised** |

## Derived Items (41) — Generation Deferred (Recorded)

Every derived class below possesses a complete, ratified field-level contract recorded as register data (fields, invariants, enumerations, constraints, typed references, deferral rationale). None possesses a Go type, validator, persistence mapping, or test. Status `Missing` reflects executable-class realisation only; the recorded `generation: deferred` posture is a design decision of ECOS-F:3 (Contract-Capable, Model-Defining, Non-Implementation charter boundary), not a silent omission.

| Register Item | Staging Ref | Architectural State | Code Representation | File(s) | Status |
|---|---|---|---|---|---|
| FA-RELATIONSHIP | CCR-STAGE-1 | Field-Level Derived | Register contract data (fields, invariants INV-1..4, typed RecordReference mappings) loaded by executable register models; generated crosswalk/manifest entries | `contracts/families/fa-knowledge.yaml`; `internal/registergen/model.go` (`LoadContractSource`); `docs/contracts/generated/crosswalk.md`; `docs/contracts/generated/manifest.md` | Missing (generation deferred — recorded) |
| FA-RELATIONSHIP-AGGREGATE | CCR-STAGE-2 | Field-Level Derived | As above (fa-knowledge family) | `contracts/families/fa-knowledge.yaml`; `internal/registergen/model.go`; `docs/contracts/generated/crosswalk.md`; `docs/contracts/generated/manifest.md` | Missing (generation deferred — recorded) |
| FA-COLLECTION | CCR-STAGE-3 | Field-Level Derived | As above (fa-knowledge family) | `contracts/families/fa-knowledge.yaml`; `internal/registergen/model.go`; `docs/contracts/generated/crosswalk.md`; `docs/contracts/generated/manifest.md` | Missing (generation deferred — recorded) |
| FA-PERSPECTIVE | CCR-STAGE-4 | Field-Level Derived | As above (fa-knowledge family) | `contracts/families/fa-knowledge.yaml`; `internal/registergen/model.go`; `docs/contracts/generated/crosswalk.md`; `docs/contracts/generated/manifest.md` | Missing (generation deferred — recorded) |
| FA-LENS | CCR-STAGE-5 | Field-Level Derived | As above (fa-knowledge family) | `contracts/families/fa-knowledge.yaml`; `internal/registergen/model.go`; `docs/contracts/generated/crosswalk.md`; `docs/contracts/generated/manifest.md` | Missing (generation deferred — recorded) |
| FA-ENGRAM | CCR-STAGE-6 | Field-Level Derived | As above (fa-knowledge family) | `contracts/families/fa-knowledge.yaml`; `internal/registergen/model.go`; `docs/contracts/generated/crosswalk.md`; `docs/contracts/generated/manifest.md` | Missing (generation deferred — recorded) |
| FA-UNDERSTANDING-EVENT | CCR-STAGE-7 | Field-Level Derived | As above (fa-knowledge family) | `contracts/families/fa-knowledge.yaml`; `internal/registergen/model.go`; `docs/contracts/generated/crosswalk.md`; `docs/contracts/generated/manifest.md` | Missing (generation deferred — recorded) |
| FB-GOVERNANCE-RECORDS | CCR-STAGE-8 | Field-Level Derived | As above (fb-governance-trust-bridge family) | `contracts/families/fb-governance-trust-bridge.yaml`; `internal/registergen/model.go`; `docs/contracts/generated/crosswalk.md`; `docs/contracts/generated/manifest.md` | Missing (generation deferred — recorded) |
| FB-TRUST-POSTURE-RECORD | CCR-STAGE-9 | Field-Level Derived | As above | `contracts/families/fb-governance-trust-bridge.yaml`; `internal/registergen/model.go`; `docs/contracts/generated/crosswalk.md`; `docs/contracts/generated/manifest.md` | Missing (generation deferred — recorded) |
| FB-ALIGNMENT-RECORD | CCR-STAGE-10 | Field-Level Derived | As above | `contracts/families/fb-governance-trust-bridge.yaml`; `internal/registergen/model.go`; `docs/contracts/generated/crosswalk.md`; `docs/contracts/generated/manifest.md` | Missing (generation deferred — recorded) |
| FB-TRUST-EVENT-RECORDS | CCR-STAGE-11 | Field-Level Derived | As above | `contracts/families/fb-governance-trust-bridge.yaml`; `internal/registergen/model.go`; `docs/contracts/generated/crosswalk.md`; `docs/contracts/generated/manifest.md` | Missing (generation deferred — recorded) |
| FB-BRIDGE-LATTICE-AGREEMENT | CCR-STAGE-12 | Field-Level Derived | As above | `contracts/families/fb-governance-trust-bridge.yaml`; `internal/registergen/model.go`; `docs/contracts/generated/crosswalk.md`; `docs/contracts/generated/manifest.md` | Missing (generation deferred — recorded) |
| FB-BRIDGE-PER-LEG-POSTURE-RECORDS | CCR-STAGE-13 | Field-Level Derived | As above | `contracts/families/fb-governance-trust-bridge.yaml`; `internal/registergen/model.go`; `docs/contracts/generated/crosswalk.md`; `docs/contracts/generated/manifest.md` | Missing (generation deferred — recorded) |
| FB-BRIDGE-GOVERNANCE-AND-LIFECYCLE-RECORDS | CCR-STAGE-14 | Field-Level Derived | As above | `contracts/families/fb-governance-trust-bridge.yaml`; `internal/registergen/model.go`; `docs/contracts/generated/crosswalk.md`; `docs/contracts/generated/manifest.md` | Missing (generation deferred — recorded) |
| FC-LIFECYCLE-STATE-RECORDS | CCR-STAGE-15 | Field-Level Derived | As above (fc-lifecycle-preservation family) | `contracts/families/fc-lifecycle-preservation.yaml`; `internal/registergen/model.go`; `docs/contracts/generated/crosswalk.md`; `docs/contracts/generated/manifest.md` | Missing (generation deferred — recorded) |
| FC-DARK-TIER-DELETION-RECORDS | CCR-STAGE-16 | Field-Level Derived | As above | `contracts/families/fc-lifecycle-preservation.yaml`; `internal/registergen/model.go`; `docs/contracts/generated/crosswalk.md`; `docs/contracts/generated/manifest.md` | Missing (generation deferred — recorded) |
| FC-SNAPSHOT-MANIFEST | CCR-STAGE-17 | Field-Level Derived | As above | `contracts/families/fc-lifecycle-preservation.yaml`; `internal/registergen/model.go`; `docs/contracts/generated/crosswalk.md`; `docs/contracts/generated/manifest.md` | Missing (generation deferred — recorded) |
| FC-SNAPSHOT-LAYER-RECORDS | CCR-STAGE-18 | Field-Level Derived | As above | `contracts/families/fc-lifecycle-preservation.yaml`; `internal/registergen/model.go`; `docs/contracts/generated/crosswalk.md`; `docs/contracts/generated/manifest.md` | Missing (generation deferred — recorded) |
| FC-VERIFICATION-GATE-RECORDS | CCR-STAGE-19 | Field-Level Derived | As above | `contracts/families/fc-lifecycle-preservation.yaml`; `internal/registergen/model.go`; `docs/contracts/generated/crosswalk.md`; `docs/contracts/generated/manifest.md` | Missing (generation deferred — recorded) |
| FC-RECOVERY-OUTCOME-RECORDS | CCR-STAGE-20 | Field-Level Derived | As above | `contracts/families/fc-lifecycle-preservation.yaml`; `internal/registergen/model.go`; `docs/contracts/generated/crosswalk.md`; `docs/contracts/generated/manifest.md` | Missing (generation deferred — recorded) |
| FC-REHYDRATION-RECORDS | CCR-STAGE-21 | Field-Level Derived | As above | `contracts/families/fc-lifecycle-preservation.yaml`; `internal/registergen/model.go`; `docs/contracts/generated/crosswalk.md`; `docs/contracts/generated/manifest.md` | Missing (generation deferred — recorded) |
| FC-DRIFT-OBSERVATION-RECORDS | CCR-STAGE-22 | Field-Level Derived | As above | `contracts/families/fc-lifecycle-preservation.yaml`; `internal/registergen/model.go`; `docs/contracts/generated/crosswalk.md`; `docs/contracts/generated/manifest.md` | Missing (generation deferred — recorded) |
| FC-RETENTION-ENFORCEMENT-RECORDS | CCR-STAGE-23 | Field-Level Derived | As above | `contracts/families/fc-lifecycle-preservation.yaml`; `internal/registergen/model.go`; `docs/contracts/generated/crosswalk.md`; `docs/contracts/generated/manifest.md` | Missing (generation deferred — recorded) |
| FD-DISCOVERY-RESULT-RECORDS | CCR-STAGE-24 | Field-Level Derived | As above (fd-discovery-exchange family) | `contracts/families/fd-discovery-exchange.yaml`; `internal/registergen/model.go`; `docs/contracts/generated/crosswalk.md`; `docs/contracts/generated/manifest.md` | Missing (generation deferred — recorded) |
| FD-DISCOVERY-CONTEXT-RECORDS | CCR-STAGE-25 | Field-Level Derived | As above | `contracts/families/fd-discovery-exchange.yaml`; `internal/registergen/model.go`; `docs/contracts/generated/crosswalk.md`; `docs/contracts/generated/manifest.md` | Missing (generation deferred — recorded) |
| FD-RANKING-SELECTION-RECORDS | CCR-STAGE-26 | Field-Level Derived | As above | `contracts/families/fd-discovery-exchange.yaml`; `internal/registergen/model.go`; `docs/contracts/generated/crosswalk.md`; `docs/contracts/generated/manifest.md` | Missing (generation deferred — recorded) |
| FD-DISTRIBUTED-DISCOVERY-RECORDS | CCR-STAGE-27 | Field-Level Derived | As above | `contracts/families/fd-discovery-exchange.yaml`; `internal/registergen/model.go`; `docs/contracts/generated/crosswalk.md`; `docs/contracts/generated/manifest.md` | Missing (generation deferred — recorded) |
| FD-EXCHANGE-RECORDS | CCR-STAGE-28 | Field-Level Derived | As above | `contracts/families/fd-discovery-exchange.yaml`; `internal/registergen/model.go`; `docs/contracts/generated/crosswalk.md`; `docs/contracts/generated/manifest.md` | Missing (generation deferred — recorded) |
| FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS | CCR-STAGE-29 | Field-Level Derived | As above | `contracts/families/fd-discovery-exchange.yaml`; `internal/registergen/model.go`; `docs/contracts/generated/crosswalk.md`; `docs/contracts/generated/manifest.md` | Missing (generation deferred — recorded) |
| FE-ANALYTICS-OBSERVATION-RECORDS | CCR-STAGE-30 | Field-Level Derived | As above (fe-observation family) | `contracts/families/fe-observation.yaml`; `internal/registergen/model.go`; `docs/contracts/generated/crosswalk.md`; `docs/contracts/generated/manifest.md` | Missing (generation deferred — recorded) |
| FE-AGGREGATE-OBSERVATION-RECORDS | CCR-STAGE-31 | Field-Level Derived | As above | `contracts/families/fe-observation.yaml`; `internal/registergen/model.go`; `docs/contracts/generated/crosswalk.md`; `docs/contracts/generated/manifest.md` | Missing (generation deferred — recorded) |
| FE-HEALTH-RECORDS | CCR-STAGE-32 | Field-Level Derived | As above | `contracts/families/fe-observation.yaml`; `internal/registergen/model.go`; `docs/contracts/generated/crosswalk.md`; `docs/contracts/generated/manifest.md` | Missing (generation deferred — recorded) |
| FF-EVOLUTION-STATE | CCR-STAGE-33 | Field-Level Derived | As above (ff-evolution-maturity-dissonance family) | `contracts/families/ff-evolution-maturity-dissonance.yaml`; `internal/registergen/model.go`; `docs/contracts/generated/crosswalk.md`; `docs/contracts/generated/manifest.md` | Missing (generation deferred — recorded) |
| FF-EVOLUTION-EVIDENCE | CCR-STAGE-34 | Field-Level Derived | As above | `contracts/families/ff-evolution-maturity-dissonance.yaml`; `internal/registergen/model.go`; `docs/contracts/generated/crosswalk.md`; `docs/contracts/generated/manifest.md` | Missing (generation deferred — recorded) |
| FF-EVOLUTION-CANDIDATE | CCR-STAGE-35 | Field-Level Derived | As above | `contracts/families/ff-evolution-maturity-dissonance.yaml`; `internal/registergen/model.go`; `docs/contracts/generated/crosswalk.md`; `docs/contracts/generated/manifest.md` | Missing (generation deferred — recorded) |
| FF-MATURITY-EVIDENCE | CCR-STAGE-36 | Field-Level Derived | As above | `contracts/families/ff-evolution-maturity-dissonance.yaml`; `internal/registergen/model.go`; `docs/contracts/generated/crosswalk.md`; `docs/contracts/generated/manifest.md` | Missing (generation deferred — recorded) |
| FF-MATURITY-CANDIDATE | CCR-STAGE-37 | Field-Level Derived | As above | `contracts/families/ff-evolution-maturity-dissonance.yaml`; `internal/registergen/model.go`; `docs/contracts/generated/crosswalk.md`; `docs/contracts/generated/manifest.md` | Missing (generation deferred — recorded) |
| FF-DISSONANCE-EVIDENCE | CCR-STAGE-38 | Field-Level Derived | As above | `contracts/families/ff-evolution-maturity-dissonance.yaml`; `internal/registergen/model.go`; `docs/contracts/generated/crosswalk.md`; `docs/contracts/generated/manifest.md` | Missing (generation deferred — recorded) |
| FF-DISSONANCE-CANDIDATE | CCR-STAGE-39 | Field-Level Derived | As above | `contracts/families/ff-evolution-maturity-dissonance.yaml`; `internal/registergen/model.go`; `docs/contracts/generated/crosswalk.md`; `docs/contracts/generated/manifest.md` | Missing (generation deferred — recorded) |

## Determined Item

| Register Item | Staging Ref | Architectural State | Code Representation | File(s) | Status |
|---|---|---|---|---|---|
| FABRIC-FF-A | CCR-STAGE-40 | Determined — No-Derivation-Owed (ADR-0142 D-8) | None owed — no derivation exists to realise; register entry records the determination and its explicit destination | `contracts/families/post-ratification-fabric.yaml` (CCR-STAGE-40 block, determination recorded); `docs/contracts/generated/crosswalk.md`; `docs/contracts/generated/manifest.md` | **N/A (Determined)** |

## FABRIC Operational Classes (Derived, Generation Deferred)

| Register Item | Staging Ref | Architectural State | Code Representation | File(s) | Status |
|---|---|---|---|---|---|
| FABRIC-FF-B | CCR-STAGE-41 | Field-Level Derived | Register contract data loaded by executable register models; generated crosswalk/manifest entries | `contracts/families/post-ratification-fabric.yaml`; `internal/registergen/model.go`; `docs/contracts/generated/crosswalk.md`; `docs/contracts/generated/manifest.md` | Missing (generation deferred — recorded) |
| FABRIC-FF-C | CCR-STAGE-42 | Field-Level Derived | As above | `contracts/families/post-ratification-fabric.yaml`; `internal/registergen/model.go`; `docs/contracts/generated/crosswalk.md`; `docs/contracts/generated/manifest.md` | Missing (generation deferred — recorded) |

## Crosswalk Completeness Statement (AC-2)

All 43 Register Revision 6 items are mapped above. No item is omitted. Coverage: 1 Realised, 41 Missing (generation deferred, recorded), 1 N/A (Determined).

---

# D-6 Coverage Matrix

## Register Concept — Type Exists — Tests Exist — Status

| Register Concept | Type Exists | Tests Exist | Status |
|---|---|---|---|
| FA-ASSERTION | Yes — generated struct, validator, path lifecycle, store seam, identity gate, 3 providers | Yes — 83 test functions across 9 suites (unit, integration, golden, dark, conformance, equivalence, restart, regression) | **Realised** |
| FA-RELATIONSHIP | No | No — nothing exists to test | Missing (generation deferred — recorded) |
| FA-RELATIONSHIP-AGGREGATE | No | No | Missing (generation deferred — recorded) |
| FA-COLLECTION | No | No | Missing (generation deferred — recorded) |
| FA-PERSPECTIVE | No | No | Missing (generation deferred — recorded) |
| FA-LENS | No | No | Missing (generation deferred — recorded) |
| FA-ENGRAM | No | No | Missing (generation deferred — recorded) |
| FA-UNDERSTANDING-EVENT | No | No | Missing (generation deferred — recorded) |
| FB-GOVERNANCE-RECORDS | No | No | Missing (generation deferred — recorded) |
| FB-TRUST-POSTURE-RECORD | No | No | Missing (generation deferred — recorded) |
| FB-ALIGNMENT-RECORD | No | No | Missing (generation deferred — recorded) |
| FB-TRUST-EVENT-RECORDS | No | No | Missing (generation deferred — recorded) |
| FB-BRIDGE-LATTICE-AGREEMENT | No | No | Missing (generation deferred — recorded) |
| FB-BRIDGE-PER-LEG-POSTURE-RECORDS | No | No | Missing (generation deferred — recorded) |
| FB-BRIDGE-GOVERNANCE-AND-LIFECYCLE-RECORDS | No | No | Missing (generation deferred — recorded) |
| FC-LIFECYCLE-STATE-RECORDS | No | No | Missing (generation deferred — recorded) |
| FC-DARK-TIER-DELETION-RECORDS | No | No | Missing (generation deferred — recorded) |
| FC-SNAPSHOT-MANIFEST | No | No | Missing (generation deferred — recorded) |
| FC-SNAPSHOT-LAYER-RECORDS | No | No | Missing (generation deferred — recorded) |
| FC-VERIFICATION-GATE-RECORDS | No | No | Missing (generation deferred — recorded) |
| FC-RECOVERY-OUTCOME-RECORDS | No | No | Missing (generation deferred — recorded) |
| FC-REHYDRATION-RECORDS | No | No | Missing (generation deferred — recorded) |
| FC-DRIFT-OBSERVATION-RECORDS | No | No | Missing (generation deferred — recorded) |
| FC-RETENTION-ENFORCEMENT-RECORDS | No | No | Missing (generation deferred — recorded) |
| FD-DISCOVERY-RESULT-RECORDS | No | No | Missing (generation deferred — recorded) |
| FD-DISCOVERY-CONTEXT-RECORDS | No | No | Missing (generation deferred — recorded) |
| FD-RANKING-SELECTION-RECORDS | No | No | Missing (generation deferred — recorded) |
| FD-DISTRIBUTED-DISCOVERY-RECORDS | No | No | Missing (generation deferred — recorded) |
| FD-EXCHANGE-RECORDS | No | No | Missing (generation deferred — recorded) |
| FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS | No | No | Missing (generation deferred — recorded) |
| FE-ANALYTICS-OBSERVATION-RECORDS | No | No | Missing (generation deferred — recorded) |
| FE-AGGREGATE-OBSERVATION-RECORDS | No | No | Missing (generation deferred — recorded) |
| FE-HEALTH-RECORDS | No | No | Missing (generation deferred — recorded) |
| FF-EVOLUTION-STATE | No | No | Missing (generation deferred — recorded) |
| FF-EVOLUTION-EVIDENCE | No | No | Missing (generation deferred — recorded) |
| FF-EVOLUTION-CANDIDATE | No | No | Missing (generation deferred — recorded) |
| FF-MATURITY-EVIDENCE | No | No | Missing (generation deferred — recorded) |
| FF-MATURITY-CANDIDATE | No | No | Missing (generation deferred — recorded) |
| FF-DISSONANCE-EVIDENCE | No | No | Missing (generation deferred — recorded) |
| FF-DISSONANCE-CANDIDATE | No | No | Missing (generation deferred — recorded) |
| FABRIC-FF-A | N/A | N/A | N/A (Determined — no-derivation-owed) |
| FABRIC-FF-B | No | No | Missing (generation deferred — recorded) |
| FABRIC-FF-C | No | No | Missing (generation deferred — recorded) |

## Matrix Distribution

```text
Realised    1
Missing    41  (all with recorded generation-deferral rationale in register data)
Determined  1
Total      43
```

## End Of Deliverable D-1 + D-6
