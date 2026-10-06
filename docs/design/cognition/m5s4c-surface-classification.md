# M.5.4.C — Surface Classification Matrix (Workstream C1)

| Field | Value |
| --- | --- |
| Authority | fig (figurativelycthulhu, tech lead) |
| Executor | Zed (GC) |
| Date | 2026-10-02 |
| Tranche | HITL-3 / Batch M — M.5.4.C (analysis only) |
| Evidence | `tests/results/HITL-3/Batch-M/m5s4c-evidence.json` (`c1_surface_inventory`, `c3_token_cost`, `c4_behavioural_value`) |

## 1. Method and Definitions

Every materialised surface family was catalogued from the 160 accepted A-2
prompts (31 families; all present for 16/16 personas; 460 distinct leaf
paths). Classification bands per the directive:

| Band | Definition used here |
|---|---|
| **Essential** | Demonstrated engine consumption **and/or** demonstrated behavioural value (lexicalisation, conformance influence); removal would measurably degrade persona identity or break runtime execution. |
| **Desirable** | Shapes behaviour with credible but weaker evidence; retain by default, monitor. |
| **Optional** | Prompt-included with low demonstrated value today; candidate for exclusion from execution-optimised materialisation; some are promotion or deferral candidates. |
| **Logistical** | Infrastructure/operational plumbing with no demonstrated behavioural value. |

Evidence levels: **Strong** = code-verified engine consumer + corpus behavioural
evidence. **Moderate** = corpus behavioural evidence only. **Weak** = lexical or
structural evidence only. **None-observed** = no behavioural evidence in either
tier; classification rests on cost/role, not on effect.

Sub-surface note: `weights.dynamic_rules` is classified separately from its
parent family because the engine consumes `weights.base` but **not**
`dynamic_rules` (verified — sole reference is a comment at
`cognition/registry/chord_adapter.py:57`).

## 2. Classification Matrix

| # | Surface | Mean chars | Class | Rationale (evidence) | Level |
|---|---|---:|---|---|---|
| 1 | `cognition.description` | 124.2 | **Essential** | Core persona identity; prose lexicalises 0.969; cheap | Moderate (prose caveat: prose-in/prose-out symmetry) |
| 2 | `cognition.temperament` | 126.4 | **Desirable** | Trait vocabulary weakly lexicalised (id 0.013 / concept 0.237); shapes style; cheap | Weak |
| 3 | `cognition.weights` (base + framing keys) | ~200.7 of 504.8 | **Essential** | Engine-consumed (`_compose_weights`); concept lexicalisation 1.000; effective weights drive realised state | Strong |
| 4 | `weights.dynamic_rules` | ~304.1 of 504.8 | **Optional** | NOT engine-consumed (verified); projected values inert; costs ≈3.3% of every prompt (≈86 est. tokens) for zero demonstrated effect; promotion or de-projection candidate (DP-C5) | Strong (for absence of consumption) |
| 5 | `cognition.weighting_preferences` | 141.1 | **Optional** | Zero identifier lexicalisation; concept rate inflated by generic words (`confidence`, `context`); no engine consumer | Weak |
| 6 | `cognition.cognitive_priorities` | 98.8 | **Essential** | Concept lexicalisation 0.944; signature-bearing; cheap | Moderate |
| 7 | `cognition.signature_hierarchy` | 99.7 | **Desirable** | Concept 0.950; partially redundant with priorities; cheap | Moderate |
| 8 | `cognition.behaviour_modes` | 518.2 | **Essential** | Engine-executed (pre/post reasoning, `orchestrator.py`); id lexicalisation 0.931; largest cognition surface; feeds output requirements | Strong |
| 9 | `cognition.epistemic_operations` | 266.7 | **Essential** | Operation vocabulary concept-lexicalises 0.912; declared-only but demonstrably reaches outputs | Moderate |
| 10 | `cognition.memory` | 160.5 | **Essential** | Engine-executed (`allocate_persona_scope`); snapshot carriage; concept 0.881 | Strong |
| 11 | `cognition.reasoning_modality` | 14.6 | **Desirable** | Strong differentiator for negligible cost; id 0.306 / concept 0.500 | Moderate |
| 12 | `cognition.composability` | 86.1 | **Desirable** | id 0.575; no engine consumer; small | Weak |
| 13 | `cognition.aggregation_modes` | 90.4 | **Optional** | Zero engine consumers; consensus-adjacent and §16.25.2-deferred; id 0.092 | Weak |
| 14 | `cognition.consensus_behaviour` | 255.9 | **Optional** | Zero engine consumers; §16.25.2-deferred; costs 2.79% of prompt with near-zero value | Moderate (for absence of value) |
| 15 | `cognition.authority_model` | 71.1 | **Optional** | Zero engine consumers; id 0.007 / concept 0.013 — weakest behavioural evidence in corpus; §16.25.2-adjacent | None-observed |
| 16 | `cognition.inheritance_rules` | 148.9 | **Optional** | Build-time only (`import_graph.py:180`); zero runtime consumers; id 0.000 | Strong (for absence of consumption) |
| 17 | `cognition.interaction_rights` | 177.9 | **Optional** | Zero engine consumers; governance/arbiter-adjacent (deferred); concept 0.600, id 0.019 | Weak |
| 18 | `cognition.governance_boundaries` | 157.8 | **Desirable** | Zero engine consumers today; carries safety-adjacent declarations (`can_override_*`); concept 0.275. Retained on safety grounds, not behavioural evidence | Weak |
| 19 | `cognition.transformation_rules` | 144.4 | **Desirable** *(R-C2 amended from Optional)* | Zero engine consumers; concept 0.688, id 0.106. R-C2: absence of a runtime consumer is not evidence of absence of model influence — transformation surfaces describe permitted reasoning operations (reframe, invert, stress-test) and remain plausible behavioural contributors; future validation may revise | Weak |
| 20 | `cognition.hooks` | 165.7 | **Essential** | Engine-executed (`HookRuntime`); identifiers never lexicalise (0.006) but concept vocabulary does (0.800) — engine-owned surfaces do not need model lexicalisation | Strong |
| 21 | `cognition.quantitative_capabilities` | 160.1 | **Optional** | Zero engine consumers; id 0.000 / concept 0.269 | None-observed |
| 22 | `cognition.signals` | 82.7 | **Optional** | Zero engine consumers; id 0.019 / concept 0.738 (emitted-signal names never appear) | Weak |
| 23 | `config.io_schema` | 525.6 | **Essential** | The conformance driver: 88.7% field presence (F-B-4); highest-cost family; duplicated partly by `metadata_requirements` (F-8) | Strong |
| 24 | `config.io_multiplicity` | 126.4 | **Logistical** | Zero lexicalisation in both tiers; duplicated by `io_contract.declared_multiplicity` (F-8) | None-observed |
| 25 | `config.metadata_requirements` | 165.0 | **Essential** | id 0.662; metadata carriage demonstrated (`confidence`, `dissent`); dedup candidate vs io_contract metadata (F-8) | Strong |
| 26 | `config.required_output_fields` | 49.0 | **Desirable** | id 0.487; overlaps io_schema outputs; trivial cost | Moderate |
| 27 | `realised.behaviour_state` | 221.1 | **Essential** | Engine-computed realised state; carries active modes; concept 0.581 (cost includes the engine-provided `intent` field, which overlaps USER carriage) | Strong |
| 28 | `realised.effective_weights` | 160.7 | **Essential** | Engine-computed; weight-key hits in outputs 0.4–4.2/response; `mentions_weights` up to 0.9 (ethicist) | Strong |
| 29 | `realised.memory_snapshot` | 147.9 | **Desirable** | Engine-computed; concept 0.881; id 0.144 | Moderate |
| 30 | `io_contract.input_fields` | 89.4 | **Essential** | Input shaping; id 0.981 | Strong |
| 31 | `io_contract.output_fields` | 285.1 | **Essential** | THE output-conformance driver; id 0.981 | Strong |
| 32 | `io_contract.metadata_expectations` | 105.4 | **Essential** | id 0.662; conformance driver; dedup candidate vs config metadata (F-8) | Strong |

