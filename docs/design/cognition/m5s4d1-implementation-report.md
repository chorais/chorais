# M.5.4.D-1 Implementation Report — Single-Source IO Metadata Consolidation

| Field | Value |
| --- | --- |
| Authority | fig (figurativelycthulhu, tech lead) |
| Executor | Zed (GC) |
| Date | 2026-10-02 |
| Tranche | HITL-3 / Batch M — M.5.4.D (Implementation and Infrastructure), stage D-1 (P3: single-source metadata consolidation) |
| Status | COMPLETE — PAUSED FOR TECH-LEAD REVIEW |
| Mode | Authorised materialisation mutation (carriage consolidation only) + corpus regeneration + comparison analysis; no provider execution, no OLLAMA, no grammar changes, no tier implementation, no D-2/D-3/D-4/D-5 work |

> **Path convention.** All paths are repository-relative. Authorisation basis: the
> M.5.4.D gate rulings G-1..G-6 (session log §28.4) authorising D-1..D-4 with the
> explicit sequencing ruling that D-1 metadata consolidation completes before any
> tier implementation work, and D-5 (validation corpus) NOT authorised; standing
> context: M.5.4.A-1 accepted findings F-1..F-9, M.5.4.C rulings R-C1..R-C9,
> ADR-0092, ADR-0093 (EBA-P) incl. the ratified registry amendment, R-2, D-7, D-8.

---

## 1. Scope Executed

M.5.4.D-1 executed exactly as authorised: consolidate the persona IO surfaces to a
**single authoritative carriage**, resolving accepted findings **F-4** (multiple
io_schema representations that do not agree) and **F-8** (metadata duplication /
presence-only admission). The declared IO surfaces are now interpreted into the
derived IO CONTRACT exactly once; their verbatim duplicates are **removed** from the
PERSONA SPECIFICATION config view (removal of duplicate data — not compression, per
the sequencing ruling). Regenerated the full corpus and proved information
equivalence against the accepted M.5.4.A-2 baseline.

| Directive element | Executed as | Evidence |
|---|---|---|
| Single authoritative carriage | Builder derives `io_contract` and strips the four IO surfaces (`io_schema`, `io_multiplicity`, `metadata_requirements`, `required_output_fields`) from the specification config view | §3.1, §4 |
| F-4 repair (one metadata object) | `_merge_metadata` union: `io_schema.outputs.metadata` wins shared keys; `metadata_requirements` contributes additional declared keys; corpus-wide value-conflict scan (zero conflicts) | §4, §5 |
| F-8 repair (dedup) | Spec config view drops verbatim IO duplicates; contract additionally gains `required_output_fields` carriage it never had under A-2 | §4, §5 |
| Losslessness | `_carry_extra_declarations` carries uninterpreted declarations verbatim (nested inputs/outputs/io_multiplicity level AND io_schema top level) | §4 |
| Dedup before tiering | No tier work performed; D-2/D-3/D-4 not commenced; D-5 not authorised | §10 |
| No grammar changes | No Chord/EBNF edits; `ioSchemaField` production untouched | AC-D1-4 |
| Corpus regeneration | 160 prompt artefacts under `materialisations-d1/` | §6 |
| Comparative analysis | Per-pair information-equivalence + repair records vs accepted A-2 corpus | `comparison-d1-vs-a2.{json,md}`; §6 |
| Determinism | 160/160 same-context byte-identical plus 160/160 cross-execution-context byte-identical | `determinism-evidence-d1.json`; §7 |
| EBA-P review | No ownership drift, no authority duplication, no registry changes | §8 |
| Mandatory pause | Paused; D-2 not commenced; no provider execution; no output.txt | §10 |

**No provider execution occurred** (AC-D1-5). The only backend is the in-process
capture backend; `OLLAMA_ENDPOINT` / `OLLAMA_MODEL` were never read; no network
calls were made. Accepted corpora (`materialisations/`, `materialisations-a2/`,
`materialisations-M-5-4-B/`) and accepted matrices (`matrix.json`, `matrix-a2.json`)
are digest-verified **unchanged** before/after the run (immutability evidence in the
transcript and `comparison-d1-vs-a2.json`).

---

