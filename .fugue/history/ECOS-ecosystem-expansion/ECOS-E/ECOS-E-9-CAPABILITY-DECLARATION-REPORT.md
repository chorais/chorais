# ECOS-E:9 — Capability Declaration Report

Work Unit: ECOS-E:9
Status: Executed — awaiting authority disposition

## Current state (evidence)

Two **disconnected** capability notions exist today (CAP-3):

1. **Protocol method** `capabilities()` (`memory/backend.py:169-183`) —
   implemented by all five backends, returning free-form mappings
   (`supports_write`, `supports_filters`, `supports_embedding`,
   `supports_vector_search`, `supports_json_crud`, `storage`, `persistence`,
   `network`, `index`, `similarity`). Its **sole consumer** is
   `MemoryWritePipeline._check_capability` (`write_pipeline.py:218-225`),
   which reads only `supports_write` — always `True` for every backend. The
   advertised capability data is otherwise **dead**: consumed by nothing,
   influencing no selection, routing, or validation.
2. **Registry-side `MemoryCapabilities` dataclass**
   (`memory/registry.py:29-36`: `supports_embedding`, `supports_persistence`,
   `supports_retrieval` + `metadata` dict holding `backend_kind`) — set
   manually at registration, **never projected from `backend.capabilities()`**.

Additional declaration defects:

- The protocol docstring names `max_top_k` and `model_name` as common keys
  (`backend.py:173-182`) — **no backend returns either**.
- `FaissVectorMemoryBackend` advertises `"index": "faiss-compatible"`
  (`faiss_vector_memory.py:80`) but contains **no FAISS import, no index
  file, no serialization** — a misadvertisement.
- `QdrantMemoryBackend` self-declares `"persistence": "durable"`
  (`qdrant_memory.py:160`) with no code enforcing or verifying it; Redis
  honestly declares `"configurable"` (`redis_memory.py:131`).

## Determined declaration model

**The protocol method remains the single source of truth; the registry
carries a projected, structured view.**

1. **Providers declare via `capabilities()`.** No registry-only declaration
   path — a capability that the backend does not advertise must not exist.
   This preserves ADR-0109 (declaration travels with the contract object)
   and C-2 (no execution-awareness: `capabilities()` takes no arguments).

2. **The registry projects at registration.** Precedent exists:
   `ProviderRegistry._project_capabilities_from_adapter`
   (`providers/registry.py:405-427`) calls `adapter.capabilities()`
   (exception-swallowed) and stores a typed projection. Memory gains the
   mirror seam: at `MemoryRegistry.register*`, call
   `backend.capabilities()` and project into the registry entry's
   `capabilities_contract` metadata domain (the validation hook already
   exists — `registry.py:301-302` validates `capabilities_contract` as a
   `MemoryCapabilities` instance).

3. **`MemoryCapabilities` is unified, not duplicated.** The existing
   dataclass becomes the projected view: `supports_embedding` /
   `supports_persistence` / `supports_retrieval` are derived from the
   backend's own advertisement, `backend_kind` retained, and the Class B/C
   capabilities of the taxonomy carried in a structured `capabilities`
   mapping within the entry. Two sources of truth collapse into one.

4. **Capability names use a controlled vocabulary.** Precedent:
   `CORE_CAPABILITY_VOCABULARY` + `register_extensible_capability`
   (`execution/capability_contract.py:89-97, 227-234`), which already
   rejects implementation names (e.g. `qdrant`) as capability names. The
   memory capability vocabulary (`memory.delete`, `memory.ttl`,
   `memory.archive`, `memory.vector-search`, `memory.namespace-filter`,
   `memory.continuity.<class>`, …) extends this pattern; implementation
   names stay in `storage`-style descriptive keys, never in capability names.

5. **Misadvertisement is an admission-time defect.** Projection SHOULD
   validate advertised keys against the implementation contract (e.g.
   `supports_json_crud: True` must correspond to actual JSON methods;
   continuity claims must carry `durability_conditions` where Conditional).
   Validation failures are admission diagnostics (X7A namespace), not
   runtime errors.

## Constraints honoured

- **C-1:** declarations describe mechanics/facts; no lifecycle meaning.
- **C-2:** `capabilities()` is argument-free and context-free.
- **C-3:** declaration rides the existing protocol method — no contract
  expansion required by the declaration model itself.
- **C-4:** absence = key absent from the advertised mapping. The current
  free-form mapping already expresses absence; the structured projection
  normalises it.
