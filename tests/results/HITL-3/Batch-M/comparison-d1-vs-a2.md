# M.5.4.D-1 vs M.5.4.A-2 — Single-Source IO Comparison Report

Generated: 2026-10-02T14:56:54+00:00

| Field | Value |
|---|---|
| Tranche | M.5.4.D-1 — Single-Source IO Metadata Consolidation (P3) |
| Programme | HITL-3 / Batch M — M.5.4.D Implementation and Infrastructure |
| Baseline | Accepted M.5.4.A-2 materialisation corpus (160 pairs) |

## Corpus-level results

- Pairs compared: 160 (16 personas x Q1-Q10).
- Prompts byte-identical to A-2: **0/160 — BY DESIGN** (F-8 dedup: the
  declared IO surfaces are removed from the specification config view;
  removal of duplicate data, not compression).
- Declared cognition byte-identical to A-2: **160/160** — the differentiation carrier is
  untouched; the re-baselined AC-A2-2 stability is cognition-scoped.
- Information-equivalent to A-2: **160/160**
  (definition below).
- required_output_fields repaired into the contract: **160/160** (F-8: the surface had NO A-2
  contract carriage; spec-verbatim carriage only).
- Contract surfaces lost vs A-2: **0/160**.
- Specification dedup (chars removed, corpus total): **199430** chars (mean -1246.4 per pair).
- Prompt size delta (chars, corpus total): -174900 (mean -1093.1 per pair) — net growth is the
  repaired contract carriage (recovered metadata keys +
  required_output_fields) minus the removed verbatim duplicates.
- Accepted artefacts immutable: **verified** (digests before == after for materialisations/, materialisations-a2/,
  materialisations-M-5-4-B/, matrix.json, matrix-a2.json).

## Information equivalence (definition)

A pair is information-equivalent iff:

1. the declared cognition is byte-identical to A-2;
2. no A-2 contract surface is lost, and every shared surface is
   value-identical (metadata_expectations: A-2 keys must survive with
   identical values — D-1 may only ADD recovered keys);
3. every A-2 specification config key is carried by the D-1 contract
   (the corpus personas declare exactly the four IO surfaces).

The F-4 metadata union (io_schema.outputs.metadata wins shared keys;
metadata_requirements contributes additional declared keys) and the
lossless extra_declarations carriage are validated in-memory by the
companion suite ``tests/test_hitl_3_batch_m_m5s4d1_single_source_io.py``.

## Per-persona summary (Q1-Q10 aggregates)

| Persona | A-2 chars | D-1 chars | Delta | Spec dedup | Cognition= | Info= | ROU repaired | Recovered metadata keys |
|---|---|---|---|---|---|---|---|---|
| adversarial_critic | 82346 | 71426 | -10920 | 12110 | 10/10 | 10/10 | 10/10 | include_dissent |
| analyst | 90006 | 79626 | -10380 | 12080 | 10/10 | 10/10 | 10/10 | include_argument_weights, include_contradiction_map |
| chaos_monkey | 80896 | 69986 | -10910 | 12100 | 10/10 | 10/10 | 10/10 | include_dissent |
| creative | 91756 | 81616 | -10140 | 11840 | 10/10 | 10/10 | 10/10 | include_argument_weights, include_contradiction_map |
| critic | 96066 | 85186 | -10880 | 12510 | 10/10 | 10/10 | 10/10 | include_argument_weights, include_risk_score |
| devils_advocate | 80886 | 69986 | -10900 | 12090 | 10/10 | 10/10 | 10/10 | include_dissent |
| engineer | 95516 | 84356 | -11160 | 12860 | 10/10 | 10/10 | 10/10 | include_argument_weights, include_contradiction_map |
| ethicist | 93956 | 82076 | -11880 | 13060 | 10/10 | 10/10 | 10/10 | include_dissent |
| historian | 96316 | 85236 | -11080 | 12780 | 10/10 | 10/10 | 10/10 | include_argument_weights, include_contradiction_map |
| librarian | 97126 | 86166 | -10960 | 12660 | 10/10 | 10/10 | 10/10 | include_argument_weights, include_contradiction_map |
| linguist | 95326 | 84546 | -10780 | 12480 | 10/10 | 10/10 | 10/10 | include_argument_weights, include_contradiction_map |
| optimiser | 95836 | 84556 | -11280 | 12970 | 10/10 | 10/10 | 10/10 | include_argument_weights, include_contradiction_map |
| red_team_operator | 81606 | 70726 | -10880 | 12070 | 10/10 | 10/10 | 10/10 | include_dissent |
| researcher | 96926 | 85946 | -10980 | 12670 | 10/10 | 10/10 | 10/10 | include_argument_weights, include_contradiction_map |
| safety_officer | 98066 | 87286 | -10780 | 12470 | 10/10 | 10/10 | 10/10 | include_argument_weights, include_contradiction_map |
| strategist | 95616 | 84626 | -10990 | 12680 | 10/10 | 10/10 | 10/10 | include_argument_weights, include_contradiction_map |

## F-4 / F-8 repair record

- **F-4 (metadata union)**: keys declared only in
  ``metadata_requirements`` — silently dropped by the A-2
  primary/fallback derivation — are recovered into the single
  metadata expectation object. Personas with recoveries: adversarial_critic, analyst, chaos_monkey, creative, critic, devils_advocate, engineer, ethicist, historian, librarian, linguist, optimiser, red_team_operator, researcher, safety_officer, strategist.
- **F-8 (single-source dedup)**: the four declared IO surfaces
  (io_schema, io_multiplicity, metadata_requirements,
  required_output_fields) appear exactly once per prompt — in the
  derived IO CONTRACT. required_output_fields additionally gains
  contract carriage it never had under A-2.

## Determinism

- Same-context double capture: 160/160 byte-identical.
- Cross-execution-context (alternate execution/request/trace ids): 160/160 byte-identical —
  prompt generation is identity-independent (D-8 delegation identity
  remains context-derived and is recorded alongside). Evidence:
  determinism-evidence-d1.json.

## Interpretation

- The M.5.4.D-1 mutation is carriage consolidation only: no cognition,
  grammar, runtime-ownership, or authority surface changed.
- Every prompt is information-equivalent to its accepted A-2
  counterpart; nothing the A-2 prompt carried has been lost.
- The corpus is the authorised D-1 materialisation baseline for any
  subsequent tier-design work (tiering remains unauthorised until a
  future ruling; D-5 validation corpus remains NOT authorised).

**Prepared By:** Zed (GC)