## 2. Gate Rulings Honoured

| Ruling | Honouring evidence |
|---|---|
| Sequencing (D-1 before tiers) | This tranche performs consolidation only. Tier-based projection (P4) not commenced; the D-1 corpus (`materialisations-d1/`) is the deduplicated baseline any future tier design must start from — tiering before deduplication would have compressed duplicate data instead of removing it |
| G-2 (fail-closed trigger semantics) | Not in D-1 scope (P2). Trigger evaluation code untouched; behaviour-state carriage unchanged |
| G-3 (host selects tier, engine renders, LLM consumes) | No tier selection introduced; materialisation tier metadata (R-C5) belongs to D-4 |
| G-4 (hash rendered prompt bytes) | No hash surface added in D-1 (D-4 scope); the corpus records `prompt_sha256` per pair as evidence only |
| G-5 (governance retained in all tiers) | Governance carriage untouched: `governance_schema_version` + delegation carriage verified 160/160; no governance compression exists to review (no tier work authorised) |
| G-6 (D-5 validation corpus not authorised) | No validation-corpus design performed; the regenerated corpus is an infrastructure baseline, not a behavioural validation corpus |

R-2 stands unchanged: the IO CONTRACT remains advisory (conformance/annotation/
acceptance); no deterministic enforcement was added.

---

## 3. Mutation Inventory

### 3.1 Production (authorised: materialisation / prompt construction)

| File | Mutation | Authorisation |
|---|---|---|
| `cognition/prompt_builder/persona.py` | `build()` now derives `io_contract = self._derive_io_contract(model.config)` and `config_view = self._single_source_config(model.config, io_contract)`; the persona specification carries `config_view` instead of the raw config. `_derive_io_contract` reworked: (a) `required_output_fields` recognised as a distinct declared surface and carried top-level in the contract (canonical sorted projection); (b) `metadata_expectations` produced by the new `_merge_metadata` union (schema metadata wins shared keys; `metadata_requirements` contributes additional keys — repairs A-2 primary/fallback dropping requirements-only keys); (c) losslessness via new `_carry_extra_declarations` (uninterpreted declarations carried verbatim under `extra_declarations` at inputs/outputs/io_multiplicity level AND io_schema top level); (d) fallback top-level `metadata_expectations` when `metadata_requirements` is declared without an outputs section (no double-carry). New `_IO_CONTRACT_SURFACES` tuple + `_single_source_config` (drops exactly the four IO keys only when a contract was derived; otherwise the view is the declared config verbatim). Mapping-level mistypes remain loud (`PromptBuildError`); lenient carriage unchanged (C-2). Old helpers `_verbatim_text` / `_declared_field_list` / `_interpret_fields` / `_interpret_type_token` unchanged | D-1 (F-4/F-8 single-sourcing); D gate rulings |
| `cognition/provider/render.py` | **Docstring only** — the PERSONA SPECIFICATION bullet now states that the specification carries declared cognition + non-IO config and that the IO surfaces are represented exactly once by the derived IO CONTRACT. No code change: the renderer already projected `persona` and `io_contract` as separate sections, so single-sourcing required no translation-surface mutation | D-1 (translation surface unchanged) |

### 3.2 Tests

| File | Mutation | Authorisation |
|---|---|---|
| `tests/test_hitl_3_batch_m_m5s4a2_materialisation_maturation.py` | **Re-baselining amendments** (see Appendix A): docstring AC-A2-2 note (byte-stability now cognition-scoped); removed the now-unused `_persona_spec_section` helper; replaced `test_persona_specification_byte_stable_vs_baseline` with `test_persona_cognition_byte_stable_and_io_single_sourced` (declared cognition byte-identical vs the accepted M.5.4.A baseline + four IO surface names absent from the specification section); extended `test_io_contract_projects_declared_surfaces_with_interpretations` (analyst recovered keys `include_argument_weights`/`include_contradiction_map`/`include_risk_score`, `required_output_fields` contract carriage, spec config `{}`, spec section IO-free); added config-view-verbatim assert to `test_io_contract_omitted_when_no_io_surfaces_declared`; declared-vs-evaluated comment wording aligned | D-1 (A-2 suite amendment; re-baselining authorised by the D gate) |
| `tests/test_hitl_3_batch_m_m5s4d1_single_source_io.py` | **New** D-1 validation suite — 17 test functions / 93 collected items: corpus-wide single-source proof (spec IO-free + contract present, 16 personas), contract superset of A-2 (16), metadata union vs declared surfaces (16), requirements-only-key recovery (16), required_output_fields preservation (16), A-2 drop grounds-truth, value-conflict loud scan, synthetic losslessness (incl. io_schema top-level extras), partial-IO single-sourcing, no-IO verbatim view, determinism (repeated + alt context), no-chorais imports, grammar unchanged + surface-tuple pin, delegated chain unchanged, hermetic capture, infrastructure exclusion | D-1 deliverable |

