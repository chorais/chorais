# ECOS-F:6:4 D-5 — Provider Conformance Report

Execution deliverable, produced under the ECOS-F:6:4 commission (S-5).
Expands provider evidence to include discovery, query, enumeration,
ordering and restart as a single certification estate across Filesystem,
SQLite and PostgreSQL. Every certified provider participates; no
provider-specific carve-outs exist. Submitted for the ECOS-F:6:4
Disposition Review; no self-acceptance occurs.

---

# 1. Corpus Provider-Conformance Gates

| Gate | Estate | Result |
|---|---|---|
| `TestDiscoveryCorpusProviderConformance` | 28 discovery fixtures, byte-deterministic across Filesystem, SQLite, PostgreSQL | PASS |
| `TestQueryCorpusProviderConformance` | 62 query fixtures, byte-identical across SQLite and PostgreSQL (Filesystem via the conformance gate default store) | PASS |

No skip-with-precondition fired in either gate: PostgreSQL was
reachable throughout (§4).

# 2. SD-1 Fresh-Process Restart Chain — Per Provider

Chain per provider (each phase a separate OS process; verify phases
reopen state persisted by prior processes):

```text
persist → enumerate-verify → discovery-persist → discovery-verify
        → query-persist → query-verify → verify
```

Chain roots under `/tmp/ecos-f-6-4-restart/<provider>/`; per-provider
reports `report-<provider>.yaml` plus enumeration, discovery and query
phase reports. All artefacts fresh for this work unit.

| Provider | Phases | Result | Report |
|---|---|---|---|
| Filesystem | 7/7 | PASS — 42 classes canonical; discovery records disc-restart-001..003 enumerated=7 expected=7; query q-restart-001..003 byte_identical=true populations_unchanged=true | `pass: true, failed: 0` |
| SQLite | 7/7 | PASS — same posture, fresh process boundaries | `pass: true, failed: 0` |
| PostgreSQL | 7/7 | PASS — same posture; maintenance DB disposed by the final verify phase (post-verify discipline) | `pass: true, failed: 0` |

# 3. Cross-Provider Compare Phases (4)

| Phase | Pairwise result |
|---|---|
| `compare` (restart verdicts) | filesystem↔sqlite AGREE · filesystem↔postgres AGREE · sqlite↔postgres AGREE — verdict, classification and rule identity agree |
| `enumerate-compare` | all 3 pairs AGREE — 42 classes, identical canonical order after restart |
| `discovery-compare` | all 3 pairs AGREE — 3 requests, identical reproduction and persistence |
| `query-compare` | all 3 pairs AGREE — 3 requests, byte-identical reproduction, unchanged populations |

Compare artefacts: `/tmp/ecos-f-6-4-restart/cross.yaml`,
`cross-enum.yaml`, `cross-disc.yaml`, `cross-qry.yaml`.

# 4. R-1 Precondition Status

R-1 (reachable local PostgreSQL maintenance server for the
full-skip-free battery) — **RECORDED: SATISFIED**. PostgreSQL was
reachable for the corpus provider gates, the three restart chains and
the compare phases; no test skipped on the availability precondition.
The postgres `verify` phase executed last and disposed the maintenance
database per the established chain discipline.

# 5. Ordering Authority

All providers consume the singular canonical ordering authority
established in ECOS-F:6:1 (Class → ID byte-wise comparator;
`LessRecordRef`/`SortRecordRefs`); no provider-specific ordering
semantics exist. Ordering equivalence is re-demonstrated by
`enumerate-compare` (identical canonical order across all providers
after restart) and by the corpus provider gates.

# 6. Completeness Statement

Discovery, query, enumeration, ordering and restart now constitute one
provider certification estate across all three certified providers,
with fresh-process restart equivalence and zero detected divergence.

End of D-5.
