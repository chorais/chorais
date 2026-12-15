# WS5A-P4-PRESERVATION-ASSESSMENT-AND-REFREEZE-PREPARATION-01

Phase P4 package per Authority direction (figurativelycthulhu, 2026-12-15): **"P4: AUTHORISED FOR PRESERVATION ASSESSMENT AND RE-FREEZE PREPARATION ONLY."** Manifest modification is NOT authorised; the re-freeze itself is NOT executed and remains deferred until the P5 consolidated return has been accepted and all structural findings have been adjudicated (Authority sequencing qualification: avoid freezing an intermediate WS5-A baseline that would require an immediate further re-freeze).

| Field | Value |
| --- | --- |
| Programme / Tranche | Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01 (OPEN AND ACTIVE) |
| Phase | WS5-A, Phase P4 |
| Parent instruments | AUTHORITY-CHORAIS-MVP-ER-01-WS5A-PROVIDER-RESOLUTION-AND-MATERIALISATION-IMPLEMENTATION-01 §12; AUTHORITY-CHORAIS-MVP-ER-01-WS5A-CERTIFIED-SURFACE-AND-DREQ1-DISPOSITION-01 §7; parent commission §15 |
| Preservation baseline | Accepted WS-3 consolidated re-freeze — manifest `tests/fixtures/mvp/lockdown_manifest.json` at digest `0cb171421964b80d88c3ca043218858f27bbf5d412144cebe098bb8b1c5c9a3c`, membership 398, status locked (version X.M.8) |
| Date / Executor / Authority | 2026-12-15 / Zed / figurativelycthulhu |
| Classification | Preservation assessment and re-freeze preparation; DRAFT re-freeze act included — the Executor issues nothing |

## 1. Drift reconciliation — P4-01 (both rows individually attributed)

Ledger: `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS5A-PERSONA-DISPATCH-01.md`.

| Row | File | Original (manifest) digest | Current digest | Modification phases | Authorising provision | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `chord/ir/effective_builder.py` | `54cf3c6999a05187a3244e9f040a9338e515ddee4c7d656f96a8d81a770d6855` | `81ea7c10a27daf804c620b8eeec12969c263c861c2ed979d1c823286fd8c1700` | P1 D1 (carriage key `__ws5a_authored_persona__`, loud `PersonaCarriageError`, PA-21 untouched) → P2 addendum (deepcopied `cognition`/`config` MapIR entries, `provenance="derived"`, PA-03) | Disposition §3.3 row "Authored persona carriage" + D-7; parent commission §5; supplementary commission §11 P1/P2 | AUTHORISED, PENDING CONSOLIDATED WS5-A RE-FREEZE |
| 2 | `chorais/runtime/stage_executor.py` | `86f6dd2a61ad63df51146f7fad37031fb2a157798ea3a3e062a62f979e025594` | `d2d1e8640ec41307fcafc6c945b81bdd0a8ccd61908705919fbe655dade2b044` | P1 D2 (dispatch bridge: `persona_executor` injection seam, `"persona"` branch, `_execute_persona_stage`, bridge-side governance carriage, loud additive codes, X9.E002 admission delta-scan) → P2 addendum (`parse_leading_json`, `WS5A_IO_SCHEMA_TYPE_TOKENS`, `_ws5a_prepare_io_schema`, `_ws5a_materialise_persona_result` reusing existing CIET `IOValidator.validate_persona_output`) | Disposition §3.3 row "Persona stage-kind dispatch" + D-7; disposition §3.2 permitted purposes; addendum WS5-A2-P Parts A/B; supplementary commission §11 P1/P2 | AUTHORISED, PENDING CONSOLIDATED WS5-A RE-FREEZE |

Superseded interim digests remain recorded in the ledger rows (`33f36755…` superseded by `dee52caf…` superseded by `d2d1e864…` on row 2; `a9db83a3…` superseded by `81ea7c10…` on row 1) — supersession chain additive, no historical text rewritten.

**Non-drift confirmation (P4-01)**: `chorais/runtime/persona_executor.py` was never modified — current digest `f0588c9193326b9155fc6c532bd86e4524574c215e3109fc61609bb666562b66` equals its manifest pin; NO re-pin is proposed for it. Unpinned permitted surfaces (`scena_executor.py`, `scena_persona_builder.py`, `admission_runtime.py` invocation-only) are non-members and produce no lockdown drift.