### 3.3 Evidence artefacts (new, additive)

| Artefact | Content |
|---|---|
| `tests/results/HITL-3/Batch-M/m5s4d1-single-source-io.py` | Companion evidence script (accepted-corpora immutability digests; capture backend only) |
| `tests/results/HITL-3/Batch-M/materialisations-d1/prompts.<q>/<persona>/prompt.txt` | 160 regenerated provider-ready prompts (D-1 single-sourced materialisation) |
| `tests/results/HITL-3/Batch-M/matrix-d1.json` | D-1 materialisation matrix (160/160 review-ready incl. single-sourcing fields) |
| `tests/results/HITL-3/Batch-M/determinism-evidence-d1.json` | Same-context + cross-context determinism evidence |
| `tests/results/HITL-3/Batch-M/comparison-d1-vs-a2.{json,md}` | D-1 vs accepted A-2 comparison: information equivalence, repair records, dedup accounting |
| `tests/results/HITL-3/Batch-M/m5s4d1-single-source-io.txt` | Script transcript + source |
| `docs/design/cognition/m5s4d1-implementation-report.md` | This document |
| `conversation_history/HITL-3/Batch-M/session-log.md` | §29 appended (execution record) |

No files were deleted; accepted corpora and matrices were never overwritten
(digest-verified).

---

## 4. Design Rationale

**Why the config view is derived in `build()`.** The four IO config keys are dropped
from the specification carriage by an explicit, pinned surface tuple
(`_IO_CONTRACT_SURFACES`) applied only when a contract was actually derived. A
persona declaring no IO surfaces keeps its config verbatim — the dedup cannot erase
data that has no contract carriage.

**Why schema-wins union (F-4).** `io_schema.outputs.metadata` is the schema-level
declaration — the more specific surface — and wins shared keys;
`metadata_requirements` contributes its additional declared keys. The corpus-wide
loud scan found **zero value conflicts** (no key is declared with disagreeing
values across the two surfaces), so the precedence rule never overrides a declared
value in the accepted corpus. The A-2 primary/fallback derivation instead
**silently dropped** requirements-only keys for **16/16 personas** (details §6).

**Why sorted field lists.** `required_output_fields` (and required/optional field
lists) project canonically sorted — deterministic carriage, consistent with the
accepted A-2 handling of `required_fields`/`optional_fields`. Field expectation
lists are semantically unordered sets; sorted projection keeps prompts
byte-deterministic.

**Why losslessness is mandatory.** Single-sourcing drops whole config keys, so any
declaration the interpreter does not project would be silently destroyed. Every
uninterpreted declaration is therefore carried verbatim under `extra_declarations`
— at nested inputs/outputs/io_multiplicity level, and (added during this tranche's
validation) at io_schema top level. Absent for conforming declarations, so the
accepted-corpus contract shape is unchanged.

**Why the fallback top-level `metadata_expectations`.** A persona declaring
`metadata_requirements` without an `io_schema.outputs` section still gets its
metadata expectations carried exactly once (no double-carry when an output contract
exists).

**Why the renderer change is docstring-only.** The boundary translation surface
already projected the specification and the contract as separate sections; D-1
changes what the *builder* puts in them. Renderer code is untouched — no
translation-authority drift.

---

## 5. Primary Outcome — Answered with Evidence

**Directive question (D-tranche):** can the materialisation layer expose one
authoritative, information-complete carriage of the declared IO surfaces —
resolving F-4/F-8 — without grammar, authority, or provider-contract changes?

