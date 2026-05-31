## **Release v1.0 Path B — Runtime & Compiler Tranche Overview**  
**Version:** 1.0  
**Status:** Active  
**Effective Date:** 2026‑06‑01  
**Scope:** scena, IR, EffectiveIR, evaluator, runtime, compiler  
**Governed By:**  
- Release v1.0 Path B Governance Charter  
- Release v1.0 Path B Persona  
- Release v1.0 Path B Semantic Integrity & Determinism Audit Suite (SIDAS‑B)  
- Path A Governance Lock  
- Runtime Contract Suite (Path A)

---

# **1. Purpose of Path B**

Release v1.0 Path B is the **semantic evolution path** for Chorais.  
It is the only path authorised to modify:

- scena semantics  
- scena → IR lowering  
- IR semantics  
- EffectiveIR semantics  
- evaluator semantics  
- runtime loop  
- provider/capability invocation semantics  
- persona enforcement semantics  
- determinism enforcement  
- error propagation  
- replay/debug semantics  
- distributed runtime semantics  
- compiler behaviour  

Path B consumes Path A artefacts but must not modify them except via the Path A reopen protocol.

---

# **2. Path B Architectural Lanes**

Path B is divided into **three major semantic lanes**, each representing a coherent domain of runtime/compiler evolution.

---

## **Lane B1 — Runtime Semantics & Execution Engine**

This lane defines the **core execution semantics** of Chorais.

### Responsibilities:
- runtime loop  
- persona enforcement  
- capability routing  
- provider invocation  
- determinism enforcement  
- error propagation  
- replay/debug  
- distributed runtime  

### Outputs:
- runtime v2 specification  
- persona enforcement v2  
- routing v2  
- determinism v2  
- error propagation v2  
- replay/debug v2  
- distributed runtime v1  

---

## **Lane B2 — Compiler & Language Semantics**

This lane defines the **language and compilation pipeline**.

### Responsibilities:
- scena syntax & semantics  
- scena → IR lowering  
- IR v2  
- EffectiveIR v2  
- static analysis  
- compile‑time persona enforcement  
- compile‑time capability/provider binding  

### Outputs:
- scena v2 specification  
- IR v2 specification  
- EffectiveIR v2 specification  
- static analysis suite  
- compile‑time routing/binding rules  

---

## **Lane B3 — Runtime Tooling & Observability**

This lane defines the **developer‑facing runtime tools**.

### Responsibilities:
- debugger  
- trace viewer  
- profiler  
- introspection tools  
- distributed execution visualiser  

### Outputs:
- runtime debugger v1  
- trace viewer v1  
- profiler v1  
- introspection tools v1  
- distributed execution visualiser v1  

---

# **3. First Tranches in Each Lane**

These are the **initial tranches** that begin Path B.  
They are chosen because they establish the semantic foundations for all later work.

---

## ⭐ **B1.1 — Runtime Loop v2 (Design)**  
**Lane:** B1 — Runtime Semantics  
**Intent:** Define the deterministic, persona‑safe, capability‑safe runtime loop.  
**Scope:**  
- execution loop  
- persona enforcement  
- capability routing  
- provider invocation  
- determinism enforcement  
- error propagation hooks  
- replay/debug hooks  

**Governance:**  
- Must comply with runtime‑contract‑suite  
- Must pass SIDAS‑B  

---

## ⭐ **B2.1 — Scena Semantics v2 (Design)**  
**Lane:** B2 — Compiler & Language  
**Intent:** Define scena v2 semantics and lowering rules.  
**Scope:**  
- scena syntax  
- scena semantics  
- scena metadata  
- scena determinism  
- scena → IR lowering rules  

**Governance:**  
- Must comply with scena‑evaluator contract  
- Must pass SIDAS‑B  

**Artifacts:**
- docs/design/tranches/release-v1.0-path-b-b2.1-scena-semantics-v2-design.md
- docs/design/diagrams/release-v1.0-path-b-b2.1-scena-semantics-v2.mmd
- docs/adr/0076-scena-semantics-v2.md

---

## ⭐ **B1.2 — Evaluator → Runtime Contract Enforcement Engine**  
**Lane:** B1 — Runtime Semantics  
**Intent:** Implement enforcement of the runtime‑contract‑suite.  
**Scope:**  
- evaluator → runtime invocation  
- persona enforcement  
- determinism enforcement  
- routing enforcement  

**Governance:**  
- Must comply with evaluator‑runtime contract  
- Must pass SIDAS‑B  

