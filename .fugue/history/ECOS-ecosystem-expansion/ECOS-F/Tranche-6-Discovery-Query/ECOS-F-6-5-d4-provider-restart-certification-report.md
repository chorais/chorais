# ECOS-F:6:5 D-4 — Provider & Restart Certification Report

Execution deliverable for **CP3-C6** (provider & restart
certification), produced under the ECOS-F:6:5 commission (S-6).
Covers discovery, query, enumeration, ordering and restart
verification across Filesystem, SQLite and PostgreSQL, with SD-1
certification and R-1 availability verification. Fresh execution
only — the chain ran on **entirely new roots** this session. No
provider excluded; no provider-specific carve-outs. Submitted for
the ECOS-F:6:5 Disposition Review; no self-acceptance occurs.

---

# 1. Certification Posture

- Roots: `/tmp/ecos-f-6-5-restart/{filesystem,sqlite,postgres}/` —
  created fresh for CP-3; no 6:1–6:4 roots or reports reused.
- Every verify phase is a **fresh OS process** (SD-1 fresh-process
  boundary), via `go run ./cmd/restartcheck`.
- Per-provider reports: `report-filesystem.yaml`,
  `report-sqlite.yaml`, `report-postgres.yaml` — each contains
  **zero `pass: false` entries** (verified by direct grep this
  session).

# 2. Per-Provider Phase Certification (SD-1)

Each provider executed the 7-phase chain; every phase PASS:

| Phase | Filesystem | SQLite | PostgreSQL |
|---|---|---|---|
| 1. persist (realised records) | PASS | PASS | PASS |
| 2. enumerate-verify (fresh process) | PASS | PASS | PASS |
| 3. discovery-persist | PASS | PASS | PASS |
| 4. discovery-verify (fresh process) | PASS | PASS | PASS |
| 5. query-persist | PASS | PASS | PASS |
| 6. query-verify (fresh process) | PASS | PASS | PASS |
| 7. verify (fresh process) | PASS | PASS | PASS |

Report artefacts: `/tmp/ecos-f-6-5-restart/{provider}/report-{provider}.yaml`
(`pass: true`, `failed: 0` per phase group).

# 3. Cross-Provider Equivalence Certification

Four compare phases, each comparing all three provider pairs, each
manifest `pass: true` with **3 × `agree: true`**:

| Compare phase | Manifest | Pairs agreeing | Detail (from manifest) |
|---|---|---|---|
| Store round-trip | `cross.yaml` | filesystem↔sqlite, filesystem↔postgres, sqlite↔postgres | agree after restart |
| Enumeration & canonical ordering | `cross-enum.yaml` | 3/3 | "enumeration agrees after restart: 42 classes, identical canonical order" |
| Discovery | `cross-disc.yaml` | 3/3 | agree after restart |
| Query | `cross-qry.yaml` | 3/3 | agree after restart |

Total: **12/12 pair-comparisons AGREE, 0 DISAGREE** (direct grep
verification this session). This certifies discovery, query,
enumeration and ordering equivalence under restart in a single
estate (S-5 posture).

# 4. R-1 Availability Verification

R-1 (PostgreSQL availability precondition) remains **SATISFIED**:
the PostgreSQL phases ran against a live maintenance database, and
the postgres `verify` phase — executed last per the standing
ordering discipline — disposed the maintenance database on success.
No availability skip was fired; had R-1 been unsatisfied the chain
would have recorded an explicit skip rather than silent bypass.

# 5. Provider-Inclusive Estate Reconciliation

Discovery, query, enumeration, ordering and restart evidence are
certified as a single provider-inclusive estate: corpus
provider-conformance gates (`TestDiscoveryCorpusProviderConformance`,
`TestQueryCorpusProviderConformance`) plus equivalence tests
(`TestQueryProviderEquivalence`,
`TestQueryProviderMalformedEquivalence`,
`TestDiscoveryProviderEquivalence`,
`TestDiscoveryCrossProviderOrderingEquivalence`) all PASS fresh
inside VB-3, complementing the restart chain above. The 6:1 finding
F-1 (case-insensitive filesystem characteristic) remains a recorded
implementation characteristic, not a divergence.

# 6. CP3-C6 Determination

**CP3-C6 — CERTIFIED PASS.** All three certified providers
participate; discovery, query, enumeration, ordering and restart
certification are complete; SD-1 obligations are discharged fresh;
R-1 is satisfied. No provider was deferred and no provider possesses
reduced capability.

End of D-4.