**Answer: YES — 160/160 pairs information-equivalent, strictly more contract
information, materially smaller prompts.**

1. **Single-source proof is total.** `io_single_sourced: 160/160` — the four IO
   surfaces are absent from every specification section (textual AND structural:
   spec config keys ∩ IO surfaces = ∅) and the IO CONTRACT is present with
   `required_output_fields` carried in 160/160.
2. **Information equivalence holds for every pair.** No A-2 contract surface lost
   (0/160), no shared-surface drift, declared cognition byte-identical (160/160),
   every A-2 spec config key accounted for in the contract. D-1 prompts carry
   **strictly more** contract information than A-2 (recovered metadata keys +
   `required_output_fields` carriage) while being smaller.
3. **The F-4 repair is real and corpus-wide.** 16/16 personas had
   metadata_requirements-only keys dropped by the A-2 derivation: 10 personas
   recovered `include_argument_weights` + `include_contradiction_map`; `critic`
   recovered `include_argument_weights` + `include_risk_score`; the 5 adversarial
   personas (adversarial_critic, chaos_monkey, devils_advocate, ethicist,
   red_team_operator) recovered `include_dissent`.
4. **The F-8 repair removes ~1.25k chars of duplication per prompt.** Specification
   dedup: **199,430 chars** removed corpus-wide (mean −1,246.4/pair, range
   −1,306..−1,184). Contract carriage growth: mean +153.3 chars/pair (range
   +118..+170) — the repaired information. Net prompt delta: **−174,900 chars**
   corpus-wide (mean −1,093.1/pair; A-2 mean 9,176.5 → D-1 mean 8,083.4 chars,
   −11.9%). D-1 is simultaneously **less verbose and more information-complete** —
   the correct precondition for any future tier work (G-ruling sequencing).
5. **The hypothesis chain holds without language changes.** No Chord/EBNF edit; all
   interpretation remains derived from existing grammar tokens; persona definitions
   untouched; declared cognition byte-identical to the accepted A-2 corpus.

---

## 6. Comparative Materialisation Analysis (AC-D1-2)

Full per-pair records in `comparison-d1-vs-a2.json`; narrative in
`comparison-d1-vs-a2.md`. Corpus-level:

| Measure | Result |
|---|---|
| Pairs compared | 160 (16 personas x Q1–Q10) |
| Prompts byte-identical to A-2 | 0/160 — **by design** (F-8 dedup) |
| Declared cognition byte-identical | **160/160** (re-baselined stability) |
| Information-equivalent | **160/160** |
| Contract surfaces lost vs A-2 | **0/160** |
| required_output_fields repaired into contract | **160/160** |
| Metadata keys recovered (F-4) | 16/16 personas (see §5.3) |
| Spec dedup (chars saved) | 199,430 corpus / mean 1,246.4 per pair |
| Contract growth (chars) | mean +153.3 per pair |
| Prompt size delta | −174,900 corpus / mean −1,093.1 per pair (−11.9%) |
| USER section (query lineage) identical | 160/160 |
| Accepted artefacts immutable | digest-verified (5 surfaces) |

Per-persona table, repair records and methodology are in
`comparison-d1-vs-a2.md`. No differentiation analysis was produced: persona
differentiation is carried by the byte-identical cognition and is unchanged by
construction; the D-1 mandate is carriage consolidation, and behavioural
evaluation remains gated (D-5 not authorised).

---

## 7. Determinism (AC-D1-3)

Methodology identical to the accepted M.5.4.A-2 standard
(`determinism-evidence-d1.json`):

| Mode | Result |
|---|---|
| Same-context double capture | 160/160 byte-identical; delegation identity identical |
| Cross-execution-context (`exec-m5s4d1-alt` / `req-m5s4d1-alt` / `trace-m5s4d1-alt`) | 160/160 byte-identical |
| Identity context-sensitivity | 160/160 delegation identities differ from canonical under the alternate context (D-8 correctly context-derived; not prompt content) |

Prompt generation is identity-independent, not merely identity-pinned.

---

## 8. EBA-P Conformance Review (AC-D1-4)