---

## ⭐ **B2.2 — IR v2 Specification**  
**Lane:** B2 — Compiler & Language  
**Intent:** Define IR v2 semantics and invariants.  
**Scope:**  
- IR schema  
- IR invariants  
- IR determinism  
- IR metadata  

**Governance:**  
- Must comply with scena → IR contract  
- Must pass SIDAS‑B  

**Artifacts:**
- docs/design/tranches/release-v1.0-path-b-b2.2-ir-v2-design.md
- docs/design/diagrams/release-v1.0-path-b-b2.2-ir-v2.mmd
- docs/adr/0077-ir-v2.md

---

## ⭐ **B1.3 — Error Propagation & Recovery Semantics**  
**Lane:** B1 — Runtime Semantics  
**Intent:** Define structured error propagation and recovery.  
**Scope:**  
- error metadata  
- fallback semantics  
- compensating actions  
- persona‑safe error handling  

**Governance:**  
- Must comply with error‑handling contract  
- Must pass SIDAS‑B  

---

## ⭐ **B3.1 — Runtime Debugger v1 (Design)**  
**Lane:** B3 — Runtime Tooling  
**Intent:** Define the first debugger for scena/IR/EffectiveIR/runtime.  
**Scope:**  
- breakpoints  
- stepping  
- state inspection  
- persona/capability/provider visibility rules  

**Governance:**  
- Must comply with replay/debug contract  
- Must pass SIDAS‑B  

**Artifacts:**
- docs/design/tranches/release-v1.0-path-b-b3.1-runtime-debugger-v1-design.md
- docs/design/diagrams/release-v1.0-path-b-b3.1-runtime-debugger-v1.mmd
- docs/adr/0079-runtime-debugger-v1.md

---

## ⭐ **B3.2 — Runtime Debugger v1 (Implementation)**  
**Lane:** B3 — Runtime Tooling  
**Intent:** Implement deterministic Runtime Debugger v1 engines, envelope inspection, and debugger pane models.  
**Scope:**  
- deterministic session coordinator and command dispatcher  
- deterministic stepping and breakpoint engines  
- deterministic state capture and replay alignment engines  
- distributed lineage and distributed stepping engines  
- schema-aware envelope inspection surfaces  

**Governance:**  
- Must comply with replay/debug, determinism, distributed, and error-handling contracts  
- Must pass SIDAS‑B  

**Artifacts:**
- docs/design/tranches/release-v1.0-path-b-b3.2-runtime-debugger-v1-implementation.md
- docs/adr/0079-runtime-debugger-v1.md
- tests/unit/test_runtime_debugger_v1_b32.py

---

## ⭐ **B3.2.1 — Runtime Debugger v1 Golden/Dark Tests + End-User Documentation (Implementation Fix-Forward)**  
**Lane:** B3 — Runtime Tooling  
**Intent:** Complete B3.2 validation-readiness with golden/dark debugger tests and end-user guidance.  
**Scope:**  
- golden debugger conformance tests  
- dark deterministic failure and divergence tests  
- end-user debugger guide and examples  
- mismatch and distributed divergence audit readiness surfaces  

**Governance:**  
- Must comply with replay/debug, determinism, distributed, scena-evaluator, evaluator-runtime, and error-handling contracts  
- Must pass SIDAS‑B  

**Artifacts:**
- tests/unit/test_runtime_debugger_v1_b321_golden.py
- tests/unit/test_runtime_debugger_v1_b321_dark.py
- docs/user/runtime-debugger-v1-guide.md
- docs/design/tranches/release-v1.0-path-b-b3.2-runtime-debugger-v1-implementation.md
- docs/adr/0079-runtime-debugger-v1.md

---

## ⭐ **B3.3 — Debugger CLI Integration (Design)**
**Lane:** B3 — Runtime Tooling
**Intent:** Define deterministic CLI integration for Runtime Debugger v1 command surfaces, output schemas, and developer UX.
**Scope:**
- CLI entrypoint and debugger session lifecycle model
- deterministic command dispatch mappings to debugger engines
- deterministic output formatting and machine-parsable render schemas
- replay/determinism/drift and distributed lineage CLI visibility
- envelope and error/recovery inspection UX surfaces

**Governance:**
- Must comply with scena-evaluator, evaluator-runtime, replay/debug, determinism, distributed semantics, and error-handling contracts
- Must pass SIDAS-B

