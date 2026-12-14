# WS1-XM8-REFREEZE-VALIDATION-REPORT-01

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS1-XM8-REFREEZE-ASSESSMENT-01
Parent commission: AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01
Preceding disposition: AUTHORITY-CHORAIS-MVP-ER-01-WS1-PHASE5-ACCEPTANCE-DISPOSITION-01 (§10 opened this commission)
Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01 · Workstream WS-1
Classification: Re-freeze validation report — Commission deliverable D1
Date: 12 December 2026
Evidence tree: commit `5ddbb88cb30ca26385314b6429d2b501a561ce1f` (branch `main`), working tree carrying the authorised WS-1 modifications (dirty by design); 27 files modified relative to HEAD, none of them the lockdown manifest.

Purpose: validate the prepared re-freeze request (`WS1-XM8-CONSOLIDATED-REFREEZE-REQUEST-01.md`) and determine whether each proposed re-pin (A1–A11, B1–B4) is complete, attributable and eligible for re-freeze execution. **This report does not execute the re-freeze and does not modify `tests/fixtures/mvp/lockdown_manifest.json` (ST-11).** The manifest remains byte-identical to its pre-WS-1 state (verified: `git diff HEAD -- tests/fixtures/mvp/lockdown_manifest.json` is empty; on-disk manifest digest `4b16b117777f002dadb3f16124e5cc865f49d597c3e729e8c2f4e50800c65ef8`).

## 1. Validation method

For every proposed re-pin:

1. The **original digest** was taken from the manifest's current pin (per the request §A/§B tables and the freeze ledger).
2. The **resulting digest** was recomputed with `shasum -a 256` against the evidence tree on 2026-12-12 (Phase-5 reconciliation pass) and **re-verified by recomputation on 2026-12-13** at the same evidence tree; both computations agree exactly with the request table.
3. The **authorised change instrument** was traced to the specific ledger entry (I-3, I-4, I-6, I-7, I-10, I-11, I-13 recorded batch) or, for B1–B4, to the opening verification §2 pre-existing-drift record.
4. **Supporting tests** were identified from the ledger entry and, where re-run in this commission, re-executed (§3).
5. **Evidence linkage** was checked: every pin's change is attributable to a named, dated ledger entry; no intermediate digest is collapsed (request §C.1).

Re-verification result: **all 15 resulting digests recomputed on 2026-12-13 match the request and ledger exactly. Zero drift since the Phase-5 reconciliation.**

## 2. Per-pin determination table

### 2.1 WS-1 authorised modifications (A1–A11) — proposed re-pins

