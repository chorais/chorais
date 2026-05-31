CHORAIS BETA TRANCHE MAP (14+ SLICES)

PHASE A — Runtime Hardening (X.12)
----------------------------------

X.12.1 — Typed Governance & Error Semantics
Intent: Replace substring-based classification with typed error codes.
Modules: scena_executor.py, scena_invocation.py, errors.py
Tests: governance golden/dark, fast-lane viability
Beta Value: Deterministic governance.

X.12.2 — Snapshot Authority Tightening
Intent: Remove fallback snapshot generation; enforce hub authority.
Modules: scena_executor.py, hub.py
Tests: snapshot golden/dark, fast-lane snapshot
Beta Value: Reliable observability.

X.12.3 — Large-Scena Stress & Mixed-Failure Cascades
Intent: Validate executor under realistic load and failure.
Modules: scena_executor.py
Tests: stress suite, mixed-failure dark tests
Beta Value: Runtime robustness.

PHASE B — Capabilities Layer (X.13)
-----------------------------------

X.13.1 — Provider Pack v1
Intent: Real LLM + embedding providers.
Modules: providers/*
Tests: provider golden/dark, E2E scenas
Beta Value: Real capabilities.

X.13.2 — Memory Pack v1
Intent: Durable + vector memory backends.
Modules: memory/*
Tests: memory golden/dark, E2E scenas
Beta Value: Persistent memory.

X.13.CORE — Protected Core Model & Identity (Design)
Intent: Freeze Protected Core Model, Core Identity Contract, and Core Precedence Model before enforcement implementation.
Modules: docs/design/capabilities/core/* (design-only)
Tests: doc review + tranche freeze sign-off (no runtime test deltas)
Beta Value: Stable anti-override/anti-impersonation design baseline for governance and replay.
Design Artefacts:
- docs/design/capabilities/core/protected-core-model.md
- docs/design/capabilities/core/contracts/core-identity-contract.md
- docs/design/capabilities/core/contracts/core-precedence-model.md
Dependencies & Ordering:
- Upstream: X.12 replay sealing + registry hash model stability
- Must precede: X.13.CORE-IMPL and X.13.3 Pipes Pack v1
Scope Guard:
- Design tranche only; no runtime implementation and no core artefact hash spec generation.

X.13.CORE-IMPL — Protected Core Enforcement & Identity Implementation
Intent: Implement protected_core enforcement across registry/discovery/hub/replay/compatibility and generate sealed core artefact hash spec.
Modules: registry/discovery/hub/replay/compatibility runtime surfaces + spec/core/*
Tests: golden + dark + fastlane + integration coverage for protected_core enforcement paths
Beta Value: Runtime-enforced anti-override/anti-impersonation identity sealing.
Implementation Artefact:
- docs/design/capabilities/core/x13-core-impl-tranche-definition.md
Spec Output:
- spec/core/core-artefact-hashes-v1.json
Dependencies & Ordering:
- Must follow: X.13.CORE design freeze
- Must precede: X.13.3 Pipes Pack v1 implementation assumptions on protected_core behavior
Scope Guard:
- Reuse existing X7R/X7C/X7B families (no new code families)
- No scena syntax or chord grammar changes

X.13.3 — Pipes Pack v1
Intent: Deliver canonical pipe capability lane foundations and replay-safe execution.
Modules: pipes/*, execution/hub.py, execution/discovery.py, execution/evaluators/replay_sealing.py
Scope:
- Core pipes
- Pipe adapters
- Pipe execution engine
- Replay sealing integration
Tests: fastlane + unit tests
Beta Value: Expressive scenas.

X.13.4 — Pipe Chains + Pipe Optimizer Pack v1
Intent: Extend the pipe capability lane with deterministic chaining and optimizer primitives.
Modules: pipes/chains/*, execution/hub.py, execution/discovery.py, execution/evaluators/replay_sealing.py, pipes/optimizer/*
Scope:
- Linear chains
- Conditional chains
- Branching chains
- Chain execution engine
- Hop-trace replay sealing
- Pipe optimizer v1 (fusion, dead-hop elimination, deterministic shortcuts)
Tests: fastlane + unit tests
Beta Value: Deterministic multi-hop and optimized pipe execution.

X.13.5 — Tools Pack v1
Intent: Provide governed tool invocation surfaces and tool contracts on top of pipe and chain capabilities.
Modules: scena_executor.py, tool_invoker.py, tools/*
Scope:
- scena_executor
- tool_invoker
- tool metadata schema
- tool execution contract
- tool golden/dark tests
- E2E scena tests
- RAG tools (retrieve, embed, chunk, hybrid_search, rerank, vector_store_query, vector_store_upsert)
Tests: tool golden/dark + E2E scenas
Beta Value: Real-world utility.

X.13.6 — MCP Integration v1
Intent: Integrate MCP capability surfaces through tool-compatible runtime boundaries.
Modules: mcp/*
Scope:
- MCP client
- MCP provider
- MCP tool wrappers
- mcp/* runtime
Tests: MCP golden/dark
Beta Value: Ecosystem interoperability.

X.13.N — Optional Packs
Intent: Optional, post-core lane expansions that preserve X.13 dependency order.
Scope:
- Provider Pack v2
- Memory Pack v2
- Pipes Pack v2
- Chains Pack v2
- Optimizer Pack v2
- Tool extensions

X.13 Dependency Rationale (Canonical)
- Chains depend on pipes.
- Optimizers depend on chains.
- Tools depend on pipes + chains.
- MCP depends on tools.

Numbering Governance Rule
- Future X.13 references must preserve this numbering and dependency order.

PHASE C — Developer Experience & Stability (X.14)
-------------------------------------------------

X.14.1 — Runtime Entrypoint Consolidation & API Freeze
Intent: One canonical runtime entrypoint; freeze public API.
Modules: runtime_loop.py, execution_engine.py, scena_executor.py
Tests: API conformance, CLI/LSP schema freeze
Beta Value: Stability.

X.14.2 — Developer Examples
Intent: 3–4 real scenas + persona/cluster/assembly/chorus.
Modules: examples/*
Tests: example E2E tests
Beta Value: Teachability.

X.14.3 — Documentation
Intent: Full developer docs for runtime, scena, persona, cluster, governance.
Modules: docs/*
Tests: doc-lint + example parity
Beta Value: Onboarding.

X.14.4 — Packaging, CI, Versioning
Intent: pip packaging, versioning, CI for fast-lane + full suite.
Modules: pyproject.toml, CI config
Tests: packaging tests
Beta Value: Release readiness.
