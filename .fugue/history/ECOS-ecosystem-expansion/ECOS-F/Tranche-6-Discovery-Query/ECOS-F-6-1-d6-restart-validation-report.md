# ECOS-F:6:1 D-6 — Restart Validation Report

Implementation deliverable, produced under the ECOS-F:6:1 commission
(S-6 — Restart Foundation; T-12..T-15). Reports what WAS implemented
and measured: the SD-1 restart chain over the Read-Only Enumeration
Contract surface, for all three certified providers, in fresh
processes. Submitted for the ECOS-F:6:1 Disposition Review; no
self-acceptance occurs.

---

# 1. Machinery (S-6)

Locator: `lattice/internal/restart/enumeration.go` (NEW — strictly
additive to the certified ECOS-F:2:5 machinery; the existing
`VerifyPhase`, its probes and reports are unmodified);
tests `lattice/internal/restart/enumeration_restart_test.go`;
CLI `lattice/cmd/restartcheck/main.go` (additive phases only).

`EnumerateVerifyPhase(manifest, postgresBaseDSN)` reopens the durable
storage a previous process left behind (Terminate Process → Reopen
Provider) and measures the enumeration surface against the persist
manifest:

- every populated class enumerates **exactly its manifest
  references**, in the **canonical enumeration order**;
- the **absent-class probe** enumerates an empty set (never
  success-shaped absence of capability);
- the outcome is **digested** (SHA-256 over the ordered enumeration)
  so three-way restart equivalence compares byte-for-byte across
  providers.

`CompareEnumerationReports` measures cross-provider restart
equivalence: identical class populations and identical digests; any
divergence is a conformance breach. For postgres, enumerate-verify is
read-only and does NOT dispose the certification database — disposal
remains the verify phase's discipline (chain order below honours
this).

# 2. In-Process Test Evidence (T-12..T-15)

| Test | Chain | Result |
|---|---|---|
| T-12 `TestEnumerationRestartFilesystem` | persist → close/reopen → enumerate | **PASS** |
| T-13 `TestEnumerationRestartSQLite` | persist → close/reopen → enumerate | **PASS** |
| T-14 `TestEnumerationRestartPostgres` | persist → close/reopen → enumerate | **PASS** (no skip — server reachable) |
| T-15 `TestCrossProviderEnumerationRestartEquivalence` | three-way compare of the reopen reports | **PASS** — 42 classes, identical canonical order, identical digests |

# 3. Fresh-Process CLI Chain (Terminate Process discipline)

Each `go run ./cmd/restartcheck` invocation below is a separate OS
process; storage roots under `/tmp/ecos-f-6-1-restart/`. Chain per
provider: **persist (process 1) → enumerate-verify (process 2) →**
for postgres additionally **verify (process 3, record surface +
certification-database disposal)** — then one cross-provider
enumerate-compare.

## Filesystem

```
process 1: restartcheck -provider filesystem -phase persist
           → PERSIST: complete (manifest written)
process 2: restartcheck -provider filesystem -phase enumerate-verify
           → CLASSES: 42  ABSENT-CLASS PROBE: PASS
             (per class: expected=enumerated, canonical=PASS, manifest=PASS)
           → ENUMERATION RESTART VALIDATION: PASS
```

## SQLite

```
process 1: -provider sqlite -phase persist → complete
process 2: -provider sqlite -phase enumerate-verify
           → ENUMERATION RESTART VALIDATION: PASS (42 classes)
```

## PostgreSQL

```
process 1: -provider postgres -phase persist → complete
           (ephemeral certification database provisioned, R-1)
process 2: -provider postgres -phase enumerate-verify
           → ENUMERATION RESTART VALIDATION: PASS (42 classes)
process 3: -provider postgres -phase verify
           → RESTART VALIDATION: PASS (record surface; positives,
             negative retries, ET-1/ET-2 probes) + database disposal
```

## Three-Way Enumeration Restart Equivalence

```
process N: -phase enumerate-compare
  filesystem vs sqlite     AGREE — 42 classes, identical canonical order
  filesystem vs postgres   AGREE — 42 classes, identical canonical order
  sqlite     vs postgres   AGREE — 42 classes, identical canonical order
ENUMERATION RESTART EQUIVALENCE: PASS
```

Report artefacts: `enum-filesystem.yaml`, `enum-sqlite.yaml`,
`enum-postgres.yaml`, `enum-cross.yaml`, `report-postgres.yaml`.

# 4. R-1 Posture

The accepted R-1 PostgreSQL availability precondition was satisfied:
the local maintenance server was **reachable** at the maintenance DSN
for every leg of this evidence. **No provider leg was skipped and no
leg was excluded** — PostgreSQL enumeration restart evidence was
produced fresh, in its own processes, this session.

# 5. Provider and Restart Equivalence Statements

- **Provider equivalence (enumeration surface): VERIFIED** —
  identical populations, order and digests across the three
  providers over the full corpus (D-5) and after restart (this
  report).
- **Restart equivalence (SD-1, enumeration surface): VERIFIED** —
  identical enumeration outcome after independent reopen for all
  three providers, evidenced in-process (T-15) and in fresh OS
  processes (§3).
