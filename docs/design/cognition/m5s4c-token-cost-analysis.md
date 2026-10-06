# M.5.4.C — Token Cost Analysis (Workstream C3)

| Field | Value |
| --- | --- |
| Authority | fig (figurativelycthulhu, tech lead) |
| Executor | Zed (GC) |
| Date | 2026-10-02 |
| Tranche | HITL-3 / Batch M — M.5.4.C (analysis only) |
| Evidence | `tests/results/HITL-3/Batch-M/m5s4c-evidence.json` (`c3_token_cost`) |

## 1. Purpose and Limits

Understand — not reduce — where the prompt budget goes. Provider-measured
calibration is corpus-level only: `prompt_eval_count` covers the whole prompt,
so per-section and per-family token figures are **estimates** derived from a
single chars/token ratio (3.551 chars/token). The purpose is understanding,
per the directive; no token-reduction work is authorised.

## 2. Calibration (provider-measured)

| Metric | Value |
|---|---:|
| Total prompt chars (160 pairs) | 1,468,236 |
| Total provider prompt-eval tokens (160 pairs) | 413,524 |
| Mean prompt chars | 9,176.5 |
| Mean prompt_eval_count | 2,584.5 |
| **Corpus chars/token** | **3.551** |
| Estimated tokens/char | 0.2816 |

Per-persona spread (mean prompt-eval tokens): from 2,303.7 (`devils_advocate`,
8,088.6 chars) to 2,759.7 (`safety_officer`, 9,806.6 chars). Chars/token is
stable across personas (3.50–3.59) — the corpus is uniformly serialised JSON,
so a single ratio is defensible.

## 3. Section Shares (measured from prompt bytes)

| Section | Mean chars | Share |
|---|---:|---:|
| SCAFFOLD (`SYSTEM:` + instruction) | 140.0 | 1.53% |
| PERSONA SPECIFICATION | 6,557.7 | **71.46%** |
| REALISED EXECUTION STATE | 822.6 | 8.96% |
| IO CONTRACT | 1,253.8 | 13.66% |
| TASK CONTEXT | 203.2 | 2.21% |
| USER (question) | 106.2 | 1.16% |

Estimated tokens: SPECIFICATION ≈ 1,846; IO CONTRACT ≈ 353; REALISED ≈ 232;
TASK CONTEXT ≈ 57; USER ≈ 30; scaffold ≈ 40. (Estimates at 0.2816 tokens/char.)

## 4. Per-Family Cost (estimates)

Mean chars measured per pair over the 160 prompts (canonical-JSON
approximation for family subtrees; raw shares above are byte-measured).
`est_tokens` = chars × 0.2816.

