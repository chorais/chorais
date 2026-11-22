# ECOS-F:2
# ECOS-F:2:3
# PostgreSQL Persistence Provider — Execution Record

## Status

Executed — Awaiting Authority Disposition

## Date

2026-11-19

## Authority Basis

Executed under the ECOS-F:2:3 commission (recorded verbatim at
`ECOS-F-2-3-postgresql-persistence-provider-commission.md`, including the
Technical Environment Note for provider-owned test databases) within:

```text
ECOS-F:2
Persistence Portability & Provider Validation
```

following acceptance of ECOS-F:2:1 and ECOS-F:2:2 (ECOS-F:2:3 determined
READY FOR COMMISSIONING at the ECOS-F:2:2 disposition D-11) and commissioning
by separate Authority direction (E2-R2 serial discipline honoured).

---

# Summary

ECOS-F:2:3 delivered the PostgreSQL-backed persistence provider — the second
portability proof of the Lattice persistence architecture and the final
provider implementation required before cross-provider certification. The
provider consumes the generated contract layer without modification, passes
the full generated fixture corpus through the provider-neutral conformance
harness, and is demonstrated equivalent to both certified baselines —
filesystem and SQLite — corpus-wide in verdict, error class and rule identity
(E2-R1). The provider-owned certification database lifecycle required by the
Technical Environment Note (provider-owned, reproducible, disposable,
non-authoritative) is a first-class provider surface. Dedicated IC-5 results
artefacts, provider documentation (D-5) and the ECOS-F:2:4 cross-provider
certification handoff package (D-6) were produced.

No contract artefacts were modified (E2-R3). No excluded capability domain
was touched (E2-R4). The regeneration gate remains passing.

---

# Implementation Evidence

## Lattice repository artefacts

| Artefact | Path | Deliverable |
|----------|------|-------------|
| PostgreSQL provider | `internal/store/postgres/postgres.go` (schema v1: `schema_meta` + `records(class,id,document BYTEA)` PK(class,id); pgx v5; no wall-clock columns) | D-1 |
| Provider-owned DB lifecycle | `internal/store/postgres/postgres.go` — `Provision` (CREATE DATABASE + connect + schema), `ProvisionEphemeral` (crypto/rand name, `lattice_cert_` prefix enforced), `DropDatabase` (DROP … WITH (FORCE)) | D-1 (Technical Environment Note; AC3/AC29) |
| Provider test suite (six strata) | `internal/store/postgres/postgres_test.go` (17 tests) | D-1 (verification; AC21–AC28) |
| Multi-baseline equivalence primitive | `internal/harness/equivalence.go` (`CrossProviderReport` added beside `EquivalenceReport`/`Compare`; `Pass()` requires all comparisons to pass) | D-4 (measurement surface) |
| Conformance CLI extension | `cmd/conformance/main.go` (`postgres` registered; `-against` accepts comma-separated baseline list; provider-owned DBs provisioned per run and dropped after) | D-3 (execution surface) |
| Provider documentation | `docs/providers/postgres.md` | D-5 |
| Cross-Provider Certification Handoff | `docs/providers/ECOS-F-2-4-HANDOFF.md` | D-6 |
| Schema/Storage Specification | embedded in provider documentation (`docs/providers/postgres.md` §2) | D-2 |

Dependency: `github.com/jackc/pgx/v5 v5.13.0` — pure-Go PostgreSQL driver,
driver name `"pgx"`. Connection binding uses `pgx.ParseConfig` →
`cfg.Database` → `stdlib.RegisterConnConfig` → `sql.Open("pgx", registered)`.
No generated artefact, Register or envelope was touched (imports use an
explicit `gen` alias; the generated package declares `package
latticecontracts`).

## Results artefacts (IC-5, D-3/D-4/D-7)

| Artefact | Path |
|----------|------|
| PostgreSQL conformance RunResult | `results/ECOS-F-2-3-postgres-conformance.yaml` |
| Filesystem ↔ SQLite ↔ PostgreSQL equivalence report (CrossProviderReport) | `results/ECOS-F-2-3-cross-provider-equivalence-report.yaml` |
| ECOS-F:1 certification report (supporting) | `results/ECOS-F-2-3-certification-report.yaml` |

All captured 2026-11-19 under the tranche results root, per IC-5 dedicated
results-artefact discipline and E2-R2 closure requirements.

---

# Technical Environment Disposition

