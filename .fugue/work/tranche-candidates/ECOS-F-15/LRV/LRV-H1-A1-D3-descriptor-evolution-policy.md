# LRV-H1-A1-D3 — Descriptor Evolution Policy

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-LRV-ADDENDUM-04 — LRV-H1-A1 Corpus Descriptor Architecture (§6 SE-1..SE-4, §10 AC-A1-4, §11 RAT-A1-G5, §13 D3 directive + "no descriptor evolution may invalidate prior evidence journals"). NOTE — Act-ID collision disclosed at filing: the stem AUTHORITY-ECOS-F-15-LRV-ADDENDUM-04 is also held by the earlier S2 Realisation Matrices addendum; this act is filed as AUTHORITY-ECOS-F-15-LRV-ADDENDUM-04-A1-CORPUS-DESCRIPTOR-ARCHITECTURE.md; a corrected/superseding Act ID is recommended to the Authority. Schema of record: LRV-H1-A1-D1; validation battery: LRV-H1-A1-D2. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 LRV · **Directive:** ADDENDUM-04 (A1) §13 — deliverable D3
- **Status:** CANDIDATE — executed 2026-12-07; act receipt and collision disclosure at session-log §194
- **Realisation surface:** `[L]` = `lattice/` — policy of record for schema evolution; no runtime change in this pack

---

## 1. Governing Constraint

Schema evolution is permitted during the LRV programme, but **backward compatibility must be maintained** (act §6) and **no descriptor evolution may invalidate prior evidence journals** (act §13). Evolution is therefore versioned, documented and replayable — never in-place semantic drift.

## 2. SE Rules Operationalised

| Rule | Operational Meaning | Enforcement |
|---|---|---|
| **SE-1** | New fields may be added | A new field enters the schema with a version bump and an evolution record (§3). Unversioned fields are refused at the validation gate (RAT-A1-F2 posture). |
| **SE-2** | Existing fields may not silently change meaning | Any change to an existing field's type, cardinality, vocabulary or carriage requires a **major** schema version — and a documented migration path. Silent meaning change is prohibited; the harness refuses a descriptor whose major version exceeds the harness's known versions (RAT-A1-F2). |
| **SE-3** | Every schema revision records Version, Reason, Migration Path | Each revision appends an evolution record (§3). The record is itself a filed artefact of the tranche-candidates estate — versioned, reviewable, replayable. |
| **SE-4** | The harness must remain capable of executing older descriptors | The validation battery is version-aware (D2 §4, RAT-A1-G5): an older-revision descriptor validates against its own declared version and executes; the harness never rewrites an old descriptor into the new schema before execution. |

## 3. Evolution Record Format

Every schema revision appends one record:

| Column | Content |
|---|---|
| Version | New schema version (`schema_version` value) |
| Reason | The Authority act / commission or corpus need motivating the change |
| Fields | Added (SE-1) / Changed (SE-2, major) / Removed (prohibited except by major-version migration) |
| Migration Path | How prior descriptors remain executable; how prior journals remain verifiable |
| Evidence | The RAT-A1-G5 demonstration that the prior revision still executes |

**Initial record (this pack):** schema v1 — the act §4 baseline plus the `schema_version: 1` carriage (D1 §2.1); reason — RAT-A1-F2 requires a version field to refuse unknown versions; migration path — none required (initial carriage).

## 4. Journal Stability Under Evolution

The critical invariant: **prior evidence journals never become unverifiable because the schema moved on.**

Mechanism, grounded in the realised journal of record:

1. **J-2 Corpus Version** (`Identity.CorpusVersion`, `-corpus-version`, default `lrv-corpus-v1`) is the corpus-level carriage already embedded in the journal digest. Descriptor schema version is a **distinct carriage** (D1 §2.1) recorded alongside the descriptor digest at J-1 metadata (D4 §3).
2. A descriptor's journal digest is a function of its **executed inputs**, not of the current schema: replaying a prior example uses the descriptor revision of record for that example, so the journal digest reproduces exactly (RAT-A1-G2 across versions).
3. Evolution is additive within a major version (SE-1); a major version change means new examples, not rewritten old ones. Old descriptors are never migrated in place — the of-record file for a prior example stays at its executed revision.
4. Consequence: the set of digests recorded in the filing estate (base `adc6fa95…`, lens `47486868…`) remains verifiable under any future schema revision — the journals embed their executed corpus version, and the descriptor of record for each remains filed at its executed revision.

This is the concrete operationalisation of "no descriptor evolution may invalidate prior evidence journals."

## 5. Version Discipline Summary

- `schema_version` lives inside the hashed canonical descriptor form (DV-5) — version is part of the identity, not external metadata.
- Unknown or missing `schema_version` → refused (RAT-A1-F2), never defaulted to latest.
- Higher major version than the harness knows → refused (RAT-A1-F2 posture), never partially interpreted.
- Older known revisions → execute as-is (SE-4, RAT-A1-G5), never silently upgraded.

## 6. Acceptance Mapping

- AC-A1-4 (evolve without breaking prior examples): §4, §5.
- SE-1..SE-4: §2, §3.
- RAT-A1-G5: §2 (SE-4 row), §4 (mechanism).

## 7. Realisation Posture

As with D1/D2: policy of record only; no runtime change under this pack. The version-aware validation battery and the J-1 schema-version carriage become executable with descriptor loading (next step, awaiting Authority acceptance / next commission).

*End of LRV-H1-A1-D3.*
