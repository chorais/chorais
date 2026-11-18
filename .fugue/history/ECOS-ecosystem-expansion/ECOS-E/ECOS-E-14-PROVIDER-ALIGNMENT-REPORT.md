# ECOS-E:14 — Provider Alignment Report

**Work Unit:** ECOS-E:14
**Date:** 2026-11-06
**Status:** Executed — awaiting authority disposition

## Scope

E14-2 Provider Alignment Assessment. For every recognised provider, the
five-stage chain was assessed:

```
Declared Capability → Projected Capability → Negotiated Capability
→ Consumed Capability → Implemented Mechanics
```

Dispositions are recorded for the E:14 drift categories: Declaration
Drift, Misadvertisement, Dead Declaration, Unconsumed Declaration,
Mechanics Without Declaration.

## Alignment evidence (E-T)

`tests/memory/test_trust_audit_alignment.py::TestProviderAlignment`:

- **Declared ↔ Projected:** `describe_provider()` projection equals the
  raw `capabilities()` mapping per provider, key-for-key and value-for-value.
  No `E12-CP-001` (derived advertisement) diagnostics anywhere. Unclassified
  keys surface exactly the expected INV-9-5 warnings —
  redis: `network`, `persistence`; qdrant: `network`, `persistence`,
  `similarity`; faiss: `index`; file: `continuity_evidence` — never dropped.
- **Declared ↔ Negotiated:** `CapabilityNegotiator` over each provider's
  descriptor satisfies required `supports_write` and preferred
  `supports_filters`; an unmet REQUIRED requirement rejects loudly (in_memory
  `supports_vector_search: False` → rejected).
- **Declared ↔ Consumed ↔ Mechanics:** for the four offline providers,
  write/embedding consumption plus capability-gated delete consumption with
  explicit, observable `deleted=True/False` outcomes. Redis/Qdrant delete
  consumption fails loudly with `E13-CON-001` (absent declaration) — silence
  is impossible.
- **Vector search:** Faiss consumption succeeds end to end; Qdrant's
  dedicated surface conflicts loudly (`E13-CON-002`) while its declaration
  remains truthful.

## Per-provider alignment disposition

| Provider | Declared→Projected | Declared→Negotiated | Declared→Consumed | Drift dispositions |
|---|---|---|---|---|
| SQLite | aligned | aligned | aligned (delete explicit) | **None.** Mechanics-without-declaration remediated (supports_delete now declared). |
| Redis | aligned (2 INV-9-5 warnings) | aligned | gate loud (`E13-CON-001`) | **No misadvertisement.** No json-CRUD/delete mechanics and no corresponding declarations — honest absence (INV-9-8 adjacent finding accepted). `persistence: "configurable"` reaffirmed Unverified. Filter-key coverage asymmetry routed. |
| Qdrant | aligned (3 INV-9-5 warnings) | aligned | dedicated surface loud (`E13-CON-002`); generic `consume_operation` route declared | **Declaration/mechanics surface mismatch** (see below). `persistence: "durable"` reaffirmed Unverified. |
| InMemory | aligned | aligned | aligned (delete explicit) | **None.** supports_delete remediated. |
| Faiss | aligned (1 INV-9-5 warning) | aligned | aligned (delete + vector search explicit) | **INV-9-6 remediated.** supports_delete + continuity_class added. |
| FilePersistent | aligned (1 INV-9-5 warning) | aligned | aligned (delete explicit) | **INV-E13-5 remediated** (mechanics-without-declaration eliminated). |

## Qdrant vector-search surface mismatch — disposition

Qdrant declares `supports_vector_search: True` and implements vector search
through its server-side `retrieve` / `query_points` mechanics; it does not
expose `search_json`. The E:13 dedicated consumption surface
(`consume_vector_search`) maps to `search_json` and therefore fails loudly
(`E13-CON-002`). Assessment:

1. The **declaration is truthful** — this is *not* a misadvertisement.
2. The mismatch is a **consumption-mapping scope** matter (which mechanics
   a dedicated consumption surface binds to), not a declaration defect.
3. The generic `consume_operation` route provides a **declared, loud**
   consumption path for exactly this shape; no ambient fallback exists or
   is needed.
4. Disposition: **reaffirm the declaration; route the consumption-mapping
   question to implementation inventory.** The E:13 machinery is not
   modified — extending `consume_vector_search` with a fallback would
   violate the ratified declared-fallbacks-only discipline (ADR-0114
   Determination 3).

## Dead declarations / unconsumed declarations

- **Dead Declaration (declared, never consumed):** none found. Every
  truthy Class B declaration across the six providers is either consumed
  (write/embedding/filters/delete/vector-search as applicable) or gated
  loudly where mechanics are absent.
- **Unconsumed Declaration:** `supports_json_crud` ×4 is consumed through
  the `MemoryRuntime` json-CRUD surface (E:8 lineage) and the generic
  `consume_operation` route; Class C facts (`storage`, `continuity_class`,
  `durability_conditions`, `index`, `network`, `persistence`, `similarity`)
  are surfaced, not "consumed" — facts are never operations.

## Mechanics Without Declaration

None remain. The census rule is machine-verified per provider:
`delete_json` present ⇔ `supports_delete` truthy; `search_json` present ⇔
`supports_json_crud` truthy (Qdrant's `supports_vector_search` documented
exception above).

## Determinations

1. Declared, projected, negotiated, consumed and implemented capability
   reality is **materially aligned** across the Memory subsystem.
2. No misadvertisement, dead declaration or mechanics-without-declaration
   remains in the current provider corpus.
3. Two routed (non-defect) observations: Qdrant vector-search
   consumption-mapping scope; filter-key coverage asymmetry.
