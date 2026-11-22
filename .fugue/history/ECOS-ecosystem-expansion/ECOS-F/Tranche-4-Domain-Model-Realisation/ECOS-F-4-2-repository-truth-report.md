# ECOS-F:4:2 — D-7 Repository Truth Report

## Status

Submitted for Authority Acceptance Review.

## 1. Purpose

Non-sampled repository-truth inspection for ECOS-F:4:2. Repository state supersedes assumptions, plans, comments and architectural expectations throughout.

## 2. Inspection Scope

Full repository inspection — all Go packages, contracts, generated artefacts, fixtures and command surfaces. No selective sampling. Packages inspected: `cmd/{lattice,registergen,certify,conformance,restartcheck}`, `internal/{registergen,contract/gen,contract,assertion,certify,harness,identity,restart,store,store/fs,store/sqlite,store/postgres}`, `tests/`, `contracts/`, `docs/contracts/generated/`, `tests/fixtures/generated/`.

## 3. Implementation Truth

### 3.1 Implemented (generated, executable)

All 17 realised classes (8 FA + 9 FC) have executable generated representations:

- **FC types**: `LifecycleStateRecords`, `DarkTierDeletionRecords`, `SnapshotManifest`, `SnapshotLayerRecords`, `VerificationGateRecords`, `RecoveryOutcomeRecords`, `RehydrationRecords`, `DriftObservationRecords`, `RetentionEnforcementRecords` in `internal/contract/gen/latticecontracts_gen.go` (901 lines).
- **Field fidelity**: 57/57 FC field contracts generated; per-class counts identical between register YAML and generated contract entries (6/6/8/5/6/7/6/6/7), verified independently.
- **Invariant fidelity**: 34/34 FC invariants recorded per class (5/4/4/3/3/4/3/3/5); invariant-bearing behaviour exercised through the negative fixture population (enum membership, reference typing, cardinality, requiredness, unknown-field, version, YAML profile, malformed value).
- **Typed references**: 6/6 FC typed-reference fields with targets resolved and enforced.
- **Persistence**: SD-1 restart validation PASS on filesystem and sqlite providers, 17/17 positives byte-identical and contract-valid post-restart.

### 3.2 Provider truth

**No provider code was modified in this work unit.** The identity path introduced in ECOS-F:4:1 (`gen.RecordIdentityField`, register-driven) handled all FC classes without change — every FC class's canonical identity is its `Id` field, consistent with the register.

### 3.3 Unrealised (by recorded posture, not by omission)

The remaining 26 register classes retain their ECOS-F:3:7 state, carried forward unchanged. FABRIC-FF-A remains determined-no-derivation with an active generation guard, verified absent from generated output at Revision 8.

## 4. Documentation-Only Findings

| Item | State | Rationale |
|------|-------|-----------|
| 26 non-realised class derivations | Documentation/derivation records only | Deferred by recorded posture (ECOS-F:3:7; charter cohort sequencing) |
| `deferral_note` prose in `fc-lifecycle-preservation.yaml` (TA-01 D-7 lifecycle-automation references) | Stale | Historical ECOS-F:3:3 provenance text; intentionally not mutated (AC-37 discipline). Recorded, destination: derivation-authority review |
| Runtime lifecycle/preservation behaviour | Not implemented | Charter exclusions; ADR-0136 D-1 negations preserved in the generated records themselves (they observe and record; they never act) |

No realised FC class is documentation-only. No FC derivation was substituted for implementation.

## 5. Shadow Implementation Search

Search across `internal/` and `cmd/` for TODO / FIXME / XXX / stub / placeholder / "not implemented" / "unimplemented" markers: **4 comment-level hits, all benign and identical to the ECOS-F:4:1 finding** (`generate.go` template-placeholder comment; `assertion/path.go` fixture-identity comment; `store/fs.go` declared-false capability posture; `cmd/lattice/main.go` entry-point placeholder). No executable stub logic, no synthetic repositories, no compatibility layers, no hidden omissions. No new hits introduced by this work unit.

## 6. Gap Identification (Explicit)

Silence is not implementation. Explicit gaps:

1. **Runtime lifecycle semantics** — the records observe and record (D-1 negations); transition behaviour, retention evaluation, recovery execution and drift evaluation remain ECOS-F:5+ scope.
2. **TemporalInstant format enforcement** — bare shape check only (deferred to ECOS-F:5, ADR-0140 D-5 layer-1 scope; carried from 4:1).
3. **sqlite `Open()` parent-directory prerequisite** — cosmetic; recorded (carried from 4:1).
4. **26 derived + 1 determined classes** — unrealised per recorded posture; realisation belongs to ECOS-F:4:3..4:5 under separate commissions.

## 7. Repository Truth Statement

Every implementation claim is linked to a repository location; every test claim was executed this session with outputs captured. Register Revision 8, the generated engine, fixtures, crosswalk and manifest are mutually consistent (certification INDEX/REGENERATION/DRIFT PASS). The strongest single truth datum: the work unit's *complete source-change surface* is two register YAML files — everything else is generator output, verified empty-diff.