## 3. Band Totals

| Band | Surfaces | Combined mean chars (of 9,176.5-char prompt) |
|---|---|---:|
| Essential | 14 (incl. `weights.base` split) | ≈3,087 (33.6%) |
| Desirable | 8 *(R-C2: incl. `transformation_rules`)* | ≈826 (9.0%) |
| Optional | 9 (incl. `dynamic_rules`) *(R-C2 amended; pre-amendment 10 ≈1,577 / 17.2%)* | ≈1,433 (15.6%) |
| Logistical | 1 | ≈126 (1.4%) |

(Remainder of the prompt is framing keys, section preambles and prose not
attributed to a single family. `realised.*` and `io_contract.*` families are
distributed across the bands above.)

The Optional band alone (~1,433 chars ≈ 403 est. tokens after the R-C2
amendment) is the primary tier-design lever (see `m5s4c-tier-design.md`).

## 4. Caveats

- Classification is **evidence-backed but not causal**: for LLM-owned surfaces,
  lexicalisation is a proxy; absence of lexicalisation does not prove absence
  of influence (e.g. `temperament` may shape tone without trait names
  appearing).
- `consensus_behaviour` / `aggregation_modes` / `authority_model` /
  `interaction_rights` classifications are also constrained by the standing
  §16.25.2 deferral: their future value depends on a ruling that does not
  exist yet. Evidence says nothing about post-deferral value.
- `governance_boundaries` is retained as Desirable on **safety-declaration
  grounds** (CR-08 context), not on measured behavioural value.

## 5. Ratification Record (tech lead, 2026-10-02)

M.5.4.C ACCEPTED; rulings R-C1..R-C9 recorded in session log §27.6. This
document carries the R-C2 amendment: `transformation_rules` **Optional →
Desirable** (row 19 and band totals updated above; band totals recomputed —
Desirable 8 ≈ 826 chars / 9.0%, Optional 9 ≈ 1,433 chars / 15.6%). Rationale
per the ruling: absence of a runtime consumer demonstrates no engine
consumption but does not demonstrate no model influence. Tier-inclusion
matrices in `m5s4c-tier-design.md` are unaffected (inclusion is a D-4 design
question, not a classification question). No implementation action taken.

---

**Prepared By:** Zed (GC)
**For:** fig (figurativelycthulhu, tech lead)
**Scope:** HITL-3 Batch M — Grammar Unification & Cognition Engine Integration