**Artifacts:**
- docs/design/tranches/release-v1.0-path-b-b3.3-debugger-cli-integration-design.md
- docs/adr/0080-debugger-cli-integration.md
- docs/audit/release-v1.0-path-b-sidas.md

---

## ⭐ **B3.4 — Debugger CLI Integration (Implementation)**
**Lane:** B3 — Runtime Tooling
**Intent:** Implement deterministic Runtime Debugger CLI command, session, dispatcher, and output surfaces from B3.3 design.
**Scope:**
- CLI entrypoint wiring and session lifecycle loop
- deterministic command dispatcher and introspection/help surfaces
- stepping, breakpoint, snapshot, replay/determinism, distributed, and inspection command implementations
- deterministic table/json/ndjson formatting pipeline
- deterministic error/recovery diagnostics and envelope inspection surfaces

**Governance:**
- Must comply with scena-evaluator, evaluator-runtime, replay/debug, determinism, distributed semantics, and error-handling contracts
- Must pass SIDAS-B

**Artifacts:**
- chorais/cli/debug_cli.py
- chorais/cli/main.py
- docs/design/tranches/release-v1.0-path-b-b3.4-debugger-cli-integration-implementation.md
- docs/adr/0080-debugger-cli-integration.md
- docs/audit/release-v1.0-path-b-sidas.md

---

## ⭐ **B3.4.1 — Debugger CLI Golden/Dark Tests + User Documentation (Implementation Fix-Forward)**
**Lane:** B3 — Runtime Tooling
**Intent:** Complete B3.4 validation readiness with deterministic golden/dark CLI evidence and end-user operator guidance.
**Scope:**
- golden CLI conformance tests across required command families
- dark CLI deterministic failure/divergence tests across replay, mismatch, distributed, and envelope surfaces
- user-facing Runtime Debugger CLI command and workflow guide
- governance-ready audit evidence updates for B3.4.1

**Governance:**
- Must comply with scena-evaluator, evaluator-runtime, replay/debug, determinism, distributed semantics, and error-handling contracts
- Must pass SIDAS-B

**Artifacts:**
- tests/unit/test_runtime_debugger_cli_b341_golden.py
- tests/unit/test_runtime_debugger_cli_b341_dark.py
- docs/user/runtime-debugger-cli-guide.md
- docs/design/tranches/release-v1.0-path-b-b3.4-debugger-cli-integration-implementation.md
- docs/adr/0080-debugger-cli-integration.md
- docs/audit/release-v1.0-path-b-sidas.md

---

## ⭐ **B3.4.SPLIT — CLI Boundary Audit & Command Surface Split (Design)**
**Lane:** B3 — Runtime Tooling
**Intent:** Freeze canonical CLI domain boundaries and command hierarchy for Chord language, Chorais runtime, and distributed runtime surfaces.
**Scope:**
- full audit of existing CLI command ownership and domain placement
- canonical command-surface split for `chord`, `chorais`, and `sutarti`
- runtime tooling namespace model and entrypoint specification
- compatibility/deprecation/migration policy for split adoption
- deterministic UX and editor integration contract stabilization

**Governance:**
- Must enforce Chord language-only and Chorais runtime-only command boundaries
- Must preserve replay/debug, determinism, distributed, and error-handling contract obligations
- Must pass SIDAS-B

**Artifacts:**
- docs/design/tranches/release-v1.0-path-b-b3.4.split-cli-boundary-audit-command-surface-split-design.md
- docs/adr/0081-cli-boundary-split.md
- docs/audit/release-v1.0-path-b-sidas.md
- docs/design/tranches/release-v1.0-path-b-overview.md

---

## ⭐ **B3.4.FIX — Debugger CLI Determinism & Boundary Compliance Fix-Forward (Implementation)**
**Lane:** B3 — Runtime Tooling
**Intent:** Resolve B3.4.V validation-gate determinism, boundary-enforcement, and design-alignment defects without changing runtime semantics.
**Scope:**
- deterministic session token generation using canonical stable digest
- canonical distributed lane ordering enforcement
- chord/chorais/sutarti boundary enforcement in entrypoint wiring and runtime identity
- design-alignment decisions for utility commands and quiet behavior
- deterministic test-surface expansion and documentation synchronization

**Governance:**
- Must not modify scena/IR/EffectiveIR semantics
- Must not modify evaluator/provider/runtime-loop semantics
- Must preserve replay/debug, determinism, distributed, and error-handling contracts
- Must pass SIDAS-B

