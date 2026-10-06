# M.5.4.A-2 Implementation Report — Materialisation Maturation

| Field | Value |
| --- | --- |
| Authority | fig (figurativelycthulhu, tech lead) |
| Executor | Zed (GC) |
| Date | 2026-10-02 |
| Tranche | HITL-3 / Batch M — M.5 (Cognition Activation), stage M.5.4.A-2 (Materialisation Maturation) |
| Status | COMPLETE — PAUSED FOR TECH-LEAD REVIEW |
| Mode | Authorised materialisation/prompt-construction mutation + corpus regeneration + comparison analysis; no provider execution, no OLLAMA, no grammar changes, no M.5.4.B/C |

> **Path convention.** All paths are repository-relative. Authorisation basis: the
> M.5.4.A-2 Materialisation Maturation Directive (HITL-3 / Batch M, 2026-10-02) with
> rulings C-1..C-4 and acceptance criteria AC-A2-1..AC-A2-9; standing context: M.5.4.A
> accepted findings (F-1..F-9), M.5.4.A-1 accepted assessment, ADR-0092, ADR-0093 (EBA-P)
> incl. the ratified registry amendment, R-2, D-7, D-8.

---

## 1. Scope Executed

M.5.4.A-2 executed exactly as authorised: transform materialisation from
**specification projection** towards **cognition realisation** — using only
already-computed cognition state and already-declared persona configuration — then
regenerate the full prompt corpus and produce comparative analysis against the accepted
M.5.4.A baseline.

| Directive element | Executed as | Evidence |
|---|---|---|
| Areas A–G maturation | Builder io-contract derivation + sectioned renderer projecting realised state; Areas A–G mapping in §4 | §4 |
| No grammar changes | No Chord/EBNF edits; all interpretation derived from existing grammar | §5, AC-A2-3 |
| Corpus regeneration | 160 prompt artefacts under `materialisations-a2/` (baseline `materialisations/` untouched) | `tests/results/HITL-3/Batch-M/materialisations-a2/` |
| Comparative analysis | Per-pair byte-comparison, size deltas, new-surface checklist, similarity deltas | `comparison-a2-vs-baseline.{json,md}`; §6 |
| Determinism | 160/160 same-context byte-identical **plus** 160/160 cross-execution-context byte-identical | `determinism-evidence-a2.json`; §7 |
| EBA-P review | No ownership drift, no authority duplication, no runtime authority changes | §8 |
| Mandatory pause | Paused; M.5.4.B not commenced; no output.txt; no behavioural scoring; no M.5.4.C | §10 |

**No provider execution occurred** (AC-A2-5). The only backend is the in-process capture
backend; `OLLAMA_ENDPOINT` / `OLLAMA_MODEL` were never read; no network calls were made.

---

## 2. Ratified Rulings Honoured

| Ruling | Honouring evidence |
|---|---|
| C-1 (Option B2 direction) | No host-authority redesign. The delegated contract was not mutated; preparation is limited to the builder's advisory `io_contract` surface, which describes (but does not enforce) structured payload expectations |
| C-2 (conformance/annotation/acceptance, not deterministic enforcement) | The IO CONTRACT prose preamble states verbatim: response conformance is advisory — "shape responses towards the declared output fields where the task allows; conformance is annotated, not deterministically enforced". No output validation, no enforcement code, no contract expansion |
| C-3 (neither output shape canonical) | Both legacy output shapes left untouched; no output-contract redesign; findings recorded in §9 |
| C-4 (adapter-path divergence = debt) | Zero adapter changes; divergence untouched; recorded as standing debt in §9 |

R-2 stands unchanged: model outputs remain probabilistic; all io/output work in this
tranche is advisory and materialisation-oriented only.

---

## 3. Mutation Inventory

### 3.1 Production (authorised: materialisation / prompt construction / prompt rendering)

| File | Mutation | Authorisation |
|---|---|---|
| `cognition/prompt_builder/persona.py` | Added 12th builder key `io_contract` derived from the persona config's declared `io_schema` / `io_multiplicity` / `metadata_requirements` surfaces (helpers `_derive_io_contract`, `_verbatim_text`, `_declared_field_list`, `_interpret_fields`, `_interpret_type_token`, `_TYPE_INTERPRETATIONS`). Mapping-level failures remain loud (`PromptBuildError`); field-level interpretation is lenient — unknown type tokens pass through verbatim, annotated advisory. F-8 precedence honoured: `io_schema.outputs.metadata` wins over config `metadata_requirements` for `metadata_expectations`. Returns `None` when no io surfaces are declared (key present, value None) | M.5.4.A-2 Areas D/E/F/G |
| `cognition/provider/render.py` | `render_text_prompt` rewritten from single-JSON projection to sectioned projection: PERSONA SPECIFICATION (declared spec verbatim — unchanged differentiation carrier), REALISED EXECUTION STATE (evaluated behaviour incl. `triggered_modes`, effective weights incl. bias keys, allocated memory snapshot; prose explaining declared-vs-evaluated; omitted if all absent), IO CONTRACT (advisory prose + contract JSON; omitted if falsy), TASK CONTEXT (restricted to `input_payload` / `risk_level` / `cluster_type`; infrastructure surfaces excluded — Area C). Fixed anchors preserved exactly: `SYSTEM:` 2-line scaffold, `USER:\n{query}\n\nASSISTANT:` (DR-S6-5). Legacy `_canonicalize` untouched | M.5.4.A-2 Areas A/B/C |

