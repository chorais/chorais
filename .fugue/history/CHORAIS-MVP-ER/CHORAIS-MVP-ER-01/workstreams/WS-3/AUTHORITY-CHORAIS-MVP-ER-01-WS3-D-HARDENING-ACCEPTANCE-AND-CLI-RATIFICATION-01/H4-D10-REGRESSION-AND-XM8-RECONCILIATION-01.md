# H4-D10 — Regression and XM8 Reconciliation Report

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01
**Addendum:** WS3-D-H4 (Gate H4-10)
**Authority:** figurativelycthulhu — **Executor:** Zed
**Date:** 2026-12-15
**Classification:** Conformance evidence — regression and preservation record
**Status:** COMPLETE — evidence delivered for Authority assessment

---

## 1. Purpose

This deliverable records the mandatory validation battery required by Addendum WS3-D-H4 §12 (Gate H4-10) after completion of the behavioural CLI-alignment implementation (gates H4-1..H4-9):

- CLI-specific tests pass.
- CP-01..CP-12 parity families pass.
- Existing WS3-D output tests pass.
- System Probe tests pass.
- `scripts/chord-sanity-all` passes.
- Full unit regression passes.
- XM8 lockdown executed with every drift entry reconciled by exact path and digest.
- No unexplained drift; lockdown manifest unchanged.
- No frozen `RuntimeResult` modification; no remote push.

All figures below are observed in this session at record date (2026-12-15). Historical figures from earlier gates are preserved in their original records and are not rewritten.

## 2. Validation battery results

| # | Validation | Command | Result at record date |
|---|---|---|---|
| 1 | Full unit regression | `.venv/bin/python3 -m pytest tests/unit -q` | **10,541 passed / 12 skipped / 0 failed** (~6.6 min) |
| 2 | Chord sanity corpus | `.venv/bin/python3 scripts/chord-sanity-all` | **141/141 PASS** |
| 3 | XM8 lockdown | `.venv/bin/python3 -m pytest tests/mvp/test_xm8_lockdown.py -q` | **18 failed / 3 passed / 385 subtests passed** — fully reconciled, zero unexplained (§4) |
| 4 | CP parity suite | `.venv/bin/python3 -m pytest tests/unit/test_cli_output_parity_h3.py -q` | **18 passed** (CP-01..CP-12 families + retained CLI-PARITY families) |
| 5 | SP-H4 probe evidence | `.venv/bin/python3 -m pytest tests/unit/test_ws3d_h4_probe_output_evidence.py -q` | **6 passed** (SP-H4-01..05 + supplementary fd15/fd16 memory no-extra-write) |
| 6 | CLI schema freeze test | included in battery 1 | PASS (`test_runtime_api_freeze_x141 :: test_cli_schema_snapshot_frozen`) after ledgered Row 2 fixture update |

### 2.1 Delta against the hardening-acceptance baseline

The Authority-accepted hardening package (Document 1 §2.1) recorded **10,525 passed / 12 skipped / 0 failed**. The delta of +16 passing tests at record date is fully attributable and additive:

| Source | Delta |
|---|---|
| Rewritten CP parity module `tests/unit/test_cli_output_parity_h3.py` (CP families + retained CLI-PARITY families) | +9 net |
| New SP-H4 evidence module `tests/unit/test_ws3d_h4_probe_output_evidence.py` (6 tests) | +6 |
| Rewritten-CP module parametrisation alignment | +1 |
| **Total** | **+16** |

No pre-existing test was removed, renamed, or re-scoped. The 12 skipped tests are unchanged from baseline (platform/environment skips, not failures).

### 2.2 Transient regression incident — disclosed

During the behavioural phase, one regression failure appeared and was resolved before the final clean battery:

- `test_runtime_api_freeze_x141 :: test_cli_schema_snapshot_frozen` — the unpinned CLI-contract test fixture observed the Q2-authorised per-command `--output` flag on the `run` subcommand options list.
- Resolution: the fixture `chorais/runtime/cli_lsp_schema_snapshot.json` was updated additively to include the `--output` option for `run`. This surface is **not XM8-pinned** and is not within the frozen-API manifest scope; the change is consistent with prior authorised CLI additions (`--envelope-in`, `--replay-golden-validate`, `--trace-output`).
- Attribution: ledger Row 2 of the WS3-D-H4 close-out gate record; digests recorded pre-edit (`308ce428…1480`) and post-edit (`adcfb8dc…c003`).
- The Authority should ratify this Row 2 attribution (see H4-D12 §4, remaining decision D-3).

## 3. Code surfaces changed (ledger reconciliation input)

Five ledger-authorised surfaces plus one ledger-tracked unpinned fixture were modified; digests recorded in the WS3-D-H4 close-out gate record of `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS3-TRANSITION-01.md` (§ "WS3-D-H4 close-out gate record — CLI alignment implementation (2026-12-15)"):

| Surface | Authorisation basis | Resulting digest (close-out) |
|---|---|---|
| `chord/cli.py` (XM8-pinned) | H4 authorisation row; Q5 help corrections only | `383526505816a49b9761782763117faf7f8432a0da95c9e8148dd3ecec63af39` |
| `chorais/cli/main.py` | H4 authorisation row; Q1/Q2/Q3/Q4 | `ff8b16859e7214586d399442b9bf7e6c6a29f5b93275c5e6e537e92d7927a8ff` |
| `chorais/cli/runtime_cli.py` | H4 authorisation row; Q4 fail-explicit (text mode unchanged) | `55d79fe0fa3d2c9632135307abbdd143cd97f2c386cc93c6e8f706f0225dc0c6` |
| `chorais/observability/_core.py` | H4 authorisation row; Q4 fail-explicit | `7a293a86622b5383ad61b475fac0e45f38c82ad1b0a65aaf55a3af34c9ee424e` |
| `chord/test_runner/reporter.py` | H4 authorisation row; Q4 fail-explicit hardening | `f09d722c27fb8e7cd5339fce3c932887dc64bf04f061207c32bb7d9d9ff56f50` |
| `chorais/runtime/cli_lsp_schema_snapshot.json` | Ledger Row 2 (unpinned; Q2-authorised flag observed by fixture) | `adcfb8dc78e59c433a1b05ed6fda85587099111d7ff1019d2dd61ae80e4dcc03` |

Pre-edit digests for all six surfaces are recorded in the H4 authorisation rows of the same ledger. No code file was modified after the close-out digests were taken.

## 4. XM8 lockdown reconciliation

Lockdown at gate: **18 failed / 3 passed / 385 subtests passed** (`tests/mvp/test_xm8_lockdown.py`).

Reconciliation method: each of the 18 unique failing paths was matched by exact path and digest against the interim drift ledger's authorised populations.

| Component | Paths |
|---|---|
| Accepted WS3-C 14-path set (carried from the accepted hardening package) | 14 |
| D5-attributed members: `chord/ir/types.py`, `chord/parser/generated/ChordVisitor.py`, `chord/bootstrap/chord_to_scena.py`, `chord/cli.py` | 4 |
| **Total reconciled** | **18** |

**Unexplained drift: NONE.** The lockdown manifest itself was verified unchanged; no manifest modification or re-freeze was performed. Consolidated XM8 re-freeze remains **deferred** until the final WS-3 preservation act, per Document 1 §9.

Current drift population at record date: **18 authorised pinned surfaces** (Rows 1–14 plus the 4 D5-attributed members) plus the unpinned WS3-A/B/C/D/H4 surfaces recorded in the ledger.

## 5. Frozen-contract integrity checks