| Boundary | Owner | D-1 effect |
|---|---|---|
| Authority | Host | **None.** No host/chorais file touched. Delegation carriage verified 160/160 (`governance_schema_version: chorais-governance:1.0.0`, `delegation_counter == 1`, `actor_reference == <persona>@1.0.0`, safety violations none, delegated true) |
| Translation | Boundary | **Docstring only** (`cognition/provider/render.py`). No code change; translation behaviour unchanged |
| Capability | Engine | `cognition/prompt_builder/persona.py` — engine-internal capability construction: the engine now carries its own interpretation exactly once. No boundary crossing; `cognition/io/validator.py` still reads `model.config` directly (admission authority untouched — D-1 does not modify validation) |

- **No ownership drift**: no responsibility moved across boundaries (table above).
- **No authority duplication**: single execution path (M.5.3-ratified delegated
  chain verified in-suite); no second provider/transport/routing/retry authority.
- **No registry changes**: Registry Ownership, Capability Registry, Discovery,
  Admission, Precedence, Reference Ownership — all untouched per the ADR-0093
  registry amendment. The `io_contract` is builder-internal derived state, not a
  registry surface.
- **No grammar changes**: `chord/grammar/Chord.g4` untouched (in-suite assertion);
  `ioSchemaField` / `IO_SCHEMA` productions unchanged; all interpretation derived
  from existing grammar.

---

## 9. Validation Results vs Acceptance Criteria

| AC | Criterion | Result | Evidence |
|---|---|---|---|
| AC-D1-1 | Single-source proof | **PASS** — `io_single_sourced` 160/160; spec IO-free (text + structural); contract present; spec config `{}` for all 16 corpus personas | `matrix-d1.json`; suite `test_spec_io_free_and_contract_present_corpus_wide` |
| AC-D1-2 | 160/160 information-equivalent | **PASS** — cognition byte-identical 160/160; 0 lost surfaces; 0 shared drift; repairs recorded | `comparison-d1-vs-a2.json`; suite superset/union/recovery tests |
| AC-D1-3 | 100% determinism | **PASS** — 160/160 same-context + 160/160 cross-context byte-identical | `determinism-evidence-d1.json` |
| AC-D1-4 | No grammar/authority changes | **PASS** — grammar untouched; no chorais imports in amended modules; delegated chain unchanged; registry untouched | §8; suite assertions |
| AC-D1-5 | No provider execution | **PASS** — in-process capture backend only; OLLAMA env never read; hermetic-capture test passes with provider env vars set | §1; suite `test_capture_hermetic_to_provider_environment` |
| AC-D1-6 | Re-baselining documented | **PASS** — Appendix A records every amended A-2 test and retired assumption | Appendix A |

**Evidence script verdict:** `M.5.4.D-1 SINGLE-SOURCE IO VERDICT: PASS` (160/160
generated, deterministic, review-ready, single-sourced; 160/160 cross-context,
cognition-identical, info-equivalent, repaired; 0 failures; immutability verified).

**Test suites (22, single run):** S1 contracts (integration/golden/dark), S3
delegation (unit/integration/golden/dark), S6 renderer-query (unit/integration/
golden/dark), M.5 suites (`m5s1`, `m5s2`, `m5s3`, `m5s4a`, `m5s4a-q6-q10`,
`m5s4a2` incl. D-1 amendments, `m5s4d1` new), chorus/provider/transition
validation contracts, smoke — **561 passed, 0 failed**.

Linting: `ruff` is not installed in the environment (`No module named ruff`);
linting skipped — noted as an environment limitation, not a passing check.

**Rollback verification:** the working tree carries accumulated authorised M.5
tranche mutations; `git checkout HEAD --` is prohibited (would destroy prior
accepted tranches). Rollback for THIS tranche is surgical and limited to the §3
inventory: revert `cognition/prompt_builder/persona.py` (restore A-2 verbatim
config carriage + A-2 `_derive_io_contract` without union/extras/required-fields),
revert the `cognition/provider/render.py` docstring, revert the A-2 companion
amendments, delete `tests/test_hitl_3_batch_m_m5s4d1_single_source_io.py`,
`materialisations-d1/`, `matrix-d1.json`, `determinism-evidence-d1.json`,
`comparison-d1-vs-a2.{json,md}`, the transcript, this report and session-log §29.
The accepted corpora and matrices require no restoration (digest-verified
untouched).

