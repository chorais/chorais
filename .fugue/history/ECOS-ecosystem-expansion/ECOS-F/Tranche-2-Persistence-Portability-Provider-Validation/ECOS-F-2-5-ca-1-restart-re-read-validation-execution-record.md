# ECOS-F:2
# ECOS-F:2:5
# CA-1 Restart / Re-Read Validation — Execution Record

## Status

Executed — Awaiting Authority Disposition

## Date

2026-11-19

## Authority Basis

Executed under the ECOS-F:2:5 commission (recorded verbatim at
`ECOS-F-2-5-ca-1-restart-re-read-validation-commission.md`) within:

```text
ECOS-F:2
Persistence Portability & Provider Validation
```

following acceptance of ECOS-F:2:1 through ECOS-F:2:4 (ECOS-F:2:5 determined
READY FOR COMMISSIONING at the ECOS-F:2:4 disposition D-14) and
commissioning by separate Authority direction (E2-R2 serial discipline
honoured).

---

# Summary

ECOS-F:2:5 resolved CA-1 (Restart / Re-Read Validation), transforming it
from `Mechanism-Inferred` into direct, measured evidence. Every certified
provider — filesystem, sqlite, postgres — executed the full defined
validation chain:

```text
Persist → Close Provider → Terminate Process →
Reopen Provider → Retrieve → Validate → Compare
```

with the Terminate Process step honoured as execution fact: persist and
verify phases ran as separate OS processes (`go run ./cmd/restartcheck`),
with the persist manifest as the sole handoff between them. All three
providers pass every measured after-restart dimension — positive re-read
(exists, byte-identical, SHA-256 agreement, contract-valid), negative
re-attempt (10/10 ET-1 fail closed for the generated index rule
identities), absent probe (ET-2, never success-shaped) and duplicate probe
(ET-1) — and agree corpus-wide after restart (three pairwise comparisons,
zero divergences).

No provider was modified (AC14). No contract artefacts were modified
(E2-R3). No excluded capability domain was touched (E2-R4). The
regeneration gate remains passing.

---

# Implementation Evidence

## Lattice repository artefacts

The commission's exclusions ("Modify Providers, Modify Contracts, Implement
New Store Actions …") and AC14 ("No provider modifications are required to
achieve restart validation") are honoured: the validation chain is an
instrument over the certified provider set, implemented entirely as new
certification code consuming `store.Store` — zero changes to
`internal/store/*`, generated artefacts, or the certification framework.

| Artefact | Path | Deliverable |
|----------|------|-------------|
| Restart validation instrument | `internal/restart/restart.go` (two-phase model, manifest, reports, cross-provider compare) | D-1 instrument |
| Validation CLI (one process per phase) | `cmd/restartcheck/main.go` | D-1 instrument |
| Instrument test suite (T-1 unit, T-2 integration, T-3 golden, T-4 dark, T-6 equivalence) | `internal/restart/restart_test.go` | testing strata |
| Restart Validation Specification | `docs/providers/restart-validation-specification.md` | D-1 |
| CA-1 Closure Recommendation | `docs/providers/ca-1-closure-recommendation.md` | D-6 |

## Results artefacts (IC-5, D-2/D-3/D-4/D-5/D-7)

All machine-measured by `cmd/restartcheck` / `cmd/certify`:

| Artefact | Path | Class |
|----------|------|-------|
| Filesystem RestartReport | `results/ECOS-F-2-5-filesystem-restart-report.yaml` | machine-measured |
| SQLite RestartReport | `results/ECOS-F-2-5-sqlite-restart-report.yaml` | machine-measured |
| PostgreSQL RestartReport | `results/ECOS-F-2-5-postgres-restart-report.yaml` | machine-measured |
| Cross-Provider Restart Equivalence Report | `results/ECOS-F-2-5-cross-provider-restart-equivalence.yaml` | machine-measured (D-5) |
| ECOS-F:1 certification matrix report (supporting) | `results/ECOS-F-2-5-certification-report.yaml` | machine-measured |

Every certifying execution recorded the statement `persist and verify
executed in separate OS processes` in its report (AC25: direct evidence
rather than inference).

## Chain execution posture (certifying runs)

Per provider, under fixed scratch roots `/tmp/lattice-restart-<provider>`:

```text
process 1:  go run ./cmd/restartcheck -provider <p> -phase persist -storage <root> -manifest <root>/manifest.yaml
            → persisted FA-ASSERTION/asrt-positive-001 (sha256 5969bce850ad16a7…)
            → provider closed; process terminated

process 2:  go run ./cmd/restartcheck -provider <p> -phase verify -manifest <root>/manifest.yaml -report <results>
            → re-opened the same durable storage
            → positive re-read, negative re-attempts, absent/duplicate probes
            → report written; (postgres) certification database disposed after the report
```

Cross-provider compare (`-phase compare`) measured all three pairs from the
per-provider reports: `AGREE` × 3, `RESTART EQUIVALENCE: PASS`.

---

# Technical Environment Disposition