## 2. Independent digest verification — P4-02

All digests recomputed live via `shasum -a 256` on 2026-12-15 in this session (not copied from ledger text):

| Surface | Manifest pin | Live recomputed | Result |
| --- | --- | --- | --- |
| `tests/fixtures/mvp/lockdown_manifest.json` | `0cb171421964b80d88c3ca043218858f27bbf5d412144cebe098bb8b1c5c9a3c` | `0cb171421964b80d88c3ca043218858f27bbf5d412144cebe098bb8b1c5c9a3c` | MATCH — baseline unchanged, membership **398** (recounted from the parsed manifest), status `locked` |
| `chord/ir/effective_builder.py` | `54cf3c69…` | `81ea7c10a27daf804c620b8eeec12969c263c861c2ed979d1c823286fd8c1700` | Manifest pin unchanged; live digest equals ledger row 1 P2 post-edit digest exactly |
| `chorais/runtime/stage_executor.py` | `86f6dd2a…` | `d2d1e8640ec41307fcafc6c945b81bdd0a8ccd61908705919fbe655dade2b044` | Manifest pin unchanged; live digest equals ledger row 2 P2 post-edit digest exactly |
| `chorais/runtime/persona_executor.py` | `f0588c9193326b9155fc6c532bd86e4524574c215e3109fc61609bb666562b66` | `f0588c9193326b9155fc6c532bd86e4524574c215e3109fc61609bb666562b66` | MATCH — UNMODIFIED |

### D-REQ-1 closure preserved (not reopened, not superseded)

The D-REQ-1 satisfaction and closure record (`.fugue/state/CHORAIS-MVP-ER/D-REQ-1-CLOSURE-RECORD-01.md`, closure basis disposition §6.2/§6.3 D-5/D-6) remains in force with its satisfaction basis (accepted WS-3 consolidated re-freeze) intact. Its four recorded digests were re-verified live this session and all MATCH:

| Fixture | Closure-record pin | Live recomputed | Result |
| --- | --- | --- | --- |
| `tests/golden/errors/ir_error.chord` (B1) | `89c15117bd5e87b419fafe9333321a6d279c4dde09d2fa60a2d6fb27780cacba` | `89c15117bd5e87b419fafe9333321a6d279c4dde09d2fa60a2d6fb27780cacba` | MATCH |
| `tests/golden/errors/validation_error.chord` (B2) | `583ab00952dbcdc38b0c89ce91134efb1adaec916619192b4d2a94a0862d9333` | `583ab00952dbcdc38b0c89ce91134efb1adaec916619192b4d2a94a0862d9333` | MATCH |
| `tests/fixtures/mvp/golden_artifact_fingerprints.json` (Row 5) | `9f26bc989de675b174dc9923eb875bac1746627ec87f20caf4092a130f078e1f` | `9f26bc989de675b174dc9923eb875bac1746627ec87f20caf4092a130f078e1f` | MATCH |
| `tests/fixtures/mvp/lockdown_manifest.json` | `0cb171421964b80d88c3ca043218858f27bbf5d412144cebe098bb8b1c5c9a3c` | `0cb171421964b80d88c3ca043218858f27bbf5d412144cebe098bb8b1c5c9a3c` | MATCH |

No fixture modification, no re-pin, no historical OPEN entry rewritten; the closure is carried forward unchanged into this package.

## 3. XM8 lockdown verification — P4-04

`python3 -m pytest tests/mvp/test_xm8_lockdown.py` re-run independently this session:

- Result: **2 failed / 3 passed / 402 subtests passed** — the exact AUTHORISED posture.
- Both subfailures resolve to ledger rows: `chord/ir/effective_builder.py` (row 1) and `chorais/runtime/stage_executor.py` (row 2), each failing only on the digest comparison at their recorded P2 post-edit digests.
- 402 other subtests MATCH; membership complete (0 missing); **zero unexplained drift** (§7.2 reconciliation clean; no stop condition triggered).

## 4. Regression evidence reconciliation — P4-05

All four reported P3 validation results were independently re-executed in this session on the committed tree (HEAD `e8ac4e3f`, P3 close-out commit):

