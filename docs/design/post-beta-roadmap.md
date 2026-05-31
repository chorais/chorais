# Post-Beta Roadmap

This document captures the planned post-Beta evolution of Chorais, split into two major phases:

- **X.15 — Ecosystem & Developer Experience Expansion**
- **X.16 — Distributed Runtime & Scale-Out Execution**

The goal is to keep the **Beta surface stable** (X.13–X.14), while giving a clear, opinionated path for how Chorais grows into a **tooling platform**, an **MCP server**, and eventually a **distributed runtime**.

---

## X.15 — Ecosystem & Developer Experience Expansion

X.15 focuses on **capability depth** and **developer experience**, not on changing the core runtime contracts established in X.13–X.14.

### X.15.1 — Provider Pack v2

**Intent:** Deepen provider capabilities and ergonomics without changing the core provider binding contract.

**Ideas / Scope:**

- **Richer provider types:**
  - Search providers (web, code, docs)
  - Analytics providers (metrics, logs, traces)
  - Storage providers (object stores, KV stores)
- **Provider composition helpers:**
  - Fallback chains (A → B → C)
  - Shadow providers (compare outputs)
  - Canary providers (sampled traffic)
- **Provider health & introspection:**
  - Health check API
  - Capability self-reporting
  - Latency and error-rate metadata

**Constraints:**

- No breaking changes to Provider Binding v1.
- All new behavior must be expressible via existing binding + capability contracts.

---

### X.15.2 — Memory Pack v2

**Intent:** Provide higher-level, governed memory capabilities on top of the core replay + state model.

**Ideas / Scope:**

- **Memory abstractions:**
  - Short-term conversation memory
  - Long-term knowledge memory
  - Episodic memory (per scena run)
- **Backends:**
  - Local file-backed memory
  - Vector-backed memory (via existing embed/vector_store tools)
  - Pluggable external stores
- **Governance:**
  - Memory visibility scoped by persona/cluster/assembly
  - Explicit retention policies
  - Replay-linked memory inspection

**Constraints:**

- No hidden state: all memory interactions must be observable via replay.
- No bypass of existing governance or capability profiles.

---

### X.15.3 — Pipes Pack v2 & Chains Pack v2

**Intent:** Make it easier to build complex flows on top of the existing scena/runtime model, without introducing a new orchestration substrate.

**Ideas / Scope:**

- **Pipes:**
  - Typed, composable transformations between tools
  - Error-aware pipes (short-circuit, fallback)
  - Replay-visible pipe graphs
- **Chains:**
  - Declarative multi-step flows
  - Tool + provider + policy sequences
  - Deterministic chain envelopes (inputs/outputs/errors)

**Constraints:**

- Chains and pipes must compile down to existing scena + tool invocations.
- No new hidden execution engine; everything must be replayable and inspectable.

---

### X.15.4 — Optimizer Pack v2

**Intent:** Provide optimization helpers that operate on scenas, chains, and tool usage patterns.

**Ideas / Scope:**

- **Cost-aware optimization:**
  - Provider selection based on cost/latency
  - Tool usage hints (e.g., avoid redundant calls)
- **Replay-driven optimization:**
  - Analyze past runs to suggest improvements
  - Identify unstable tools or providers
- **Static analysis:**
  - Detect unreachable branches
  - Detect unused tools/providers in scenas

**Constraints:**

- Optimizers must be advisory, not magical.
- All changes must be explicit and diffable (no hidden mutations).

---

### X.15.5 — Tool Extensions & Advanced Tooling

**Intent:** Extend the tool model with higher-level patterns while preserving the core execution contract.

**Ideas / Scope:**

- Tool groups / bundles
- Tool aliases (friendly names over canonical IDs)
- Tool capability tags (e.g., “safe_for_autonomous”, “requires_human_review”)
- Tool-level rate limiting and quotas

**Constraints:**

- No changes to the core tool execution envelope.
- All extensions must be representable as metadata.

---

### X.15.6 — Chorais as an MCP Server

