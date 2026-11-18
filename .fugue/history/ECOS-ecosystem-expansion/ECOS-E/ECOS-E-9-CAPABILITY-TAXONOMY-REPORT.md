# ECOS-E:9 — Capability Taxonomy Report

Work Unit: ECOS-E:9
Status: Executed — awaiting authority disposition

## Capability classes (CAP-1, CAP-2)

Capabilities are organised into four classes. The class determines
declaration, negotiation, and evolution behaviour.

### Class A — Contract-core capabilities (mandatory)

The five protocol methods (`embed`, `retrieve`, `score`, `write`,
`capabilities` — `memory/backend.py:57-183`) are the mandatory capability
floor. Every provider must implement all five; `assert_backend_conformance`
enforces presence at wiring time. Absence is not expressible here by design
— a backend without them is not a memory provider.

### Class B — Behavioural capabilities (optional, capability-flagged)

Operational features a provider may or may not implement. Absence MUST be
expressible (constraint C-4):

| Capability | Definition | Candidate status |
|---|---|---|
| `supports_delete` | Destructive record removal | **Valid** (E9-5/INV-9-1: Optional) |
| `supports_archive` | Moves records to archival storage | **Valid** (Optional; zero implementations today) |
| `supports_ttl` | Time-based expiry mechanics | **Valid** (Optional; zero implementations today) |
| `supports_vector_search` | Relevance-ordered retrieval against embeddings | **Valid** (Optional; honestly advertised today by Qdrant/Faiss) |
| `supports_namespace_filter` | Retrieve-side enforcement of namespace/key filters | **Valid — MISSING from the candidate list; added** (the audit shows write-side tagging is universal but retrieve-side enforcement varies; the distinction matters — see matrix) |

### Class C — Declarative capabilities (declared facts, not behaviours)

| Capability | Definition | Candidate status |
|---|---|---|
| `continuity_class` | Declared position on the ADR-0113 lattice: `execution-only` / `restart-survivable` / `deployment-survivable` / `permanent` | **Valid** (E9-6/INV-9-4) |
| `durability_conditions` | Conditions attached to a continuity claim (e.g. "server-side RDB/AOF config", "persistent volume required") | **Valid — MISSING from the candidate list; added** (deployment-dependent capabilities must be expressible as Conditional) |
| `embedding_model` / `embedding_dimension` | Identity of the embedding function (the protocol docstring already reserves `model_name`, `backend.py:173-182`) | **Valid — MISSING from the candidate list; added** (embedder heterogeneity makes cross-backend scores incomparable today: 4-dim ord-hash family vs sha256-8-dim vs pluggable) |

### Class D — Derived properties (computed, never declared by providers)

| Property | Definition | Candidate status |
|---|---|---|
| `replay_survivable` | Record-level replay reconstruction | **INVALID as a provider capability — rejected.** Per ADR-0113, replay-survivability = identity carriage (Boundary, ADR-0111) + deterministic selection (Boundary) + persistence (Provider). A provider declaring it would claim Boundary semantics (violates C-1). |
| `supports_identity_carriage` | Persisting execution identity | **INVALID as a provider capability — rejected as named.** Carriage is Boundary-owned (ADR-0110/0111). The honest provider-side fact is metadata passthrough: every backend already stores arbitrary `MemoryEntry.metadata`. Providers must never interpret identity keys. |
| `supports_retention_metadata` | Storing retention declarations with records | **ALIASED to metadata passthrough.** Storage of `retention_hint` is a metadata capability all five providers satisfy; enforcement is Boundary semantics (C-1). Not a distinct capability. |
| `supports_provenance` | Storing provenance data | **ALIASED to metadata passthrough** — same reasoning. |

## Verdict summary

- **Valid capabilities:** `supports_delete`, `supports_archive`,
  `supports_ttl`, `supports_vector_search`, `supports_namespace_filter`,
  `continuity_class`, `durability_conditions`, `embedding_model`/`embedding_dimension`.
- **Invalid (rejected):** `supports_identity_carriage`,
  `supports_replay_survivable` — both claim Boundary-owned semantics.
- **Aliased:** `supports_provenance`, `supports_retention_metadata` →
  metadata passthrough.
- **Missing from candidate list (added):** `supports_namespace_filter`
  (retrieve-side vs write-side distinction), `durability_conditions`,
  `embedding_model`/`embedding_dimension`.

## Constraint compliance

- **C-1 (capabilities ≠ semantics):** honoured — no capability redefines
  lifecycle meaning; retention/deletion *meaning* stays Boundary-owned;
  classes B/C declare mechanics and facts only.
- **C-2 (no execution-awareness):** honoured — no capability references
  execution context; `supports_identity_carriage` was rejected precisely
  because it would pull execution semantics provider-side.
- **C-3 (ADR-0109 compliance):** honoured — all capabilities are additive
  metadata over the existing five-method contract; no method signature
  changes implied by the taxonomy itself.
- **C-4 (absence expressible):** honoured — every Class B capability is
  optional with an expressible absent state (verified: Redis/Qdrant already
  lack delete; all five lack TTL/archive).