| Evidence | Authority-reported (P3) | P4 independent re-run | Reconciled |
| --- | --- | --- | --- |
| Chord sanity | 147/147, 0 errors | `scripts/chord-sanity tests` → "Files passed: 147", "Total errors: 0" | YES |
| Golden + dark | 650 passed + 14 subtests | `python3 -m pytest tests/golden tests/dark -q` → `650 passed, 14 subtests passed` | YES (exact) |
| Full unit | 10,579 passed / 12 skipped / 0 failed | `python3 -m pytest tests/unit -q` → `10579 passed, 12 skipped` | YES (exact) |
| XM8 lockdown | exactly 2 authorised subfailures | 2 failed (rows 1+2) / 3 passed / 402 subtests | YES (exact) |

Delta attribution (carried, unchanged): the unit delta vs the P2 HEAD baseline 10,568/12/0 is +11 = exactly the eleven E2E-P1..P10 tests in `tests/unit/test_ws5a_persona_e2e.py`; sanity delta 141→147 = the six additive `tests/fixtures/persona/ws5a_persona_*.chord` fixtures; golden/dark unchanged; no register re-fates; no other population change.

## 5. Structural findings preserved without promotion — P4-06

The P3 structural findings are carried into the P5 consolidated return as AUTHORITY-RESERVED decision inputs. None is promoted to PASS, closed, or resolved by this package:

1. **Bootstrap refusal-path reachability**: authored X9.E002 refusal is unreachable on the pure bootstrap path; harness-level refusal requires `dataclasses.replace` on the camelCase `governanceMetadata` InitVar; authorable provider selection is reserved language authority. (Authority decision required.)
2. **`governanceMetadata` camelCase/InitVar and silent-no-op behaviour**: replacing the snake_case `governance_metadata` field is a silent no-op; a schema version must accompany any allowlist narrowing or X9.E001 refuse-all would be induced (never permitted). (Authority decision required.)
3. **Refusal metadata structure**: verified shape `stage_id`, `persona` (`Analyst@1.0.0`), `provider`, `model` (null), `error_type` (`PersonaProviderError`), `reason`, `admission_code` (`X9.E002`), `refused_before_provider_execution=True`. (Recorded for adjudication; no change requested.)
4. **`run_chord.py` persona-executor injection**: `run_chord.py` (XM8-pinned) constructs `DefaultStageExecutor` WITHOUT `persona_executor` (L808–815) — literal-CLI persona execution and PA-16 downstream tool-stage consumption are not exercisable without an Authority act. (Authority decision required; PA-16 remains QUALIFIED, not passed.)

No re-freeze condition below depends on the resolution of any structural finding; per the Authority sequencing qualification, execution of the re-freeze is deferred until after P5 adjudication regardless.

## 6. Proposed manifest diff — P4-03 (DRAFT, NOT APPLIED)

Limited to the two authorised drift rows. **No membership change (398 → 398); no new entries; no deletions; no field other than the two digests.**

```diff
--- tests/fixtures/mvp/lockdown_manifest.json (current baseline 0cb171421964b80d88c3ca043218858f27bbf5d412144cebe098bb8b1c5c9a3c)
+++ tests/fixtures/mvp/lockdown_manifest.json (proposed re-frozen state)
@@ files @@
-  "chord/ir/effective_builder.py": "54cf3c6999a05187a3244e9f040a9338e515ddee4c7d656f96a8d81a770d6855"
+  "chord/ir/effective_builder.py": "81ea7c10a27daf804c620b8eeec12969c263c861c2ed979d1c823286fd8c1700"
-  "chorais/runtime/stage_executor.py": "86f6dd2a61ad63df51146f7fad37031fb2a157798ea3a3e062a62f979e025594"
+  "chorais/runtime/stage_executor.py": "d2d1e8640ec41307fcafc6c945b81bdd0a8ccd61908705919fbe655dade2b044"
```

Post-application expected state: 398 members, 0 drift, 0 missing; lockdown 0 failed / 5 passed / 404 subtests. The post-application manifest digest is to be computed and recorded at execution time (not pre-asserted here).

## 7. Draft Authority re-freeze act — P4-07 (DRAFT FOR AUTHORITY ISSUE; the Executor issues nothing)

