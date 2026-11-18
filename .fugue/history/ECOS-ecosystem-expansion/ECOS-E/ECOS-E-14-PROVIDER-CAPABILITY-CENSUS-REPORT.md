# ECOS-E:14 — Provider Capability Census Report

**Work Unit:** ECOS-E:14
**Date:** 2026-11-06
**Status:** Executed — awaiting authority disposition

## Scope

E14-4 Provider Capability Census. A fresh census of every recognised
provider capability, classified per the E:10 evidence model:

- **Implemented** — mechanics exist in source (E-S).
- **Demonstrated** — exercised under automated test (E-T).
- **Verified Inputs** — evidence sufficient for E:10 verification elevation
  (none produced by E:14).
- **Operational Inputs** — deployment/operational evidence (none produced
  by E:14).

This census does **not** assign maturity states (L1–L5 remain E:10/GOV
framework territory); it records the evidence position from which such
states would be assessed.

## Census matrix

Legend: ✅ implemented + demonstrated · ⬜ declared, not demonstrated here
· ◻ honest absence (undeclared, no mechanics) · — key absent (undeclared)

| Capability | SQLite | InMemory | Faiss | FilePersistent | Redis | Qdrant |
|---|---|---|---|---|---|---|
| `supports_write` | ✅ | ✅ | ✅ | ✅ | ⬜ (lazy; E:10 Trusted) | ⬜ (lazy; E:10 Trusted) |
| `supports_filters` | ✅¹ | ✅ | ✅¹ | ✅ | ⬜¹ | ⬜¹ |
| `supports_embedding` | ✅ | ✅ | ✅ | ✅ | ⬜ | ⬜ |
| `supports_json_crud` | ✅ | ✅ | ✅ | ✅ | ◻ | ◻ |
| `supports_delete` | ✅ | ✅ | ✅ | ✅ | ◻ | ◻ |
| `supports_vector_search` | — (explicit `False`) | — (explicit `False`) | ✅ | — (explicit `False`) | — (explicit `False`) | ⬜² |
| `continuity_class` | —³ | — | `execution-only` ✅ | `restart-survivable` ✅ | —³ | —³ |
| `durability_conditions` | — | — | — | prose ✅ (UNEVALUABLE by design) | — | — |
| `storage` fact | `sqlite` | — | — | `file` | `redis` | `qdrant` |
| `index` fact | — | — | `in-process-brute-force-cosine` ✅ | — | — | — |
| `network` / `persistence` facts | — | — | — | — | `True` / `configurable` (Unverified) | `True` / `durable` (Unverified) |
| `similarity` fact | — | — | — | — | — | `cosine` |

Notes:

1. **Filter coverage asymmetry:** SQLite/Redis/Qdrant honour `source`
   (plus backend-specific keys); Faiss honours `namespace`;
   InMemory/FilePersistent honour `namespace`/`key`/`source`. The single
   boolean cannot express this — routed (INV-E14-5), not remediated.
2. **Qdrant vector search:** declaration truthful (server-side mechanics);
   dedicated consumption surface conflicts loudly (`E13-CON-002`); generic
   `consume_operation` route declared and loud (see Alignment Report).
3. **Continuity declaration gap:** SQLite/Redis/Qdrant/InMemory declare no
   `continuity_class` despite substrate characteristics that suggest one
   could honestly be declared. Continuity facts are provider-authoritative
   (Class C) — E:14 does not invent provider facts. Routed (INV-E14-8).

## Verification-state position (E:10 vocabulary)

| Verification state | Position after E:14 |
|---|---|
| Misadvertised | **None** (INV-9-6 remediated) |
| Unsupported | Redis/Qdrant delete & json-CRUD (honest, loud, observable) |
| Unverified | Redis `persistence: "configurable"`; Qdrant `persistence: "durable"` (evidence-gated) |
| Unverifiable | FilePersistent prose `durability_conditions` (by design — INV-E13-3 reaffirmed) |
| Declaration-Pinned | all truthy Class B declarations and Class C facts censused |
| Demonstrated | write / embedding / retrieval / filters / delete / json-CRUD / vector-search on the four offline providers; full replay sequence on FilePersistent |
| Verified / Self-Declared | no claim holds Verified; none regress to bare Self-Declared |

## Determinations

1. Every provider's declared surface is implemented, absent, or explicitly
   false — the census found no unimplemented truthy declaration.
2. All Demonstrated evidence is E-T (automated test) on offline providers;
   no Verified Inputs or Operational Inputs were produced.
3. The census is machine-verified (`TestTrustAuditReassessment`,
   `TestMisadvertisementDispositions`) and reproducible.
