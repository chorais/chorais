# M.5.4.C — Behavioural Value Analysis (Workstream C4)

| Field | Value |
| --- | --- |
| Authority | fig (figurativelycthulhu, tech lead) |
| Executor | Zed (GC) |
| Date | 2026-10-02 |
| Tranche | HITL-3 / Batch M — M.5.4.C (analysis only) |
| Evidence | `tests/results/HITL-3/Batch-M/m5s4c-evidence.json` (`c4_behavioural_value`) |

## 1. Method and Its Limits

Two lexicalisation tiers over the 160 accepted B responses:

- **Identifier tier** — whole snake_case tokens from the surface (strict).
- **Concept tier** — subtokens split from snake_case keys/values with a
  documented stoplist (lenient).

**Standing caveat (binding for every reading below):** lexical absence is NOT
proof of no influence. LLM-owned surfaces can shape behaviour without their
vocabulary appearing in the output. The strongest evidence of overall
specification effect remains accepted F-B-3 (persona differentiation without
collisions). Where a family's concept rate depends on generic words
(`confidence`, `context`), that is flagged inline as inflated.

## 2. Family Lexicalisation (both tiers)

| Family | Identifier rate | Concept rate | Reading |
|---|---:|---:|---|
| `config.io_schema` | 0.981 | 1.000 | Output/input vocabulary near-universally surfaces |
| `io_contract.input_fields` | 0.981 | 0.981 | Same |
| `io_contract.output_fields` | 0.981 | 1.000 | The conformance driver lexicalises |
| `cognition.description` | 0.969 | 0.969 | Prose-in/prose-out symmetry — weak evidence (inflated) |
| `cognition.behaviour_modes` | 0.931 | 1.000 | Mode vocabulary strongly surfaces |
| `config.metadata_requirements` | 0.662 | 0.994 | Metadata carriage demonstrated |
| `io_contract.metadata_expectations` | 0.662 | 0.994 | Duplicate representation, same story |
| `cognition.composability` | 0.575 | 0.662 | Moderate |
| `cognition.weights` | 0.562 | 1.000 | Weight concepts universally surface; identifiers less often |
| `config.required_output_fields` | 0.487 | 0.494 | Moderate |
| `cognition.cognitive_priorities` | 0.350 | 0.944 | Concepts surface, identifiers rarely |
| `cognition.signature_hierarchy` | 0.350 | 0.950 | Same pattern |
| `realised.effective_weights` | 0.350 | 1.000 | Engine-computed values visibly steer vocabulary |
| `cognition.reasoning_modality` | 0.306 | 0.500 | Moderate |
| `cognition.memory` | 0.200 | 0.881 | Field names rarely, concepts often |
| `realised.memory_snapshot` | 0.144 | 0.881 | Same |
| `cognition.epistemic_operations` | 0.131 | 0.912 | Operation verbs surface as concepts |
| `cognition.consensus_behaviour` | 0.113 | 0.706 | Concepts partially; identifiers rarely (deferred surface) |
| `cognition.transformation_rules` | 0.106 | 0.688 | Same pattern |
| `cognition.aggregation_modes` | 0.092 (elig 120) | 0.167 | Weak (eligible only where markers exist) |
| `cognition.interaction_rights` | 0.019 | 0.600 | Rights vocabulary as concepts only |
| `cognition.signals` | 0.019 | 0.738 | Emitted signal names never appear |
| `realised.behaviour_state` | 0.019 | 0.581 | Mode ids never lexicalise (see §4) |
| `cognition.temperament` | 0.013 | 0.237 | Weak in both tiers |
| `cognition.authority_model` | 0.007 (elig 150) | 0.013 | **Weakest in corpus** |
| `cognition.hooks` | 0.006 | 0.800 | Engine-owned — does not need lexicalisation |
| `cognition.governance_boundaries` | 0.000 | 0.275 | Declared-only |
| `cognition.inheritance_rules` | 0.000 | 0.306 | Declared-only (build-time) |
| `cognition.quantitative_capabilities` | 0.000 | 0.269 | Declared-only |
| `cognition.weighting_preferences` | 0.000 | 0.925 | **Inflated** by generic words (`confidence`, `context`) — weak evidence |
| `config.io_multiplicity` | 0.000 | 0.000 | Zero in both tiers |

## 3. Conformance Channels and Truncation (reconfirms F-B-8)

Extraction channels across 530 observations: `separator` 457 (100% present),
`json` 13 (100% present), `mention` 16 (all partial), none 44 (absent).