**AUTHORITY-CHORAIS-MVP-ER-01-WS5A-XM8-CONSOLIDATED-REFREEZE-01 — DRAFT FOR AUTHORITY ISSUE**

- **Authority**: figurativelycthulhu. Executor: Zed. Programme: Chorais MVP Execution Realisation. Tranche: CHORAIS-MVP-ER-01. Phase: WS5-A. Classification: Consolidated XM8 re-freeze (separate Authority act per disposition D-9 and §7.3).
- **Status**: DRAFT — prepared under the P4 authority direction; NOT issued, NOT executed.
- **1. Basis.** Accepts the P4 preservation package (this record) and the P5 consolidated return prerequisite. Both drift rows are individually attributed (P4-01), independently digest-verified (P4-02), and reconciled against a green validation battery (P4-05) with zero unexplained drift (P4-04).
- **2. Determination (proposed).** The Authority authorises the consolidated WS5-A re-freeze: the two manifest digest re-pins in §6 of this package, and nothing else. Membership remains 398. No other manifest field changes.
- **3. Execution sequencing condition (binding).** This act SHALL NOT be executed until (a) the WS5-A Phase P5 consolidated return (PRM-D1..D14) has been returned and accepted, and (b) all structural findings requiring further implementation have been adjudicated, so that the re-frozen state is the FINAL WS5-A baseline and no further WS5-A re-freeze is required. If adjudication produces further authorised implementation on either pinned surface, this draft is superseded by a refreshed diff in an addendum before execution.
- **4. Execution checklist (proposed).** (i) Re-verify both current digests and the manifest baseline immediately before edit; (ii) apply the two re-pins exactly as in §6; (iii) recompute and record the new manifest digest; (iv) run the full lockdown suite and require 0 failed / 404 subtests; (v) re-run sanity + golden/dark + full unit and require baseline-exact results; (vi) mark ledger rows 1+2 RE-FROZEN with the act citation and new manifest digest; (vii) record execution in the session log and active tranche; (viii) no remote push.
- **5. Preservation invariants.** D-REQ-1 closure remains intact; the two D-REQ-1 golden-fixture pins and the fingerprint pin are untouched by this act. All thirteen standing pauses remain in force. No grammar/parser, CIET, System Probe, or frozen-contract surface is affected by the two re-pins.
- **6. Stop conditions.** Any digest mismatch other than the two proposed re-pins discovered immediately before execution; any membership discrepancy; any unexplained drift between P5 acceptance and execution → stop and return the smallest corrective determination.

## 8. P4 completion gates

| Gate | Requirement | Result |
| --- | --- | --- |
| P4-01 | All drift paths individually attributed | PASS — rows 1+2 attributed in §1 with phases, provisions, and supersession chains; `persona_executor.py` confirmed never modified |
| P4-02 | Current digests independently verified | PASS — all digests recomputed live via `shasum -a 256` (§2); manifest baseline and membership 398 re-verified |
| P4-03 | Proposed manifest diff limited to authorised changes | PASS — exactly two digest re-pins, no membership change (§6) |
| P4-04 | No unexplained drift | PASS — lockdown 2 failed (rows 1+2) / 402 subtests MATCH; zero unexplained (§3) |
| P4-05 | Regression evidence reconciled | PASS — all four reported results independently re-executed and matched exactly (§4) |
| P4-06 | Structural findings preserved without promotion to PASS | PASS — findings 1–4 and the PA-16 qualification carried AUTHORITY-RESERVED, unchanged (§5) |
| P4-07 | Draft re-freeze act prepared | PASS — DRAFT act prepared with binding sequencing condition (§7); Executor issues nothing |
| P4-08 | No manifest modification performed | PASS — manifest byte-identical at baseline digest `0cb17142…`; diff recorded as DRAFT text only |

## 9. Posture

P4 COMPLETE as preservation assessment and re-freeze preparation. The manifest remains UNMODIFIED at `0cb171421964b80d88c3ca043218858f27bbf5d412144cebe098bb8b1c5c9a3c` (398 members, lockdown at the authorised two-row posture). D-REQ-1 closure preserved intact. Structural findings AUTHORITY-RESERVED. PA-16 REMAINS QUALIFIED. Phase P5 (PRM-D1..D14 consolidated Authority return) next; the draft re-freeze act awaits P5 acceptance and adjudication before any execution request. WS5-A closure NOT authorised; WS5-B NOT OPENED; WS-6 NOT OPENED; thirteen standing pauses in force with the one narrow certified-surface exception; no remote push.