### 3.2 Tests

| File | Mutation | Authorisation |
|---|---|---|
| `tests/unit/test_hitl_3_batch_m_s6_renderer_query_unit.py` | Builder key-set pin 11 → 12 (`io_contract` added), with authorisation comment | M.5.4.A-2 (builder key addition) |
| `tests/smoke/test_prompt_generation_output.py` | Smoke allow-list gains `io_contract` key, with authorisation comment | M.5.4.A-2 (same key-set amendment class) |
| `tests/test_hitl_3_batch_m_m5s4a_prompt_materialisation.py` | `test_query_lineage_canonical_chain` — removed stale assertion that `user_intent` (as redundant projected JSON) appears in the prompt; hops 2+3 of the canonical lineage are now evidenced by the USER section carrying the query verbatim; removed unused `import json` | M.5.4.A-2 Area C (infrastructure surface no longer projected) |
| `tests/test_hitl_3_batch_m_m5s4a_q6_q10_materialisation.py` | Same lineage-test amendment as the baseline suite | Same |
| `tests/test_hitl_3_batch_m_m5s4a2_materialisation_maturation.py` | **New** A-2 validation suite — 24 tests covering realised-state projection, io-contract projection, F-8 precedence, infrastructure exclusion, anchor preservation, determinism | M.5.4.A-2 deliverable |

### 3.3 Evidence artefacts (new, additive)

| Artefact | Content |
|---|---|
| `tests/results/HITL-3/Batch-M/m5s4a2-materialisation-maturation.py` | Companion evidence script (mirrors accepted M.5.4.A audit script; capture backend only) |
| `tests/results/HITL-3/Batch-M/materialisations-a2/prompts.<q>/<persona>/prompt.txt` | 160 regenerated provider-ready prompts (A-2 materialisation) |
| `tests/results/HITL-3/Batch-M/matrix-a2.json`, `materialisation-matrix-a2.md` | A-2 materialisation matrix (160/160 review-ready) |
| `tests/results/HITL-3/Batch-M/determinism-evidence-a2.json` | Same-context + cross-context determinism evidence |
| `tests/results/HITL-3/Batch-M/comparison-a2-vs-baseline.{json,md}` | A-2 vs accepted-baseline comparison |
| `tests/results/HITL-3/Batch-M/differentiation-analysis-a2.md` | A-2 differentiation analysis |
| `tests/results/HITL-3/Batch-M/io-schema-interpretation-a2.md` | AC-A2-7 artefact |
| `tests/results/HITL-3/Batch-M/runtime-metadata-classification-a2.md` | AC-A2-6 artefact |
| `tests/results/HITL-3/Batch-M/m5s4a2-materialisation-maturation.txt` | Script transcript + source |
| `docs/design/cognition/m5s4a2-*.md` | The four A-2 reports (this document + three companions) |

No files were deleted; the accepted M.5.4.A corpus (`materialisations/`) and all accepted
baseline artefacts were never overwritten.

---

## 4. Areas A–G Implementation Summary

