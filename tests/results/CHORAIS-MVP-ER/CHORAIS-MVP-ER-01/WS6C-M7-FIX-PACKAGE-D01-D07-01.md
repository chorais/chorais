# WS6C M7-FIX Consolidated Corrective Return Package (D01–D07)

Executor: Zed (FM-M7 Fugue-Fast)
Programme: CHORAIS-MVP-ER-01 · Workstream WS-6 · Phase WS6-C · Milestone M7 (correction cycle)
Governing instruments:
- AUTHORITY-CHORAIS-MVP-ER-01-WS6C-CERTIFIED-IMPLEMENTATION-AND-MILESTONE-EXECUTION-COMMISSION-01
- AUTHORITY-CHORAIS-MVP-ER-01-WS6C-M7-LIVE-ACCEPTANCE-REGRESSION-AND-PRESERVATION-CHECKLIST-01
- AUTHORITY-CHORAIS-MVP-ER-01-WS6C-M7-CORRECTIVE-DISPOSITION-01 (verbatim copy: `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/AUTHORITY-CHORAIS-MVP-ER-01-WS6C-M7-CORRECTIVE-DISPOSITION-01.md`)

Status: CORRECTION COMPLETE — all FIX-C gates PASS, all 20 M7 gates PASS live, final regression GREEN. **WS6-C implementation acceptance and closure remain AUTHORITY-RESERVED.** No manifest re-freeze, no XM7 re-pin, no remote push.

---

## D01 — Certified-Surface Correction Report

### Original failure (preserved)

The original M7 live attempt (`WS6C-M7-LIVE-RUNNER-OUTPUT-01.txt`, preserved unmodified; 5 batch logs) demonstrated 13/20 gates but failed 7 live gates because the WS5-C single-object native-format contract constrained the provider to ONE JSON object, structurally blocking live R-28 multiple-output materialisation. This was an integration-contract limitation, not an R-28 materialisation defect.

### Authority decision implemented

Option A — narrow certified-surface exception for `chorais/runtime/persona_executor.py`, region `_io_schema_to_native_format` plus the minimum directly associated prompt-format construction. Options B (reclassification) and C (single-output live variant) were NOT implemented, per disposition §2.

### Single-output native schema (unchanged, byte-identical)

```json
{"type": "object", "properties": {...}, "required": [...]}
```
plus prompt instruction "You must respond with a single JSON object and no other text." — byte-identical to the accepted WS5-C contract (FIX-C02).

### Multiple-output native representation (selected approach)

For an explicitly authored `io_schema.outputs.multiplicity: "multiple"` declaration:

```json
{"type": "array", "items": {"type": "object", "properties": {...}, "required": [... ]}}
```
plus prompt instruction "You must respond with a JSON array of output documents and no other text. Each document must be a JSON object conforming exactly to this authored output schema…". Deterministic selection: schemas without exactly that declaration take the unchanged single-object path; a non-string multiplicity declaration fails closed (`PersonaExecutionError`).

Deliberate design boundaries (recorded as qualifications):
- **No `minItems`/`maxItems` provider-side.** Authored cardinality remains enforced post-hoc by the accepted M4 runtime materialisation (`runtime.stage.persona_output_cardinality_failed`); the native format deliberately expresses exactly the downstream-enforced semantics so the M4 failure taxonomy stays unmasked.
- **No silent fallback** between array and prompt-only representations: the array representation is the selected approach (probe verdict below); a prompt-only fallback was built but is not selected and never activates.
- Provider transport, governance, invocation ceilings, single-output schemas, CIET validation and strict parsing: unchanged.

### Provider-compatibility evidence

`WS6C-M7-FIX-PROBE-01.py` → `WS6C-M7-FIX-PROBE-OUTPUT-01.txt`: probe-scoped LIVE-G0 P01–P09 ALL PASS. Invocation A (array `format`): **PASS — array of 2 conforming documents from gemma4:12b under strict post-hoc verification**. Invocation B (no-format control): array-conforming (informational). **PROBE VERDICT: PROVIDER-COMPATIBLE** — the certified array-representation approach stands; no prompt-only fallback required.

### Exact code change

