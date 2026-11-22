# ECOS-F:4:4 — D-7 Repository Truth Report

## Status

Submitted for Authority Acceptance Review.

## 1. Purpose

Non-sampled repository-truth inspection for ECOS-F:4:4. Repository state supersedes assumptions, plans, comments and architectural expectations throughout.

## 2. Inspection Scope

Full repository inspection — all Go packages, contracts, generated artefacts, fixtures and command surfaces. No selective sampling. Packages inspected: `cmd/{lattice,registergen,certify,conformance,restartcheck}`, `internal/{registergen,contract/gen,contract,assertion,certify,harness,identity,restart,store,store/fs,store/sqlite,store/postgres}`, `tests/`, `contracts/`, `docs/contracts/generated/`, `tests/fixtures/generated/`.

## 3. Implementation Truth

### 3.1 Implemented (generated, executable)

All 35 realised classes (8 FA + 7 FB + 9 FC + 2 FABRIC + 6 FD + 3 FE) have executable generated representations:

- **FD types**: `DiscoveryResultRecords`, `DiscoveryContextRecords`, `RankingSelectionRecords`, `DistributedDiscoveryRecords`, `ExchangeRecords`, `REEvaluationTriggerAndOutcomeRecords` in `internal/contract/gen/latticecontracts_gen.go` (1549 lines).
- **FE types**: `AnalyticsObservationRecords`, `AggregateObservationRecords`, `HealthRecords`.
- **Field fidelity**: 126/126 cohort field contracts generated (FD 103: 8/32/31/10/12/10; FE 23: 9/7/7); per-class counts identical between register YAML and generated contract entries, verified independently.
- **Invariant fidelity**: 76/76 cohort invariants recorded per class in the generated documentation pages (FD 51: 7/8/8/8/10/10; FE 25: 8/8/9), per-class counts identical to the register; invariant-bearing behaviour exercised through the negative fixture population (enum membership, reference typing, cardinality, requiredness, unknown-field, version, YAML profile, malformed value).
- **Typed references**: 34/34 cohort reference fields emitted as registered — 28 with declared typed targets, all resolving to existing register classes (no unresolved declared target); 6 recorded-not-enumerated by register authority (the discovery-request sibling surface: Request Linkage ×3, Root Request, Discovery Request Reference, Materialisations). Firsts: the first self-referential class (FD-DISCOVERY-CONTEXT-RECORDS, 12 self-references), the widest typed-target set (FE-HEALTH `Observation Inputs`, 9 targets across FB/FC/FD).
- **Identities**: all nine cohort classes `Id` through the register-driven identity path.
- **Persistence**: SD-1 restart validation PASS on filesystem and sqlite providers, 35/35 positives byte-identical and contract-valid post-restart; provider equivalence PASS.

### 3.2 Generator truth (zero corrections)

**No provider code was modified in this work unit.** No generator, engine, store, harness, restart or certify source change — `internal/registergen/` is byte-identical to the pre-execution baseline, and the only `internal/` change is the generated output file itself. The complete 126-field surface, the self-referential structure, the nine-target cross-family reference set, the recorded-not-enumerated bindings and the widespread optional-cardinality posture were all absorbed by the pipeline hardened at ECOS-F:4:0 without correction (OBS-4:4-A).

### 3.3 Unrealised (by recorded posture, not by omission)

The remaining 7 derived classes (FF family, CCR-STAGE-33..39) retain their recorded state, carried forward unchanged. FABRIC-FF-A remains determined-no-derivation with an active generation guard.

## 4. FABRIC-FF-A Absence Proof

Search across every generation surface — `internal/contract/gen/latticecontracts_gen.go`, `tests/fixtures/generated/`, `internal/store/`, `internal/harness/`, `internal/certify/`, `cmd/` — for `FF-A` / `FFA` machine-surface identifiers: **zero hits in any generation surface**. FF-A appears only in crosswalk/manifest register-status rows (determined-no-derivation) and in ADR-verbatim provenance prose — the correct CC-4/IC2-1 discipline. The FF-A no-generation guard test in `internal/registergen/generate_test.go` (established at ECOS-F:4:0) was exercised unchanged against the realised population and passes. FABRIC-FF-A cannot generate through any generation path.