**Artifacts:**
- chorais/cli/debug_cli.py
- chorais/cli/main.py
- pyproject.toml
- tests/unit/test_runtime_debugger_cli_b341_golden.py
- tests/unit/test_runtime_debugger_cli_b341_dark.py
- docs/user/runtime-debugger-cli-guide.md
- docs/design/tranches/release-v1.0-path-b-b3.4-debugger-cli-integration-implementation.md
- docs/adr/0080-debugger-cli-integration.md
- docs/audit/release-v1.0-path-b-sidas.md

---

## ⭐ **B3.M1 — Observability Tools Unified Design (Design)**
**Lane:** B3 — Runtime Tooling
**Intent:** Define the shared envelope, UX, and CLI architecture for the observability tool family under Chorais runtime.
**Scope:**
- unified envelope model for trace, profiling, distributed, replay, determinism, and lineage views
- shared CLI and output-format model across all observability tools
- tool-specific design documents for Trace Viewer, Profiler, Distributed Execution Visualiser, Replay Inspector, Determinism Visualiser, and Lineage Debugger
- governance and audit alignment for deterministic observability surfaces

**Governance:**
- Must remain contract-consumptive and non-mutating
- Must preserve Chord/Chorais/Sutarti boundary rules
- Must pass SIDAS-B

**Artifacts:**
- docs/design/tranches/release-v1.0-path-b-b3.m1-observability-tools-unified-design.md
- docs/design/tranches/release-v1.0-path-b-b3.m1-trace-viewer-v1-design.md
- docs/design/tranches/release-v1.0-path-b-b3.m1-profiler-v1-design.md
- docs/design/tranches/release-v1.0-path-b-b3.m1-distributed-execution-visualiser-v1-design.md
- docs/design/tranches/release-v1.0-path-b-b3.m1-replay-inspector-v1-design.md
- docs/design/tranches/release-v1.0-path-b-b3.m1-determinism-visualiser-v1-design.md
- docs/design/tranches/release-v1.0-path-b-b3.m1-lineage-debugger-v1-design.md
- docs/adr/0082-trace-viewer-v1.md
- docs/adr/0083-profiler-v1.md
- docs/adr/0084-distributed-execution-visualiser-v1.md
- docs/adr/0085-replay-inspector-v1.md
- docs/adr/0086-determinism-visualiser-v1.md
- docs/adr/0087-lineage-debugger-v1.md
- docs/audit/release-v1.0-path-b-sidas.md
- docs/design/tranches/release-v1.0-path-b-overview.md

---

## ⭐ **B3.M2 — Observability Tools Unified Implementation Skeleton (Implementation)**
**Lane:** B3 — Runtime Tooling
**Intent:** Provide importable skeleton classes and deterministic placeholder CLI surfaces for the observability tool family.
**Scope:**
- pure Python module scaffolding under `chorais/observability`
- deterministic placeholder outputs for the six observability tool commands
- CLI dispatcher wiring for the placeholder commands and `--format` support
- governance alignment for scaffold-only implementation work

**Governance:**
- Must remain non-mutating and placeholder-only
- Must preserve Chord/Chorais/Sutarti boundary rules
- Must pass SIDAS-B

**Artifacts:**
- docs/design/tranches/release-v1.0-path-b-b3.m2-observability-tools-unified-implementation.md
- chorais/observability/__init__.py
- chorais/observability/trace_viewer_v1.py
- chorais/observability/profiler_v1.py
- chorais/observability/distributed_visualiser_v1.py
- chorais/observability/replay_inspector_v1.py
- chorais/observability/determinism_visualiser_v1.py
- chorais/observability/lineage_debugger_v1.py
- chorais/cli/main.py
- docs/adr/0082-trace-viewer-v1.md
- docs/adr/0083-profiler-v1.md
- docs/adr/0084-distributed-execution-visualiser-v1.md
- docs/adr/0085-replay-inspector-v1.md
- docs/adr/0086-determinism-visualiser-v1.md
- docs/adr/0087-lineage-debugger-v1.md
- docs/audit/release-v1.0-path-b-sidas.md

---

## ⭐ **B3.M3 — Observability Tools Unified Implementation (Implementation)**
**Lane:** B3 — Runtime Tooling
**Intent:** Implement full deterministic observability logic for the six Path B tools using envelope-driven analysis models.
**Scope:**
- deterministic envelope ingestion and classification
- deterministic filtering, grouping, diffing, and graph/timeline construction
- deterministic table/json/ndjson rendering
- CLI integration with envelope inputs, reference envelopes, and filter flags