Three M7-FIX edits in `chorais/runtime/persona_executor.py` (within the narrow exception region):
1. `_to_provider_request`: multiple-mode branch appends the array prompt instruction (else branch keeps the single-object instruction byte-identical).
2. `_io_schema_to_native_format`: deterministic `multiple_mode` selection (`outputs_multiplicity == "multiple"`); non-string declaration fails closed.
3. `_io_schema_to_native_format` return: array native schema (`{"type":"array","items":{per-document object}}`, no min/maxItems) with an explicit note; single path returns the unchanged object schema.

Digest: `ad752a54302e23c30cfe50288b17a76637cd84051501b6fedffdbf1e0f1b1277` → `12490bbe2b26517602e197556e3032fcd964138551715b94de3e9205f74be5c7` (XM8 ledger entry M7F-1).

### Negative paths

- Invalid multiplicity value (non-string): fail-closed `PersonaExecutionError`.
- Cardinality violations: `runtime.stage.persona_output_cardinality_failed` with min/max/actual bounds metadata (FIX-C04 component route).
- Malformed documents: strict parsing + CIET failure, whole-invocation, no partial acceptance (FIX-C06).
- Tampered journal record: `replay.journal.integrity_mismatch`, no reuse payload. Missing record: `replay.journal.missing_record`.

### Prompt-format behaviour change

Multiple-mode only: the appended instruction changes from a single-object demand to an array-of-documents demand carrying the same authored schema JSON. Single-output prompt text: zero change.

---

## D02 — FIX-C01..C10 Gate Matrix

Evidence: `tests/unit/test_ws6c_m7_fix_native_format_correction.py` — **23/23 PASS** (suite digest `9b8f031ec70346a519f325d4f704109a307e85278f44dc59bd6cc651abc535a7`).

| Gate | Requirement | Result | Evidence |
|---|---|---|---|
| FIX-C01 | Multiple-output declarations correctly identified | PASS | deterministic `multiplicity == "multiple"` selection tests; non-multiple schemas take the single path |
| FIX-C02 | Single-output native-format behaviour byte-compatible | PASS | mirror tests compare single-mode prompt text and native schema against the accepted WS5-C contract exactly |
| FIX-C03 | Multiple-output representation permits ≥2 documents | PASS | array native schema tests + probe invocation A (2 conforming docs) + live Branches materialisation (2 docs) |
| FIX-C04 | Authored cardinality remains enforced | PASS | component-route tests: min 2/max 3/actual 1 → `runtime.stage.persona_output_cardinality_failed` + bounds metadata (M4 precedent: mirror route surfaces `cluster_arbitration_empty`) |
| FIX-C05 | Strict parsing + CIET validation effective | PASS | per-document strict parse + CIET validation tests over the array representation |
| FIX-C06 | Invalid/malformed outputs fail explicitly | PASS | malformed-document tests: explicit failure, no partial acceptance, no fabrication |
| FIX-C07 | No response repair / silent fallback | PASS | no-repair and no-fallback tests; array path always array, single path always object |
| FIX-C08 | No provider transport / governance modification | PASS | digest assertions: ollama_llm `2b0b0e3f…`, stage_executor `765b3518…`, structured_consumption `2e010eb1…`, parallel_coordinator `59cb23b7…`, consensus engine `e0ce4ec9…` (unwired), journal/replay trio unchanged (independently recomputed, see D04/D05) |
| FIX-C09 | Targeted WS5-C/WS6-C regression passes | PASS | 768 passed / 50 subtests, 0 failed (see D04) |
| FIX-C10 | All new protected-file drift recorded | PASS | ledger M7F-1..M7F-3 (`.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS6C-IMPLEMENTATION-01.md` §M7-FIX) |

**FIX-C01..C10: 10/10 PASS.**

---

## D03 — Corrected Live Conformance Evidence

### Batch 1 (first corrected live run) — preserved

`WS6C-M7-FIX-LIVE-RUNNER-OUTPUT-01-BATCH1-A18-RUNNER-DEFECT-PRESERVED.txt`: **19/20 PASS**, only M7-A18 FAIL. Root cause: an evidence-runner defect (inherited from the M7 runner) — the batch-1 runner expected `value_type_tokens` as a string-keys-only projection `{statement: string, verdict: string}` while the certified `_type_tokens` (`replay_harness.py`) returns the FULL pinned skeleton `{confidence: float, statement: string, verdict: string}`. Implementation defect ruled out: replay identity, digest and integrity all matched in batch 1. Remediated in the FIX runner (evidence tooling only, per the M7 batches 1–4 runner-defect precedent); batch-1 log preserved unmodified.

