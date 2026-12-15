# H4-D12 — Authority Completion Recommendation

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01
**Addendum:** WS3-D-H4 (§13 H4-D12; §15 Completion Determination)
**Authority:** figurativelycthulhu — **Executor:** Zed
**Date:** 2026-12-15
**Classification:** Executor recommendation — NOT self-certification
**Status:** COMPLETE — returned for Authority acceptance

---

## 1. Recommendation

**PASS WITH RESIDUAL CONCERNS.**

The ratified Q1–Q7 CLI-alignment decisions are implemented within the bounded permitted-surface schedule, the complete validation battery is green, XM8 lockdown is 100% reconciled with zero unexplained drift, and all frozen contracts are preserved. Four residual concerns (R1–R4, §4) require Authority disposition; none is a behavioural defect in the ratified scope.

Per Addendum WS3-D-H4 §15, the Executor does **not** self-certify CLI acceptance or WS3-D closure. This recommendation is evidence-only; the WS3-D closure decision remains reserved to the Authority.

## 2. Ratified-decision implementation status

| Decision | Ratified content | Implementation status | Evidence |
|---|---|---|---|
| Q1 | Canonical `--output text|json|yaml` on `chord run` + `chorais run` | IMPLEMENTED — both commands accept the vocabulary; other commands retain existing contracts | H4-D2 §3; H4-D3 §2; CP-01..03 |
| Q2 | Per-command `--output` on `chorais run`; global `--output-format` preserved; precedence local > global > default | IMPLEMENTED — dest `run_output`; `_resolve_run_output_format` applied to both new-run and replay paths | H4-D2 §4; H4-D3 §3; CP-09 |
| Q3 | T2 text presentation: expanded OUTPUTS block + concise envelope summary (status, execution identity, failure info) | IMPLEMENTED — `_print_run_text`/`_render_text_value`/`_render_runtime_pipeline_text` in `chorais/cli/main.py`; declared outputs trace-independent | H4-D4 §2; CP-01; CP-11; SP-H4-01/02 |
| Q4 | Fail-explicit: eliminate silent JSON substitution | IMPLEMENTED on all in-schedule formatters: `chorais/cli/runtime_cli.py::format_output` (text mode unchanged), `chorais/observability/_core.py::render_result` (ValueError), `chord/test_runner/reporter.py` (RuntimeError on yaml ImportError); negative-path tests per formatter | H4-D5; CP-10 |
| Q5 | Remove unsupported `CHORAIS_OUTPUT_FORMAT` help-text claims | PARTIALLY IMPLEMENTED — in-schedule corrections done; residuals R1 (`chorais/cli/argparse_utils.py` L60–70) and R2 (`chord/cli.py` L51) recorded only, outside schedule | H4-D6 §3–§5 |
| Q6 | Sutarti CLI: DEFER WITH EXPLICIT OWNERSHIP | DONE — future concern **R-25 · RC-SUTARTI-1** registered in `.fugue/state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md` (duplicate check performed; no Sutarti surface modified) | Register R-25 addendum; H4-D6 §5 |
| Q7 | Exit-code semantics ratified with qualifications | DONE — behaviour verified unchanged; replay-path discrepancy assessed and dispositioned (no change required); format-failure exit 1 is the only addition | H4-D7; H4-D10 §6 |

## 3. CLI-A01..A18 acceptance matrix

