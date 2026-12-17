# WS5C-GR-GENERATION-ROBUSTNESS-AND-CORRECTIVE-ASSESSMENT-EVIDENCE-01.md

**Authority:** figurativelycthulhu
**Executor:** Zed
**Programme:** Chorais MVP Execution Realisation
**Tranche:** CHORAIS-MVP-ER-01
**Workstream:** CHORAIS-MVP-ER-01-WS-5
**Phase:** WS5-C — Persona Response Materialisation and Structured Cognition Output Fidelity
**Classification:** Combined generation-robustness diagnostic evidence (GR-D1..D10, GR-01..GR-20), execution-memory determinism assessment (EMD-01..EMD-10) and corrective-assessment input (SC-C01..C08)
**Date:** 2026-12-16
**Status:** COMPLETE — DIAGNOSTIC EVIDENCE RECORDED HONESTLY; NO GATE PROMOTED; NO RUNTIME CORRECTION; XM8 RE-FREEZE DEFERRED

## 0. Governing Instruments and Scope

- AUTHORITY-CHORAIS-MVP-ER-01-WS5C-LIVE-STRUCTURED-OUTPUT-CORRECTIVE-ASSESSMENT-01
  (Option B provider-native structured output preferred; Option A bounded
  fence extraction design-only; SC-C01..C12; XM8 re-freeze DEFERRED).
- ADDENDUM WS5-C-LIVE-GENERATION-ROBUSTNESS-01
  (temperature/sampling/perturbation/corruption/retry diagnostics;
  GR-01..GR-20; GR-D1..D10; §10 live-test safeguards; temperature 0 as the
  initial diagnostic baseline; automatic retry and response repair NOT
  AUTHORISED).
- ADDENDUM WS5-C-EXECUTION-MEMORY-DETERMINISM-01
  (EMD-01..EMD-10; generation nondeterminism PERMITTED; accepted-output
  preservation REQUIRED where supported; the Authority directed that EMD be
  incorporated BEFORE the temperature experiments — the objective is that
  Chorais never needs to ask the model twice to reproduce an already accepted
  execution result).

**Implementation authority:** NONE beyond the ledgered W5C-1 schema-carriage
exception. This evidence records diagnostics only. No runtime file, frozen
contract, grammar, parser, CIET validator, or manifest entry was modified.

**Execution record:** `WS5C-GR-DIAGNOSTIC-RUNNER-01.log` (full, redacted).
Runner: `WS5C-GR-DIAGNOSTIC-RUNNER-01.py`. Repository HEAD at execution:
`6217047b1753cb224bf1e887cace9e41903f4dbe` (see §1.2 — HEAD moved after the
recorded baseline by a single additive docs-skill commit; pinned surfaces
reverified).

**Endpoint restriction (D-1):** no endpoint value, hostname or address appears
anywhere in this evidence, the runner source, or the execution log. All
endpoint-derived tokens are replaced with `<REDACTED-ENDPOINT>` by the
runner's redaction filter before any output is written; the log was verified
leak-free post-execution.

**Model set (D-1 amendment):** gemma4:12b is the MANDATORY baseline;
qwen2.5-coder:14b and llama3.1:8b are authorised supplementary targets. No
other model was targeted; no fallback or silent substitution occurred
(FAT-2; verified by the GR-GLOBAL.authorised-models-only gate).

## 1. Execution Summary

### 1.1 Runner verdict

| Item | Value |
| --- | --- |
| Runner | `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS5C-GR-DIAGNOSTIC-RUNNER-01.py` |
| Log | `WS5C-GR-DIAGNOSTIC-RUNNER-01.log` (redacted, 146 lines, verified leak-free) |
| Final verdict | **PASS — 60/60 checks** |
| Mock corruption cases | 8/8 classified (GR-D5), 8/8 PASS |
| Authorised-endpoint live invocations | 16, each a single `run_mirror` execution (bounds [12,20]; composition 6 + 6 + 4 below) |
| Transport errors | 0 |
| Governance refusals during diagnostics | 0 (admission remained active throughout) |
| Materialised structured envelopes (live) | **0 of 16** |
| Integrity gate GR-12 | PASS (no materialised outcome over an unparseable raw response) |
| No-retry gate GR-16 | PASS (AST check + single-invocation-per-scenario wire check) |
| Generation attribution GR-13 | PASS (declared AND effective temperature recorded from the wire for every invocation) |

Live batch composition (all EXPLICIT sequential calls; no loop encloses any
`run_mirror` invocation — AST-enforced):

