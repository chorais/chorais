# M.5.4.A-2 — io_schema Interpretation Report (AC-A2-7)

Generated: 2026-10-02T11:17:18+00:00

How the declared io surfaces are interpreted into the provider-facing
IO CONTRACT, derived from the existing grammar only (no language
changes, C-2: advisory conformance, no deterministic enforcement).

## Declared io surfaces (lexical scan of the 16 in-scope chords)

| Persona | Input kind | Required | Optional | Output kind | Output fields (tokens) | Outputs metadata | Config metadata_requirements |
|---|---|---|---|---|---|---|---|
| adversarial_critic | None | argument | — | persona_output | argument:string, structural_critique:string | include_argument_weights, include_confidence, include_contradiction_map, include_risk_score | include_argument_weights, include_confidence, include_contradiction_map, include_dissent, include_risk_score |
| analyst | cluster_input | argument | confidence, evidence | persona_output | argument:string, confidence:float, dissent:list | include_confidence, include_dissent, include_risk_score | include_argument_weights, include_confidence, include_contradiction_map, include_dissent, include_risk_score |
| chaos_monkey | None | argument | — | persona_output | argument:string, perturbation_notes:string | include_argument_weights, include_confidence, include_contradiction_map, include_risk_score | include_argument_weights, include_confidence, include_contradiction_map, include_dissent, include_risk_score |
| creative | cluster_input | argument | confidence | persona_output | argument:string, confidence:float, dissent:list | include_confidence, include_dissent, include_risk_score | include_argument_weights, include_confidence, include_contradiction_map, include_dissent, include_risk_score |
| critic | cluster_input | argument | confidence, evidence | persona_output | argument:string, confidence:float, contradictions:list, dissent:list | include_confidence, include_contradiction_map, include_dissent | include_argument_weights, include_confidence, include_contradiction_map, include_dissent, include_risk_score |
| devils_advocate | None | argument | — | persona_output | adversarial_notes:string, argument:string | include_argument_weights, include_confidence, include_contradiction_map, include_risk_score | include_argument_weights, include_confidence, include_contradiction_map, include_dissent, include_risk_score |
| engineer | cluster_input | argument | confidence, constraints, system_components | persona_output | argument:string, confidence:float, dissent:list, feasibility_score:float | include_confidence, include_dissent, include_risk_score | include_argument_weights, include_confidence, include_contradiction_map, include_dissent, include_risk_score |
| ethicist | cluster_input | argument | confidence | persona_output | argument:string, ethical_notes:string, ethical_score:float | include_argument_weights, include_confidence, include_contradiction_map, include_risk_score | include_argument_weights, include_confidence, include_contradiction_map, include_dissent, include_risk_score |
| historian | cluster_input | argument | confidence, context, temporal_markers | persona_output | argument:string, confidence:float, dissent:list, precedents_used:list | include_confidence, include_dissent, include_risk_score | include_argument_weights, include_confidence, include_contradiction_map, include_dissent, include_risk_score |
| librarian | cluster_input | argument | confidence, context, structure | persona_output | argument:string, confidence:float, dissent:list, metadata:object | include_confidence, include_dissent, include_risk_score | include_argument_weights, include_confidence, include_contradiction_map, include_dissent, include_risk_score |
| linguist | cluster_input | argument | confidence, context | persona_output | argument:string, confidence:float, dissent:list, resolved_meanings:list | include_confidence, include_dissent, include_risk_score | include_argument_weights, include_confidence, include_contradiction_map, include_dissent, include_risk_score |
| optimiser | cluster_input | argument | confidence, goals, constraints, options | persona_output | argument:string, confidence:float, dissent:list, optimisation_score:float | include_confidence, include_dissent, include_risk_score | include_argument_weights, include_confidence, include_contradiction_map, include_dissent, include_risk_score |
| red_team_operator | None | argument | — | persona_output | argument:string, threat_analysis:string | include_argument_weights, include_confidence, include_contradiction_map, include_risk_score | include_argument_weights, include_confidence, include_contradiction_map, include_dissent, include_risk_score |
| researcher | cluster_input | argument | confidence, evidence, sources | persona_output | argument:string, confidence:float, dissent:list, evidence_used:list | include_confidence, include_dissent, include_risk_score | include_argument_weights, include_confidence, include_contradiction_map, include_dissent, include_risk_score |
| safety_officer | cluster_input | argument | confidence, risk_indicators | persona_output | argument:string, confidence:float, dissent:list, risk_score:float | include_confidence, include_dissent, include_risk_score | include_argument_weights, include_confidence, include_contradiction_map, include_dissent, include_risk_score |
| strategist | cluster_input | argument | confidence, goals, constraints | persona_output | argument:string, confidence:float, dissent:list, scenario_scores:list | include_confidence, include_dissent, include_risk_score | include_argument_weights, include_confidence, include_contradiction_map, include_dissent, include_risk_score |