| ID | Requirement | Verdict | Evidence |
|---|---|---|---|
| CLI-A01 | Both canonical run commands accept the ratified `--output` vocabulary | **PASS** | H4-D2 §3; CP-01..CP-03 (`tests/unit/test_cli_output_parity_h3.py`, 18 passed) |
| CLI-A02 | Text mode produces genuine human-readable output | **PASS** | H4-D4 §2 (T2: OUTPUTS block + envelope summary); CP-01; SP-H4-01/02 |
| CLI-A03 | JSON mode produces valid structured JSON | **PASS** | CP-02; H4-D4 §3 |
| CLI-A04 | YAML mode produces valid YAML | **PASS** | CP-03; H4-D4 §4 |
| CLI-A05 | Structured values preserve types | **PASS** | CP-02/03/05; H4-D4 §3.3 (additive `names`/`authored` keys; no lossy conversion) |
| CLI-A06 | Existing `--output-format` invocations remain compatible | **PASS** | H4-D3 §3; CP-09 (direct argv construction, global+local combos) |
| CLI-A07 | Per-command precedence is correct (local > global > default) | **PASS** | H4-D3 §3; CP-09 |
| CLI-A08 | Invalid formats fail explicitly | **PASS** | CP-10; H4-D5 §3 (negative-path tests per modified formatter) |
| CLI-A09 | Unavailable YAML support fails explicitly | **PASS** | H4-D5 §3 (reporter ImportError → RuntimeError; runtime_cli fail-explicit both paths; observability ValueError) |
| CLI-A10 | Declared outputs remain trace-independent | **PASS** | CP-11; SP-H4-01..03 (trace/verbosity-independent presentation via canonical contract); OUT-BLOCK-1..3 preserved |
| CLI-A11 | Governance-refused values are not disclosed | **PASS** | CP-06 (fd17 refusal fixture); H4-D4 §5; OUT-BLOCK-6 preserved |
| CLI-A12 | Output failures remain attributable | **PASS** | CP-07 (fd10 missing reference); H4-D4 §6; OUT-BLOCK-5 preserved |
| CLI-A13 | No-output compositions preserve accepted behaviour | **PASS** | CP-08; OUT-B03 byte-identical guarantee (`test_ob_15_no_declared_outputs_byte_identical`) |
| CLI-A14 | Existing exit-code semantics remain compatible | **PASS** | H4-D7 §3 (exit 0 on terminated; non-success on error; format failure exit 1 additive); H4-D10 §6 |
| CLI-A15 | Replay-path exit behaviour assessed and dispositioned | **PASS (DISPOSITIONED)** | H4-D7 §4: replay pathway couples exit to outcome already; H3-D2 §10 "unconditional 0" described an earlier state; no change required |
| CLI-A16 | Help text accurately describes implemented behaviour | **PASS WITH RESIDUALS** | H4-D6 (Q5 in-schedule corrections done; residuals R1/R2 recorded only — out-of-schedule) |
| CLI-A17 | Existing CLI regression tests remain green | **PASS** | H4-D10 §2: full battery 10,541 passed / 12 skipped / 0 failed; sanity 141/141; delta vs 10,525 baseline fully attributed (§2.1) |
| CLI-A18 | All protected-surface changes individually ledgered | **PASS** | Ledger WS3-D-H4 authorisation rows + close-out gate record (5 pinned surfaces + Row 2 unpinned fixture; pre/post digests); Row 2 ratification pending (residual R4) |

**Matrix verdict:** 17 PASS + 1 PASS WITH RESIDUALS (A16). No FAIL. No mandatory requirement is unmet within the authorised scope.

## 4. Residual concerns requiring Authority disposition

| ID | Concern | Where recorded | Proposed disposition |
|---|---|---|---|
| R1 | `chorais/cli/argparse_utils.py` L60–70 retains an unsupported `CHORAIS_OUTPUT_FORMAT` env-var precedence claim (Q5 residual; surface outside permitted schedule) | H4-D6 §5 | Requires separate Authority approval for a one-line help-text correction; no behavioural change |
| R2 | `chord/cli.py` L51 "overrides CHORAIS_OUTPUT_FORMAT" claim stale relative to implemented behaviour (XM8-pinned surface, Q5 residual) | H4-D6 §5 | Same basis as R1; pinned-surface edit would add a ledger row; alternatively Authority may dispose as accepted-stale |
| R3 | Wider formatter population (H4-D5 §population table) contains additional formatter surfaces that may warrant fail-explicit treatment in future | H4-D5 §4 | Deferred; classify-and-return if a future commission opens them |
| R4 | Snapshot fixture Row 2 (`chorais/runtime/cli_lsp_schema_snapshot.json`) requires ratification as a ledgered attribution | H4-D10 §2.2, §4; ledger Row 2 | Recommend ratification; change is unpinned, additive, consistent with prior authorised CLI flag additions |