| Aspect | Disposition |
|--------|-------------|
| Local server | PostgreSQL 15.18 installed via Homebrew (`postgresql@15`); cluster initialised at `/opt/homebrew/var/postgresql@15`; server started via `pg_ctl` for certification and left running, with start/stop commands documented in `docs/providers/postgres.md` §4 for reproducibility (AC29) |
| Provider-owned databases | Every test/harness run provisions an ephemeral `lattice_cert_<16-hex>` database and disposes it after the run (`DROP DATABASE … WITH (FORCE)`); no database created by this work unit persists as a dependency |
| Maintenance DSN | `LATTICE_PG_BASE_DSN` env override with default `postgres://127.0.0.1:5432/postgres?sslmode=disable`; unsafe names rejected ET-1 (`checkDBName` enforces the `lattice_cert_` prefix) |
| Skip discipline | `internal/store/postgres` tests skip with a directive when no server is reachable — the standard repository test run remains green (AC27); all certification evidence was captured against the live server |

---

# Activities Disposition

| Activity | Disposition | Evidence |
|----------|-------------|----------|
| A-1 Review accepted equivalence specification | Complete | `docs/providers/equivalence-specification.md` reviewed; E2-R1 measured surfaces implemented as provider obligations |
| A-2 Review PostgreSQL handoff package | Complete | `docs/providers/ECOS-F-2-3-HANDOFF.md` R-1..R-5 honoured (see Ruling Posture) |
| A-3 Design PostgreSQL storage schema and lifecycle | Complete | Schema v1 — `records(class,id,document BYTEA)` PK(class,id); `schema_meta` version bookkeeping; no wall-clock columns; provider-owned DB lifecycle designed beside it |
| A-4 Implement PostgreSQL-backed `store.Store` | Complete | `internal/store/postgres` — Open/Close/Capabilities/Persist/Retrieve/Exists + Provision/ProvisionEphemeral/DropDatabase |
| A-5 Create provider-owned certification databases and schemas | Complete | `Provision`/`ProvisionEphemeral` create the database from the maintenance connection, connect, and apply the schema; `DropDatabase` disposes with FORCE |
| A-6 Execute full generated fixture corpus | Complete | 11/11 fixtures executed through `harness.RunCorpus` against a real PostgreSQL database |
| A-7 Execute provider-neutral conformance harness | Complete | `go run ./cmd/conformance -provider postgres` — CONFORMANCE: PASS |
| A-8 Validate ET-1/ET-2 equivalence | Complete | All 10 negative fixtures ET-1 with correct rule; absent retrieval ET-2; corruption ET-1 (dark tests); classification identical to both baselines |
| A-9 Execute cross-provider comparisons | Complete | `go run ./cmd/conformance -provider postgres -against filesystem,sqlite` — CROSS-PROVIDER EQUIVALENCE: PASS (both pairs agree corpus-wide) |
| A-10 Produce certification and results artefacts | Complete | Three results artefacts above; `cmd/certify` PASS |

---

# Acceptance Criteria Disposition

## Base commission (AC1..AC20)

| AC | Statement | Disposition | Evidence |
|----|-----------|-------------|----------|
| AC1 | A PostgreSQL implementation of `store.Store` exists | MET | `internal/store/postgres/postgres.go` |
| AC2 | Generated contract artefacts consumed without modification | MET | `gen.ValidateLatticeDocument` sole validation authority; no contract file touched; explicit `gen` import alias |
| AC3 | Provider-owned test databases and schemas created reproducibly | MET | `Provision`/`ProvisionEphemeral` from `BaseDSN()` (env-overridable); schema applied at provision; lifecycle documented (AC29) |
| AC4 | Complete generated fixture corpus executes against PostgreSQL | MET | Harness corpus run — total=11 |
| AC5 | All positive fixtures accepted | MET | positive_accepted=1 |
| AC6 | All negative fixtures rejected | MET | negative_rejected=10 |
| AC7 | Negative fixtures fail for expected rule identities | MET | Per-fixture `provider.rule` == `expected_rule` for all 10 (E-UNKNOWN-FIELD, E-MISSING-REQUIRED, E-CARDINALITY, E-REF-TYPING ×3, E-ENUM-MEMBERSHIP, E-MALFORMED-VALUE, E-YAML-PROFILE, E-VERSION) |
| AC8 | ET-1 classifications match certified baselines | MET | Equivalence report: class agreement corpus-wide vs both baselines |
| AC9 | ET-2 classifications match certified baselines | MET | Absent-record ET-2 behaviour identical to both baselines (unit + integration + dark tests; equivalence `agree: true`) |
| AC10 | Rule identities match certified baselines | MET | Equivalence report: rule identity agreement corpus-wide vs both baselines |
| AC11 | Conformance harness execution succeeds | MET | CONFORMANCE: PASS; failed=0 |
| AC12 | Filesystem ↔ PostgreSQL equivalence demonstrated | MET | Equivalence report pair 1 — agree: true, PASS |
| AC13 | SQLite ↔ PostgreSQL equivalence demonstrated | MET | Equivalence report pair 2 — agree: true, PASS |
| AC14 | No provider-specific contract interpretation exists | MET | No per-class or PostgreSQL-specific contract logic; validation exclusively via generated validator |
| AC15 | Regeneration gate remains passing | MET | `cmd/certify` REGENERATION: PASS; zero contract artefact changes |
| AC16 | No contract drift introduced | MET | Register, envelopes and generated artefacts byte-untouched |
| AC17 | Dedicated results artefacts satisfy IC-5 | MET | Three artefacts under tranche `results/` |
| AC18 | Build verification passes | MET | `go build ./...` clean |
| AC19 | Vet verification passes | MET | `go vet ./...` clean |
| AC20 | Test verification passes | MET | `go test ./...` all packages ok, incl. `internal/store/postgres` executed live |