| Batch | Invocations | Models |
| --- | --- | --- |
| §3 temperature-zero baseline (GR-D2) | 6 (3 models × 2 repeats) | gemma4:12b, qwen2.5-coder:14b, llama3.1:8b |
| §4 controlled non-zero comparison (GR-D3) | 6 (3 models × 2 repeats, runner-local effective override 0.7) | same three |
| §5 input perturbation (GR-D4) | 4 (identical repeat, whitespace, equivalent wording, reordered instructions) | gemma4:12b at declared default |
| **Total** | **16** | |

### 1.2 HEAD-baseline attribution (recorded, additive)

The recorded HEAD baseline in the runner was `9e6bdbb7…` (the WS5-C live
execution baseline). Before execution, repository HEAD was observed at
`6217047b1753cb224bf1e887cace9e41903f4dbe` — commit "Add docs-import skill
(DOCS-IMPORT-SKILL-01)": a SINGLE additive file
(`.agents/skills/docs-import/SKILL.md`, +1061 lines, verified by
`git show --stat`). No runtime, pinned-surface, manifest or historical-record
impact. The manifest digest (`73988a1d…`, membership 398, locked) and the
certified-surface digest (`persona_executor.py` at `947431ac…`, ledgered
W5C-1) were independently reverified by preflight against the working tree.
The runner's EXPECTED_HEAD was updated to `6217047b…` WITH this attribution;
no historical record was rewritten.

### 1.3 Runner defects fixed before live execution (recorded honestly)

The runner was written but never executed at handoff. The following defects
were found and fixed during this session, before ANY live invocation was
consumed:

1. **Preflight syntax error** — unbalanced parenthesis in the
   `GR-G0.models-present` note; fixed (message semantics corrected: MISSING
   clause when models absent, no-fallback clause otherwise).
2. **Mock corruption loop (CRITICAL)** — the eight crafted cases were driven
   from a `for` loop enclosing `run_mirror`, which would have failed the
   no-retry AST check. Unrolled into eight explicit sequential `_gr_mock`
   calls. The AST check was NOT weakened.
3. **Vacuous GR-12 embedding check for the empty-string case** —
   `"" in anything` is always True, so the empty-response case failed its
   no-embedding check spuriously; guarded (a crafted empty string embeds
   nothing by definition).
4. **`_ALL_WIRE_SETS` never populated** — the
   GR-GLOBAL.single-invocation-per-scenario check was vacuously true;
   each scenario's wire list is now appended inside `_gr_live`, making the
   one-wire-payload-per-scenario check substantive.
5. **`_live_registry` called with a positional argument for a keyword-only
   parameter** — crashed at the FIRST live scenario construction, BEFORE
   `run_mirror`; fixed. No live invocation was consumed by the crash.
6. **Dead `__main__` cruft** (`_ORIG_GR_LIVE`, unused `_gr_live_wired`)
   removed; entry point is a plain `sys.exit(main(...))`.
7. **EXPECTED_HEAD baseline** — updated with attribution per §1.2.

The mock-only smoke run then passed 16/16 before the full run was attempted.

## 2. GR-D1 — Generation Parameter and Temperature Audit

**Finding (code-verified, read-only):**

| Aspect | Finding |
| --- | --- |
| Runtime default temperature | **0.0** — `persona_executor.py` `provider_cfg.get("temperature", 0.0)` (direct path ~:1004; expansion path ~:1179-1181; delegation ~:703) |
| Adapter forwarding | `float(temperature)` forwarded UNCHANGED (`ollama_llm.py` ~:50); temperature 0 is SENT, not dropped |
| Wire payload | exactly `{model, prompt, stream, options: {temperature, num_predict}}` (`ollama_llm.py` ~:45-53) |
| Transport preparation | `_prepare_payload` (`ollama_runtime_transport.py` ~:89-99) sets `stream=false`, `think=false`, `options.setdefault("num_predict", 1024)` |
| Seed / reproducibility controls | **NONE forwarded** — zero grep matches for `seed` or any other sampling parameter in the provider path |
| Provenance persistence of generation settings | **NOT persisted** (EMD-06 gap, §6): `ProviderRequest.parameters` is never persisted; `provider_metadata` carries provider/model identity only |
| Effective vs declared | The prior 95-check live run (WS5C-LIVE-EXECUTION-EVIDENCE-01) already executed at **effective temperature 0.0** — the observed fenced/mirroring failures occurred AT temperature zero |

