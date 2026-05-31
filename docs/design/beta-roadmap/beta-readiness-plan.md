CHORAIS BETA READINESS PLAN & CHECKLIST

Goal:
Deliver a credible, stable, developer-usable Beta of Chorais with:
- deterministic scena execution
- strict governance enforcement
- real capabilities (providers, memory, pipes, tools, MCP)
- stable CLI/LSP surfaces
- frozen public API
- developer examples
- packaging + CI
- fast-lane + golden/dark coverage

Core Principles:
1. Determinism over convenience.
2. Governance over permissiveness.
3. Observability over opacity.
4. Minimalism over expansion.
5. Stability over novelty.

Runtime Requirements:
- No fallback snapshot generation in production mode.
- No substring-based error classification.
- All governance decisions must be typed and explainable.
- All scena executions must produce complete provenance, snapshots, diagnostics.
- All outputs must be JSON-serializable.

Capabilities Requirements:
- At least one real LLM provider.
- At least one real embedding provider.
- At least one durable memory backend.
- At least one vector memory backend.
- A minimal but real pipes library.
- Deterministic pipe chains and hop-trace replay sealing aligned with the pipe lane.
- Deterministic pipe optimizer v1 (fusion, dead-hop elimination, deterministic shortcuts).
- A minimal but real tools library.
- RAG tools in Tools Pack v1 (retrieve, embed, chunk, hybrid_search, rerank, vector_store_query, vector_store_upsert).
- MCP integration v1.

Canonical X.13 Numbering and Dependency Alignment:
- X.13.3 = Pipes Pack v1.
- X.13.4 = Pipe Chains + Pipe Optimizer Pack v1.
- X.13.5 = Tools Pack v1.
- X.13.6 = MCP Integration v1.
- Future optional packs stay in X.13.N and do not reorder 13.3-13.6.
- Dependency rationale: chains depend on pipes; optimizers depend on chains; tools depend on pipes + chains; MCP depends on tools.

Integration Requirements:
- CLI and LSP must be semantically identical to direct executor.
- All integration surfaces must be covered by golden/dark tests.
- Fast-lane must catch regressions in <2 seconds.

Developer Experience Requirements:
- 3–4 real scenas.
- 1 persona, 1 cluster, 1 assembly, 1 chorus.
- All runnable via CLI/LSP.
- Documentation for runtime, scena, persona, cluster, governance, provenance, diagnostics.

API Stability Requirements:
- Freeze runtime entrypoints.
- Freeze CLI/LSP schema.
- Freeze Chord validation transport.
- Versioning strategy defined.

Checklist for Each Tranche:
- Does this tranche move Chorais closer to Beta?
- Does it reduce ambiguity or increase determinism?
- Does it improve developer experience?
- Does it add or harden tests?
- Does it avoid scope creep?
- Does it preserve all X.10/X.11 invariants?
- Does it maintain fast-lane <2s?
- Does it avoid introducing new runtime behavior unless required?