## Commission additions (AC21..AC30, following the Addendum A pattern)

| AC | Statement | Disposition | Evidence |
|----|-----------|-------------|----------|
| AC21 | Unit-test coverage for material provider behaviours | MET | T-1 suite (see Test Strata table) |
| AC22 | Integration tests against a real PostgreSQL database | MET | T-2 suite incl. close → reopen via rebuilt DSN → byte-identical retrieve |
| AC23 | Golden tests where deterministic outputs form certification evidence | MET | T-3 suite against generated `index_gen.yaml` expectations |
| AC24 | Dark-test coverage for persistence failure, corruption and invalid-input scenarios | MET | T-4 suite (storage-level tamper via direct SQL connections) |
| AC25 | Conformance tests execute the complete generated fixture corpus | MET | T-5 suite — harness vs real PostgreSQL, 11 fixtures |
| AC26 | Equivalence tests demonstrate agreement with certified baselines | MET | T-6 suite — `harness.Compare(fs, pg)` AND `harness.Compare(sqlite, pg)` both Pass + summary-count agreement |
| AC27 | All required test suites execute in the standard repository test run | MET | `go test ./...` — `internal/store/postgres` ok (all 17 tests, executed live; skip-guard preserves green runs without a server) |
| AC28 | Results artefacts identify executed test categories and outcomes | MET | Results artefacts carry full corpus outcomes; this record carries the test-category table below |
| AC29 | Provider lifecycle reproducible from an empty local PostgreSQL installation | MET | Bootstrap commands documented (`docs/providers/postgres.md` §4); maintenance DSN overridable via `LATTICE_PG_BASE_DSN`; ephemeral DB names enforced provider-owned |
| AC30 | ECOS-F:2:4 may commence without redefining provider-equivalence criteria | MET | Handoff package supplied against the unchanged accepted specification |

**Result: 30/30 MET**

---

# Test Strata (Addendum A pattern T-1..T-6)

| Stratum | Status | Tests (`internal/store/postgres/postgres_test.go`) |
|---------|--------|-----------------------------------------------------|
| T-1 Unit | ☑ Implemented | `TestUnitOpenEmptyDSN`, `TestUnitProvisionRejectsUnsafeName` (no server required), `TestUnitCapabilitiesHonest`, `TestUnitSchemaVersion`, `TestUnitPersistRetrieveByteIdentity`, `TestUnitDuplicatePersistFailClosed`, `TestUnitPersistRejectsNonConformant`, `TestUnitRetrieveAbsentET2`, `TestUnitRefValidation`, `TestUnitExists` |
| T-2 Integration | ☑ Implemented | `TestIntegrationPersistRetrieveValidateRestart` (persist → retrieve → close → reopen via rebuilt DSN → byte-identical retrieve; anticipates CA-1 restart/re-read) |
| T-3 Golden | ☑ Implemented | `TestGoldenFixtureOutcomes` (per-fixture verdict/class/rule vs generated index) |
| T-4 Dark | ☑ Implemented | `TestDarkCorruptStoredRecord` (corrupted bytes → ET-1, never ET-2, never returned), `TestDarkTamperedIdentityRow` (re-keyed row → ET-2 absent), `TestDarkInsertInvalidDocumentDirectly` (injected invalid doc → ET-1 on retrieval) |
| T-5 Conformance | ☑ Implemented | `TestConformanceFullCorpus` (harness vs real PostgreSQL, 11 fixtures; ephemeral DB provisioned and dropped around the run) |
| T-6 Equivalence | ☑ Implemented | `TestEquivalenceCertifiedBaselines` (`harness.Compare(filesystem, postgres)` AND `harness.Compare(sqlite, postgres)` Pass + summary-count agreement) |