## 10. SF-3(b) corrective-phase addendum (2026-12-15, post-P5 disposition) — §1/§2/§3/§6/§7 SUPERSEDED IN PART

Under AUTHORITY-CHORAIS-MVP-ER-01-WS5A-P5-STRUCTURAL-FINDINGS-AND-CORRECTIVE-DIRECTION-01 (D-5 narrow bootstrap correction; §9 "Recompute all affected digests after correction … Update the proposed re-freeze diff only where justified"), the corrective phase produced the following additive changes to this package. Sections 1–9 above are preserved unchanged as the P4 historical state.

### 10.1 Drift row 3 — `chord/bootstrap/run_chord.py` (SF-3(b), newly authorised surface)

| Field | Value |
| --- | --- |
| Original (manifest) digest | `6ebbb09fa7ebf7c7d7dfeb377cd89449bc637d29cdb184f2dd06b0e46321a916` (manifest pin, verified pre-edit) |
| Current digest | `1280925bce7d5a9b1a60fb3b716cd5d67474cf239f3cdf638f74b404a7446555` (live-recomputed post-edit) |
| Authorising provision | P5 disposition D-5 + §5.2 (`run_chord.py` `DefaultStageExecutor` construction, `_build_persona_executor` + `persona_executor=` injection) |
| Modification | Minimum dependency wiring: `_build_persona_executor(runtime_context)` materialising the existing `PersonaExecutor` over mock-first `MockProviderAdapter` registrations; `persona_executor=` passed to the existing `DefaultStageExecutor` construction |
| Full attribution | Ledger row 3 (`.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS5A-PERSONA-DISPATCH-01.md`) |

### 10.2 Row 2 digest refresh — `chorais/runtime/stage_executor.py` (SF-4 revalidation extension)

The P5 disposition §6 (SF-4 "RETURN FOR BOUNDED REVALIDATION") requires demonstrating downstream persona consumption through the accepted WS-3 binding model. Authored persona ARGUMENTS were verified to pass through unresolved (pre-edit negative probe silently `terminated`), so `_execute_persona_stage` now resolves arguments through the EXISTING `_ws3a_resolve_authored_container` (the same resolver as tool/prompt stages — no second resolver, no new syntax, no grammar change). **This extension is recorded as an implementation action requiring Authority adjudication** (D-5 authorised the run_chord.py wiring specifically; the extension applies the already-authorised stage_executor surface). Ledger row 2 SF-4 addendum carries the full attribution; the supersession chain is now `86f6dd2a…` → `dee52caf…` → `d2d1e864…` → `d9390b09b800cff43a8c59a77a20edeb47659011e10eba454cc7228417da73eb` (live-recomputed).

### 10.3 Updated proposed manifest diff (SUPERSEDES §6) — P4-03/§9

Exactly THREE digest re-pins. **Membership 398 → 398; no new entries; no deletions; no other field.** D-9: re-freeze execution remains Authority-RESERVED.

```diff
--- tests/fixtures/mvp/lockdown_manifest.json (current baseline 0cb171421964b80d88c3ca043218858f27bbf5d412144cebe098bb8b1c5c9a3c)
+++ tests/fixtures/mvp/lockdown_manifest.json (proposed re-frozen state)
@@ files @@
-  "chord/ir/effective_builder.py": "54cf3c6999a05187a3244e9f040a9338e515ddee4c7d656f96a8d81a770d6855"
+  "chord/ir/effective_builder.py": "81ea7c10a27daf804c620b8eeec12969c263c861c2ed979d1c823286fd8c1700"
-  "chorais/runtime/stage_executor.py": "86f6dd2a61ad63df51146f7fad37031fb2a157798ea3a3e062a62f979e025594"
+  "chorais/runtime/stage_executor.py": "d9390b09b800cff43a8c59a77a20edeb47659011e10eba454cc7228417da73eb"
-  "chord/bootstrap/run_chord.py": "6ebbb09fa7ebf7c7d7dfeb377cd89449bc637d29cdb184f2dd06b0e46321a916"
+  "chord/bootstrap/run_chord.py": "1280925bce7d5a9b1a60fb3b716cd5d67474cf239f3cdf638f74b404a7446555"
```

