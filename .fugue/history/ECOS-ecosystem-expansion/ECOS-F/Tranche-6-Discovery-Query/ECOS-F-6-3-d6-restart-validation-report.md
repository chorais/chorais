# ECOS-F:6:3 D-6 — Restart Validation Report

Implementation deliverable, produced under the ECOS-F:6:3 Query
Behaviour Implementation commission (AC-24, T-28..T-31). Reports the
SD-1 restart validation of the B-9 query surface: the additive restart
machinery, the in-process phase tests, and the certified fresh-process
CLI chain executed on all three providers with three-way cross-provider
equivalence. Submitted for the ECOS-F:6:3 Disposition Review; no
self-acceptance occurs.

---

# 1. Basis

| Input | Locator |
|---|---|
| Commission | AC-24, T-28..T-31; SD-1 mandatory; R-1 PostgreSQL-availability precondition |
| Machinery | `lattice/internal/restart/query.go` (NEW, additive — restart.go, enumeration.go and discovery.go unmodified) |
| Chain CLI | `lattice/cmd/restartcheck` — additive phases `query-persist`, `query-verify`, `query-compare` + `-qmanifest` flag |
| Chain root | `/tmp/ecos-f-6-3-restart/<provider>/` (fresh roots, fresh processes) |

# 2. The Query Restart Chain

The chain honours the certified Terminate Process discipline with two
additive phases, executed as separate OS processes:

- **query-persist** — reopens the durable storage the record persist
  phase left behind, executes three canonical queries, and records each
  outcome (SHA-256, tallies) plus the observed class populations
  (FA-ASSERTION, FA-COLLECTION, FB-TRUST-POSTURE-RECORD,
  FD-DISCOVERY-RESULT-RECORDS) into the query manifest.
- **query-verify** — a further fresh process reopens the same storage,
  re-executes the canonical requests and verifies the query estate:
  every re-executed outcome is **byte-identical** to the recorded
  outcome (query outcomes are deterministic and query persists no
  record, so byte identity is the strictest reproduction measure), and
  every measured class population is **unchanged** — the read-only
  posture across a process restart.

Canonical requests: `q-restart-001` (intrinsic-filtered ordered ids),
`q-restart-002` (multi-class multi-level sort with LIMIT, references
shape), `q-restart-003` (USING-context trust count). The set is fixed —
restart requests are constants of the evidence, not parameters.

Neither phase mutates the corpus and neither disposes postgres; both
follow discovery-verify in the chain without disturbing its population
expectations. The authoritative full chain order:
persist → (enumerate-verify) → discovery-persist → discovery-verify →
query-persist → query-verify → verify.

# 3. Executed Chain Results (certified fresh-process chain)

| Provider | persist | enumerate-verify | discovery-persist | discovery-verify | query-persist | query-verify | verify (record re-read) |
|---|---|---|---|---|---|---|---|
| Filesystem | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| SQLite | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| PostgreSQL | PASS | PASS | PASS | PASS | PASS | PASS | PASS |

R-1 status: a reachable maintenance PostgreSQL server was present; no
phase skipped on provider reachability. Per-phase evidence logs and
manifests/reports retained under the chain root
(`persist.log`, `enum.log`, `dp.log`, `dv.log`, `qp.log`, `qv.log`,
`verify.log`, plus per-phase YAML artefacts).

# 4. Cross-Provider Equivalence (T-31)

| Comparison | Result |
|---|---|
| Record restart equivalence (`compare`) | AGREE × 3 pairs — PASS |
| Enumeration restart equivalence (`enumerate-compare`) | AGREE × 3 pairs — 42 classes, identical canonical order |
| Discovery restart equivalence (`discovery-compare`) | AGREE × 3 pairs |
| **Query restart equivalence (`query-compare`)** | **AGREE × 3 pairs — byte-identical reproduction and unchanged populations** — PASS |

The query pair agreements are measured on the per-provider verification
digests: every canonical request `outcome_exists`, `byte_identical` and
`populations_unchanged`.

# 5. In-Process Phase Tests (SD-1 support battery)

`lattice/internal/restart/query_restart_test.go` (additive) exercises
the same phases in-process with a provider close/reopen between them:
`TestQueryRestartFilesystem`, `TestQueryRestartSqlite`,
`TestQueryRestartPostgres` (all PASS; postgres live, not skipped), plus
`TestCompareQueryReportsAgreement` for the comparison surface.

# 6. Summary

| Obligation | Evidence | Status |
|---|---|---|
| Filesystem restart verification (T-28) | §3 | PASS |
| SQLite restart verification (T-29) | §3 | PASS |
| PostgreSQL restart verification (T-30) | §3 | PASS |
| Restart equivalence verification (T-31) | §4 | PASS |
| SD-1 obligation | §2–§4 | SATISFIED |
| R-1 precondition | §3 | RECORDED — satisfied |

End of D-6.