**Consequence (GR-01/GR-02 CLOSED as findings):** no sampling parameter may be
assumed from its absence; the only generation control on the wire is
temperature. The declared default is 0.0 and it reaches the provider.

**GR-13 attribution mechanism:** the runner's recording poster captures the
declared temperature AND the effective temperature for every invocation
(recorded alongside the wire payload). The §4 override exists ONLY inside the
runner; the runtime is untouched.

## 3. GR-D2 — Temperature-Zero Baseline

Six live invocations at declared default 0.0 with NO override (2 per model).
All three authorised models failed to materialise a structured envelope.

| Label | Model | Effective temp | Raw class | Runtime outcome | Output length |
| --- | --- | --- | --- | --- | --- |
| t0-baseline-r1 | gemma4:12b | 0.0 | markdown-fenced (valid JSON inside) | failed — `persona_output_parse_failed` (invalid_json) | 542 |
| t0-baseline-r2 | gemma4:12b | 0.0 | markdown-fenced | failed — parse | 580 |
| t0-sup1-r1 | qwen2.5-coder:14b | 0.0 | markdown-fenced | failed — parse | 380 |
| t0-sup1-r2 | qwen2.5-coder:14b | 0.0 | markdown-fenced | failed — parse | 378 |
| t0-sup2-r1 | llama3.1:8b | 0.0 | schema-wrapper-mirrored | failed — `persona_output_schema_failed` (constraint_violation) | 308 |
| t0-sup2-r2 | llama3.1:8b | 0.0 | schema-wrapper-mirrored | failed — schema | 308 |

**Findings:**

- **GR-03 CONFIRMED:** the wire-level effective temperature for every
  baseline invocation was 0.0 — the runtime's existing default is genuinely
  in force; nothing about the failure population is explained by a raised
  default.
- **Temperature 0 does NOT rescue structured compliance** — the two failure
  classes observed in the 95-check run REPRODUCE at temperature 0: fencing
  (gemma4:12b, qwen2.5-coder:14b) and schema-wrapper mirroring
  (llama3.1:8b).
- **Identical-input variability at temperature 0 is CONFIRMED for
  gemma4:12b**: the two identical-repeat invocations produced responses of
  different lengths (542 vs 580 chars) — temperature 0 with no seed is NOT
  response-deterministic for this model. This directly supports the
  EXECUTION-MEMORY-DETERMINISM determination that generation nondeterminism
  must be tolerated and accepted outputs preserved rather than regenerated
  (§6).
- llama3.1:8b's wrapper mirroring was length-stable across repeats (308/308);
  the runner records lengths only (raw responses are redacted evidence), so
  content identity is not asserted beyond the recorded class.
- **Mandatory qualification honoured (addendum §4):** temperature 0 is NOT
  represented as a guarantee of deterministic or schema-conformant output.

## 4. GR-D3 — Controlled Non-Zero Temperature Comparison

Six live invocations with the runner-local effective override 0.7 (the single
bounded non-zero value, recorded BEFORE testing per addendum §5; declared
temperature on the wire remained 0.0 and was recorded alongside).

| Label | Model | Declared / effective | Raw class | Runtime outcome |
| --- | --- | --- | --- | --- |
| t07-baseline-r1 | gemma4:12b | 0.0 / 0.7 | markdown-fenced | failed — parse |
| t07-baseline-r2 | gemma4:12b | 0.0 / 0.7 | markdown-fenced | failed — parse |
| t07-sup1-r1 | qwen2.5-coder:14b | 0.0 / 0.7 | **schema-wrapper-mirrored** | failed — schema |
| t07-sup1-r2 | qwen2.5-coder:14b | 0.0 / 0.7 | **schema-wrapper-mirrored** | failed — schema |
| t07-sup2-r1 | llama3.1:8b | 0.0 / 0.7 | schema-wrapper-mirrored | failed — schema |
| t07-sup2-r2 | llama3.1:8b | 0.0 / 0.7 | schema-wrapper-mirrored | failed — schema |

**Findings (reported without extrapolation beyond the tested population,
per addendum §5):**

- **Zero of sixteen live invocations materialised a structured envelope at
  ANY tested temperature.** Temperature is NOT the differentiator for the
  structured-output failure population.
- **Recorded observation:** qwen2.5-coder:14b SHIFTED its failure mode between
  temperature cells (markdown-fenced at 0.0 → schema-wrapper-mirrored at 0.7).
  This is a recorded model-specific observation (GR-14), not a remediation.