Post-application expected state: 398 members, 0 drift, 0 missing; lockdown 0 failed / 404 subtests. `chorais/runtime/persona_executor.py` remains UNMODIFIED at `f0588c91…` (no re-pin). Manifest verified UNMODIFIED at baseline `0cb17142…` post-correction (live-recomputed, membership 398 recounted).

### 10.4 Post-correction validation battery (replaces §4 reconciliation for the corrective state)

| Evidence | Pre-correction (P4 §4) | Post-correction re-run | Delta attribution |
| --- | --- | --- | --- |
| Chord sanity | 147/147 | **149/149**, 0 errors | +2 = additive fixtures `ws5a_persona_cli_downstream.chord`, `ws5a_persona_cli_missing_field.chord` |
| Golden + dark | 650 + 14 | **650 passed + 14 subtests** | unchanged (exact) |
| Full unit | 10,579 / 12 / 0 | **10,590 passed / 12 skipped / 0 failed** | +11 = exactly the eleven tests in `tests/unit/test_ws5a_sf3b_cli_conformance.py` |
| XM8 lockdown | 2 failed (rows 1+2) / 3 passed / 402 subtests | **3 failed (rows 1+2+3) / 3 passed / 401 subtests passed** | +1 failure = exactly drift row 3 (`run_chord.py`); 401+3 = 404 subtests total, unchanged; zero unexplained drift |

### 10.5 Sequencing condition (unchanged)

The updated THREE-re-pin diff represents the FINAL corrected WS5-A implementation baseline. Re-freeze execution remains Authority-RESERVED (P5 disposition D-9) until the Authority accepts the corrective completion package and any further adjudicated implementation is complete; if the Authority directs corrections touching any pinned surface, this diff is superseded again by addendum.

### 10.6 Execution annotation — three-entry re-freeze EXECUTED under the issued instrument (additive, 2026-12-15)

**Authorising instrument:** AUTHORITY-CHORAIS-MVP-ER-01-WS5A-CORRECTIVE-ACCEPTANCE-AND-XM8-ISSUE-01, FORMALLY ISSUED (§3, recorded verbatim in programme history). The §6 THREE-re-pin proposed diff was applied EXACTLY as recorded: `chord/ir/effective_builder.py` → `81ea7c10…`, `chorais/runtime/stage_executor.py` → `d9390b09…`, `chord/bootstrap/run_chord.py` → `1280925b…`; membership 398 → 398; no membership change; no other manifest modification. All three on-disk digests were independently recomputed pre- and post-application and MATCH the authorised posts. Manifest digest updated `0cb17142…` → `761abb8090bcfed734571e0f330ea66ea13defb49c42d8e336e8fad973720eab`.

Post-application battery (instrument §4) met exactly: XM8 lockdown 3 passed / 404 subtests / 0 failed; chord-sanity 149/149 / 0 errors; golden+dark 650 passed + 14 subtests; full unit 10,590 passed / 12 skipped / 0 failed; zero unexplained drift; D-REQ-1 closure preserved (all three rows re-verified MATCH; additive annotation in `D-REQ-1-CLOSURE-RECORD-01.md` §8); `persona_executor.py` unchanged `f0588c91…`. Full pre/post verification detail: ledger gate record `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS5A-PERSONA-DISPATCH-01.md` (Re-freeze execution gate record) and execution record `.fugue/state/CHORAIS-MVP-ER/WS5A-XM8-REFREEZE-EXECUTION-RECORD-01.md`.

**Status update:** this package's §6/§7 DRAFT status is discharged — the proposed diff is no longer DRAFT; it is EXECUTED under explicit Authority authorisation. P4-08 ("No manifest modification performed") was satisfied at P4 assessment time and has been superseded by the separately authorised execution act; no historical section above is rewritten. T10 remains PARTIAL as recorded pending the Executor's PASS recommendation and separate Authority determination of WS5-A completion (instrument §5).

End of WS5A-P4-PRESERVATION-ASSESSMENT-AND-REFREEZE-PREPARATION-01 (with §10 corrective-phase addendum and §10.6 execution annotation).