| # | File | Original digest (manifest pin) | Resulting digest (on-disk, verified) | Authorised change | Supporting tests | Evidence linkage | Determination |
|---|---|---|---|---|---|---|---|
| A1 | `chorais/execution/admission.py` | `94c5e01664e69aeef08d54099d5d249412471b666bf9d4be305a09a4a6a10d0c` | `1a8a8449ddd68896229ef8718153c91edded6b3c86c3f52ef09a8108fac3c272` | Two-hop chain: I-3 (A-1 three-source version carrier, `94c5e016… → d66fdfa9…`) then I-11 (bounded provider-loader LOCAL-DEVELOPER disposition, `d66fdfa9… → 1a8a8449…`); hops separately recorded | `tests/unit/test_ws1_version_carrier.py`; `tests/unit/test_ws1_i11_loader_disposition.py`; `tests/unit/test_ws1_i11_real_distribution.py`; `tests/unit/test_registry_autoload.py`; `tests/unit/test_registry_category_loader_x410.py`; `tests/unit/test_loader_admission_security_gate_authoritative_x841.py`; `tests/unit/test_pipe_admission_x81h.py` | Ledger §I-3 + §I-3-A1 + §I-11; I-11 report `WS1-I11-LOADER-DISPOSITION-REPORT.md`; I-11 acceptance disposition D-1..D-3 | VALID |
| A2 | `chord/bootstrap/run_chord.py` | `2feeb1559aff37c4a3fd8184dc9ed6161d0bcbcb070dd6e200223c49ae19de48` | `a0c856178f281ccc5848a18196b6bb5cd0856e1293d22cd8ffe2cda200728178` | Two-hop chain: I-4 (A-2 bridge injection, `2feeb155… → 862e99cd…`) then Phase-4 sub-modification (authored `tool_denylist` tuple carriage, `862e99cd… → a0c85617…`), accepted by Phase-4 acceptance disposition §8 | `tests/unit/test_ws1_a2_plugin_invocation_bridge.py`; `tests/unit/test_ws1_phase4_canonical_execution.py`; `tests/unit/test_run_chord_x5410c.py`; `tests/unit/test_bootstrap_governance_x881.py`; `tests/unit/test_behavioral_drift_governance_metadata_x563.py`; `tests/unit/test_ws1_phase5_entrypoint_parity.py` (SP-15 parity suite) | Ledger §I-4 (with I-4 original and resulting digest evidence per I-11 acceptance disposition §7.2); Phase-3 record `WS1-PHASE3-BRIDGE-RECORD.md`; Phase-4 record; Phase-4 acceptance disposition §8 | VALID |
| A3 | `chorais/scena/ast.py` | `19844e11ae24e312c701821ef38e65ae5331048035b460ebabf49012f9310fd2` | `503ff1704ff71adc929fa5df2c5a1aeb49dbe8fce4fce8d983869c0e9d2ffbc5` | I-6: execution-anchor materialisation at Locus B (areas 1a/1b/1c/1d/2a/4a/6b), incl. the recorded 1b seeding-gate amendment | `tests/unit/test_ws1_semantic_fidelity_x1a.py`; `tests/unit/test_conformance_dispositions_ws1.py`; golden runtime ×6; `tests/unit/test_scena_effective_ir.py`; `tests/unit/test_chord_visualise_execution_plan_e3a.py` | Ledger §I-6 (incl. amendment attribution); Phase-5 record D2 (I-8 deviation cross-ref) | VALID |
| A4 | `chorais/runtime/stage_executor.py` | `40355060e8830cbff2d152d92d970b62c6d1c145ba51ff0f3dcc1c503957f349` | `7168be3c06261aea761bbf3309c98bf7c45e1d16f9bedb81350e9cd340605b87` | I-7: areas 3a/5a (authored invocation carriage), 3b (`runtime.stage.invocations_unexecuted` loudness) + 3b-companion (mixed-row loud fix) | `tests/unit/test_ws1_runtime_fidelity_x1b.py`; golden runtime ×6; `tests/unit/test_run_chord_x5410c.py` | Ledger §I-7; I-13 fixture-rewrite record | VALID |
| A5 | `chorais/runtime/context_builder.py` | `599f5b5f3716d7244abaa47e85c8342d684da7282b20591a67ff4ebe0a78fb53` | `90fc99742f0dae84780223784bfda66389a97ee3e953095be7503bb4b4b845c9` | I-10: area 4b provider-reference loud validation (conditional 4b EXERCISED), incl. the recorded falsy-invocation exemption amendment | `tests/unit/test_runtime_context_builder_x5410b.py`; `tests/unit/test_ws1_runtime_fidelity_x1b.py` (incl. `test_synthetic_default_is_exempt`); `tests/examples/test_provider_scena_x142.py` | Ledger §I-10 (incl. amendment) | VALID |
| A6 | `tests/golden/simple/runtime_result.json` | `0273406e2b30c9bc6f57e71b0489e8171161fffba6f52aeda7f0de4dee0e6193` | `983e689762bf8ac4bc81f016640ac3f39ea031a4a04f5dd38bcba598a169139d` | I-13 recorded batch, step (a): mandated 3b `runtime.stage.invocations_unexecuted` loudness expectation | `tests/test_golden_runtime.py`; `tests/mvp/test_xm8_lockdown.py` | Ledger §I-13; `WS1-I13-FIXTURE-REWRITE-RECORD-01.md` step (a) | VALID |
| A7 | `tests/golden/multi_stage/runtime_result.json` | `2664f34f3309e683adbb381fb63c4ea981ee187876c213c4af26ecae35b3248a` | `1e7f84f0dbb80279f6b892d811acb1f835bd51c2c48cab9d338b13cfd4bd1adb` | I-13 recorded batch, step (a) | As A6 | As A6 | VALID |
| A8 | `tests/golden/transitions/runtime_result.json` | `44cf6fbf979acf616c502d14dd45c903a36b436c05051471b7f744969adbb93b` | `d05903bf8ebb2bc46832fc9a5d4000b650c1790d46a6bc4169ab7999f74a0ffd` | I-13 recorded batch, step (a) | As A6 | As A6 | VALID |
| A9 | `tests/golden/invocations/runtime_result.json` | `8002bdd6ed84bd55ec21d094117d4150a6f859b8775024bd5b9f11d9964eda21` | `f640da0773d45220b619cb93d91b70eeda46f1ff813584a3800ef744b2127b2f` | I-13 recorded batch, step (a) | As A6 | As A6 | VALID |
| A10 | `tests/golden/governance/runtime_result.json` | `48388189094a70f0c8f109369d3364e568bed2d1b890fd78ccef8c92452d0d7d` | `117e618cbd2e7e9b2aa8bc9fa1fba70ca928f5de82d9a2f929050bfeac96ab76` | I-13 recorded batch, step (a) | As A6 | As A6 | VALID |
| A11 | `tests/golden/expansions/runtime_result.json` | `a951285bc9f135c5bd7b96940c5e95125d773130c0d5bf939682e561f1e9be9d` | `db40bb56f6f92937a9f529c20206e1d289c086a092393aa94d792c5b379ed1e1` | I-13 recorded batch, step (a) | As A6 | As A6 | VALID |

