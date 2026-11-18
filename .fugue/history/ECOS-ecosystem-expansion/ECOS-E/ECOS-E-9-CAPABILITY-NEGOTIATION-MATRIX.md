# ECOS-E:9 — Capability Negotiation Matrix

Work Unit: ECOS-E:9
Status: Executed — awaiting authority disposition

The definitive matrix replacing every commission "Assess" entry.
Legend: **S** Supported · **PS** Partially Supported · **NS** Not
Supported · **C** Conditional · **U** Unknown. Evidence follows the matrix.

| Capability | SQLite | Redis | Qdrant | InMemory | Faiss |
|---|---|---|---|---|---|
| Persistence (durability) | S (file-backed) | C (server config) | S (self-declared, unverified) | NS | NS |
| Restart Survivable | S | S | S | NS | NS |
| Deployment Survivable | C (persistent volume) | C (server ops) | C (server ops) | NS | NS |
| Replay Survivable | NS | NS | NS | NS | NS |
| Vector Search | PS | PS | S | PS | S |
| Provenance Storage | PS | S | S | S | S |
| Namespace Isolation | PS (write-side only) | NS | NS | S | PS (namespace only) |
| Delete Capability | PS (kv-twin only) | NS | NS | S | S |
| Archive Capability | NS | NS | NS | NS | NS |
| TTL Capability | NS | NS | NS | NS | NS |
| Retention Metadata | S | S | S | S | S |
| Continuity Class | restart-survivable | deployment-survivable (conditional) | deployment-survivable (claimed) | execution-only | execution-only (misadvertised today) |
| Embedding Comparability | PS (family A) | PS (family A) | PS (family A) | NS (sha256, 8-dim) | NS (pluggable) |

*Replay Survivable and Continuity Class are recorded for completeness;
per ADR-0113/Taxonomy Report, replay-survivability is a Boundary-derived
property, not a provider capability. Retention Metadata is storage-only —
enforcement is Boundary semantics (C-1). Embedding Comparability is added
beyond the commission list (Taxonomy Report Class C addition).*

## Row evidence

- **Persistence:** SQLite file-backed (`storage: sqlite`). Redis
  `persistence: "configurable"` — honest, but survival depends on server
  RDB/AOF configuration → Conditional. Qdrant `persistence: "durable"` is
  self-declared and unverified (INV-9-7) → Supported with caveat; conditions
  required per Continuity Assessment. InMemory/Faiss process-local only.
- **Restart Survivable:** SQLite (file), Redis and Qdrant (server process
  live across client restarts) Supported; InMemory/Faiss lose everything.
- **Deployment Survivable:** SQLite Conditional (persistent volume
  required); Redis/Qdrant Conditional (server deployment and ops discipline).
- **Replay Survivable:** all NS — no backend carries execution-unique or
  replay-deterministic identity into persisted records (ADR-0111 carriage
  absent). Becomes possible post-carriage-population (E:8E roadmap Phase 1).
- **Vector Search:** Qdrant server-side — the only relevance-ordered
  retrieve; Faiss in-proc cosine. SQLite/Redis/InMemory implement cosine
  `score()` but retrieve is recency-only (`del query`) → Partially.
- **Provenance Storage:** metadata passthrough all five (Taxonomy Report
  aliasing). SQLite Partially: kv-twin metadata is not retrievable via
  `read_json` — stored but unreadable through the JSON surface.
- **Namespace Isolation:** write-side tagging universal. Retrieve-side:
  InMemory honours ns+key+source (Supported); **Faiss honours namespace
  only — key/source silently dropped** (corrects prior inventory claims);
  SQLite tags but ignores filters at read; **Redis/Qdrant ignore ns/key at
  retrieve and carry the wrong-key read hazard** (undeclared fallback
  returning another key's value).
- **Delete Capability:** InMemory/Faiss full (entry + kv twin). SQLite
  partial — kv twin only, entry orphaned. Redis/Qdrant absent.
  `MemoryRuntime.delete_json` is a silent no-op (PF-MEM-004; Delete
  Assessment).
- **Archive / TTL:** zero machinery in `chorais/memory/**`; retention hint
  persisted as inert metadata on the non-legacy path, never enforced.
- **Retention Metadata:** stored with records by all five; enforcement is
  Boundary semantics per C-1 — no provider interprets `retention_hint`.
- **Continuity Class:** see Continuity Assessment for conditions and caveats.
- **Embedding Comparability:** SQLite/Redis/Qdrant share the 4-dim
  ord-hash embedder (mutually score-comparable); InMemory sha256 8-dim;
  Faiss pluggable — cross-backend scores are incomparable today. The
  protocol docstring reserves `model_name`/`max_top_k`
  (`backend.py:173-182`); no backend implements them.

## Matrix conclusions

1. No provider supports the full capability set; C-4 (absence expressible)
   is therefore architecturally necessary, not optional.
2. The strongest existing differentiation axes are persistence/continuity
   and vector search — matching the E:8E roadmap's dependency on
   capability-aware selection.
3. Three misadvertisement/candour defects (INV-9-6 Faiss, INV-9-7 Qdrant,
   silent delete no-op) must be repaired before the matrix becomes
   machine-readable truth via the projected contract.
4. Replay Survivable is uniformly NS — the highest-value gap, resolved
   Boundary-side by identity carriage, not by any provider.