| Check | Result |
|---|---|
| Frozen `RuntimeResult` shape | UNCHANGED — no modification (stop condition not triggered) |
| Canonical output resolver | UNCHANGED — no second resolver introduced |
| Governance surfaces | UNCHANGED — no bypass path introduced or observed |
| System Probe | UNCHANGED — evidence uses the existing distribution wheel unmodified |
| Parser / grammar / AST | UNCHANGED — no parser regeneration performed in H4 |
| XM8 manifest | UNCHANGED — digest verified at close-out |
| `format_output` text mode (`chorais/cli/runtime_cli.py`) | UNCHANGED — text mode untouched per permitted-surface schedule |
| Excluded surfaces (`chorais/cli/text_formatters.py`, `chorais/cli/cli_output_wrapper.py`, `chord/cli_helpers/output_system.py`, `chorais/cli/argparse_utils.py`, sutarti transport) | UNCHANGED |

## 6. Exit-code semantics under regression

Gate H4-7 / CLI-A14 checks against the full regression battery:

- Normal terminated status retains exit code 0 — verified across CP-01..CP-12 families.
- Runtime error status retains existing non-success exit behaviour — verified by CP-07 (missing output reference) and CP-06 (governance refusal) families and the fd10/fd17 fixture-based tests within the WS3-D output suite.
- Format-failure exits non-success (exit 1) — verified by CP-10 and the H4-D5 negative-path formatter tests (Q4, RATIFY FAIL-EXPLICIT).
- Replay-path exit behaviour — assessed and dispositioned in H4-D7 §CLI-A15: the replay pathway already couples exit status to execution outcome; the H3-D2 §10 "unconditional 0" observation described an earlier state. No change required; no regression observed.

## 7. Preservation posture

1. **Interim XM8 ledger** — H4 authorisation rows and the H4 close-out gate record complete in `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS3-TRANSITION-01.md`. Every modified pinned surface carries an attributable row with pre-edit and post-edit digests.
2. **Consolidated re-freeze** — remains DEFERRED until the final WS-3 preservation act. No manifest modification performed or authorised by this addendum.
3. **Standing pauses** — all thirteen standing pauses remain binding; none was invoked or breached.
4. **Remote push** — not performed. Local commit only.
5. **Deliberately untracked files** — `chord-test-all-failures.json` and `.fugue/work/AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01/ER-01-RC-FCP-01-AGGREGATE-STRATEGY-ALL.md` remain untracked and uncommitted.

## 8. Residual concerns carried into H4-D12

| ID | Concern | Origin | Disposition |
|---|---|---|---|
| R1 | `chorais/cli/argparse_utils.py` L60–70 retains an unsupported `CHORAIS_OUTPUT_FORMAT` env-var precedence claim | H4-D6 §residuals | RECORDED ONLY — surface outside permitted schedule; requires Authority approval (Q5 scope extension) |
| R2 | `chord/cli.py` L51 "overrides CHORAIS_OUTPUT_FORMAT" claim is stale relative to implemented behaviour | H4-D6 §residuals | RECORDED ONLY — same basis; note `chord/cli.py` was modified in-schedule for Q5, but this specific claim line was left untouched pending Authority direction to avoid a second behavioural interpretation of the pinned surface |
| R3 | Wider formatter population classification (H4-D5 §population table) identifies additional formatter surfaces that may need fail-explicit treatment in future | H4-D5 | Deferred; no out-of-schedule modification performed |
| R4 | Snapshot fixture Row 2 requires Authority ratification as a ledgered attribution | This report §2.2 | Pending in H4-D12 |

## 9. Gate H4-10 verdict

**PASS.** All mandatory validations pass or are fully reconciled:

- Regressions: 10,541/12/0 — zero failures, additive delta fully attributed.
- Sanity: 141/141.
- Lockdown: 18 failed / 3 passed / 385 subtests — 100% path-and-digest reconciliation, zero unexplained.
- Manifest unchanged; re-freeze deferred; standing pauses intact; no remote push.

This report feeds H4-D12 (Authority Completion Recommendation). The Executor does not self-certify WS3-D closure.

---

**Posture:** WS3-D closure RESERVED (Authority acceptance pending). WS-5 NOT OPENED. Thirteen standing pauses in force. XM8 re-freeze deferred. No remote push performed.