Recorded deviation (ledger I-8): `chord/ir/builder.py` was listed as a Class-B surface for modification in the readiness package but was **not modified** — 6b diagnostics were implemented at Locus B (`chorais/scena/ast.py`, row A3). Its manifest entry therefore appears in this request only under §B as pre-existing-drift repair (row B3). The request records this correctly; no unattributed pin exists.

### 2.2 Pre-existing stale manifest entries (B1–B4) — proposed repair re-pins

These entries were stale **at WS-1 opening** (opening verification §2). On-disk files are unchanged from baseline digests (recomputed and re-verified 2026-12-13). Repair is consolidation housekeeping, **not** a WS-1 authorised modification; no retrospective attribution to WS-1 is made (Phase-5 commission §9.2).

| # | File | Stale manifest pin (original) | Current on-disk digest (baseline, unchanged) | Change | Supporting tests | Evidence linkage | Determination |
|---|---|---|---|---|---|---|---|
| B1 | `chorais/execution/node_executor.py` | `f0a6ced9e1662e06e9be21ce2d64d2f65b08e6c4bde2542ac3ab8bbcf28be540` | `d35ac6640c752d4a2740d1aa07f454d719b73edbb25169a8ffc583f2f1ab9b6f` | None (file untouched; pin repair only) | Full unit regression only (no file change) | Opening verification §2; ledger §2 | VALID |
| B2 | `chord/emitter/common.py` | `c548a48c92b35169e75ad82ba26754cadcedc77d3a5ff62c89fd4a7d3d01f39c` | `97e89a4262553e5900e4b136e709815983d62e924884163d967bb6af4b73a374` | None (file untouched; pin repair only) | Full unit regression only | As B1 | VALID |
| B3 | `chord/ir/builder.py` | `55d51be53e4669f0b5c9454765c8cd34c291c6d9db353449fca27efccc414d4b` | `a1c2cbcbabacc7bae3d1d54a2ba3f055a7e1d79a617f4a7cca764a54d4020879` | None (file untouched; pin repair only; also Class-B surface unmodified per I-8 deviation) | Full unit regression only; preserved parsing corpus for WS-4 | As B1; ledger §I-8 | VALID |
| B4 | `chord/ir/effective_builder.py` | `ddcf2f1f6c39fafc50b3b33e08d5a861fde4262a20326719c749201ee0e24cca` | `54cf3c6999a05187a3244e9f040a9338e515ddee4c7d656f96a8d81a770d6855` | None (file untouched; pin repair only) | Full unit regression only | As B1 | VALID |

## 3. Lockdown completeness proof

The lockdown test (`tests/mvp/test_xm8_lockdown.py`, SC-07 manifest at `tests/fixtures/mvp/lockdown_manifest.json`) was re-executed on 2026-12-13 at the evidence tree:

- Result: **15 failed subtests, 3 passed, 388 subtests passed.**
- The 15 failed subtests map **1:1 and exhaustively** onto the request's proposed re-pins:
  - 5 production pinned sources: `admission.py` (A1), `run_chord.py` (A2), `scena/ast.py` (A3), `stage_executor.py` (A4), `context_builder.py` (A5).
  - 6 golden fixtures: `simple`, `multi_stage`, `transitions`, `invocations`, `governance`, `expansions` `runtime_result.json` (A6–A11).
  - 4 pre-existing stale pins: `node_executor.py` (B1), `emitter/common.py` (B2), `ir/builder.py` (B3), `ir/effective_builder.py` (B4).
- **No unaccounted drift exists**: there is no manifest entry failing the lockdown test that is absent from the request, and no request row that is absent from the failure set.