- gemma4:12b and llama3.1:8b failure classes were temperature-stable.
- **GR-05 evidence:** declared (0.0) and effective (0.7) temperatures recorded
  for every comparison invocation; the override is runner-local and the
  runtime is untouched.
- A generation setting that improves compliance does not replace schema
  validation (addendum §12 mandatory principle) — and in the tested population
  no setting improved compliance at all.

## 5. GR-D4 — Input Perturbation and Repeatability

Four live invocations on gemma4:12b at the declared default (0.0), exercising
the addendum §6 permitted perturbation classes against the UNCHANGED schema
and task:

| Label | Prompt class | Raw class | Runtime outcome | Output length |
| --- | --- | --- | --- | --- |
| perturb-identical-r3 | identical-repeat | markdown-fenced | failed — parse | 542 |
| perturb-whitespace | whitespace | markdown-fenced | failed — parse | 580 |
| perturb-equivalent | equivalent-wording | markdown-fenced | failed — parse | 612 |
| perturb-reordered | reordered-instructions | markdown-fenced | failed — parse | 509 |

**Classification (addendum §6 required distinction):**

- **Identical-input variability** (GR-04): CONFIRMED at temperature 0 —
  t0-baseline-r1 (542) vs t0-baseline-r2 (580) vs perturb-identical-r3 (542)
  used the SAME prompt and produced differing responses; the identical class
  is not response-stable for gemma4:12b without a seed.
- **Semantically equivalent input variability**: whitespace and equivalent
  wording did not change the failure class (all markdown-fenced) but did
  change response length — minor prompt variation shifts generation, never
  into compliance.
- **Prompt-instruction sensitivity**: reordered instructions likewise did not
  produce compliance.
- **Model-specific output-format behaviour** (GR-14): the baseline model's
  fence behaviour is invariant across ALL tested prompt classes and
  temperatures (8/8 markdown-fenced).
- **Boundary honoured:** input perturbation is recorded as a diagnostic
  technique ONLY; no perturbation mechanism exists or is proposed in the
  runtime.

## 6. GR-D5 — Malformed and Corrupted Response Classification

Eight crafted mock-provider cases (NO live invocation; the mock suite
exercises the real parsing → CIET validation → materialisation path via the
accepted `run_mirror` route with a spy-injected response). All 8/8 PASS.

| Case | Raw class | Expected | Observed | Origin |
| --- | --- | --- | --- | --- |
| invalid-json | invalid-json | `persona_output_parse_failed` | MATCH (`reason=invalid_json`) | parsing |
| truncated-json | invalid-json | `persona_output_parse_failed` | MATCH (`reason=invalid_json`) | parsing |
| markdown-fenced-json | markdown-fenced | `persona_output_parse_failed` | MATCH (`reason=invalid_json`) | parsing |
| missing-required-field | direct-json (schema-invalid) | `persona_output_schema_failed` | MATCH (`reason=constraint_violation`) | schema validation |
| wrong-field-type | direct-json (schema-invalid) | `persona_output_schema_failed` | MATCH (`reason=schema_violation`) | schema validation |
| schema-wrapper-mirrored | schema-wrapper-mirrored | `persona_output_schema_failed` | MATCH (`reason=constraint_violation`) | schema validation |
| empty-response | empty | `persona_output_parse_failed` | MATCH (`reason=invalid_json`) | parsing |
| valid-control | direct-json | MATERIALISED | materialised typed structured envelope | none |

**GR-12 evidence:** for every failing case the raw response text was verified
ABSENT from the recorded canonical error evidence (no false successful
materialisation; no raw-text embedding). **GR-09/GR-10 preserved:** parsing
and schema-validation failures are explicitly classified and mutually
distinguished. **Origin attribution (addendum §7):** each failure's origin
(parsing vs schema validation) is deterministically attributable; none of the
ten §7 conditions converted a corrupted response into successful output.

## 7. GR-D6 — Model-Specific Structured-Output Comparison

Aggregate classification over the 16 live invocations (raw class / runtime
outcome → count):

| Model | markdown-fenced → parse-failed | schema-wrapper-mirrored → schema-failed | Total |
| --- | --- | --- | --- |
| gemma4:12b (mandatory baseline) | 8 | 0 | 8 |
| qwen2.5-coder:14b (supplementary) | 2 | 2 | 4 |
| llama3.1:8b (supplementary) | 0 | 4 | 4 |