## 5. Remaining Authority decisions

1. **Accept or return this recommendation** — and with it, CLI-A01..A18 (§3).
2. **Dispose residuals R1–R4** — approve the out-of-schedule help-text corrections (R1/R2), ratify snapshot Row 2 (R4), and record R3 as future scope.
3. **Ratify R-25 · RC-SUTARTI-1 destination** — Q6 records the concern additively in the residual-concerns register; the destination (Sutarti transport successor commission vs CLI-alignment successor addendum) is Authority-reconciled per the register note.
4. **XM8 consolidated re-freeze timing** — remains deferred until the final WS-3 preservation act per Document 1 §9; H4 adds no manifest change.
5. **WS3-D closure determination** — per Document 1 §10: WS3-D FINAL CLOSURE is withheld until CLI alignment acceptance (this package) and consolidated XM8 preservation; the Executor returns all evidence and does not self-certify.

## 6. Deliverable index (H4-D1..D12)

| ID | Deliverable | File |
|---|---|---|
| H4-D1 | Opening Scope and Baseline Record | `WS3-D-H4-OPENING-SCOPE-RECORD-01.md` |
| H4-D2 | CLI Option Implementation Report | `H4-D2-CLI-OPTION-IMPLEMENTATION-REPORT-01.md` |
| H4-D3 | Compatibility and Precedence Matrix | `H4-D3-COMPATIBILITY-AND-PRECEDENCE-MATRIX-01.md` |
| H4-D4 | Text/JSON/YAML Conformance Report | `H4-D4-TEXT-JSON-YAML-CONFORMANCE-REPORT-01.md` |
| H4-D5 | Fail-Explicit Formatter Assessment | `H4-D5-FAIL-EXPLICIT-FORMATTER-ASSESSMENT-01.md` |
| H4-D6 | Help-Text Correction Record | `H4-D6-HELP-TEXT-CORRECTION-RECORD-01.md` |
| H4-D7 | Exit-Code and Replay Assessment | `H4-D7-EXIT-CODE-AND-REPLAY-ASSESSMENT-01.md` |
| H4-D8 | CLI Parity Test Results | `H4-D8-CLI-PARITY-TEST-RESULTS-01.md` |
| H4-D9 | System Probe End-to-End Evidence | `H4-D9-SYSTEM-PROBE-END-TO-END-EVIDENCE-01.md` |
| H4-D10 | Regression and XM8 Reconciliation | `H4-D10-REGRESSION-AND-XM8-RECONCILIATION-01.md` |
| H4-D11 | Documentation Designator Updates | `H4-D11-DOCUMENTATION-DESIGNATOR-UPDATES-01.md` |
| H4-D12 | Authority Completion Recommendation | `H4-D12-AUTHORITY-COMPLETION-RECOMMENDATION-01.md` (this file) |

## 7. Posture

- WS3-D closure: **RESERVED** — withheld pending Authority acceptance of this CLI-alignment package and the consolidated XM8 preservation act.
- WS-3 final closure: **WITHHELD** until consolidated XM8 preservation.
- WS-5: **NOT OPENED**.
- Recovery: CAND-0162 remains **PROPOSED ONLY**; RC-WS3D-1 remains OPEN; no recovery implementation performed.
- Thirteen standing pauses: in force; none invoked or breached.
- XM8: manifest unchanged; interim ledger complete with H4 authorisation rows and close-out gate record; re-freeze deferred.
- No remote push performed.

---

**Executor recommendation:** PASS WITH RESIDUAL CONCERNS, returned for Authority acceptance. The Executor does not self-certify CLI acceptance or WS3-D closure.