| Area | Directive question | Implementation | Evidence |
|---|---|---|---|
| A — Projection vs Realisation | Surface already-computed cognition state | REALISED EXECUTION STATE section projects `behaviour_state`, `weights` (as `effective_weights`), `memory_snapshot` from the built prompt — all computed pre-execution by the cognition engine | 160/160 prompts carry the section; sample: analyst Q1 shows `active_modes: ["strict_analysis"]`, `triggered_modes: []`, intent echo, `effective_weights` with `intent_bias`/`risk_bias`, `memory_snapshot` |
| B — Behaviour State Materialisation | Declared vs effective behaviour state | Both projected, with prose: "`behaviour_state.active_modes` are the persona's declared modes; `behaviour_state.triggered_modes` are the modes the behaviour engine evaluated as triggered for this execution." `triggered_modes` present in 160/160 prompts (vs inert/absent in baseline) | `triggered_modes_in_realised: 160/160` |
| C — Runtime Metadata Separation | Cognition-relevant vs infrastructure-relevant | TASK CONTEXT restricted to `input_payload`/`risk_level`/`cluster_type`; `execution_id`, `request_id`, `routing_metadata`, `user_intent` excluded from the prompt body (carried in request artefact metadata / delegation carriage instead) | `infrastructure_excluded: 160/160`; `runtime-metadata-classification-a2.md` |
| D — io_schema as Expression Contract | Inputs/outputs/metadata/multiplicity contributions | Builder derives a single `io_contract` object: `input_contract` (payload_kind, multiplicity, required/optional fields), `output_contract` (payload_kind, multiplicity, per-field declared_type + projected expectation, metadata_expectations) | `io-schema-interpretation-a2.md` |
| E — Output Shaping | Declared output fields → response expectations | Field tokens interpreted: `string`→text, `float`→number, `list`→"ordered list of items", `object`→"structured object (named fields)"; e.g. `ethical_score: "float"` projects as "number (advisory)" expectation | Interpretation table in io report |
| F — Input Shaping | Declared input contracts → prompt construction | `required_fields` and `optional_fields` projected per persona (e.g. analyst: required `["argument"]`, optional `["confidence","evidence"]`), multiplicity verbatim | 160/160 io contracts |
| G — Schema Interpretation | Type tokens as conformance declarations | Fixed interpretation map over existing grammar tokens; `list<T>` generic path implemented but **unexercised** by the stdlib corpus (recorded); unknown tokens → verbatim advisory (leniency rule) | io report §Interpretation rules |

---

## 5. Primary Question — Answered with Evidence (AC-A2-9)

**Directive question:** can the materialiser produce a substantially richer cognition
prompt without introducing any Chord language changes?

**Answer: YES — with quantified evidence.**

1. **Corpus growth is config-derived, not grammar-derived.** Every A-2 prompt carries
   +1,301..+1,713 chars (mean +1,542.2) of new material vs the accepted baseline, all of
   it derived from (a) cognition state the engine had already computed and the baseline
   renderer dropped (`effective_weights`, `memory_snapshot`, evaluated `triggered_modes`)
   and (b) persona config surfaces the baseline never interpreted (`io_schema`,
   `io_multiplicity`, `metadata_requirements`). Zero grammar constructs were added
   (AC-A2-3); the declared persona payload is byte-identical to the accepted baseline for
   160/160 pairs.
2. **New-surface coverage is total.** `realised_execution_state`, `triggered_modes_in_realised`,
   `effective_weights`, `memory_snapshot`, `io_contract`, `task_context_restricted`,
   `infrastructure_excluded` — 160/160 each (`comparison-a2-vs-baseline.json`
   `new_surface_counts`).
3. **The hypothesis holds:** existing persona definitions already contained sufficient
   information for materially stronger prompt generation. The value obtained came through
   improved interpretation (io-schema interpretation + realised-state projection), not
   language expansion.

---

## 6. Comparative Materialisation Analysis (AC-A2-8)

Full detail in `comparison-a2-vs-baseline.{json,md}` and
`differentiation-analysis-a2.md`. Headline findings:

| Measure | Result |
|---|---|
| Declared persona payload vs baseline | **Byte-identical 160/160** — differentiation carrier preserved (AC-A2-2) |
| Mean declared-payload similarity | 0.1421 (both corpora) — personas remain strongly distinct |
| Mean realised-carrier similarity | 0.5403 (Q1–Q5) / 0.5742 (Q6–Q10) — new surfaces distinguish personas moderately; structurally shared shape |
| Mean full-prompt similarity | 0.3716 vs baseline 0.3071 (+0.0645); 0.3879 vs 0.3388 (+0.0492) |
| Prompt collapse (declared ≥ 0.99) | **None** |
| Clustering (declared ≥ 0.90) | **None** (max pair mean 0.4866) |
| Accepted weak-differentiation cluster | `researcher` / `linguist` / `engineer` — all three remain among the five weakest-declared personas in both corpora; ordering shifts under per-corpus aggregation are aggregation-scope effects, not materialisation changes |

**Interpretation (record-only, per directive):** the A-2 full-prompt similarity increase
reflects SHARED new section structure (identical scaffold, prose, realised-state shape
across personas), not differentiation loss. The declared carrier is byte-identical and
remains the primary differentiation surface. The realised carrier adds persona-distinguishing
material where effective weights, evaluated behaviour, and io contracts differ.

---

## 7. Determinism (stronger than baseline)

| Check | Baseline (M.5.4.A) | A-2 |
|---|---|---|
| Same-context repeated capture | 160/160 byte-identical (fixed canonical context REQUIRED — baseline embedded `execution_id`/`request_id` in the prompt body) | 160/160 byte-identical under the same methodology |
| Cross-execution-context capture | Not possible (context ids were projected) | **160/160 byte-identical** under materially different execution/request/trace ids (`exec-m5s4a2-alt` etc.) |
| Delegation identity (D-8) | Stable across captures | Stable across same-context captures; differs from canonical in 160/160 cross-context captures (identity is context-derived per D-8, while prompts are context-independent — the intended separation) |
| io-contract question invariance | n/a (not projected) | 16/16 personas identical across Q1–Q10 (config-derived) |