| Rank | Family | Mean chars | % of prompt | Est. tokens |
|---:|---|---:|---:|---:|
| 1 | `config.io_schema` | 525.6 | 5.73% | 148.0 |
| 2 | `cognition.behaviour_modes` | 518.2 | 5.65% | 145.9 |
| 3 | `cognition.weights` | 504.8 | 5.50% | 142.2 |
| 4 | `io_contract.output_fields` | 285.1 | 3.11% | 80.3 |
| 5 | `cognition.epistemic_operations` | 266.7 | 2.91% | 75.1 |
| 6 | `cognition.consensus_behaviour` | 255.9 | 2.79% | 72.1 |
| 7 | `cognition.interaction_rights` | 177.9 | 1.94% | 50.1 |
| 8 | `realised.behaviour_state` | 221.1 | 2.41% | 62.3 |
| 9 | `cognition.hooks` | 165.7 | 1.81% | 46.7 |
| 10 | `config.metadata_requirements` | 165.0 | 1.80% | 46.5 |
| 11 | `realised.effective_weights` | 160.7 | 1.75% | 45.3 |
| 12 | `cognition.memory` | 160.5 | 1.75% | 45.2 |
| 13 | `cognition.quantitative_capabilities` | 160.1 | 1.75% | 45.1 |
| 14 | `cognition.governance_boundaries` | 157.8 | 1.72% | 44.4 |
| 15 | `cognition.inheritance_rules` | 148.9 | 1.62% | 41.9 |
| 16 | `realised.memory_snapshot` | 147.9 | 1.61% | 41.6 |
| 17 | `cognition.transformation_rules` | 144.4 | 1.57% | 40.7 |
| 18 | `cognition.weighting_preferences` | 141.1 | 1.54% | 39.7 |
| 19 | `cognition.temperament` | 126.4 | 1.38% | 35.6 |
| 20 | `config.io_multiplicity` | 126.4 | 1.38% | 35.6 |
| 21 | `cognition.description` | 124.2 | 1.35% | 35.0 |
| 22 | `io_contract.metadata_expectations` | 105.4 | 1.15% | 29.7 |
| 23 | `cognition.signature_hierarchy` | 99.7 | 1.09% | 28.1 |
| 24 | `cognition.cognitive_priorities` | 98.8 | 1.08% | 27.8 |
| 25 | `cognition.aggregation_modes` | 90.4 | 0.99% | 25.5 |
| 26 | `io_contract.input_fields` | 89.4 | 0.97% | 25.2 |
| 27 | `cognition.composability` | 86.1 | 0.94% | 24.3 |
| 28 | `cognition.signals` | 82.7 | 0.90% | 23.3 |
| 29 | `cognition.authority_model` | 71.1 | 0.78% | 20.0 |
| 30 | `config.required_output_fields` | 49.0 | 0.53% | 13.8 |
| 31 | `cognition.reasoning_modality` | 14.6 | 0.16% | 4.1 |

Note: `realised.behaviour_state` includes the engine-provided `intent` field
(the question text), which overlaps USER/TASK CONTEXT carriage — its cost is
slightly confounded with content measured elsewhere and is recorded as
measured, not adjusted.

(Family subtree canonicalisation omits one nesting level, so family chars sum
to ≈4,462 within the 6,557.7-byte SPECIFICATION section; both measures are
recorded and neither replaces the other.)

## 5. Findings (evidence only)

1. **Three families cost ≈17% of the prompt**: io_schema + behaviour_modes +
   weights ≈ 1,548.6 chars ≈ 436 est. tokens. All three are Essential-band
   (engine-consumed and/or conformance-driving) — the cost is currently
   justified, not flagged.
2. **`consensus_behaviour` is the largest poorly-evidenced consumer**: 72.1
   est. tokens (2.79%) per prompt with zero engine consumers and 0.113
   identifier lexicalisation.
3. **Declared-only consensus cluster combined cost**: consensus_behaviour +
   aggregation_modes + authority_model + interaction_rights ≈ 595 chars ≈ 167
   est. tokens ≈ 6.5% of every prompt, all with zero production consumers and
   §16.25.2-deferred semantics.
4. **Duplication cost (F-8)**: `config.metadata_requirements` +
   `io_contract.metadata_expectations` (46.5 + 29.7 est. tokens) and
   `config.io_multiplicity` + `io_contract.declared_multiplicity` (35.6 +
   part of declared_multiplicity) carry the same information twice in every
   prompt.
5. **Output budget asymmetry**: prompts average ≈2,585 eval tokens while the
   corpus ran with `max_tokens` 512 — 60/160 responses truncated (F-B-8).
   Prompt budget consumption vs behavioural benefit (CF-5) is therefore now a
   first-class analysis input; the prompt:output token ratio is ≈5:1.
6. **`weights.dynamic_rules` measured split** (refines the family figure):
   `base` ≈ 118.7 chars; `dynamic_rules` ≈ 304.1 chars (min 65, max 444) ≈
   85.6 est. tokens ≈ 3.3% of every prompt — the single largest
   zero-consumer cost in the specification section.

---

**Prepared By:** Zed (GC)
**For:** fig (figurativelycthulhu, tech lead)
**Scope:** HITL-3 Batch M — Grammar Unification & Cognition Engine Integration