---

## Appendix A — Evidence Re-Baselining (authorised amendments)

The D gate characterises D as **Implementation and Infrastructure**. D-1's
carriage change intentionally invalidates specific A-2 evidence assumptions; the
following amendments and retirements are recorded so no stale evidence survives.

### A.1 Amended tests

| Test (A-2 companion) | Amendment | Reason |
|---|---|---|
| `test_persona_specification_byte_stable_vs_baseline` | **Replaced** by `test_persona_cognition_byte_stable_and_io_single_sourced`: declared cognition byte-identical vs the accepted M.5.4.A baseline; four IO surface names asserted absent from the specification section | Full-section byte-stability is intentionally invalidated by F-8 dedup; the differentiation carrier (declared cognition) must remain byte-stable |
| `test_io_contract_projects_declared_surfaces_with_interpretations` | Extended: analyst recovered keys (`include_argument_weights`/`include_contradiction_map`/`include_risk_score` all `false`), `required_output_fields == ["input_payload","persona_id","prompt"]` (canonical sorted projection), spec config `{}`, spec section IO-free | D-1 repair assertions; strengthens the A-2 suite against regression |
| `test_io_contract_omitted_when_no_io_surfaces_declared` | Added: config view verbatim (`{"temperature": 0.2}`) when no contract derived | Pins the dedup's no-IO guard |
| Docstring (AC-A2-2 bullet) + declared-vs-evaluated comment | Re-baselining notes | Future readers must not expect full-section byte-stability |
| `_persona_spec_section` helper | Removed | Unused after the replacement |

### A.2 Retired assumptions

| Retired assumption | Replacement evidence |
|---|---|
| "PERSONA SPECIFICATION section is byte-stable against the accepted baseline (full section)" — A-2 AC-A2-2 | Cognition-scoped stability: declared cognition byte-identical 160/160 (`comparison-d1-vs-a2.json`); specification intentionally diverges (dedup, mean −1,246 chars/pair) |
| A-2 report: corpus personas "declare both metadata surfaces, agreeing" | **False as stated.** The declarations never conflict on shared keys (value-conflict scan: 0 conflicts) but the surfaces do not carry the same keys: 16/16 personas declare keys ONLY in `metadata_requirements` that `io_schema.outputs.metadata` lacks — and the A-2 primary/fallback derivation silently dropped them from the contract. Repaired by the D-1 union (schema wins shared keys; requirements contribute the rest) |
| "The derived contract carries the declared IO surfaces" — A-2 (implicit completeness) | Incomplete: the A-2 contract never carried `required_output_fields` at all (verified 16/16 in the accepted A-2 corpus) and dropped requirements-only metadata keys (16/16). D-1 contract carriage is now superset-verified against the accepted A-2 corpus (0 lost, 0 drift) and losslessly carries uninterpreted declarations under `extra_declarations` |
| A-2 interpreter docstring implicitly claimed general losslessness | Now true and tested: nested AND io_schema-top-level unknown declarations are carried verbatim (`test_extra_declarations_lossless_synthetic`); conforming-declaration contract shape unchanged |

No M.5.4.B evidence, M.5.4.C conclusions, or M.5.4.D gate rulings are affected:
the D-1 corpus is an infrastructure baseline; no behavioural claim rests on the
retired assumptions.

---

## 10. Mandatory Pause

**PAUSED.** D-2 (P1: `weights.dynamic_rules` engine-composed ownership), D-3 (P2:
trigger evaluation activation), D-4 (P4: tier-based projection) not commenced; D-5
(validation corpus) NOT authorised. No provider execution. No output.txt
artefacts. No behavioural scoring. No tier implementation. Awaiting tech-lead
review of the D-1 consolidation and the re-baselining appendix before any D-2
consideration.

---

**Prepared By:** Zed (GC)
**For:** fig (figurativelycthulhu, tech lead)
**Scope:** HITL-3 Batch M — Grammar Unification & Cognition Engine Integration