Methodology recorded in `determinism-evidence-a2.json`.

---

## 8. EBA-P Conformance Review

| Boundary | Assessment | Evidence |
|---|---|---|
| Host owns authority | UNCHANGED. Provider authority (`invoke_provider` path), routing, transport, registry, identity derivation, replay storage untouched. Zero host-authority files mutated | Mutation inventory §3.1 — only `prompt_builder/persona.py` and `provider/render.py` |
| Boundary owns translation | STRENGTHENED. The renderer (translation layer) now projects realised state faithfully; transport envelopes, carriage, and governance metadata untouched. The IO CONTRACT prose explicitly frames conformance as advisory (C-2) — the boundary does not acquire governance or enforcement authority | `render.py`; A-2 suite anchor/carriage tests |
| Engine owns capability | UNCHANGED. Cognition capability (reasoning, resolution, transformation) untouched; the engine's computed state is now *visible* at the boundary rather than silently dropped | Realised-state projection; declared payload byte-identical |

No mutation moved responsibility across EBA-P boundaries (AC-A2-4). No registry surfaces
were touched (registry amendment holdings hold). No new authority, no new execution path,
no provider invocation surface was created.

---

## 9. Recorded Findings (no fixes proposed — directive constraint)

- **F-A2-1 (observation):** Realised-carrier similarity is high (0.88–0.90) for
  adversarial-family pairs (`adversarial_critic`/`red_team_operator`,
  `adversarial_critic`/`chaos_monkey`): their evaluated behaviour state and io contract
  shapes are near-identical even though their declared specifications differ. The realised
  carrier differentiates capability posture, not specification nuance.
- **F-A2-2 (observation):** All 16 personas declare `metadata_requirements` AND
  `io_schema.outputs.metadata`, and F-8 precedence (outputs.metadata wins) is honoured
  16/16 — the config-level `metadata_requirements` surface is effectively shadowed for
  prompt purposes. Record-only; semantics per existing grammar.
- **F-A2-3 (observation):** The `list<T>` generic token path exists in the interpreter but
  no stdlib persona declares a parameterised list token; corpus tokens are
  `string`/`float`/`list`/`object` only.
- **F-A2-4 (standing debt, per C-4):** Adapter-path divergence untouched. Both legacy
  output shapes remain non-canonical (per C-3).
- **F-A2-5 (observation):** `user_intent` appears inside declared persona specifications
  (weighting-rule triggers) — that is grammar declaration within PERSONA SPECIFICATION,
  correctly retained; its removal from runtime projection (Area C) affects only the
  duplicated context projection.

---

## 10. Validation Results and Pause

Final combined sweep — all affected/consumer suites in one run:

| Suites included | Result |
|---|---|
| S1 contracts, S3 delegation, S6 renderer-query units | included |
| M.5 suites (`m5s1`, `m5s2`, `m5s3`, `m5s4a`, `m5s4a-q6-q10`, `m5s4a2`) + provider/transition/chorus contracts + `provider_systems_x286` | included |
| S6 golden + dark, golden providers, golden engine, golden chord execution (`x27`) | included |
| Smoke (incl. amended allow-list), Batch E e2e user surfaces | included |
| **Total (21 suites, single run)** | **456 passed, 0 failed** |

Evidence script verdict: `M.5.4.A-2 MATURATION VERDICT: PASS` (160/160 generated,
deterministic, review-ready; 160/160 cross-context identical; 0 failures).

Linting: `ruff` is not installed in the environment (`No module named ruff`); linting
skipped — noted as an environment limitation, not a passing check.

**Rollback verification:** the working tree carries accumulated authorised M.5 tranche
mutations; `git checkout HEAD --` is prohibited (would destroy prior accepted tranches).
Rollback for THIS tranche is surgical and limited to the §3 inventory: revert
`cognition/prompt_builder/persona.py` (remove `io_contract` derivation), revert
`cognition/provider/render.py` (restore single-JSON projection), revert the five test
amendments, delete `materialisations-a2/` and the A-2 evidence/report artefacts. The
accepted M.5.4.A baseline corpus and artefacts require no restoration (never modified).

**PAUSED.** M.5.4.B not commenced. No provider execution. No output.txt artefacts. No
behavioural scoring. No M.5.4.C. Awaiting tech-lead review of the regenerated corpus and
the hypothesis finding before any M.5.4.B consideration.

---

**Prepared By:** Zed (GC)
**For:** fig (figurativelycthulhu, tech lead)
**Scope:** HITL-3 Batch M — Grammar Unification & Cognition Engine Integration