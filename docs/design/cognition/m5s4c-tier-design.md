# M.5.4.C — Materialisation Tier Design Assessment (Workstream C5)

| Field | Value |
| --- | --- |
| Authority | fig (figurativelycthulhu, tech lead) |
| Executor | Zed (GC) |
| Date | 2026-10-02 |
| Tranche | HITL-3 / Batch M — M.5.4.C (analysis only) |
| Evidence | `m5s4c-evidence.json`; companion classification/ownership/token docs |

## 1. Status: Design Only

This document designs a tiered materialisation approach. **No tier is
implemented**, no prompt or materialiser code changes, and no provider
execution occurs. Adoption is a decision for the DP package
(`m5s4c-decision-package.md`, DP-C3). All token figures are **estimates** at
the corpus-measured 0.2816 tokens/char (provider calibration covers whole
prompts only).

Baseline for deltas: the accepted A-2 Full materialisation — mean 9,176.5
chars ≈ 2,584.5 eval tokens.

## 2. Is Tiering Justified? (evidence answer)

Yes, conditionally — the evidence meets the bar for *considering* tiers:

1. **Cost is concentrated in weakly-evidenced surfaces.** The Optional band
   (9 surfaces incl. `dynamic_rules`, post-R-C2) costs ≈1,433 chars ≈ 403
   est. tokens ≈ 15.6% of every prompt while exhibiting the weakest
   behavioural and consumption evidence in the corpus
   (`m5s4c-surface-classification.md` §3; pre-amendment figures were 10
   surfaces ≈1,577 chars ≈ 444 est. tokens ≈ 17.2%).
2. **Truncation is output-budget-bound, not cognition-bound** (F-B-8): 60/160
   responses truncated at `max_tokens` 512; prompt:output ratio ≈ 5:1. If a
   future execution tranche wants better conformance without raising output
   budget, prompt-side reduction is one of the few levers that does not touch
   grammar or provider contracts.
3. **Counter-evidence recorded honestly:** the corpus provides **no
   ablation proof** that removing Optional surfaces preserves behaviour.
   Tier value is inferred from cost-plus-weak-evidence, not demonstrated.
   Any tier adoption should be validated by an M.5.4.B-style corpus run
   (future authorisation).

## 3. Tier Matrices

Inclusion per surface family. `dyn` = `weights.dynamic_rules` sub-surface.

| Surface | Full | Balanced | Lean | Compressed |
|---|:-:|:-:|:-:|:-:|
| `cognition.description` | ✔ | ✔ | ✔ | ✔ |
| `cognition.temperament` | ✔ | ✔ | ✔ | — |
| `cognition.weights` (base) | ✔ | ✔ | ✔ | ✔ |
| `weights.dynamic_rules` | ✔ | — | — | — |
| `cognition.weighting_preferences` | ✔ | — | — | — |
| `cognition.cognitive_priorities` | ✔ | ✔ | ✔ | ✔ |
| `cognition.signature_hierarchy` | ✔ | ✔ | — | — |
| `cognition.behaviour_modes` (declared, full) | ✔ | ✔ | ✔ | active-only |
| `cognition.epistemic_operations` | ✔ | ✔ | ✔ | — |
| `cognition.memory` (fields) | ✔ | ✔ | ✔ | ✔ (fields only) |
| `cognition.reasoning_modality` | ✔ | ✔ | ✔ | ✔ |
| `cognition.composability` | ✔ | ✔ | — | — |
| `cognition.aggregation_modes` | ✔ | — | — | — |
| `cognition.consensus_behaviour` | ✔ | — | — | — |
| `cognition.authority_model` | ✔ | — | — | — |
| `cognition.inheritance_rules` | ✔ | — | — | — |
| `cognition.interaction_rights` | ✔ | ✔ | — | — |
| `cognition.governance_boundaries` | ✔ | ✔ | ✔ | ✔ *(compressed equivalent — G-5)* |
| `cognition.transformation_rules` | ✔ | ✔ | — | — |
| `cognition.hooks` | ✔ | ✔ | ✔ | — (engine-executed) |
| `cognition.quantitative_capabilities` | ✔ | — | — | — |
| `cognition.signals` | ✔ | — | — | — |
| `config.io_schema` | ✔ | ✔ | ✔ | — (dedup → io_contract) |
| `config.io_multiplicity` | ✔ | — | — | — |
| `config.metadata_requirements` | ✔ | ✔ | ✔ | — (dedup) |
| `config.required_output_fields` | ✔ | ✔ | — | — |
| `realised.behaviour_state` | ✔ | ✔ | ✔ | ✔ |
| `realised.effective_weights` | ✔ | ✔ | ✔ | ✔ |
| `realised.memory_snapshot` | ✔ | ✔ | ✔ | — |
| `io_contract.input_fields` | ✔ | ✔ | ✔ | ✔ |
| `io_contract.output_fields` | ✔ | ✔ | ✔ | ✔ |
| `io_contract.metadata_expectations` | ✔ | ✔ | ✔ | ✔ |
| TASK CONTEXT + USER + scaffold | ✔ | ✔ | ✔ | ✔ |

