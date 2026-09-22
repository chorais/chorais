# HITL-3 Future Tranche Roadmap (Batches I → K)

## Dependency Graph
```mermaid
graph TD
    H3[Batch H.3: Scena Merge Semantics] --> I[Batch I: Runtime Hydration]
    I --> J[Batch J: Concurrency Semantics]
    J --> K[Batch K: Persona Grammar Hardening]
    
    subgraph Execution & Graph
    H3
    end
    
    subgraph Engine & Runtime
    I
    J
    end
    
    subgraph Identity & Capabilities
    K
    end
```

## Batch I — Runtime Hydration & Execution Semantics
**Focus:** Execution of the lowered IR.
**Constraints:** NO grammar changes.

**Deliverables:**
1.  **Hydration Engine:** Hydrate execution personas and cognition personas at runtime.
2.  **Context Binding:** Bind `scena` → `persona` → `provider` execution contexts perfectly.
3.  **Boundary Integration:** Integrate persona capabilities, epistemic operations, and governance boundaries into the runtime validation gates.
4.  **Handoff:** Ensure the output of Batch H.3 (EffectiveIR) maps cleanly into the runtime execution engine.

## Batch J — Concurrency Semantics & Multi‑Persona Execution
**Focus:** Advanced parallel orchestration.
**Constraints:** NO grammar changes.

**Deliverables:**
1.  **Multi-Persona Scenas:** Introduce multi-persona scena execution capabilities.
2.  **Concurrency Models:** Implement parallel execution pipelines.
3.  **Consensus:** Add persona voting, weighted consensus, and persona clusters.
4.  **Routing:** Integrate persona routing and strict capability enforcement at runtime.

## Batch K — Persona Grammar Hardening & Lowering
**Focus:** Unification and hardening of the Persona DSL and AST.
**Constraints:** Massive grammar updates authorized. Replaces temporary H.1/H.2 persona logic.

**Deliverables:**
*   See `docs/design/tranches/batch-k-persona-grammar-spec.md` for full specification.