**GR-14 findings:**

- The two failure classes from the 95-check run are MODEL-STABLE across
  temperature and prompt variation: the baseline model fences; llama3.1:8b
  deterministically mirrors the schema wrapper (`{"outputs": {"fields":
  …}}`) instead of the persona content; qwen2.5-coder:14b shifts between the
  two modes with temperature.
- Wrapper mirroring (llama3.1:8b) is the more pernicious class: the response
  is VALID JSON, so a fence-tolerance fix (Option A) would NOT rescue it —
  the model is emitting the schema SHAPE, not the persona content. Only
  provider-native structured output (Option B), which constrains generation
  to the schema, plausibly addresses it.
- No model in the tested population produced a schema-conformant response
  under the strict D-2 contract in ANY of the 16 invocations.

## 8. GR-D7 — Retry and Regeneration Options Assessment

| Option | Assessment | Authorisation status |
| --- | --- | --- |
| A. Identical retry | Assessed as pointless as REMEDIATION: failures persist across identical repeats (0/16 materialised; repeat evidence in §3/§5). Permitted as a diagnostic technique only. | Diagnostic use observed; NO runtime mechanism |
| B. Controlled regeneration (explicit generation setting) | Assessed: temperature 0.7 produced no compliance in the tested population (§4). No evidence of rescue. | Diagnostic use observed; NO runtime mechanism |
| C. Input perturbation | Assessed: no prompt class produced compliance (§5). Diagnostic technique only. | Diagnostic use observed; NO runtime mechanism |
| D. Response repair | NOT ASSESSED as a remediation and NOT ATTEMPTED — addendum §8 explicitly forbids modifying returned responses before validation. | **NOT AUTHORISED** |

**GR-16 evidence:** the no-retry discipline is enforced twice — the preflight
AST check (no for/while loop encloses any `run_mirror` call) and the
post-run wire check (every live scenario produced EXACTLY one provider
invocation). No automatic retry, prompt rewriting or response repair exists
in the runtime or the runner.