## 4. Tier Rationale and Estimated Cost

| Tier | Excluded (vs Full) | Excluded chars | Est. tokens saved | Est. prompt size | Intended use |
|---|---|---:|---:|---:|---|
| **Full** (current A-2) | — | — | — | ≈2,585 tok | Audit / diagnostic materialisation; accepted baseline |
| **Balanced** | consensus_behaviour, aggregation_modes, authority_model, inheritance_rules, weighting_preferences, quantitative_capabilities, signals, io_multiplicity, `dynamic_rules` | ≈1,381 | ≈389 (15.0%) | ≈2,196 tok | Default execution materialisation: removes zero-consumer surfaces; keeps all Shared-Contract and safety-adjacent surfaces |
| **Lean** | Balanced − signature_hierarchy, composability, transformation_rules, interaction_rights, required_output_fields | +557 (≈1,938 cum.) | ≈546 (21.1%) | ≈2,039 tok | High-persona-count / budget-constrained execution; keeps all conformance-driving surfaces |
| **Compressed** | Lean − temperament, epistemic_operations, hooks (prompt carriage), memory_snapshot, declared behaviour_modes (active-only), full io_schema (dedup), full memory fields (fields only); **`governance_boundaries` RETAINED in compressed form (G-5)** | ≈1,811 (≈3,749 cum.) — *indicative: compressed-governance carriage form and final cost defined at D-4* | ≈1,056 (40.9%) — *indicative* | ≈1,529 tok — *indicative* | Constrained fallback for extreme context-pressure and smaller-context models; **not** the normal execution baseline (R-C3); governance-compressed, not governance-removed (G-5) |

Rationale highlights:

- **Balanced** removes exactly the surfaces with zero engine consumers AND
  weak/absent behavioural evidence, while explicitly retaining
  `governance_boundaries` (safety declaration; CR-08 context) and
  `interaction_rights` (governance-adjacent, concept-lexicalised 0.600).
  §16.25.2-deferred surfaces are excluded from execution tiers *without
  prejudice* — a future §16.25.2 ruling may restore them.
- **Lean** additionally removes redundancy (signature_hierarchy overlaps
  priorities; required_output_fields overlaps io_schema; composability and
  transformation_rules are weakly evidenced).
- **Compressed** keeps: identity (description), realised engine state, weight
  concepts, priorities, modality, active modes, memory field names, and the
  full IO CONTRACT (the demonstrated conformance driver). It drops prompt
  carriage of engine-executed hooks (engine does not need the model to know)
  and deduplicates io_schema/metadata to the single io_contract
  representation (addresses F-8 in tier form).

## 5. Validation Requirement for Any Future Adoption

Any tier adoption must be validated with the M.5.4.B methodology before it
replaces Full as an execution baseline:

- full corpus run through the delegated provider path,
- prompt byte-equality and determinism evidence per pair,
- conformance and differentiation comparison against the accepted B corpus,
- explicit check that persona differentiation (F-B-3) does not degrade.

These are future-tranche activities; nothing here authorises them.

## 6. Ratification Record (tech lead, 2026-10-02)

M.5.4.C ACCEPTED; rulings R-C1..R-C9 recorded in session log §27.6. Applied
to this document:

- **R-C3:** tier names ratified as Full / Balanced / Lean / **Compressed**;
  the previously proposed *Minimum* designation is retired. Compressed is a
  constrained execution strategy for extreme context-pressure scenarios and
  smaller-context models — a fallback materialisation strategy, **not** the
  normal execution baseline. All tier names above updated.
- **R-C4:** **Balanced** is ratified as the primary validation target. This
  is not a production-adoption or execution-default decision: if a future
  validation corpus is authorised, Balanced is the first optimisation target
  evaluated. The accepted Full materialisation remains the baseline until
  validation demonstrates otherwise.
- **R-C2 note:** §2 band figures updated for the `transformation_rules`
  Optional → Desirable amendment; the §3 inclusion matrices are unchanged
  (inclusion composition is an M.5.4.D design question; the amended
  Desirable classification may be revisited at tier-composition review).
- **G-5 amendment (2026-10-02):** governance carriage retained in ALL
  execution-eligible tiers — the Compressed matrix now carries
  `governance_boundaries` in compressed form (matrix cell and §4 cost row
  updated; figures indicative until D-4 defines the compressed-governance
  carriage). Rationale: compression reduces verbosity, not safeguards
  (CR-08 context).

No implementation action taken.

---

**Prepared By:** Zed (GC)
**For:** fig (figurativelycthulhu, tech lead)
**Scope:** HITL-3 Batch M — Grammar Unification & Cognition Engine Integration