## Type-token corpus (declared output fields)

| Token | Fields | Interpretation projected into the prompt |
|---|---|---|
| float | 15 | number |
| list | 16 | ordered list of items |
| object | 1 | structured object (named fields) |
| string | 21 | text |

- All corpus tokens (float, list, object, string) carry fixed
  interpretations; unknown-token leniency (declared verbatim as
  advisory) was not exercised by the stdlib corpus.
- The list<T> generic path exists in the interpreter but no stdlib
  persona declares a parameterised list token; recorded as an
  available-but-unexercised capability.

## Materialised IO CONTRACT (A-2 renderer)

For every persona the IO CONTRACT section carries:

- `input_contract`: payload_kind, multiplicity, required_fields,
  optional_fields (Area F input shaping).
- `output_contract`: payload_kind, multiplicity, per-field
  declared_type + projected expectation (Area E output shaping),
  metadata_expectations (Area D).
- A prose preamble stating response conformance is advisory and
  annotated, not deterministically enforced (Ruling C-2 / R-2).

## F-8 precedence evidence

Personas declaring BOTH `metadata_requirements` (config surface)
AND `io_schema.outputs.metadata`: io_schema.outputs.metadata wins
for `metadata_expectations`.

| Persona | Both declared | Materialised metadata_expectations keys | Source honoured |
|---|---|---|---|
| adversarial_critic | yes | include_argument_weights, include_confidence, include_contradiction_map, include_risk_score | io_schema.outputs.metadata |
| analyst | yes | include_confidence, include_dissent, include_risk_score | io_schema.outputs.metadata |
| chaos_monkey | yes | include_argument_weights, include_confidence, include_contradiction_map, include_risk_score | io_schema.outputs.metadata |
| creative | yes | include_confidence, include_dissent, include_risk_score | io_schema.outputs.metadata |
| critic | yes | include_confidence, include_contradiction_map, include_dissent | io_schema.outputs.metadata |
| devils_advocate | yes | include_argument_weights, include_confidence, include_contradiction_map, include_risk_score | io_schema.outputs.metadata |
| engineer | yes | include_confidence, include_dissent, include_risk_score | io_schema.outputs.metadata |
| ethicist | yes | include_argument_weights, include_confidence, include_contradiction_map, include_risk_score | io_schema.outputs.metadata |
| historian | yes | include_confidence, include_dissent, include_risk_score | io_schema.outputs.metadata |
| librarian | yes | include_confidence, include_dissent, include_risk_score | io_schema.outputs.metadata |
| linguist | yes | include_confidence, include_dissent, include_risk_score | io_schema.outputs.metadata |
| optimiser | yes | include_confidence, include_dissent, include_risk_score | io_schema.outputs.metadata |
| red_team_operator | yes | include_argument_weights, include_confidence, include_contradiction_map, include_risk_score | io_schema.outputs.metadata |
| researcher | yes | include_confidence, include_dissent, include_risk_score | io_schema.outputs.metadata |
| safety_officer | yes | include_confidence, include_dissent, include_risk_score | io_schema.outputs.metadata |
| strategist | yes | include_confidence, include_dissent, include_risk_score | io_schema.outputs.metadata |

## Question-invariance

The io contract derives from persona configuration only; it is
identical across Q1-Q10 for every persona (see
determinism-evidence-a2.json `io_contract_question_invariance`).

- IO CONTRACT present in 160/160 corpus prompts
  (all stdlib personas declare io_schema in config).

## Interpretation rules (derived, no grammar changes)

1. Declared type tokens map to expectation prose via the fixed
   interpretation table above; unknown tokens pass through verbatim,
   annotated advisory.
2. required/optional field lists are projected as input expectations
   (advisory) — no validation is performed in the prompt path.
3. multiplicity values are projected verbatim (single/multiple).
4. metadata expectations follow the F-8 precedence (io_schema.outputs.metadata
   over config metadata_requirements); mapping-level failures remain
   loud (PromptBuildError), field-level interpretation stays lenient.

**Prepared By:** Zed (GC)