| Aspect | Disposition |
|--------|-------------|
| PostgreSQL server | Running 2026-11-19 under standing directive SD-1 (ECOS-F:2:3 disposition D-11 — regression testing and capability validation are named required uses); PostgreSQL 15.18 at `/opt/homebrew/var/postgresql@15`, accepting on 127.0.0.1:5432; server to be stopped after evidence capture (execution infrastructure, not authoritative programme state) |
| Provider-owned databases | The postgres persist phase provisioned an ephemeral `lattice_cert_<16-hex>` certification database, recorded in the manifest; the verify phase re-opened it via the manifest and disposed it only after the report was assembled; no database created by this work unit persists as a dependency |
| Scratch state | Persist-phase storage roots and manifests under `/tmp/lattice-restart-<provider>` — execution scratch, non-authoritative (IA-01 §12.1) |

---

# Activities Disposition

| Activity | Disposition | Evidence |
|----------|-------------|----------|
| A-1 Review ECOS-F:2:4 certification outputs | Complete | ECOS-F:2:4 execution record and results artefacts; certified provider set and equivalence standard consumed unchanged |
| A-2 Define restart-validation test corpus | Complete | Generated fixture corpus + `index_gen.yaml` as sole expectation source (IF-4); chain defined in `docs/providers/restart-validation-specification.md` |
| A-3 Persist records through each certified provider | Complete | Persist phase per provider — positive fixture persisted, reference and SHA-256 recorded in manifest |
| A-4 Close provider surfaces cleanly | Complete | Persist phase closes the provider before process exit (WAL commit verified by cross-process success) |
| A-5 Restart execution processes | Complete | Verify phase executed as a separate OS process for every provider |
| A-6 Re-open provider surfaces | Complete | Verify phase reopened the same durable storage via the manifest |
| A-7 Retrieve previously persisted records | Complete | Exists=true, retrieved=true per provider report |
| A-8 Revalidate retrieved records | Complete | byte_identical=true, sha256_match=true, contract_valid=true per provider report |
| A-9 Verify byte-identity preservation | Complete | Byte-identity and SHA-256 agreement measured true on every provider (AC11) |
| A-10 Produce certification evidence and closure recommendations | Complete | Five results artefacts; `docs/providers/ca-1-closure-recommendation.md` recommends CA-1 closure at disposition |

---

# Acceptance Criteria Disposition

| AC | Statement | Disposition | Evidence |
|----|-----------|-------------|----------|
| AC1 | Restart validation is executed against the filesystem provider | MET | `results/ECOS-F-2-5-filesystem-restart-report.yaml` — PASS, two OS processes |
| AC2 | Restart validation is executed against the SQLite provider | MET | `results/ECOS-F-2-5-sqlite-restart-report.yaml` — PASS, two OS processes |
| AC3 | Restart validation is executed against the PostgreSQL provider | MET | `results/ECOS-F-2-5-postgres-restart-report.yaml` — PASS, two OS processes |
| AC4 | Previously persisted records are retrieved successfully after restart | MET | exists=true, retrieved=true — all three provider reports |
| AC5 | Retrieved records remain contract-valid after restart | MET | contract_valid=true via `gen.ValidateLatticeDocument` — all three reports |
| AC6 | Positive fixtures continue to pass after restart | MET | Positive verification PASS per provider |
| AC7 | Negative fixtures continue to fail for their expected rule identities after restart | MET | 10/10 negative retries: ET-1, rule == generated index rule — all three reports |
| AC8 | ET-1 classifications remain unchanged after restart | MET | All negative rejections ET-1 after restart (machine reports) |
| AC9 | ET-2 classifications remain unchanged after restart | MET | Absent probe ET-2 after restart on every provider |
| AC10 | Rule identities remain unchanged after restart | MET | Per-fixture rule identity == generated index expectations after restart |
| AC11 | Byte identity is preserved for persisted and retrieved records | MET | byte_identical=true and sha256_match=true per provider |
| AC12 | Provider open/close/re-open cycles do not alter certified behaviour | MET | Certified behaviour measured identical across close → terminate-process → reopen cycles; cross-provider agreement confirms no drift |
| AC13 | Cross-provider restart equivalence is demonstrated | MET | `results/ECOS-F-2-5-cross-provider-restart-equivalence.yaml` — 3/3 pairs AGREE, PASS |
| AC14 | No provider modifications are required to achieve restart validation | MET | Zero changes to `internal/store/*`; instrument only |
| AC15 | The regeneration gate remains passing | MET | `cmd/registergen -verify` empty diff; `cmd/certify` REGENERATION: PASS |
| AC16 | No contract drift is introduced | MET | `cmd/certify` DRIFT: PASS; zero contract artefact changes |
| AC17 | Dedicated results artefacts exist and satisfy IC-5 | MET | Five machine-measured artefacts under the tranche results root |
| AC18 | Build verification passes | MET | `go build ./...` — PASS |
| AC19 | Vet verification passes | MET | `go vet ./...` — PASS |
| AC20 | Test verification passes | MET | `go test -count=1 ./...` — all packages ok; `internal/store/postgres` executed live (not skipped) |
| AC21 | Unit-test coverage exists for restart paths | MET | T-1: manifest round trip, compare agreement/divergence (`internal/restart/restart_test.go`) |
| AC22 | Integration tests exercise real provider restart behaviour | MET | T-2: two-phase chain in-process analogue for all three providers (postgres live) |
| AC23 | Dark-test coverage exists for restart-failure scenarios | MET | T-4: corrupted record → ET-1 never success-shaped; missing record → ET-2 — all three providers |
| AC24 | Cross-provider equivalence remains certified following restart validation | MET | D-5 report PASS; `cmd/certify` corpus conformance unchanged |
| AC25 | CA-1 is supported by direct evidence rather than inference | MET | Terminate Process executed as separate OS processes; measured reports (not structural inference) |
| AC26 | A closure recommendation for CA-1 is produced | MET | `docs/providers/ca-1-closure-recommendation.md` |