### Batch 2 (corrected re-run, fresh LIVE-G0)

`WS6C-M7-FIX-LIVE-RUNNER-OUTPUT-01.txt`: **20/20 PASS — FINAL VERDICT PASS**. 7 authorised-endpoint invocations (planned bounds [3,7]); every wire model `gemma4:12b`; model resolutions recorded honestly (`"default"` → `gemma4:12b`); endpoint tokens redacted.

Live evidence highlights:
- 6 authored aliased members executed live (Scribe, Assessor, Branches, Skeptic, ApproverA, ApproverB + Echo) — A03.
- Strict JSON parsing on every applicable output — A04; CIET validation typed content — A05.
- Branches (Explorer) materialised **2 strictly-parsed, CIET-validated documents** with per-document `{member_id, output_index}` identity — A06; cardinality min 2 / max 3 enforced — A07.
- Downstream binding `${stages.Deliberate.members.Branches.outputs.1.branch_id}` resolved against a LIVE materialised document — A08.
- unanimous_agreement reached (3/3 eligible approve); majority_agreement reached with attributable Review dissent — A12; genuine dissent/abstention distinctions preserved — A13/A14; no silent `first_non_empty` fallback (LIVE-C05b) — A11.
- Governance refusal: zero wire calls for refused members — A15.
- 7 per-document records (record_version 2) + legacy Echo record (record_version 1, no silent reinterpretation) — A16/A17.
- **A18: recorded replay with ZERO provider calls** — Scribe `output_index-0` record replays under recorded identity, digest verified, governance revalidated; wire length unchanged 7→7; tamper and missing-record negative paths explicit.
- Zero unexplained XM8 drift; canonical persona identity separately attributable — A09/A10.

Outstanding gates from the corrective disposition (M7-A03..A08, A18): **all 7 now PASS live**. No mock or component evidence was substituted for any live gate.

---

## D04 — Final Regression Report

| Population | Result |
|---|---|
| FIX gate suite (`tests/unit/test_ws6c_m7_fix_native_format_correction.py`) | 23/23 PASS |
| Targeted runtime/binding/WS3/WS4/WS5/WS6/EMR battery (36 suites) | 768 passed / 50 subtests, 0 failed |
| Chord sanity (`tests` directory) | 175/175 PASS |
| **Complete unit suite** (`tests/unit`, rerun ONCE against the corrected behavioural baseline per corrective disposition §6) | **10,946 passed / 12 skipped / 351 subtests — GREEN, zero failed** (10,923 pre-correction + 23 FIX tests) |
| XM8 lockdown (`tests/mvp/test_xm8_lockdown.py`) post-correction | exactly 10 pinned-surface discrepancies, all ledger-attributed, 0 unexplained |

Pre-correction baseline (accepted, preserved): targeted 556 + 1263 + 129 pops; full suite 10,923/12/351; chord sanity 175/175. No further full-suite rerun will occur solely for preservation/recording work (passing-suite policy).

---

## D05 — Updated XM8/XM7 Preservation Proposal

`WS6C-XM8-XM7-CONSOLIDATED-PRESERVATION-PROPOSAL-01.md` (updated in place; proposal only, executes nothing):
- §3 re-pin schedule now **10 entries**: row 10 `chorais/runtime/persona_executor.py` `ad752a54…` → `12490bbe…` (M7F-1, AUTHORISED BEHAVIOURAL DRIFT per corrective disposition §3).
- §4 ledger reconciliation now includes M7-FIX (M7F-1..M7F-3); post-M7-FIX lockdown = 10 discrepancies, zero unexplained.
- §5 unpinned inventory adds the FIX gate suite (M7F-2) and probe/runner evidence tooling (M7F-3).
- §10 regression status updated (10,946/12/351 post-correction).
- §12 Authority request: approval of the 10-entry re-pin schedule + the single-field XM7 golden-fingerprint correction (`172e202d…` → `bf5ae096…`), both separately AUTHORITY-RESERVED.
- Interim ledger: `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS6C-IMPLEMENTATION-01.md` §M7-FIX appended.

Manifest `tests/fixtures/mvp/lockdown_manifest.json` SHA-256 `7d4c4093…`, membership 399 — UNCHANGED. XM7 golden fixture UNCHANGED.

---

## D06 — Updated M7 Acceptance Matrix