| done_reason | present | partial | absent |
|---|---:|---:|---:|
| `length` (60 responses) | 159 | 13 | **32** |
| `stop` (100 responses) | 311 | 3 | 12 |

Absent fields concentrate overwhelmingly in truncated responses — the accepted
F-B-8 finding is reproduced exactly from the accepted corpus. Observed
schema-conformance must not be read as pure cognition failure.

## 4. Realised-State Carriage (engine state → output vocabulary)

Per-persona aggregates (prompt state from the prompt's REALISED section;
response hits from the accepted `realised-state-m54b.json` rows, which are
**response-derived lexical hits**, not prompt state):

| Persona | Active modes (prompt) | Triggered (prompt) | Mode-token hits (response) | Weight-key hits (response) | Mentions weights |
|---|---:|---:|---:|---:|---:|
| ethicist | 1.0 | 0.0 | 0.1 | **4.2** | 0.9 |
| optimiser | 1.0 | 0.0 | 0.0 | 2.0 | 0.5 |
| historian | 1.0 | 0.0 | 0.0 | 1.1 | 0.6 |
| safety_officer | 1.0 | 0.0 | 0.0 | 1.1 | 0.3 |
| adversarial_critic | 1.0 | 0.0 | 0.0 | 0.8 | 0.4 |
| creative | 1.0 | 0.0 | 0.0 | 0.4 | 0.2 |

Findings:

- **`prompt_triggered_modes_mean` = 0.0 for all 16 personas** — direct corpus
  confirmation of accepted F-2 (trigger matching effectively inert). The
  behaviour engine runs (engine-executed) but evaluates nothing as triggered
  on this corpus.
- **Mode identifiers never reach outputs** (0.0–0.1 hits): the model does not
  echo `active_modes`; mode *concepts* do surface (concept tier 0.581).
- **Effective-weight vocabulary reaches outputs at persona-dependent rates**
  (0.4–4.2 weight-key hits per response; ethicist mentions weights in 90% of
  responses) — realised-state surfaces demonstrably steer output vocabulary,
  supporting CF-3's qualification that realised-state surfaces are less
  influential than output-contract surfaces but not absent.

## 5. Spec-Similarity → Response-Similarity (Spearman)

For each question, all 120 persona pairs: spec Jaccard over leaf
`path=value` fingerprints (question-invariant, mean 0.2614) vs response
Jaccard over stopword-filtered token sets. Manual Spearman (average ranks).

| Q | ρ | Mean response Jaccard | Highest-response-similarity pair |
|---|---:|---:|---|
| Q1 | 0.174 | 0.163 | linguist ~ researcher (0.276) |
| Q2 | 0.471 | 0.148 | researcher ~ safety_officer (0.269) |
| Q3 | **0.590** | 0.155 | librarian ~ researcher (0.290) |
| Q4 | 0.413 | 0.140 | adversarial_critic ~ critic (0.266) |
| Q5 | 0.269 | 0.127 | linguist ~ optimiser (0.289) |
| Q6 | 0.574 | 0.187 | researcher ~ safety_officer (0.328) |
| Q7 | 0.475 | 0.147 | linguist ~ researcher (0.252) |
| Q8 | 0.562 | 0.144 | analyst ~ critic (0.235) |
| Q9 | 0.502 | 0.181 | optimiser ~ strategist (0.321) |
| Q10 | 0.340 | 0.171 | linguist ~ researcher (0.279) |
| **Overall** | **0.413** (1,200 pairs) | 0.127–0.187 | — |

Reading (evidence, labelled as such):

- ρ is positive on all 10 questions: **spec similarity predicts response
  similarity** — persona value content, not structure, carries
  differentiation.
- Response similarity stays low everywhere (mean ≤ 0.19, max 0.33): consistent
  with accepted F-B-3 — no collisions; the previously identified weak cluster
  (`linguist`/`librarian`/`researcher`) remains the most similar group in
  these pairs.
- Highest ρ on evaluative questions (Q3, Q6, Q8); lowest on Q1/Q5 — evidence
  only; no causal claim.

## 6. What This Workstream Cannot Say

- Which single surface *caused* which behaviour (no ablation corpus exists;
  generating one would require provider execution — not authorised).
- Whether `temperament` or `weighting_preferences` influence style without
  lexicalising (unfalsifiable with this evidence; recorded as insufficient).
- Post-§16.25.2 value of consensus-adjacent surfaces (deferral stands).

---

**Prepared By:** Zed (GC)
**For:** fig (figurativelycthulhu, tech lead)
**Scope:** HITL-3 Batch M — Grammar Unification & Cognition Engine Integration