# HITL-3 Session Log: Roadmap Update & Batch K Expansion

**Date:** 2026-09-18
**Role:** Governance Compiler (GC) - HITL-3 Mode
**Subject:** Correction of Batch K Definition and Roadmap Refinement

## 1. Correction to Batch K's Definition
Previously, Batch K was narrowly defined as "Cognition Persona Lowering." This definition was incomplete. The architectural authority has corrected this: Batch K is the **Full Persona Grammar Hardening + Persona Lowering Tranche**. It encompasses the unification of all persona models (execution and cognition), native grammar support for inheritance, visibility scoping, imports, and registry binding.

## 2. Expansion of Batch K
Batch K is now expanded to include:
*   **Grammar Unification:** Unifying Execution Personas (assembly-local) and Cognition Personas (registry-level) under a single grammar model.
*   **Native Inheritance:** Adding `persona ChildPersona@1.0 extends ParentPersona@1.0 { ... }` natively to the EBNF grammar.
*   **Visibility & Imports:** Adding `public`/`private` modifiers and `import persona Analyst@1.0` syntax.
*   **Composition:** Allowing composite agents (`uses cognition`, `uses config`).
*   **Capability Enforcement:** Adding `requires capability: "..."` syntax to stages.
*   **Override Semantics:** Explicit `override` blocks for persona metadata.
*   **Conflict Detection:** Comprehensive detection for metadata, capability, inheritance, and visibility conflicts.
*   **Lowering Pipeline:** Parsing, merging, validating schemas, producing `PersonaIR`, and integrating it into `EffectiveIR`.
*   **Round-Trip Determinism:** Raising back to `.chord` with perfect fidelity.

## 3. Rationale for Separation
Why separate Scena Grammar changes (Batch H.3) from Persona Grammar changes (Batch K)?
*   **Separation of Concerns:** Scena (Batch H) defines the *Orchestration and Execution Graph*. Persona (Batch K) defines the *Identity, Capability, and Epistemology* of the actor executing the graph.
*   **Risk Mitigation:** The Scena merge semantics (H.3) are highly complex due to deterministic ordering and graph validation. Mixing this with a massive refactor of Persona grammar and registry semantics would violate tranche boundaries and risk catastrophic regressions.
*   **Logical Progression:** We must finalize the execution graph (H.3), prove it works at runtime (Batch I), and prove it works concurrently (Batch J) *before* we harden the complex identity model (Batch K) that will utilize those concurrent execution graphs.

## 4. Updated Roadmap (Batches I → K)
*   **Batch I (Runtime Hydration):** Hydrates execution/cognition personas at runtime. Binds scena -> persona -> provider. No grammar changes.
*   **Batch J (Concurrency Semantics):** Introduces multi-persona execution, voting, weighted consensus. No grammar changes.
*   **Batch K (Persona Grammar Hardening):** The massive grammar and lowering refactor for unified Personas.

## 5. Architectural Implications
*   **Lowering:** Batch K will replace the temporary dictionary-based persona resolution built in H.1/H.2 with a robust AST-driven pipeline.
*   **Raising:** The AST changes in K require a complete update to the raising engine to ensure `EffectiveIR` can reconstruct `extends` and `imports` accurately.
*   **Runtime Hydration:** Batch I will hydrate using the current model, but must be designed flexibly so Batch K's unified `PersonaIR` can slot in without breaking the runtime execution engine.
*   **Registry Behavior:** The registry must support public/private scoping and composite dependency resolution for the first time.