**Governance:**
- Must not modify scena/IR/EffectiveIR/evaluator/provider/runtime-loop/debugger semantics
- Must remain deterministic and contract-consumptive
- Must pass SIDAS-B

**Artifacts:**
- docs/design/tranches/release-v1.0-path-b-b3.m3-observability-tools-unified-implementation.md
- chorais/observability/_core.py
- chorais/observability/trace_viewer_v1.py
- chorais/observability/profiler_v1.py
- chorais/observability/distributed_visualiser_v1.py
- chorais/observability/replay_inspector_v1.py
- chorais/observability/determinism_visualiser_v1.py
- chorais/observability/lineage_debugger_v1.py
- chorais/cli/main.py
- docs/adr/0082-trace-viewer-v1.md
- docs/adr/0083-profiler-v1.md
- docs/adr/0084-distributed-execution-visualiser-v1.md
- docs/adr/0085-replay-inspector-v1.md
- docs/adr/0086-determinism-visualiser-v1.md
- docs/adr/0087-lineage-debugger-v1.md
- docs/audit/release-v1.0-path-b-sidas.md

---

## ⭐ **B3.M4 — Observability Tools Unified Golden/Dark Test Suites + User Documentation (Tests + Documentation)**
**Lane:** B3 — Runtime Tooling
**Intent:** Certify observability implementations using deterministic golden/dark coverage and publish end-user operator guidance.
**Scope:**
- golden and dark tests for all six observability tools
- deterministic success/failure surface validation across render modes and CLI paths
- unified user documentation for envelope models, CLI usage, filtering, and error workflows

**Governance:**
- No implementation logic changes
- Must preserve deterministic CLI and envelope contracts
- Must pass SIDAS-B

**Artifacts:**
- tests/unit/observability/test_trace_viewer_v1_golden.py
- tests/unit/observability/test_trace_viewer_v1_dark.py
- tests/unit/observability/test_profiler_v1_golden.py
- tests/unit/observability/test_profiler_v1_dark.py
- tests/unit/observability/test_distributed_visualiser_v1_golden.py
- tests/unit/observability/test_distributed_visualiser_v1_dark.py
- tests/unit/observability/test_replay_inspector_v1_golden.py
- tests/unit/observability/test_replay_inspector_v1_dark.py
- tests/unit/observability/test_determinism_visualiser_v1_golden.py
- tests/unit/observability/test_determinism_visualiser_v1_dark.py
- tests/unit/observability/test_lineage_debugger_v1_golden.py
- tests/unit/observability/test_lineage_debugger_v1_dark.py
- docs/user/observability-tools-guide.md
- docs/adr/0082-trace-viewer-v1.md
- docs/adr/0083-profiler-v1.md
- docs/adr/0084-distributed-execution-visualiser-v1.md
- docs/adr/0085-replay-inspector-v1.md
- docs/adr/0086-determinism-visualiser-v1.md
- docs/adr/0087-lineage-debugger-v1.md
- docs/audit/release-v1.0-path-b-sidas.md

---

## ⭐ **B3.M5.FIX — Trace Viewer Implementation Alignment (Implementation Fix-Forward)**
**Lane:** B3 — Runtime Tooling
**Intent:** Resolve B3.M5 design-compliance drift by fully aligning Trace Viewer CLI, required-field handling, and ordering semantics to B3.M1.
**Scope:**
- implement `chorais trace` subcommands: `timeline`, `stream`, `inspect`, `filter`
- enforce required trace event fields and deterministic missing-field errors
- enforce canonical timeline ordering: timestamp, domain rank, index
- update trace golden/dark tests, user guide, ADR-0082, and SIDAS-B addendum

**Governance:**
- Must not weaken or modify B3.M1 design requirements
- Must remain deterministic and contract-consumptive
- Must not mutate scena/evaluator/provider/runtime-loop semantics
- Must pass SIDAS-B

**Artifacts:**
- chorais/cli/main.py
- chorais/observability/_core.py
- chorais/observability/trace_viewer_v1.py
- tests/unit/observability/test_trace_viewer_v1_golden.py
- tests/unit/observability/test_trace_viewer_v1_dark.py
- docs/user/observability-tools-guide.md
- docs/adr/0082-trace-viewer-v1.md
- docs/audit/release-v1.0-path-b-sidas.md
- docs/design/tranches/release-v1.0-path-b-overview.md
- conversation_history/2026-05-31-b3-m5-fix-trace-viewer-implementation-alignment.md