Attribution note (ledger correction): the ledger's I-13 entry cites "6 of the 13 known subfails" — a point-in-time figure from the I-13 batch. The current measured population is **15** (the 13 I-13-era figures plus the A1/A2/A5 production pins modified after that measurement). The ledger's Phase-5 reconciliation section (§4) records the current figure; the historical entry is preserved unmodified.

## 4. Regression evidence

Re-executed in this commission:

- `tests/test_golden_runtime.py`: **4 passed, 32 subtests passed** (2026-12-13, standalone run; green — confirms the A6–A11 fixture states and their runtime consumers agree). Within the combined Phase-5-era runs the suite also ran green alongside the lockdown suite.
- `tests/mvp/test_xm8_lockdown.py`: 15 failed / 388 subtest-passed, with the failure set fully accounted per §3.

Accepted baseline (Phase-4/Phase-5 records, not re-run per-pin in this commission): full unit suite **9,988 passed / 12 skipped / 0 failed** (Phase-4 acceptance) and **10,007 passed / 12 skipped / 0 failed** (Phase-5 reconciliation tree). The per-pin supporting-test files listed in §2 were all green in the runs recorded against their ledger entries; no new failure attributable to any A1–A11 change is known at the evidence tree.

The 61-figure pre-existing batch/integration failures remain under M-1 (441F+145E current population across 27 files, mechanisms in unmodified files); no WS-1 attribution; disposition separately commissioned and a WS-1 closure blocker per AC-P5-14.

## 5. Attributability and preservation checks

1. **Separate attribution:** A1's two-hop chain (I-3, I-11) and A2's two-hop chain (I-4, Phase-4 sub-modification) remain individually attributable in the ledger with intermediate digests; the manifest update collapses only the final pin value, never the provenance. ✓
2. **No retrospective attribution:** B1–B4 are explicitly stale-at-opening; repair is housekeeping within the same Authority act, not a WS-1 change. ✓
3. **Non-pinned artefacts excluded:** new modules `chorais/execution/plugin_manifest_loader.py`, `chorais/runtime/plugin_invocation_bridge.py`, and the non-pinned expectation updates of `WS1-I13-FIXTURE-REWRITE-RECORD-01.md` steps (b)–(f) are correctly outside the request. ✓
4. **No silent additions:** the request proposes exactly 15 pin-value replacements and no other manifest content change. ✓
5. **Frozen API/vocabulary surfaces:** verified untouched (SC-08 sweep recorded in ledger §3) — `_TOOL_CAPABILITY_IDS`, `capability_for_tool_id`, `chorais.runtime.__all__`, `provider_backed_tools.py` literals. ✓
6. **Manifest non-execution:** manifest untouched (git diff empty vs HEAD; digest `4b16b117…`). ✓

## 6. Determination

**READY FOR REFREEZE** — with the following conditions recorded:

1. **The re-freeze act must remain mechanical**: replace only the 15 pin values stated in request §A/§B; no other manifest content change; executed only upon separate Authority authorisation.
2. **X710 re-baseline must not ride on this act.** The X710 golden fixture (`tests/golden/…/` decision-render corpus) is **not** among the 15 proposed pins (confirmed: no X710-path manifest entry appears in the lockdown failure set), so there is no manifest interaction; the re-baseline remains governed by `WS1-X710-REBASELINE-RECORD-01.md` (recommendation: REBASELINE AUTHORISED — not yet executed) and must be authorised and recorded separately.
3. **Post-execution verification**: immediately after an authorised re-freeze, `tests/mvp/test_xm8_lockdown.py` must return to fully green (0 failed subtests); any residual failure indicates an unauthorised manifest edit and triggers ST-11 referral.
4. **Consolidated attribution**: the resulting manifest digest after execution must be recorded in the ledger so A1–A11 and B1–B4 remain separately traceable to their instruments.

## 7. Deliverable cross-reference

- D1 (this document): Re-freeze Validation Report.
- D2: Re-freeze Approval Recommendation — §6 of this report (READY FOR REFREEZE, conditions as stated).
- D3: Updated Freeze Ledger — `WS1-FREEZE-DIGEST-LEDGER.md` §4 (Phase-5 reconciliation section appended).
- D4: Authority Re-freeze Draft — `WS1-XM8-REFREEZE-AUTHORITY-DRAFT-01.md` (DRAFT, NOT ISSUED, NOT EXECUTED).

Authority: figurativelycthulhu
End of WS1-XM8-REFREEZE-VALIDATION-REPORT-01