| Gate | Result | Class |
|---|---|---|
| M7-A01 authorised provider/model | PASS | LIVE-G0 |
| M7-A02 LIVE-G0 safeguards | PASS | LIVE-G0 |
| M7-A03 ≥2 authored aliased members live | PASS | LIVE |
| M7-A04 strict JSON parsing | PASS | LIVE |
| M7-A05 CIET validation | PASS | LIVE |
| M7-A06 R-28 multiple-output materialisation | PASS | LIVE |
| M7-A07 authored cardinality enforced | PASS | LIVE |
| M7-A08 typed alias-indexed downstream binding | PASS | LIVE |
| M7-A09 PPRST logical identities attributable | PASS | LIVE |
| M7-A10 canonical identity separately attributable | PASS | LIVE |
| M7-A11 first_non_empty compatibility | PASS | REGRESSION + LIVE (C05b no-fallback) |
| M7-A12 agreement procedure live | PASS | LIVE |
| M7-A13 genuine disagreement/insufficient agreement | PASS | LIVE |
| M7-A14 abstention/dissent distinctions | PASS | LIVE |
| M7-A15 governance refusal excludes execution | PASS | LIVE |
| M7-A16 collective-result journalling | PASS | LIVE |
| M7-A17 per-document {member_id, output_index} journal identity | PASS | LIVE |
| M7-A18 recorded replay, zero provider calls | PASS | COMPONENT (over LIVE journal records; wire length asserted unchanged) |
| M7-A19 actual provider/model attribution or explicit absence | PASS | LIVE |
| M7-A20 evidence complete, attributable, redacted | PASS | STATIC+LOG |

**M7-A01..A20: 20/20 PASS** (batch 2). Prior attempt 13/20 (original M7) and 19/20 (batch 1) preserved as evidence.

---

## D07 — Remaining Qualifications and Authority Recommendation

### Qualifications carried (unchanged or newly recorded)

1. **Durable restart NOT established** — the accepted journal remains in-memory; M5 demonstrates recorded-result replay and integrity, not durable crash recovery (M5 recorded qualification; carries).
2. **Recorded replay is same-process (S-1)** — no process-termination restart is evidenced; carries.
3. **Model attribution "default" → `gemma4:12b`** — every wire payload names the mandatory baseline; the resolution was via the canonical literal `"default"` recorded honestly under A19 (carries; XM8/XM7 proposal records it).
4. **Cardinality deliberately not expressed provider-side** — no `minItems`/`maxItems` in the array native format; authored cardinality remains runtime-enforced (M4 taxonomy unmasked). Deliberate design boundary under the narrow exception.
5. **M6 dissent-truthiness qualification** — `0` and `"false"` are truthy dissent values under the implemented rule; accepted at M6 as reported behaviour, not ratified as general dissent semantics; carries unchanged.
6. **XM7 golden-fingerprint correction** — attribution verified (M2/M3 `effective_builder.py` changes; exactly one differing field); PROPOSED, NOT AUTHORISED.
7. **XM8 re-freeze** — 10-entry re-pin schedule PROPOSED, NOT AUTHORISED; manifest unchanged.
8. **R-28 remains OPEN** pending final implementation acceptance; WS6-C closure AUTHORITY-RESERVED.

### Authority decisions requested

1. Final WS6-C implementation acceptance determination (M7-A01..A20 evidence, D01–D06 above).
2. R-28 concern disposition (implementation accepted → R-28 closable under the accepted runtime-local Option R).
3. XM8 re-freeze approval (10-entry schedule, membership 399 unchanged) and XM7 re-pin approval — separate preservation disposition.
4. WS6-C closure-readiness determination (Authority-reserved; WS6-D remains committed but unopened).

### Recommendation

**PASS WITH RECORDED QUALIFICATIONS.**

All seven outstanding M7 gates now pass against actual live `gemma4:12b` execution; FIX-C01..C10 pass; the full unit suite is green against the corrected behavioural baseline (10,946/12/351); zero unexplained XM8 drift; zero unexplained XM7 differences. The qualifications above are preservation-scoped (in-memory journal, same-process replay, proposed-not-authorised re-pins) and do not weaken governance, refusal integrity or the accepted WS6-C capability contracts. WS6-C is NOT self-certified as closed; the final acceptance, preservation dispositions and closure remain with the Authority.