No test category is absent; no justification is required under the Addendum
A "Reasonable Maximum Coverage" standard — every category has a meaningful
implementation surface and is covered.

---

# Tranche Ruling Posture

| Ruling | Posture |
|--------|---------|
| E2-R1 Equivalence standard | Honoured and demonstrated — verdict, error class and rule identity agree filesystem ↔ postgres AND sqlite ↔ postgres corpus-wide (`agree: true` both pairs; CROSS-PROVIDER EQUIVALENCE: PASS) |
| E2-R2 Serial discipline | Honoured — ECOS-F:2:3 executed alone after separate commission; execution record + passing verification + dedicated results artefacts supplied |
| E2-R3 Contract freeze | Honoured — zero contract artefact changes; regeneration empty diff; no envelope change |
| E2-R4 Scope boundary | Honoured — all three charter-named providers now implemented and certified; no excluded capability domain touched; no provider stubs remain in the conformance registry |

---

# Deliverables Checklist

| Deliverable | Status |
|-------------|--------|
| PostgreSQL Provider (D-1) | ☑ `internal/store/postgres` |
| PostgreSQL Schema Specification (D-2) | ☑ `docs/providers/postgres.md` §2 |
| Conformance Harness Results (D-3) | ☑ `results/ECOS-F-2-3-postgres-conformance.yaml` |
| Filesystem ↔ SQLite ↔ PostgreSQL Equivalence Report (D-4) | ☑ `results/ECOS-F-2-3-cross-provider-equivalence-report.yaml` |
| PostgreSQL Provider Documentation (D-5) | ☑ `docs/providers/postgres.md` |
| Cross-Provider Certification Handoff (D-6) | ☑ `docs/providers/ECOS-F-2-4-HANDOFF.md` |
| Dedicated Results Artefacts (D-7) | ☑ three artefacts incl. certification report |
| Build Verification | ☑ PASS |
| Vet Verification | ☑ PASS |
| Unit Test Verification | ☑ PASS (T-1) |
| Golden Test Verification | ☑ PASS (T-3) |
| Dark Test Verification | ☑ PASS (T-4) |
| Integration Test Verification | ☑ PASS (T-2, live server) |
| Execution Record | ☑ (this record) |

---

# Completion Statement

```text
PostgreSQL satisfies the
same contract-derived
persistence behaviour as
the certified filesystem
and SQLite providers.
```

This statement is demonstrably true: the full generated fixture corpus was
executed against a real PostgreSQL database through the provider-neutral
conformance harness (11/11 PASS — 1 accepted, 10 rejected with the correct
rule identities), and `harness.Compare` demonstrates corpus-wide agreement in
verdict, error class and rule identity against **both** certified baselines
per E2-R1 (`agree: true` for filesystem ↔ postgres and sqlite ↔ postgres;
CROSS-PROVIDER EQUIVALENCE: PASS). No provider-specific contract
interpretation exists; the generated layer was consumed without modification.

---

# Handoff

The ECOS-F:2:4 Cross-Provider Certification & Equivalence Report work unit
may be commissioned against the handoff package at lattice
`docs/providers/ECOS-F-2-4-HANDOFF.md`, the equivalence specification at
`docs/providers/equivalence-specification.md`, and the three certified
providers at `internal/store/fs`, `internal/store/sqlite` and
`internal/store/postgres`.

Commissioning of ECOS-F:2:4 requires separate Authority direction (E2-R2
serial discipline; no auto-commencement).

---

# IC Disposition Within This Work Unit

| Item | Disposition |
|------|-------------|
| IC-1 CCR-STAGE-1..42 | Untouched — DEFERRED per charter §9; not resolvable within ECOS-F:2:3 |
| IC-2 CC-4 naming flags | No new observations surfaced; CARRY |
| IC-3 CC-5 / C-R7 / OC-5 | Untouched — CARRY |
| IC-4 AQ-2 envelope evolution | Untouched — CARRY (contract freeze; no envelope change made) |
| IC-5 Results capture discipline | IMPLEMENTED — three dedicated results artefacts captured from this execution |

## End Of Execution Record
