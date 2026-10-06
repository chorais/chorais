# M.5.4.C Analysis Report — Materialisation Optimisation and Ownership Analysis

| Field | Value |
| --- | --- |
| Authority | fig (figurativelycthulhu, tech lead) |
| Executor | Zed (GC) |
| Date | 2026-10-02 |
| Tranche | HITL-3 / Batch M — M.5 (Cognition Activation), stage M.5.4.C (Materialisation Optimisation and Ownership Analysis) |
| Status | COMPLETE — PAUSED FOR TECH-LEAD REVIEW |
| Mode | Analysis-only. No code, prompt, grammar, persona, io_schema or runtime mutations. No provider execution. No new corpus generation. |

> **Path convention.** All paths are repository-relative. Authorisation basis: the
> M.5.4.C Materialisation Optimisation and Ownership Analysis Directive
> (HITL-3 / Batch M, 2026-10-02) with workstreams C1–C8, acceptance criteria
> AC-C-1..AC-C-10, and the special instruction ("where evidence is insufficient,
> say evidence is insufficient"). Standing inputs treated as accepted evidence,
> not re-litigated: M.5.4.A findings F-1..F-9, M.5.4.A-1 findings, M.5.4.A-2
> acceptance, M.5.4.B findings F-B-1..F-B-8 and CF-1..CF-6, ADR-0092, ADR-0093
> (EBA-P) incl. the ratified registry amendment, R-2, D-7, D-8.

---

## 1. Purpose and Question

M.5.4.C is an analysis tranche. It does not decide how changes are implemented
(that is M.5.4.D); it determines **what should change**, using the accepted
A-2 prompt corpus (`tests/results/HITL-3/Batch-M/materialisations-a2/`, 160
prompts) and the accepted B execution corpus
(`tests/results/HITL-3/Batch-M/materialisations-M-5-4-B/`, 160 provider
responses) as its evidence base.

Primary question (directive):

> What is the optimal allocation of cognition, contract and operational
> information between Materialisation, Engine Runtime, Host Runtime, and
> Post-Provider Processing — without changing Chord grammar?

## 2. Inputs and Method (read-only)

| Input | Role |
|---|---|
| `tests/results/HITL-3/Batch-M/materialisations-a2/` | Accepted A-2 prompts (160). Parsed into sections; spec sections verified question-invariant (16/16 personas). |
| `tests/results/HITL-3/Batch-M/materialisations-M-5-4-B/corpus-m54b.jsonl` | Provider responses, `prompt_eval_count`, `done_reason`, latency, token counts. |
| `…/conformance-m54b.json` | 530 per-field conformance observations with `via` extraction channel. |
| `…/differentiation-m54b.json` | Accepted F-B-3 distinctiveness/pair-similarity evidence (reused, not recomputed). |
| `…/realised-state-m54b.json` | Response-derived lexical hit rows (mode/weight tokens found in outputs). |
| `tests/results/HITL-3/Batch-M/matrix-a2.json` | Accepted A-2 matrix; `output_fields_declared` cross-checked 160/160. |

Evidence was produced by one read-only script:

- `tests/results/HITL-3/Batch-M/m5s4c-analysis.py` — single `analyse` mode,
  stdlib-only, transcript at `…/m5s4c-analysis.txt`, machine evidence at
  `…/m5s4c-evidence.json`. It never reads provider environment variables,
  never captures prompts, never executes providers.

Corpus integrity before analysis: 160/160 prompts read; 160/160 user sections
equal the recorded question; 160/160 prompt io output fields equal matrix-a2
declared fields; 16/16 persona spec sections byte-invariant across questions.

Method notes recorded in the evidence file itself:

- Family sizes use canonical `json.dumps(subtree, sort_keys=True)` lengths —
  a documented approximation; raw section shares are measured separately from
  prompt bytes (C3).
- Token calibration is provider-measured at corpus level
  (`prompt_eval_count` ÷ prompt chars = **3.551 chars/token**). Per-family
  token figures are estimates only.
- Lexical representation is reported in two tiers: **identifier tier**
  (whole snake_case tokens) and **concept tier** (subtoken split with a
  documented stoplist). Both are evidence; neither is proof.

## 3. Corpus Shape (the single most important structural fact)

The prompt is dominated by the PERSONA SPECIFICATION section:

| Section | Mean chars | Share of prompt |
|---|---:|---:|
| SCAFFOLD (`SYSTEM:`) | 140.0 | 1.53% |
| PERSONA SPECIFICATION | 6,557.7 | **71.46%** |
| REALISED EXECUTION STATE | 822.6 | 8.96% |
| IO CONTRACT | 1,253.8 | 13.66% |
| TASK CONTEXT | 203.2 | 2.21% |
| USER (question) | 106.2 | 1.16% |

Mean prompt: 9,176.5 chars ≈ 2,584.5 provider-evaluated tokens. All 16
personas declare the **same 21 cognition keys + 4 config keys** (uniform
grammar); 460 distinct leaf paths exist across the corpus. Differentiation is
therefore carried entirely by **values**, not structure — and the 88.7%
observed output-field conformance (F-B-4) is attributable to the
io-contract surfaces, not to structural variety.

## 4. Workstream Results (summaries; detail in companion docs)

### C1 — Semantic surface classification
All 31 materialised families are present for 16/16 personas. Largest
surfaces: `config.io_schema` (525.6 chars), `cognition.behaviour_modes`
(518.2), `cognition.weights` (504.8); smallest: `cognition.reasoning_modality`
(14.6). Classification with per-surface rationale:
**`m5s4c-surface-classification.md`**.

### C2 — Ownership analysis
Verified engine consumers exist for: behaviour modes (executed pre/post
reasoning, `cognition/engine/orchestrator.py`), base-weight composition
(`cognition/weights/engine.py` `_compose_weights`), memory scope
(`allocate_persona_scope`), hooks (`cognition/hooks/runtime.py`), io shape
validation (`cognition/io/validator.py`). Verified **zero production
consumers** for: `authority_model`, `aggregation_modes`,
`consensus_behaviour`, `inheritance_rules` (build-time only:
`chord/stdlib/import_graph.py:180`), `transformation_rules`,
`interaction_rights`, `governance_boundaries`, `signals`, and
`weights.dynamic_rules` (sole reference is a comment at
`cognition/registry/chord_adapter.py:57` stating no engine surface evaluates
it). **`m5s4c-ownership-matrix.md`**.

### C3 — Token cost
Top family consumers: io_schema 5.73%, behaviour_modes 5.65%, weights 5.50%
of the mean prompt (≈436 est. tokens combined); `consensus_behaviour` alone
costs 2.79% (≈72 est. tokens) with near-zero demonstrated value. **`m5s4c-token-cost-analysis.md`**.

### C4 — Behavioural value
Identifier-tier lexicalisation is high for io/output-field surfaces (0.981),
behaviour modes (0.931) and description (0.969); near-zero for
`authority_model` (0.007), `hooks` (0.006), `governance_boundaries`/
`inheritance_rules`/`quantitative_capabilities` (0.000). Concept-tier
evidence shows LLM-owned vocabularies (weights 1.000, epistemic operations
0.912, hooks 0.800, cognitive priorities 0.944) do reach outputs even when
their identifiers do not — lexical absence is **not** proof of no influence.
Per-question Spearman ρ between spec-similarity and response-similarity is
positive on all 10 questions (0.174–0.590, overall 0.413 over 1,200 pairs):
more similar specs produce more similar outputs, while response similarity
stays low (mean 0.13–0.19) — consistent with accepted F-B-3 (no collisions).
Truncation cross-tab reconfirms F-B-8: absent fields concentrate in
`done_reason=length` (32/44). **`m5s4c-behavioural-value.md`**.

### C5 — Materialisation tier design
Four tiers (Full / Balanced / Lean / Compressed — *Minimum* retired by R-C3)
designed as surface matrices only; Balanced excludes ≈15.0% of mean prompt
chars (≈389 est. tokens) with the weakest-evidence surfaces. **No
implementation.** **`m5s4c-tier-design.md`**.

### C6 — Output contract
Raw response shapes: embedded JSON 60 (37.5%), markdown-labelled 45 (28.1%),
prose/other 51 (31.9%), pure JSON 3 (1.9%), fenced JSON 1 (0.6%). Markdown
labels appear somewhere in 98/160 (61.3%) of responses — the de facto
extraction surface; pure-JSON conformance is rare at the 512-token output
budget and truncation disproportionately destroys JSON structure.
Recommendations only; parsers/validators NOT implemented. **`m5s4c-output-contract-assessment.md`**.

### C7 — Inheritance and operational semantics
`inheritance_rules`: consumed at **build time only** (import graph); the
declared boolean flags have zero runtime consumers; at execution time
inheritance is not performed by anyone. `authority_model` and
`aggregation_modes`: zero production consumers; grammar/parser/validator
only; their semantics belong to the §16.25.2-deferred cluster/consensus
boundary. Behaviour-mode execution, weight composition, memory scoping and
hook execution are the engine-owned operations that DO run. **`m5s4c-inheritance-semantics.md`**.

### C8 — Future decision package
DP-C1..DP-C5 produced as proposals, each with options and evidence, none
implemented: surface classification ratification, ownership model (incl. a
`weights.dynamic_rules` engine-promotion candidate), tier adoption, output
strategy, and operational-promotion candidates. **`m5s4c-decision-package.md`**.

## 5. Evidence-Sufficiency Statement (special instruction)

Insufficient evidence exists for the following, and this tranche does **not**
infer beyond it:

- **Per-surface causal attribution.** Lexical absence ≠ no influence:
  LLM-owned surfaces shape behaviour without being referenced. Differentiation
  evidence (F-B-3) proves the specification as a whole works; it cannot prove
  which single surface caused which behaviour.
- **Concept-tier rates for `weighting_preferences` (0.925) and
  `cognition.description` (0.969) are inflated** by generic vocabulary
  (`confidence`, `context`) or by prose-in/prose-out symmetry; treat them as
  weak evidence.
- **Tier token savings are estimates** derived from a corpus-level
  chars/token ratio; provider-side measurement would require execution that
  this tranche does not authorise.
- **Output-format preferences** are measured on one provider, one model,
  one 512-token budget; generalisation beyond this configuration is not
  evidenced.

## 6. EBA-P Confirmation

- Host owns authority; Boundary owns translation; Engine owns capability —
  re-confirmed. This tranche mutated nothing, so no responsibility moved.
- Registry surfaces untouched; no provider execution; no governance change.
- All analysis artefacts live under `tests/results/HITL-3/Batch-M/` and
  `docs/design/cognition/` (documentation), consistent with the established
  evidence-script exception used by M.5.4.A/A-2/B.

## 7. Acceptance Criteria Status

| AC | Criterion | Status | Evidence |
|---|---|---|---|
| AC-C-1 | Every materialised surface classified | MET — 31/31 families (+ dynamic_rules sub-surface) classified | `m5s4c-surface-classification.md` |
| AC-C-2 | Every surface assigned an ownership model | MET — 31/31 assigned (incl. explicit "declared-only / deferred" labels) | `m5s4c-ownership-matrix.md` |
| AC-C-3 | Token-cost assessment completed | MET | `m5s4c-token-cost-analysis.md`; `m5s4c-evidence.json` c3 |
| AC-C-4 | Behavioural-value assessment completed | MET | `m5s4c-behavioural-value.md`; evidence c4 |
| AC-C-5 | Tier-design package produced | MET — matrices only, no implementation | `m5s4c-tier-design.md` |
| AC-C-6 | Output-contract assessment completed | MET — recommendations only | `m5s4c-output-contract-assessment.md` |
| AC-C-7 | Inheritance analysis completed | MET | `m5s4c-inheritance-semantics.md` |
| AC-C-8 | No code mutations performed | MET — read-only script + evidence artefacts only (established exception) | `m5s4c-analysis.py` |
| AC-C-9 | No prompt mutations performed | MET — accepted corpora read, never written | evidence `read_only_inputs` |
| AC-C-10 | Future implementation decision package exists, sufficient to scope M.5.4.D | MET — DP-C1..DP-C5 | `m5s4c-decision-package.md` |

## 8. Mandatory Pause

**PAUSED.** M.5.4.D not commenced. No findings implemented. No provider
execution. No prompt or persona changes. Awaiting tech-lead review of the
analysis and the DP-C1..DP-C5 decision package; M.5.4.D will determine how
any accepted changes are implemented.

---

**Prepared By:** Zed (GC)
**For:** fig (figurativelycthulhu, tech lead)
**Scope:** HITL-3 Batch M — Grammar Unification & Cognition Engine Integration