Result: **26/26 MET.**

---

# Testing Strata Disposition (T-1..T-6)

| Stratum | Disposition | Evidence |
|---------|-------------|----------|
| T-1 Unit | Executed | Manifest YAML round trip; compare agreement plus six measured divergence classes |
| T-2 Integration | Executed | Full two-phase chain per provider in-process analogue; postgres live |
| T-3 Golden | Executed | After-restart negative rule identities equal generated index rules (deterministic); probe classifications exact |
| T-4 Dark | Executed | Storage-layer corruption → ET-1 fail closed; storage-layer deletion → ET-2, never success-shaped |
| T-5 Conformance | Executed | `cmd/certify` full-corpus matrix PASS (regeneration, register linkage, taxonomy, path, drift) |
| T-6 Equivalence | Executed | Cross-provider compare: all pairs AGREE after restart |

No stratum omitted.

---

# Tranche Ruling Posture

| Ruling | Posture | Evidence |
|--------|---------|----------|
| E2-R1 Provider Equivalence Standard | COMPLIANT | After-restart verdict, classification and rule identity agree corpus-wide across the certified provider set |
| E2-R2 Serial Discipline | COMPLIANT | ECOS-F:2:5 executed only on its own commission; ECOS-F:2:6 NOT commissioned — commissioning requires separate authority |
| E2-R3 Contract Freeze | COMPLIANT | Zero contract artefact changes; regeneration gate PASS |
| E2-R4 Scope Boundary | COMPLIANT | No provider modified; no new store actions; no excluded capability domain touched |

---

# Deliverables Checklist

| Deliverable | Status |
|-------------|--------|
| Restart Validation Specification (D-1) | ☑ `docs/providers/restart-validation-specification.md` |
| Filesystem Restart Validation Report (D-2) | ☑ `results/ECOS-F-2-5-filesystem-restart-report.yaml` |
| SQLite Restart Validation Report (D-3) | ☑ `results/ECOS-F-2-5-sqlite-restart-report.yaml` |
| PostgreSQL Restart Validation Report (D-4) | ☑ `results/ECOS-F-2-5-postgres-restart-report.yaml` |
| Cross-Provider Restart Equivalence Report (D-5) | ☑ `results/ECOS-F-2-5-cross-provider-restart-equivalence.yaml` |
| CA-1 Closure Recommendation (D-6) | ☑ `docs/providers/ca-1-closure-recommendation.md` |
| Dedicated Results Artefacts (D-7) | ☑ five machine-measured artefacts |
| Build Verification | ☑ PASS |
| Vet Verification | ☑ PASS |
| Test Verification | ☑ PASS (postgres live) |
| Execution Record | ☑ this record |

---

# Completion Statement

```text
Persisted records remain
retrievable, valid and
equivalent across certified
providers following complete
provider shutdown and
process restart.
```

Demonstrably true: every certified provider persisted the positive fixture,
closed, terminated its process, reopened the same durable storage in a new
process, and re-read the record byte-identical, SHA-256-agreeing and
contract-valid; negative fixtures still fail closed for their generated
rule identities; absent and duplicate probes classify exactly; and all
three providers agree after restart.

---

# Handoff

ECOS-F:2:6 — Inheritance Disposition & Records Closure-Readiness — is the
next work unit of the tranche per charter §6. It is NOT commissioned;
commissioning requires separate Authority direction (E2-R2). CA-1 formal
closure is requested at the ECOS-F:2:5 disposition (see
`docs/providers/ca-1-closure-recommendation.md`).

---

# IC Disposition Within This Work Unit

| Item | Disposition |
|------|-------------|
| IC-1 CCR-STAGE-1..42 | Unchanged (OP-15/OP-16 remain deferred through IC-1) |
| IC-2 CC-4 naming / instrument-form review items | Unchanged |
| IC-3 CC-5 C-R7 + OC-5 alignment items | Unchanged |
| IC-4 AQ-2 envelope evolution | Unchanged |
| IC-5 Results capture discipline | Compliant — five dedicated machine-measured artefacts captured |

CA-1 is demonstrated and certified by this work unit and its formal closure
is recommended to the disposition.

## End Of Execution Record