**Intent:** Allow Chorais to act as an MCP server, exposing its tools, scenas, and capabilities to external MCP clients.

**High-Level Design:**

- **Server surfaces:**
  - `mcp/server.py`
  - Handlers for:
    - Tool listing
    - Tool invocation
    - Capability listing
    - Replay inspection (read-only)
- **What Chorais exposes:**
  - Tool registry (intrinsic + provider-backed)
  - Capability profiles
  - Scena entrypoints (as MCP “tools”)
  - Replay metadata (for inspection)
- **Governance:**
  - Persona/cluster-scoped access
  - Read-only replay access
  - Strict error typing and envelope stability
- **Integration:**
  - Reuse ToolInvoker + ProviderBinding v1
  - Reuse deterministic envelopes and error codes
  - Reuse replay sealing

**Constraints:**

- MCP server mode must not change the internal runtime contracts.
- External clients must see a stable, versioned MCP surface.

---

### X.15.7 — Chord Developer Tooling

**Intent:** Make Chorais easier to understand, debug, and operate.

**Ideas / Scope:**

- **VSCode extension:**
  - Scena syntax highlighting
  - Inline tool/capability hints
  - Run/Debug scenas
- **Debugging tools:**
  - Step-through scena execution
  - Breakpoints on tool invocations
  - Replay timeline viewer
- **Inspectors:**
  - Capability profile inspector
  - Provider binding inspector
  - Tool registry browser

**Constraints:**

- All debugging must be replay-backed (no hidden state).
- No changes to runtime contracts; this is pure tooling.

---

### X.15.8 — Visualisation & Registry Browser

**Intent:** Provide visual insight into how Chorais is wired and what it can do.

**Ideas / Scope:**

- **Visualisation:**
  - Scena graphs (nodes = stages, edges = transitions)
  - Persona → cluster → assembly → chorus diagrams
  - Tool invocation graphs (per replay)
- **Registry browser:**
  - Provider registry viewer
  - Capability registry viewer
  - Scena registry viewer

**Constraints:**

- Visualisation is read-only.
- All data comes from existing registries and replay logs.

---

## X.16 — Distributed Runtime & Scale-Out Execution

X.16 is **not** a small “extra”; it is a dedicated phase for turning Chorais from a single-node runtime into a **distributed execution engine**.

This is intentionally **post-Beta**, because it affects:

- execution semantics  
- failure modes  
- replay guarantees  
- scheduling  
- resource isolation  

### X.16.1 — Distributed Execution Model

**Intent:** Define a clear, deterministic model for running scenas across multiple nodes.

**Ideas / Scope:**

- Node roles (worker, coordinator, scheduler)
- Stage-level or tool-level distribution
- Deterministic scheduling envelopes
- Failure semantics (retry, backoff, compensation)

**Constraints:**

- Replay must remain authoritative.
- Distributed runs must be reconstructable from logs.

---

### X.16.2 — Distributed Replay & Observability

**Intent:** Preserve Chorais’ replay guarantees in a distributed setting.

**Ideas / Scope:**

- Sharded replay logs
- Correlated trace IDs across nodes
- Cross-node replay reconstruction
- Distributed timeline visualisation

**Constraints:**

- No “best-effort” replay; determinism remains a hard requirement.
- Observability must be first-class, not bolted on.

---

### X.16.3 — Cluster Management & Governance

**Intent:** Govern how scenas, personas, and providers are deployed and used across a cluster.

**Ideas / Scope:**

- Cluster-level capability profiles
- Per-tenant / per-persona quotas
- Provider placement and locality
- Governance policies at cluster scope

**Constraints:**

- Governance model must extend, not replace, the existing one.
- No hidden cross-tenant leakage.

---

## Summary

- **X.15** is about **ecosystem and developer experience**:
  - richer packs
  - MCP server mode
  - VSCode + debugging
  - visualisation + registry browser

- **X.16** is about **distributed runtime**:
  - multi-node execution
  - distributed replay
  - cluster governance

Both phases build on the **stable, Beta-ready core** delivered in X.13–X.14, without destabilising the runtime contracts that developers rely on.
