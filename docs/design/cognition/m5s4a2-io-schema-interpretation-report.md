# M.5.4.A-2 io_schema Interpretation Report

| Field | Value |
| --- | --- |
| Authority | fig (figurativelycthulhu, tech lead) |
| Executor | Zed (GC) |
| Date | 2026-10-02 |
| Tranche | HITL-3 / Batch M — M.5, stage M.5.4.A-2 (AC-A2-7 deliverable) |
| Status | COMPLETE — RECORD-ONLY DOCUMENTATION |
| Mode | Documentation of derived interpretation; no grammar changes, no provider execution |

> **Directive basis.** Ruling C-2: provider-mediated outputs governed through conformance /
> annotation / acceptance, NOT deterministic enforcement; R-2 stands. This report documents
> how the declared io surfaces (existing grammar only) are interpreted into the
> provider-facing IO CONTRACT. Full evidence: `tests/results/HITL-3/Batch-M/io-schema-interpretation-a2.md`.

---

## 1. Declared io Surfaces (lexical scan, 16 in-scope chords)

Every in-scope stdlib persona declares, in its `persona > config` block:

- `io_multiplicity { inputs, outputs, constraints }` — 16/16
- `metadata_requirements { include_* }` — 16/16
- `io_schema { inputs { type, multiplicity, required_fields, optional_fields }, outputs { type, multiplicity, fields, metadata } }` — 16/16

Corpus distribution of declared payload kinds (io_schema blocks only):
`inputs.type = cluster_input` (16/16), `outputs.type = persona_output` (16/16).
No stdlib persona declares `persona_output_list`, `adjudication`, `filtered_output`, or
`cluster_unified_output` — those payload kinds exist in the builder's derived vocabulary
but are **unexercised** by the stdlib corpus (recorded as available-but-unused).

Declared input fields (examples): analyst requires `["argument"]` optional
`["confidence","evidence"]`; safety_officer optional `["confidence","risk_indicators"]`.

---

## 2. Type-Token Corpus and Interpretations

| Token | Declared fields (corpus) | Interpretation projected into the prompt |
|---|---|---|
| `string` | majority (e.g. `argument`, `adversarial_notes`, `ethical_notes`) | text |
| `float` | e.g. `confidence`, `ethical_score`, `risk_score`, `feasibility_score`, `optimisation_score`, `scenario_scores` | number |
| `list` | e.g. `dissent`, `contradictions`, `precedents_used`, `evidence_used`, `resolved_meanings` | ordered list of items |
| `object` | e.g. `metadata`, `scenario_scores` (where structured) | structured object (named fields) |

Interpretation rules (derived from the existing grammar — `_TYPE_INTERPRETATIONS` map in
`cognition/prompt_builder/persona.py`):

1. Each declared output field projects as `{field: {declared_type, expectation}}` where
   `expectation` is the mapped interpretation prose (e.g. `ethical_score: "float"` →
   "number (advisory)"; `precedents_used: "list"` → "ordered list of items (advisory)").
2. `list<T>` generic tokens: the interpreter handles parameterised lists recursively, but
   **no stdlib persona declares one** — available-but-unexercised capability.
3. Unknown type tokens pass through verbatim, annotated "declared type token 'X'
   (advisory; no fixed interpretation)" — leniency rule; **not exercised** by the stdlib
   corpus (all corpus tokens carry fixed interpretations).
4. Mapping-level structural failures remain loud (`PromptBuildError`); field-level
   interpretation is lenient. Loud-at-admission / lenient-at-interpretation is the F-series
   derivation of the existing admission posture (presence-only admission, F-9, unchanged).

---

## 3. Materialised IO CONTRACT (A-2 renderer)

For every persona, the IO CONTRACT section carries:

- `input_contract`: `payload_kind`, `multiplicity`, `required_fields`, `optional_fields`
  (Area F input shaping).
- `output_contract`: `payload_kind`, `multiplicity`, per-field `declared_type` +
  `expectation` (Area E output shaping), `metadata_expectations` (Area D).
- A prose preamble stating response conformance is advisory and annotated, not
  deterministically enforced (C-2 / R-2).

IO CONTRACT presence: 160/160 corpus prompts. Question-invariance: 16/16 personas
identical across Q1–Q10 — the contract derives from persona configuration only
(`determinism-evidence-a2.json` → `io_contract_question_invariance`).

---

## 4. F-8 Precedence Evidence (metadata surfaces)

All 16 personas declare BOTH `metadata_requirements` (config surface) AND
`io_schema.outputs.metadata`. The builder honours F-8 precedence —
`io_schema.outputs.metadata` wins for `metadata_expectations` — verified 16/16 against
lexical chord evidence (e.g. analyst: materialised `metadata_expectations` =
`include_confidence, include_dissent, include_risk_score` = outputs.metadata, NOT the
config surface's superset including `include_argument_weights` /
`include_contradiction_map`).

Record-only observation (F-A2-2): the config-level `metadata_requirements` surface is
effectively shadowed for prompt purposes wherever `io_schema.outputs.metadata` exists —
which is everywhere in the stdlib corpus.

---

## 5. Admission vs Materialisation vs Output Roles

M.5.4.A-1 asked whether `io_schema` can serve as Admission Contract, Materialisation
Contract, and Output Contract without language changes. The A-2 evidence:

| Role | A-2 status |
|---|---|
| Admission contract | UNCHANGED — admission remains presence-only (F-9); no validation semantics added |
| Materialisation contract | NOW REALISED — io_schema surfaces are interpreted and projected into the prompt (this tranche) |
| Output contract | PARTIALLY REALISED — declared output fields project as advisory response expectations (C-2). No conformance enforcement, no acceptance scoring, no output-contract redesign (C-3) |

All three roles are expressible from the existing grammar. The remaining gap to a full
output contract is acceptance semantics (governance), which is explicitly out of scope
per C-2/C-3 and deferred to a future authorised tranche.

---

**Prepared By:** Zed (GC)
**For:** fig (figurativelycthulhu, tech lead)
**Scope:** HITL-3 Batch M — Grammar Unification & Cognition Engine Integration