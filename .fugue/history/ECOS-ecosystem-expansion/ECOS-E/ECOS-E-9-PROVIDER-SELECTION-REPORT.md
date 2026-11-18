# ECOS-E:9 — Provider Selection Report

Work Unit: ECOS-E:9
Status: Executed — awaiting authority disposition

## Current selection flow (evidence)

1. **Declaration:** `memory_declarations` carry exactly `{provider, config}`
   per alias (`runtime/context.py:140-169, 411-413`). No capability or
   requirement field exists. No chord-grammar → declarations compiler path
   was found; declarations enter via `initial_context`.
2. **Admission:** `MemoryRegistry.register*` validates `configuration_requirements`
   (when present — no production author today) against the adapter's own
   config snapshot; outcome recorded redacted (`registry.py:316-369`).
   Variants stamp `backend_kind` (`ephemeral`/`durable`/`vector`,
   `registry.py:82-143`). The hub builder registers adapters **without**
   `configuration_requirements` or `capabilities_contract`
   (`execution/discovery.py:2395-2426`).
3. **Selection:** `select_backend(name, backend_kind)` — exact-name lookup,
   optional kind check (`registry.py:204-214`).
4. **Resolution:** `hub.get_memory_backend(name)` (`hub.py:1798-1821`) and
   `MemoryRuntime._resolve` (conformance check only,
   `memory_runtime.py:410-416`). No capability consultation anywhere.
5. **Consumption:** declaration `config` reaches retrieval only
   (`memory/runtime.py:302-332, 89-109`); writes consume none.

## Determined selection model (CAP-5)

Capabilities influence four stages without changing the name-primary spine:

### Admission — capability projection + advertisement validation

At registration, `backend.capabilities()` is projected into the entry's
`capabilities_contract` (Declaration Report). Advertisement validation
(defects like Faiss's cosmetic `"faiss-compatible"` or Qdrant's unverified
`"durable"`) becomes an admission diagnostic (X7A continuation). Existing
`configuration_requirements` behaviour is unchanged — it remains the
config-key seam; capabilities are a distinct, parallel projection.

### Selection — name-primary, kind-refined, capability-filtered

- Default: exact name, as today (deterministic, auditable).
- Refinement: `backend_kind` continues to act as a coarse capability class
  filter (`ephemeral`/`durable`/`vector` map naturally onto
  `execution-only` continuity and `memory.vector-search`).
- Extension (declared-consumer only): where a consumer declares capability
  requirements, candidate sets may be filtered by them — reusing the
  ADR-0102 **matching-engine pattern**: produce candidates + exclusions,
  never select (`execution/capability_matching.py:201-304` produces
  possibilities and enforces an anti-leak stage boundary forbidding
  select/resolve/admit/score/rank). The memory equivalent inherits that
  boundary: matching terminates at candidates.

### Resolution — verification, not discovery

At `_resolve`, the resolved backend's projected capabilities are verified
against the consumer's `required` set (Negotiation Report). This is the
same seam as the existing `assert_backend_conformance` check — capability
verification joins it. Fail-loud on `required` mismatch; recorded shortfall
on `preferred`.

### Fallback — declared chains only

A consumer may declare an ordered fallback chain; the resolver walks it,
verifying requirements per candidate, and records which candidate served.
No ambient fallback exists — today's accidental soft paths (default-True
write gate; retrieval kwargs fallback; the Redis/Qdrant `read_json`
fallback returning wrong-key data) are the anti-pattern the model
prohibits.

## What does NOT change

- Name-primary resolution remains the default and the auditable spine.
- `configuration_requirements` (config keys) remains separate from
  capability requirements (behaviours/facts).
- Providers remain context-free: selection consumes capability metadata
  only; requirement sources are declarations, never execution state
  (C-2). Registry selection remains execution-blind — consistent with the
  E:8EA registry verdict and ADR-0109.