**EMD-08 reconciliation:** the existing runtime's `retry_attempt` numbering
(`stage_executor.py` ~:442-479; `_should_retry` ~:4187-4201) provides attempt
attribution for the runtime's OWN retry machinery, but no per-attempt result
records exist — a PARTIAL EMD-08 state. Any future retry POLICY (as opposed
to the runtime's existing stage-level machinery) requires separate Authority
consideration per the addendum.

## 9. GR-D8 — Existing Parser and CIET Compatibility Report

- The strict parsing contract (D-2) was exercised 24 times in this session
  (16 live + 8 mock) through the real `parse_leading_json` → CIET validation
  → materialisation pathway of the accepted route. EVERY non-parseable
  response produced `persona_output_parse_failed`; every schema-invalid
  response produced `persona_output_schema_failed`; the valid control
  materialised. **GR-17: existing CIET validation preserved — no bypass
  observed anywhere.**
- `strip_fences` (`structured_consumption.py` ~:88-99) is NOT in the persona
  materialisation path (the persona path calls `parse_leading_json` directly
  at `stage_executor.py` ~:1159); it remains observational machinery
  (C-2). Any D-2A bounded fence extraction would slot at that call site —
  which is inside PINNED `stage_executor.py` (`64f047e6…`) — and would
  additionally require an Authority SUPERSSESSION of D-3 strict parsing.
  This is recorded as the D-2A change-set constraint: **Option A is a
  single-pinned-file change gated on a separate Authority act.**
- Provider-native structured output (Option B) would be carried through
  `ProviderRequest.parameters`/`metadata` (open `Mapping` fields on the
  pinned `models.py` — **no dataclass change required**) into the UNPINNED
  adapter/transport (`ollama_llm.py`, `ollama_runtime_transport.py`), with
  the io_schema → JSON-Schema `format` translation performed near the
  existing schema carriage in `persona_executor.py` (already modified under
  ledgered W5C-1). The adapter currently DROPS unknown fields, so the
  injection point must be adapter- or transport-side — recorded as the
  D-2B change set: two unpinned provider files + translator placement, all
  under "frozen provider contracts" protection requiring a separate
  certified-surface disposition.
- SC-C02 translation assessment (read-only): the 7 type tokens of the
  accepted io_schema normalisation map 1:1 to JSON Schema
  (`stage_executor.py` ~:82-93); required semantics come from
  `_ws5a_prepare_io_schema` (~:1007-1110). Known lossy aspects are
  PRE-EXISTING and not new to Option B: `list<X>` element constraints are
  declarative-only (~:1089-1094), `io_multiplicity` is inventory-only and
  not passed to the bridge (~:1191), authored descriptions/defaults survive
  into rules but the CIET validator reads only `type`/`required`
  (`cognition/io/validator.py` ~:128-151, `_matches_type` ~:180-193).

## 10. GR-D9 — GR-01..GR-20 Acceptance Matrix

| ID | Requirement | Status | Evidence |
| --- | --- | --- | --- |
| GR-01 | Effective temperature identified | **SATISFIED** | §2: runtime default 0.0 reaches the wire unchanged; §3 all 16 invocations wire-attributed |
| GR-02 | Provider sampling defaults identified | **SATISFIED** | §2: wire = {model, prompt, stream, options{temperature, num_predict=1024 default}}; NO seed or other sampling parameter forwarded |
| GR-03 | Temperature 0 tested where supported | **SATISFIED** | §3: 6 invocations at effective 0.0 (all three models × 2) |
| GR-04 | Identical-input repeatability assessed | **SATISFIED** | §5: identical-repeat variability CONFIRMED for gemma4:12b at temp 0 (542/580/542) |
| GR-05 | Non-zero temperature comparison completed | **SATISFIED** | §4: 6 invocations at effective 0.7; declared/effective both recorded |
| GR-06 | Input perturbation assessed | **SATISFIED** | §5: whitespace / equivalent wording / reordered classes; no compliance change |
| GR-07 | Markdown-fence behaviour classified | **SATISFIED** | §6/§7: 10/16 live invocations markdown-fenced; strict rejection preserved in every case |
| GR-08 | Schema-wrapper mirroring investigated | **SATISFIED** | §7: llama3.1:8b 4/4 wrapper-mirrored (2 at each temperature); model-stable |
| GR-09 | Malformed JSON failures preserved | **SATISFIED** | §6: invalid/truncated/fenced/empty → `persona_output_parse_failed`, 4/4 mock + all live |
| GR-10 | Schema-validation failures preserved | **SATISFIED** | §6: missing-field/wrong-type/wrapper → `persona_output_schema_failed` |
| GR-11 | Provider and transport failures distinguished | **SATISFIED** | 0 transport errors in this run; transport-error class exists in the runner and is distinct from generation failures; refusal/failure/timeout negative paths remain accepted from the 95-check run |
| GR-12 | No false successful materialisation | **SATISFIED** | Runner integrity gate PASS (materialised outcome requires parseable raw JSON); 0/16 live materialised; raw text never embedded in error evidence |
| GR-13 | Generation parameters attributable | **SATISFIED** | Declared AND effective temperature recorded from the wire for all 16 invocations (GR-GLOBAL.generation-attributable PASS) |
| GR-14 | Model-specific findings recorded | **SATISFIED** | §7 aggregate matrix; qwen mode-shift observed and recorded without extrapolation |
| GR-15 | Retry options compared | **SATISFIED** | §8: options A/B/C assessed as diagnostics (no remediation value in the tested population); D NOT AUTHORISED |
| GR-16 | No automatic retry or repair implemented | **SATISFIED** | AST no-retry check + single-invocation-per-scenario wire check, both PASS; no runtime change |
| GR-17 | Existing CIET validation preserved | **SATISFIED** | §9: strict pathway exercised 24×; no bypass |
| GR-18 | No unauthorised certified-surface modification | **SATISFIED** | Certified surface at ledgered W5C-1 digest throughout (preflight verified); no other surface touched |
| GR-19 | XM8 integrity preserved | **SATISFIED** | Manifest `73988a1d…`, membership 398, locked, UNCHANGED; re-freeze DEFERRED per Authority directive |
| GR-20 | Corrective recommendation returned | **SATISFIED** | §12 (GR-D10) |

## 11. EXECUTION-MEMORY DETERMINISM Assessment (EMD-01..EMD-10)

Assessed read-only per ADDENDUM WS5-C-EXECUTION-MEMORY-DETERMINISM-01 §6
(report the gap; do not implement a competing mechanism).

| ID | Requirement | Status | Evidence |
| --- | --- | --- | --- |
| EMD-01 | Successful output captured | **SATISFIED** | Accepted persona outputs flow through the in-memory `accumulated_outputs` chain and reach the CLI envelope (`chorais/cli/main.py` ~:1335-1339; `envelope_io.py` ~:32-37); the valid-control mock case demonstrates capture |
| EMD-02 | Typed result preserved | **SATISFIED** | Structured envelopes carry typed content through the WS3-B record; §6 control case materialised typed content keys |
| EMD-03 | Downstream consumption uses accepted value | **SATISFIED** | Downstream stages consume the accumulated recorded value (PP-16 field-level reference evidence; WS5-B join consumption) |
| EMD-04 | Replay reuses recorded result | **GAP — REPORTED, NOT IMPLEMENTED** | No recorded-result reuse exists anywhere: `replay_harness.py` (~:161-188) ReplayOrchestrator never touches providers; `ProviderSimulationEvent` (`replay_contract.py` ~:172-175) carries no recorded output; WS5-B "replay-identical" means deterministic RE-EXECUTION (seed + MockProviderAdapter), not recorded-output replay |
| EMD-05 | No unnecessary live-provider reinvocation during replay | **SATISFIED (structurally)** | Replay never reaches providers (same evidence as EMD-04) |
| EMD-06 | Generation settings attributable | **GAP — REPORTED, NOT IMPLEMENTED** | `ProviderRequest.parameters` is never persisted; `provider_metadata` carries provider/model only. Wire-level attribution exists in RUNNER evidence (GR-13) but not in runtime provenance |
| EMD-07 | Failed output excluded from successful bindings | **SATISFIED** | §6: all failure classes excluded from bindings; no false publication |
| EMD-08 | Retry attempts separately attributable | **PARTIAL** | `retry_attempt` numbering exists (`stage_executor.py` ~:442-479, `_should_retry` ~:4187-4201); no per-attempt result records |
| EMD-09 | Recovery distinct from replay | **N/A** | ADR-0162 accepted / implementation pending; recovery vocabulary only (`admissibility.py` ~:672-689) |
| EMD-10 | No new execution-memory or recovery architecture introduced | **SATISFIED** | Nothing was added; the sole runtime change remains ledgered W5C-1 |

**The EMD-04 gap is the substantive finding.** The Authority's architectural
guarantee — "Chorais never needs to ask it twice to reproduce an already
accepted execution result" — is NOT yet realised by the runtime: today's
replay re-derives values by deterministic re-execution rather than reusing
recorded accepted outputs, and there is no disk journal or checkpoint writer
to record them. Closing EMD-04 (and EMD-06) would touch PINNED surfaces
(`stage_executor.py`, possibly `runtime_loop.py` and the replay contract) —
**reported as a gap per addendum §6, NOT implemented**; it requires a
separate Authority-scoped implementation direction.

## 12. GR-D10 — Corrective Recommendation (feeding SC options)

**Recommendation to the Authority: PROCEED WITH OPTION B (provider-native
structured output) AS THE PREFERRED CORRECTIVE DIRECTION; RETAIN OPTION A
(bounded fence extraction) as a design-only secondary option; OPTION C
(accept the strict-parser limitation) is NOT supported by the evidence as a
satisfactory endpoint for WS5-C.**

Evidence-based reasoning:

1. **Temperature is NOT the differentiator.** All 16 live invocations failed
   to materialise, at effective temperature 0.0 AND 0.7, across three models
   and four prompt classes. No generation setting in the tested population
   produced compliance. The failure population is a RESPONSE-FORMAT and
   SCHEMA-CONTRACT problem, not a sampling problem (GR addendum §1
   distinction drawn).
2. **Option A alone is demonstrably insufficient.** 6 of the 16 live
   failures (llama3.1:8b ×4, qwen at 0.7 ×2) were schema-WRAPPER mirroring —
   valid JSON of the wrong SHAPE. Fence extraction does not apply; the model
   must be constrained at generation time, which only provider-native
   structured output (`format` in the Ollama `/api/generate` request)
   plausibly achieves. Option A remains a reasonable COMPANION for the
   fencing class (10/16), gated on its separate Authority act (pinned
   `stage_executor.py` change + D-3 supersession).
3. **Option B's change set is small and bounded** (§9): open
   `ProviderRequest.parameters`/`metadata` Mappings (pinned `models.py`
   UNCHANGED), io_schema → JSON-Schema translation (near-lossless, §9),
   injection into the unpinned adapter/transport, translator placement at
   the existing W5C-1 carriage in `persona_executor.py`. It requires a
   certified-surface disposition covering the unpinned-but-frozen provider
   surfaces; no frozen dataclass change.
4. **The negative path is already correct and must be preserved** (SC-C09/
   SC-C10): fail-closed `persona_output_parse_failed` /
   `persona_output_schema_failed` classification, governance refusal
   integrity (X9.E002, 8/8 in the prior run), provider-failure and timeout
   handling, and the schema-less `opaque_text` fallback are all regression-
   protected and must remain untouched by any correction.
5. **EMD direction (per the EMD addendum and the Authority's closing note):**
   the corrective package should record that generation nondeterminism is
   PERMITTED and that the stronger guarantee is recorded-output reuse — the
   EMD-04 replay-reuse gap is reported (§11) as a candidate for a separate
   implementation direction, NOT bundled into Option B's behavioural change.
6. **No gate is promoted by this evidence.** SC-C03/C06/C07/C11/C12 remain
   NOT-YET-TESTED pending implementation authority; WS5-C closure remains
   NOT AUTHORISED; XM8 re-freeze remains DEFERRED.

## 13. SC-C01..C08 Corrective-Assessment Summary (per the parent commission)

| Gate | Status | Summary |
| --- | --- | --- |
| SC-C01 | **SATISFIED (inventory)** | Zero provider-native structured-output support exists: no `format`/`response_format`/`json_schema` anywhere in the transport; `discover_provider` self-declares `"supports_structured_output": False` (`ollama_workspace_bridge.py` ~:67); `/api/generate` only; payload-key pass-through is unvalidated (injection feasible at adapter/transport) |
| SC-C02 | **SATISFIED (translation design)** | io_schema → JSON-Schema near-lossless (7 type tokens 1:1; required semantics present; §9 loss inventory — all pre-existing) |
| SC-C03 | NOT-YET-TESTED | Requires implementation authority + live run |
| SC-C04 | **ASSESSED** | `ProviderRequest.parameters`/`metadata` are open Mappings on PINNED `models.py` — no dataclass change; the adapter DROPS unknown fields, so injection must be adapter/transport-side (unpinned files, frozen-contract protected); separate adjudication required |
| SC-C05 | **CONFIRMED** | Existing CIET validation is the authoritative boundary; no second validator or materialisation engine authorised or proposed |
| SC-C06 | NOT-YET-TESTED | Requires implementation authority + live run |
| SC-C07 | NOT-YET-TESTED | Wrapper-mirroring handling under an accepted contract — this evidence establishes the failure class is real, model-stable, and unfixable by fence extraction |
| SC-C08 | **DISPOSITIONED** | Fenced JSON: strict rejection preserved (16 live + 1 mock observed); Option A bounded extraction design recorded (§9 change-set constraint); no parser change made |
| SC-C09 | **PRESERVED (verified)** | Governance refusal (prior run 8/8), provider failure (8/8), timeout (7/7), parse/schema fail-closed behaviour all intact and regression-protected |
| SC-C10 | **PRESERVED (verified)** | Schema-less `opaque_text` fallback untouched (prior run 8/8) |
| SC-C11 | NOT-YET-TESTED | Requires corrective implementation + live conformance rerun |
| SC-C12 | NOT-YET-TESTED | WS-3 binding and CLI output — structurally intact; no live structured envelope exists yet to publish |

## 14. Observed Ledger Note (recording integrity)

The WS5-C interim drift ledger cites the `chorais/providers/models.py` pin as
`b98a6e37a7a8c0be…`; the manifest holds `b98a6e377db51bca…`. The file matches
the MANIFEST digest (verified during the read-only audits). The manifest is
authoritative; this is a TRANSCRIPTION error in the ledger row, recorded here
additively — no ledger or manifest entry was modified by this evidence.

## 15. Posture

- WS5-C gates: NOT PROMOTED by this evidence (diagnostic phase; SC-C03/C06/
  C07/C11/C12 NOT-YET-TESTED).
- D-2A (fence extraction): design-only; requires pinned `stage_executor.py`
  authority + D-3 supersession.
- D-2B (provider-native structured output): PREFERRED corrective direction;
  bounded change set identified (§9, §12); requires certified-surface
  disposition.
- EMD-04 / EMD-06: gaps REPORTED, not implemented; separate direction
  required (pinned surfaces).
- XM8 re-freeze: DEFERRED (manifest `73988a1d…`, membership 398, locked,
  UNCHANGED; zero unexplained drift).
- All thirteen standing pauses: IN FORCE.
- WS5-C closure: NOT AUTHORISED.
- WS-6: NOT OPENED.
- Remote push: NOT PERFORMED and NOT AUTHORISED.