---

## ⭐ **B3.M5.FIX2 — Trace Viewer Envelope Contract Completion (Implementation Fix-Forward)**
**Lane:** B3 — Runtime Tooling
**Intent:** Complete remaining B3.M1 Trace Viewer contract requirements by adding direct-form CLI support and envelope-level required-field enforcement.
**Scope:**
- support direct-form CLI invocation: `chorais trace <trace-envelope>`
- preserve and validate trace subcommands: `timeline`, `stream`, `inspect`, `filter`
- enforce required envelope-level fields and deterministic error envelopes
- preserve canonical ordering: timestamp asc, domain rank, index asc
- synchronize tests, user guide, ADR-0082, SIDAS-B, and overview artifacts

**Governance:**
- Must not weaken or reinterpret B3.M1 design requirements
- Must remain deterministic and contract-consumptive
- Must not mutate scena/evaluator/provider/runtime-loop semantics
- Must pass SIDAS-B

**Artifacts:**
- chorais/cli/main.py
- chorais/observability/_core.py
- chorais/observability/trace_viewer_v1.py
- tests/unit/observability/test_trace_viewer_v1_golden.py
- tests/unit/observability/test_trace_viewer_v1_dark.py
- docs/user/observability-tools-guide.md
- docs/adr/0082-trace-viewer-v1.md
- docs/audit/release-v1.0-path-b-sidas.md
- docs/design/tranches/release-v1.0-path-b-overview.md
- conversation_history/2026-05-31-b3-m5-fix2-trace-viewer-envelope-contract-completion.md

---

## ⭐ **B2.3 — EffectiveIR v2 (Design)**
**Lane:** B2 — Compiler & Language
**Intent:** Define EffectiveIR v2 semantics and invariants.
**Scope:**
- EffectiveIR node families
- EffectiveIR metadata
- EffectiveIR determinism
- EffectiveIR distributed semantics
- IR → EffectiveIR projection contract

**Governance:**
- Must comply with IR → EffectiveIR contract
- Must pass SIDAS‑B

**Artifacts:**
- docs/design/tranches/release-v1.0-path-b-b2.3-effective-ir-v2-design.md
- docs/design/diagrams/release-v1.0-path-b-b2.3-effective-ir-v2.mmd
- docs/adr/0078-effective-ir-v2.md

---

## ⭐ **B2.4 — Compiler Pipeline v2 (Implementation)**
**Lane:** B2 — Compiler & Language
**Intent:** Implement deterministic compiler pipeline v2 from Scena -> IR -> EffectiveIR -> semantic scena and handoff envelopes.
**Scope:**
- deterministic lowering engine
- deterministic projection engine
- deterministic semantic projection engine
- deterministic metadata/distributed/error propagation
- evaluator-runtime handoff envelope construction

**Governance:**
- Must comply with B2.1/B2.2/B2.3 semantic contracts
- Must pass SIDAS‑B

**Artifacts:**
- docs/design/tranches/release-v1.0-path-b-b2.4-compiler-pipeline-v2-implementation.md
- docs/adr/0078-effective-ir-v2.md
- tests/unit/test_compiler_pipeline_v2_b24.py

---

# **4. Tranche Structure & Requirements**

Every Path B tranche must include:

- tranche design document  
- ADR  
- diagrams  
- semantic rules  
- invariants  
- SIDAS‑B audit expansion  
- semantic tests  
- determinism tests  
- replay/debug tests  
- error propagation tests  
- persona enforcement tests  
- routing tests  

This mirrors Path A’s structure but with **semantic authority**.

---

# **5. Governance Boundaries**

Path B must not modify:

- Path A ecosystem surfaces  
- Path A publishing surfaces  
- Path A docs‑site automation  
- Path A governance surfaces  
- Path A audit surfaces  
- runtime‑contract‑suite (documentation only)  

Path B must not introduce:

- Pinecone  
- pg_vector  
- Qdrant  
- SQL backends  
- document loaders  
- cloud connectors  
- ensemble tools  

These belong to **Path C**.

---

# **6. Activation Rules**

Path B activates only when:

- Path A is locked  
- Path B Governance Charter is approved  
- Path B Persona is defined  
- SIDAS‑B is created  
- This tranche overview is in place  
- Path B architecture diagram is created  

---

# **7. Deactivation Rules**

Path B deactivates when:

- runtime/compiler semantics reach v1.0 stability  
- Path C is activated  

---
