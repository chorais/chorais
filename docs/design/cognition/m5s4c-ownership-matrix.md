# M.5.4.C — Ownership Matrix (Workstream C2)

| Field | Value |
| --- | --- |
| Authority | fig (figurativelycthulhu, tech lead) |
| Executor | Zed (GC) |
| Date | 2026-10-02 |
| Tranche | HITL-3 / Batch M — M.5.4.C (analysis only) |
| Evidence | `m5s4c-evidence.json`; code inspection (paths cited inline) |

## 1. Definitions (directive)

| Ownership | Definition used here |
|---|---|
| **LLM-Owned** | The surface must be interpreted by the model to achieve intended persona behaviour; the runtime does not execute it. |
| **Engine-Owned** | The surface is (or must be) executed deterministically by Chorais; prompt carriage is informational and should not rely on model interpretation. |
| **Shared Contract** | Both the model and the runtime must understand the surface: the model shapes behaviour/structure, the runtime validates, annotates or executes parts of it. |

Where a surface is declared but has **no consumer on either side** today, it is
labelled within LLM-Owned with an explicit **declared-only** qualifier rather
than silently claiming model consumption. Consensus/cluster-adjacent surfaces
carry the standing §16.25.2 deferral marker. **No ownership changes are
implemented by this tranche.**

## 2. Verified Consumption Evidence (code, 2026-10-02)

| Operation | Consumer | Location |
|---|---|---|
| Behaviour-mode execution (active/triggered modes, pre/post reasoning) | `BehaviourEngine` | `cognition/engine/orchestrator.py` (import L12; engine wiring L78–80) |
| Effective-weight composition | `WeightsEngine._compose_weights` — base weights + deterministic generic biases (`intent_bias`/`cluster_bias`/`risk_bias` +0.1) | `cognition/weights/engine.py` (~L120–147) |
| `weights.dynamic_rules` consumption | **NONE** — sole reference is a docstring comment stating no engine surface evaluates it | `cognition/registry/chord_adapter.py:57` |
| Memory persona scope/state | `MemoryManager.allocate_persona_scope` | `cognition/engine/orchestrator.py` L158; `cognition/memory/manager.py` |
| Hook execution (before/after reasoning) | `HookRuntime` | `cognition/hooks/runtime.py`; orchestrator wiring |
| io shape validation (loud contract validation) | io validator | `cognition/io/validator.py`; loud shape validation `cognition/engine/runtime.py` |
| `authority_model`, `aggregation_modes`, `consensus_behaviour`, `transformation_rules`, `interaction_rights`, `governance_boundaries`, `signals` | **NONE** — grammar/parser/validator surfaces only | grep of `cognition/**`: zero production matches |
| `inheritance_rules` (declared flags) | **NONE at runtime** — build-time import-graph dependency specs only | `chord/stdlib/import_graph.py:180`; grammar/validator `chord/ir/validator.py` |

## 3. Ownership Matrix

