# ECOS-F:5:5 D-2 — Provider & Restart Certification Report

Work unit ECOS-F:5:5. Deliverable D-2 per the commission: CP-2 C-6
(provider equivalence and SD-1 restart validation on all certified
providers; no provider excluded). Status: Submitted for Authority
Disposition Review (no self-acceptance).

All executions in this report are fresh (2026-11-20): CLI processes
spawned anew, no cached or previously recorded result reused.

## 1. Provider Certification Battery (VB-8)

`go run ./cmd/conformance -provider {filesystem,sqlite,postgres}` — each
executed as a separate fresh process:

| Provider | Total | Positive accepted | Negative rejected | Failed | Verdict |
|---|---|---|---|---|---|
| filesystem | 401 | 42 | 359 | 0 | CONFORMANCE: PASS |
| sqlite | 401 | 42 | 359 | 0 | CONFORMANCE: PASS |
| postgres | 401 | 42 | 359 | 0 | CONFORMANCE: PASS |

Every fixture verdict, error class and rule identity was exercised
corpus-wide per provider. Postgres ran against a live local PostgreSQL 15
server (started for this battery after the initial unit run revealed it
stopped — see D-5 §5 finding OBS-5:5-A); the provider-owned ephemeral
certification-database lifecycle (provision, certify, drop) executed in
full.

## 2. Provider Equivalence (E2-R1)

```
go run ./cmd/conformance -provider sqlite -against filesystem
  EQUIVALENCE filesystem vs sqlite: PASS — verdict, error class and rule
  identity agree corpus-wide

go run ./cmd/conformance -provider postgres -against filesystem,sqlite
  CROSS-PROVIDER EQUIVALENCE postgres vs 2 baseline(s): PASS
  EQUIVALENCE filesystem vs postgres: PASS — verdict, error class and rule
  identity agree corpus-wide
  EQUIVALENCE sqlite vs postgres: PASS — verdict, error class and rule
  identity agree corpus-wide
```

Three-way equivalence certified over the complete 401-fixture population.

## 3. Restart Certification (SD-1, VB-9)

Persist phase — one fresh process per provider, durable storage under
`/tmp/lattice-restart-{filesystem,sqlite,postgres}`:

| Provider | Phase | Verdict |
|---|---|---|
| filesystem | persist | `PERSIST: complete` (manifest written) |
| sqlite | persist | `PERSIST: complete` (manifest written) |
| postgres | persist | `PERSIST: complete` (manifest written) |

Verify phase — a new OS process per provider reopened the storage written
by the prior process, re-read, revalidated and reported:

| Provider | Verdict |
|---|---|
| filesystem | `RESTART VALIDATION: PASS` → `report.yaml` |
| sqlite | `RESTART VALIDATION: PASS` → `report.yaml` |
| postgres | `RESTART VALIDATION: PASS` → `report.yaml` |

Cross-provider comparison — a further fresh process compared the three
reports:

```
filesystem   vs sqlite       AGREE — after-restart verdict, classification
                                   and rule identity agree across providers
filesystem   vs postgres     AGREE — after-restart verdict, classification
                                   and rule identity agree across providers
sqlite       vs postgres     AGREE — after-restart verdict, classification
                                   and rule identity agree across providers
RESTART EQUIVALENCE: PASS
```

Restart equivalence is evidenced three-way. No provider was excluded.

## 4. Invocation Observation (recorded, not remediated)

The sqlite persist phase fails closed with `ET-1 open: create schema:
unable to open database file (14)` when the `-storage` root does not
already exist. The filesystem provider creates its own root; the sqlite
provider opens `file:<root>/records.db` and requires the root directory
to pre-exist (the in-repo restart tests use `t.TempDir()`, which always
exists). The battery resolved this operationally by creating the storage
directory before invocation. This is recorded as an observation on
invocation ergonomics — no code was modified (no implementation or
remediation authority exists in ECOS-F:5:5). Destination for any future
normalisation: a subsequent commissioning decision, not this work unit.