Qualified-label corroboration: zero unqualified `FF-B`/`FF-C` machine-surface identifiers in generated code or fixtures; no unqualified `FF-` identifier appears in the generated Go file.

## 5. Documentation-Only Findings

| Item | State | Rationale |
|------|-------|-----------|
| 7 non-realised FF class derivations | Documentation/derivation records only | Deferred by recorded posture (ECOS-F:3:7; charter cohort sequencing — ECOS-F:4:5 scope) |
| `fd-discovery-exchange.yaml` family header ("Generation: all classes deferred…") | Stale | Historical ECOS-F:3:5 provenance prose; intentionally not mutated (AC-37 discipline). Recorded — OBS-4:4-D, destination: derivation-authority review |
| `fe-observation.yaml` family header ("Generation: all classes deferred…") | Stale | Same provenance posture; not mutated. Recorded — OBS-4:4-D |
| Runtime discovery/exchange/analytics/health behaviour | Not implemented | Charter exclusions; TA-01 D-7 standing pauses preserved in the generated records themselves (they observe and record; they never execute discovery, ranking, exchange, analytics or health operations) |

No realised FD/FE class is documentation-only. No FD/FE derivation was substituted for implementation.

## 6. Shadow Implementation Search

Search across `internal/` and `cmd/` for TODO / FIXME / XXX / stub / placeholder / "not implemented" / "unimplemented" markers: **8 comment-level hits, all benign and byte-identical to the pre-execution baseline** (the ECOS-F:4:3 report recorded 4 grouped hits; the complete ungrouped count is 8, unchanged): `generate.go` template-placeholder comment; `assertion/path.go` + `assertion/path_test.go` fixture-identity comments; `store/fs/fs.go` declared-false capability posture; `cmd/lattice/main.go` entry-point placeholder; `store/sqlite/sqlite_test.go` and `store/postgres/postgres_test.go` unimplemented-surface guard assertions (tests that *fail* if capabilities declare unimplemented surfaces — benign guards). No executable stub logic, no synthetic repositories, no compatibility layers, no hidden omissions. No new hits introduced by this work unit.

## 7. Gap Identification (Explicit)

Silence is not implementation. Explicit gaps:

1. **Runtime discovery/query/exchange/analytics/health semantics** — the records observe and record (TA-01 D-7 exclusions); query execution, candidate evaluation, ranking execution, boundary operation, observation execution, aggregation execution and health evaluation remain ECOS-F:5+ scope.
2. **Discovery-request sibling surface** — no register class exists for the discovery request; its target-class binding is recorded-not-enumerated by register authority and its serialisation remains a successor concern (register-recorded, not a defect; first production exercise of the ECOS-F:4:0 recorded-not-enumerated pathway).
3. **Element-enum membership for Sequence-of-ClosedEnumValue** — layer-1 validation does not enforce enum membership on individual Sequence elements (FD positive triggers, pass set, outcome taxonomy elements); recorded as OBS-4:3-C, destination ECOS-F:5.
4. **TemporalInstant format enforcement** — bare shape check only (deferred to ECOS-F:5, ADR-0140 D-5 layer-1 scope; carried from 4:1).
5. **sqlite `Open()` parent-directory prerequisite** — cosmetic; re-observed during SD-1 execution (carried from 4:1).
6. **7 derived + 1 determined classes** — unrealised per recorded posture; realisation belongs to ECOS-F:4:5 under separate commission (FF) and to the recorded FF-A determination.

## 8. Repository Truth Statement

Every implementation claim is linked to a repository location; every test claim was executed this session with outputs captured. Register Revision 10, the generated engine, fixtures, crosswalk and manifest are mutually consistent (certification INDEX/REGENERATION/DRIFT PASS). The complete source-change surface is: three register YAML files and generator output verified empty-diff — **zero source-code change of any kind**; everything else unchanged.