| Surface | Ownership | Qualifier / Evidence |
|---|---|---|
| `cognition.description` | **LLM-Owned** | Persona identity prose; no runtime consumer by design |
| `cognition.temperament` | **LLM-Owned** | Declared-only; weak lexical evidence (id 0.013 / concept 0.237) |
| `cognition.weights` — `base` | **Shared Contract** | Engine composes effective weights (`_compose_weights`); model benefits from seeing both declared and effective values; realised-state carriage is engine-computed |
| `cognition.weights` — `dynamic_rules` | **Declared-only (no owner today)** | Zero engine consumers (verified); values never evaluated; projection-only; §16.25.2-independent — engine promotion is a DP-C5 candidate |
| `cognition.weighting_preferences` | **LLM-Owned** (declared-only) | No engine consumer; behavioural evidence weak |
| `cognition.cognitive_priorities` | **LLM-Owned** | Strong concept lexicalisation (0.944) |
| `cognition.signature_hierarchy` | **LLM-Owned** | Concept 0.950; overlaps priorities |
| `cognition.behaviour_modes` | **Shared Contract** | Engine executes modes (active/triggered); declared triggers currently engine-inert (F-2) while modes materialise into prompts and output requirements; trigger promotion is a DP-C5 candidate |
| `cognition.epistemic_operations` | **LLM-Owned** | Declared-only; concept lexicalisation 0.912 |
| `cognition.memory` | **Shared Contract** | Engine allocates scope/snapshot; model produces field content |
| `cognition.reasoning_modality` | **LLM-Owned** | Tiny; strong differentiator |
| `cognition.composability` | **LLM-Owned** (declared-only) | No engine consumer |
| `cognition.aggregation_modes` | **Deferred (§16.25.2)** — currently declared-only | Zero consumers; consensus semantics not ruled |
| `cognition.consensus_behaviour` | **Deferred (§16.25.2)** — currently declared-only | Zero consumers; vote/veto/threshold semantics not ruled |
| `cognition.authority_model` | **Deferred (§16.25.2)** — currently declared-only | Zero consumers; weakest behavioural evidence in corpus (id 0.007 / concept 0.013) |
| `cognition.inheritance_rules` | **Engine-Owned (build-time only)** | Import-graph dependency specs at build time; declared boolean flags have **zero runtime consumers**; execution-time inheritance does not occur |
| `cognition.interaction_rights` | **LLM-Owned** (declared-only) | Governance/arbiter-adjacent; enforcement deferred (§16.25.2) |
| `cognition.governance_boundaries` | **LLM-Owned** (declared-only; safety-relevant) | No enforcement engine today; retained for CR-08 governance context |
| `cognition.transformation_rules` | **LLM-Owned** (declared-only) | No engine consumer |
| `cognition.hooks` | **Engine-Owned** | `HookRuntime` executes before/after reasoning; prompt carriage informational |
| `cognition.quantitative_capabilities` | **LLM-Owned** (declared-only) | No engine consumer; weak evidence |
| `cognition.signals` | **LLM-Owned** (declared-only) | Emitted signal names never lexicalise (id 0.019) |
| `config.io_schema` | **Shared Contract** | Model shapes responses to fields; runtime validates shape loudly (`runtime.py`) and annotates conformance (C-2, advisory) |
| `config.io_multiplicity` | **Logistical** — duplicated surface | Zero lexicalisation; duplicated by `io_contract.declared_multiplicity` (F-8) |
| `config.metadata_requirements` | **Shared Contract** | Runtime annotation expectations; **duplicate representation** of `io_contract.metadata_expectations` (F-8) — single-source candidate (DP-C5) |
| `config.required_output_fields` | **Shared Contract** | Overlaps io_schema output fields |
| `realised.behaviour_state` | **Engine-Owned** | Engine-computed state; prompt carriage is realisation evidence, not model instruction |
| `realised.effective_weights` | **Engine-Owned** | Engine-computed composition result |
| `realised.memory_snapshot` | **Engine-Owned** | Engine-computed scope snapshot |
| `io_contract.input_fields` | **Shared Contract** | Input shaping; runtime validation exists (F-5 divergence recorded in A-1) |
| `io_contract.output_fields` | **Shared Contract** | The conformance driver (88.7% field presence) |
| `io_contract.metadata_expectations` | **Shared Contract** | Conformance driver; duplicate representation (F-8) |

## 4. Observations (evidence only, no recommendations executed)

1. **Engine-owned surfaces are a minority.** Exactly five operations execute
   deterministically today: behaviour-mode evaluation, base-weight
   composition, memory scoping, hook execution, io shape validation. All other
   declared surfaces are model-facing prose.
2. **The largest declared-only surfaces are consensus-adjacent.**
   `consensus_behaviour` (255.9 chars) + `aggregation_modes` (90.4) +
   `authority_model` (71.1) ≈ 417 chars ≈ 2.9% of every prompt, with zero
   consumers and near-zero lexical evidence — but their future ownership is a
   §16.25.2 question, deliberately out of scope here.
3. **`weights.dynamic_rules` is the clearest ownership gap**: declared per
   persona, projected into every prompt, never evaluated. Either the engine
   should consume it (promotion candidate) or materialisation should stop
   projecting rule values as if effective (tier-design lever).
4. **F-8 duplication is an ownership-adjacent defect**: the same metadata
   expectations and multiplicity are materialised in two disagreeing
   representations (`config.*` vs `io_contract.*`), both carried in every
   prompt.

---

**Prepared By:** Zed (GC)
**For:** fig (figurativelycthulhu, tech lead)
**Scope:** HITL-3 Batch M — Grammar Unification & Cognition Engine Integration