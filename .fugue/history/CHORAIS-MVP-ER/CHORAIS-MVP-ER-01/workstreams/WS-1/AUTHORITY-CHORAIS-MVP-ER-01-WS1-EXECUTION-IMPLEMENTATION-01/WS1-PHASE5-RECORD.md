# WS1-PHASE5-RECORD

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS1-PHASE5-VALIDATION-COMMISSION-01
Parent: AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01
Preceding: AUTHORITY-CHORAIS-MVP-ER-01-WS1-PHASE4-ACCEPTANCE-DISPOSITION-01 (Phase 4 ACCEPTED; System Probe R4 RUNTIME-REALISED; RC-I11-2 CLOSED WITH QUALIFICATIONS)
Authority: figurativelycthulhu
Executor: Zed
Classification: Executor evidence record — SP-15 parity, governance/provenance/replay validation, wider regression, freeze reconciliation, R1–R5 assessment, completion readiness
Date: 12 December 2026
Evidence tree: commit `5ddbb88cb30ca26385314b6429d2b501a561ce1f`, branch `main`; working tree carries only authorised WS-1 surfaces plus permitted new modules and recorded expectation updates (dirty by design; full inventory in D6 §6)

Scope discipline: this record contains NO WS-1 closure, NO XM8 re-freeze execution, NO R5 self-acceptance and no lifting of standing pauses. All determinations are Executor recommendations reserved to the Authority (commission §13 AC-P5-25, §17).

---

## D1 · Entry-Point Parity Matrix (EP-01..EP-05)

**Evidence instrument:** `tests/unit/test_ws1_phase5_entrypoint_parity.py` — 19 tests / 45 subtests, passing (`19 passed, 45 subtests passed in 29.19s`, rerun and confirmed on the evidence tree). The suite is self-contained: `setUpModule` builds the real `chorais-probe` wheel (`uv build`) and installs it to a temporary target, then exercises each entry point through its real transport.

| Entry point | Path exercised | Mechanism | Result |
|---|---|---|---|
| EP-01 `chord run` | CLI, `chord.cli:main` with real argv (`["run", fixture]`), cwd = temp rundir | subprocess-isolated child per scenario; `Popen`-boundary start observer | PASS (P5-01..P5-05, P5-09..P5-12 CLI legs) |
| EP-02 `chorais run` (default mode) | CLI, `chorais.cli.main:main`, `CHORAIS_STD_DIR` set for non-repo cwd | same child isolation | PASS |
| EP-03 `run_chord_source` | programmatic, in-process | batched scenarios with per-scenario start deltas | PASS |
| EP-04 `run_chord_file` | programmatic file-based, in-process | batched scenarios | PASS |
| EP-05 Sutarti `POST /api/execute` | real `SutartiRuntime` + uvicorn (port=0) + login/CSRF + HTTP execute | positives batched; negatives isolated per-child for zero-start proof | PASS |

**Parity dimensions verified on every entry point:** Chord source interpretation, plugin discovery/admission, capability resolution, provider identity, authored argument carriage, governance decision, subprocess invocation, result propagation, failure typing, provenance, trace correlation (commission §4.2).

**Permitted differences observed (presentation-only, commission §4.3):** CLI prints human-readable output; HTTP returns the Sutarti response envelope. None of the SHALL-NOT-differ dimensions (plugin identity, selected capability, authored arguments, governance decision, refusal-before-execution ordering, failure classification, invocation provenance) differ — see D3 for the recorded HTTP presentation divergence and its Gate P5-B disposition.

**I11 acceptance gates carried forward (commission §5.2/I11 addendum §7):** Gate I11-A (origin classification), I11-B (loader policy), I11-C (canonical admission), I11-D (governance), I11-E (regression), I11-F (real installed wheel) — all remain satisfied at the evidence tree; I11-F is exercised by the parity suite itself, which installs and drives the actual built wheel.

## D2 · SP-15 Conformance Report (P5-01..P5-16)

| Test | Scenario | Result | Evidence |
|---|---|---|---|
| P5-01 | `chord run` executes `greet` | PASS | correct `Hello <value>` output; plugin identity `probe@0.1.0`; real subprocess start delta observed |
| P5-02 | `chorais run` executes `greet` | PASS | equivalent canonical execution |
| P5-03 | `run_chord_source` executes `greet` | PASS | equivalent execution and trace |
| P5-04 | `run_chord_file` executes `greet` | PASS | equivalent execution and trace |
| P5-05 | Sutarti HTTP executes `greet` | PASS | equivalent execution and governance through `POST /api/execute` |
| P5-06 | zero-argument `system_name` | PASS | succeeds on all 5 paths, no fabricated arguments |
| P5-07 | `read_fixture` | PASS | packaged fixture content preserved on all 5 paths |
| P5-08 | `delayed_echo` | PASS | identifier, bounded delay and completion result preserved; sequential, correct |
| P5-09 | governance refusal | PASS | equivalent refusal semantics across all 5 paths (D3) |
| P5-10 | unknown capability | PASS | explicit failure, no fallback, on all 5 paths |
| P5-11 | unadmitted plugin | PASS | fail-closed behaviour on all 5 paths |
| P5-12 | invalid arguments | PASS | explicit validation failure on all 5 paths |
| P5-13 | provider identity | PASS | `probe@0.1.0` preserved on all 5 paths |
| P5-14 | invocation identity | PASS | stable deterministic identity, equal across all 5 entry points and stable across 2 independent child runs |
| P5-15 | trace correlation | PASS | execution evidence attributable across interfaces; persisted artefacts on CLI (`outputs/traces/*.json`) and HTTP (`trace_artefact`) legs |
| P5-16 | replay | PASS | applicable replay evidence valid; deterministic identity stable under equivalent inputs |

**Gate P5-A: PASS.** All five entry points demonstrate the accepted canonical execution semantics; the passing programmatic legs alone were not relied upon (commission §5, "A passing programmatic test alone is insufficient" — EP-01 and EP-05 are real end-user transports).

**Recorded limitations carried from I-13 (unchanged):** the 1b scena `memory{}` shape limitation and the 3b loudness delta-class limitation remain as recorded in `WS1-I13-FIXTURE-REWRITE-RECORD-01.md`; they are component-evidence classifications, not SP-15 failures.

## D3 · Governance Parity Report

**Positive control (§6.1):** authorised `greet` invocation on every entry point — passes governance, executes the real subprocess, returns the expected result, preserves plugin identity, produces attributable evidence. PASS ×5.

**Negative control (§6.2):** equivalent invocation with an authored `tool_denylist` denial on every entry point — refused by runtime governance (`runtime.policy.tool_disallowed`, origin `tool_invoker`), shell subprocess never starts (independent `Popen`-boundary observation, zero starts), explicit refusal outcome, refusal attribution preserved in returned evidence and in persisted trace artefacts, no fallback execution. PASS ×5.

**Refusal-before-execution ordering (§6.2, mandatory controls):** governance evaluation precedes subprocess invocation on every path; a refused operation cannot invoke the shell command; the refusal is distinguishable from an execution failure (typed governance outcome vs typed execution error); refusal evidence is preserved; no synthetic success is produced; missing signature evidence is never represented as verified.

**Transport presentation divergence (§6.3):** the HTTP surface returns outer status `completed` with the typed refusal fully present inside `result.output` (outcome class, reason, origin), whereas the CLI surfaces the typed refusal as the failure itself. Classification: **presentation-only envelope difference** — the governance semantics, refusal type, refusal reason, attribution and process-non-start property are identical inside the envelope; nothing is concealed and no diagnostic information is lost. A surface that concealed refusal as successful execution would fail; this one does not (the outcome class inside the envelope is the refusal). **Gate P5-B: PASS.**

**Security distinction (preserved verbatim, binding):** SP-08 proves refusal before the shell subprocess starts. It does not prove that Python plugin import was prevented. Observed separately at the evidence tree: during authorised discovery/admission the plugin module IS imported before governance (`plugin_imported: true` in child-payload evidence, zero subprocess starts); during unauthorised-posture runs (unadmitted, missing local authorisation, version mismatch) the plugin is NOT imported at all (`plugin_imported: false`). Post-load admission is NOT equivalent to pre-load verification.

## D4 · Provenance and Replay Report

| Property | Result |
|---|---|
| Distribution identity | real built `chorais-probe` wheel, installed to isolated target; distribution `EntryPoint.dist.version` cross-validated per A-1 |
| Plugin identity and version | `probe@0.1.0` retained through discovery → admission → resolution → invocation → result on all 5 entry points (P5-13) |
| Capability identity | invoked operation identifiable in trace and result evidence |
| Authored arguments | exact carriage verified (greet value, delayed_echo identifier/delay, denylist membership) |
| Invocation identity | deterministic and stable: equal across all 5 entry points for equivalent invocations (P5-14); stable across 2 independent child runs |
| Execution result | propagates unchanged through bridge and transports |
| Governance decision | recorded in returned evidence and persisted traces |
| Trace correlation | programmatic `tool_trace` and canonical `trace` shapes normalised and correlated; persisted artefacts: `outputs/traces/*.json` (CLI cwd), Sutarti `trace_artefact` (HTTP) |
| Replay evidence | refusal/failure invocations remain attributable in replay evidence (P5-16, SP-11C class) |
| No fabrication | no signature, ownership or trust evidence fabricated anywhere in the pathway (I11-24 class; §8.2) |

**Environmental variation (§7.2):** `system_name` returns the host `uname` value — an environmental output that may differ between systems; this is distinguished from the deterministic invocation identity, which does not vary for equivalent inputs. Deterministic orchestration evidence is separated from environmental outputs throughout the suite.

**Gate P5-C: PASS.**

## D5 · Regression Assessment

### Unit suite (AC-P5-11)

- `pytest tests/unit -q` → **10,007 passed, 12 skipped, 0 failures**.
- Accepted Phase-4 baseline: 9,988 passed / 12 skipped / 0 failed. Delta: **+19 passing tests, zero regressions** (the 19 new Phase-5 parity tests). Fully attributed.

### Integration suite

- `pytest tests/integration -q` → **292 passed, 3 failed**. Failures: CLI persona-resolution (`ArtifactNotFoundError: persona reference not found in stdlib scope`) raised from **unmodified** `cognition/registry/resolve.py:147`. Pre-existing; no failing module exercises any WS-1 surface; no WS-1 attribution. Recorded, not repaired (outside scope).

### Batch suite (M-1 population, AC-P5-14)

- Current run of the batch population (`test_batch_g1_inventory.py`, `test_batch_g2_audit_harness.py`, `test_hitl_2_batch_*`, `test_hitl_3_batch_*`) → **891 passed, 441 failed, 145 errors across 27 files**.
- This far exceeds the "61 pre-existing failures" recorded at consolidated ratification; the 61 figure dates to the pre-WS-1 ratification snapshot and does not describe the current tree. Per commission §8.1 discipline ("any subsequent difference SHALL be attributed"), the current state is recorded as observed rather than attempting to reproduce 61.
- Failure mechanisms verified: (a) `RegistryIdentityVersionError` from **unmodified** `chorais/registry/base_registry.py:397` (unversioned legacy registrations such as `openai-gpt4`); (b) `ArtifactNotFoundError` stdlib-scope persona resolution from **unmodified** `cognition/registry/resolve.py:147`. No failing batch module exercises `admission.py`, `context_builder.py`, `stage_executor.py`, `scena/ast.py` or `run_chord.py`. **No WS-1 attribution.**
- NC-6/M-1 disposition remains OUTSTANDING (separately commissioned per the programme-open record). **WS-1 closure blocker per AC-P5-14** — see D10.

### Golden / replay / ecos_hello suite

- 337 passed, **1 failed**: `tests/golden/governance/test_x710_contract_wiring_golden.py::test_contract_wiring_snapshot_matches_expected` — actual `admission_ingestion.admitted_names=[]`, `shim_codes=[]`; expected `["demo-provider"]` / `["X8701"]`.
- Root cause (verified): the fixture generator `tests/golden/x69_asset_generators.py:460` feeds a synthetic `_FakeEntryPoint("demo-provider", "demo.module:Adapter")` — a name lacking the `Name@Version` carrier form — into the A-1-modified `_load_entry_point` (`chorais/execution/admission.py:762–770` → `_resolve_entry_point_identity_version` fail-closed). The fail-closure is the authorised I-3 behaviour working as specified; the golden expectation predates A-1 and was never re-baselined.
- Attribution: **WS-1-attributed (authorised I-3 contract change)**; invisible to Phases 1–4 because their "full unit suite" scope was `tests/unit` only. No WS-1 record mentions X710 prior to this record.
- Disposition: **NOT fixed.** §8.3 prohibits silent fixture rewriting, and no authority instrument covers the X710 fixture. Recorded as residual concern **RC-P5-1** (D8); correction requires a separately authorised I-13-style re-baseline act.

**Gate P5-D: PASS with recorded attribution** — regression results are complete, attributable and consistent with the accepted implementation baseline; the two outstanding items (M-1, X710) are attributed and routed, not absorbed.

## D6 · Freeze Reconciliation

All digests recomputed 2026-12-12 with `shasum -a 256` at the evidence tree; manifest pins extracted from `tests/fixtures/mvp/lockdown_manifest.json`.

### WS-1 modified pinned files — reconciled

| File | Ledger original (= manifest pin, verified) | Ledger resulting | On-disk (recomputed) | Reconciles |
|---|---|---|---|---|
| `chorais/execution/admission.py` | `94c5e016…` | `1a8a8449…` | `1a8a8449…` | ✓ (chain I-3 `94c5e016…→d66fdfa9…`, I-11 `d66fdfa9…→1a8a8449…`) |
| `chord/bootstrap/run_chord.py` | `2feeb155…` | `a0c85617…` | `a0c85617…` | ✓ (chain I-4 `2feeb155…→862e99cd…`, Phase-4 sub-mod `862e99cd…→a0c85617…`) |
| `chorais/scena/ast.py` | `19844e11…` | `503ff170…` | `503ff170…` | ✓ (I-6) |
| `chorais/runtime/stage_executor.py` | `40355060…` | `7168be3c…` | `7168be3c…` | ✓ (I-7) |
| `chorais/runtime/context_builder.py` | `599f5b5f…` | `90fc9974…` | `90fc9974…` | ✓ (I-10) |
| `tests/golden/{simple,multi_stage,transitions,invocations,governance,expansions}/runtime_result.json` ×6 | per-ledger originals | per-ledger resulting | all 6 match | ✓ (I-13 recorded batch) |

### Pre-existing stale manifest entries — unchanged from baseline (repair, not modification)

`chorais/execution/node_executor.py`, `chord/emitter/common.py`, `chord/ir/builder.py`, `chord/ir/effective_builder.py`: on-disk digests equal the baseline digests recorded at opening (`d35ac664…`, `97e89a42…`, `a1c2cbcb…`, `54cf3c69…`) and differ from their (stale) manifest pins. The files were NOT modified by WS-1; their manifest entries enter the re-freeze request only as pre-existing-drift repair (§9.2: not retrospectively attributed to WS-1).

### Recorded deviation (ledger I-8, carried into D2/D6 as required)

`chord/ir/builder.py` (Class-B listed surface) was NOT modified; the 6b scheduling-qualifier diagnostics were implemented at Locus B (`chorais/scena/ast.py`). Sanctioned by the semantic-realisation audit (materialisation-locus diagnostics); manifest entry handled as pre-existing repair only.

### Non-pinned expectation updates

Authorised and attributed by `WS1-I13-FIXTURE-REWRITE-RECORD-01.md` steps (b)–(f): ensemble/onboarding `expected_canonical.json` ×3, ecos_hello replay pins, x107 docs-gallery expectations, x10/x5410c unit expectations, xm7 golden variants. These are outside the XM8 manifest and require no re-freeze action.

### New modules (unpinned, permitted)

`chorais/execution/plugin_manifest_loader.py` (I-11) and `chorais/runtime/plugin_invocation_bridge.py` (A-2): new files, outside the pinned set; no manifest entry required.

### Working-tree inventory

Modified production files: exactly the five WS-1 permitted surfaces above. Modified test/fixture files: the I-13-recorded expectation set listed above. New: WS-1 conformance test modules, the two permitted new modules, and Fugue programme records. No excluded certified surface touched.

**Gate P5-E: PASS** — the freeze ledger is reconciled; the consolidated re-freeze request (`WS1-XM8-CONSOLIDATED-REFREEZE-REQUEST-01.md`) is complete and ready for Authority consideration. The manifest itself is untouched (AC-P5-17).

## D7 · Consolidated XM8 Re-freeze Request

Prepared and filed as `WS1-XM8-CONSOLIDATED-REFREEZE-REQUEST-01.md` (same directory). Contents: proposed re-pins A1–A11 (WS-1 authorised modifications, chains separately attributable) and B1–B4 (pre-existing stale repairs), attributability and preservation rules, supporting evidence, and an explicit non-execution statement. **Not executed; execution is a separate Authority decision.**

## D8 · Residual Concerns Register (updated)

| Concern | Status | Destination / gate |
|---|---|---|
| RC-I11-1 / DG-I11-1 (admitted identity collision, last-wins) | **OPEN** | ECOS-J Plugin Formalisation or separately authorised corrective commission; System Probe uses collision-free identities; no safe-arbitration claim |
| RC-P4-1 (admission-refusal reason not carried into canonical error; carries RC-I11-2-Q1) | **OPEN** | ECOS-J or narrowly commissioned bridge-diagnostic correction; no bridge empty-provider change authorised; remains visible in subsequent reports |
| RC-I11-2 | **CLOSED WITH QUALIFICATIONS** (Phase-4 acceptance disposition §5; qualification preserved verbatim in D3) | — |
| **NEW · RC-P5-1** (X710 contract-wiring golden predates the A-1 version carrier; snapshot expects pre-A-1 admission of the synthetic `demo-provider` entry point; now fails on the authorised I-3 fail-closed behaviour) | **OPEN, PRESERVED AND ROUTED** | Correction via separately authorised I-13-style fixture re-baseline act; no silent rewrite under §8.3; does not block SP-15 or Phase-5 completion; SHALL be visible in WS-1 acceptance and any R5 determination |

Full RC-P5-1 entry appended to `WS1-RESIDUAL-CONCERNS-REGISTER.md` (identifier, evidence, impact, destination, acceptance consequence — per commission §10.4). No concern is silently absorbed into WS-1.

## D9 · R1–R5 Realisation Assessment

| Level | Evidence | Assessment |
|---|---|---|
| R1 DESIGN-REALISED | accepted design (consolidated ratification) | ESTABLISHED |
| R2 CONTRACT-REALISED | ratified plugin/execution contracts; CS-B; D9–D11; A-1; A-2; I-11 | ESTABLISHED |
| R3 COMPONENT-REALISED | independently built/executed `chorais-probe` wheel; adapter; manifest loader; I-11 real-distribution RD-1..RD-3 | ESTABLISHED |
| R4 RUNTIME-REALISED | canonical Chord→runtime execution with governed subprocess invocation — Authority-determined at Phase-4 acceptance §4 | ESTABLISHED (Authority determination) |
| R5 END-USER-REALISED | see below | **RECOMMENDED: R5 DEMONSTRATED WITH QUALIFICATIONS** (not self-accepted) |

**R5 supporting evidence (§11.1 requirements):**
- Intended end-user CLI execution: **real `chord run` CLI process** (EP-01) executing `greet`, `system_name`, `read_fixture`, `delayed_echo` with observable results, plugin identity, attributable provenance and explicit failure behaviour (P5-01, P5-06..P5-08 CLI legs; P5-09 refusal leg).
- Accepted HTTP pathway: **real Sutarti runtime** (`POST /api/execute`) with equivalent semantics (EP-05; P5-05, P5-09 HTTP legs).
- Equivalent governance behaviour across all pathways (D3, Gate P5-B).
- Actual plugin subprocess execution (Popen-boundary start observation, every positive leg).
- Attributable provenance and replay (D4, Gate P5-C).

**Qualifications bounding the R5 recommendation:**
1. M-1 maintenance disposition is OUTSTANDING (AC-P5-14) — WS-1 closure blocker.
2. RC-P5-1 (X710 golden re-baseline) is outstanding — an authorised-surface behavioural change with an unrebaselined golden expectation.
3. Consolidated XM8 re-freeze is pending Authority decision.
4. RC-P4-1 admission-refusal attribution limitation remains visible.
5. Final R5 acceptance and WS-1 closure remain reserved to the Authority; this record makes no self-acceptance.

Per §11.2 the recommendation is **R5 DEMONSTRATED WITH QUALIFICATIONS** — R5 is not claimed solely from programmatic execution; both an end-user CLI and the accepted HTTP pathway are evidenced.

## D10 · WS-1 Completion Readiness Report

**Executor recommendation: PHASE 5 — PASS WITH RESIDUAL CONCERNS. WS-1 closure NOT recommended at this time.**

### Phase-5 acceptance criteria checklist (AC-P5-01..25)

| AC | Criterion | Status |
|---|---|---|
| P5-01..05 | all entry points inspected | ✓ (D1) |
| P5-02 | SP-15 canonical execution parity | ✓ (D2, Gate P5-A) |
| P5-03 | operations execute through intended user-facing pathways | ✓ (real CLI + real HTTP) |
| P5-04 | provider identity and authored arguments consistent | ✓ (D2/D4) |
| P5-05 | governance admission/refusal semantics equivalent | ✓ (D3, Gate P5-B) |
| P5-06 | no prohibited subprocess executes | ✓ (Popen-boundary zero-start evidence) |
| P5-07 | unknown capabilities fail explicitly | ✓ (P5-10 ×5) |
| P5-08 | plugin provenance preserved | ✓ (D4) |
| P5-09 | invocation identity deterministic | ✓ (P5-14) |
| P5-10 | replay evidence satisfies contracts | ✓ (P5-16, Gate P5-C) |
| P5-11 | full unit regression passes against baseline | ✓ (10,007/12/0; +19 new, 0 regressions) |
| P5-12 | integration and golden tests assessed | ✓ (D5: 292/3 integration; 337/1 golden) |
| P5-13 | pre-existing failures distinguished from new regressions | ✓ (D5 attribution) |
| P5-14 | M-1 disposition obtained or identified as closure blocker | **IDENTIFIED AS CLOSURE BLOCKER** (D5/D10) |
| P5-15 | modified pinned files have reconciled digests | ✓ (D6) |
| P5-16 | consolidated re-freeze request complete | ✓ (D7) |
| P5-17 | no unauthorised manifest update | ✓ (manifest untouched) |
| P5-18 | frozen API compatibility preserved | ✓ (SC-08 verification after each pinned edit; ledger §3) |
| P5-19 | thirteen standing pauses respected | ✓ (no pause-lifting activity undertaken) |
| P5-20 | R-17-6 concerns accounted for | ✓ (ledger preserved by reference; no concern touched) |
| P5-21 | RC-I11-1 and RC-P4-1 correctly routed | ✓ (D8) |
| P5-22 | R5 supported by actual end-user evidence | ✓ (D9, CLI + HTTP) |
| P5-23 | no excluded certified surface modified | ✓ (D6 inventory) |
| P5-24 | no implementation scope widened | ✓ (Phase 5 was validation + permitted fixtures/tests only) |
| P5-25 | completion recommendation without self-certification | ✓ (this record) |

### WS-1 closure readiness

**Not ready.** Outstanding Authority actions before WS-1 closure can be recommended for acceptance:

1. **M-1 maintenance disposition** (NC-6 concern ledger): current batch population 441F+145E/27 files, mechanisms in unmodified files, no WS-1 attribution; disposition required per AC-P5-14 before closure.
2. **RC-P5-1**: separately authorised I-13-style re-baseline of the X710 contract-wiring golden.
3. **WS1-XM8-CONSOLIDATED-REFREEZE-REQUEST-01**: Authority determination to execute the proposed re-pins A1–A11 and repairs B1–B4.
4. **R5 determination** and final WS-1 acceptance: reserved to the Authority (recommended: R5 DEMONSTRATED WITH QUALIFICATIONS).
5. Standing reservations remain: RC-I11-1 → ECOS-J; RC-P4-1 → ECOS-J or narrow bridge-diagnostic commission.

### Remaining Executor statements

- All thirteen standing pauses remain in force; no pause is lifted.
- The R-17-6 sixteen-concern ledger remains preserved by reference; nothing reopened, reassigned, absorbed or silently closed.
- No excluded certified surface was modified at any point in Phase 5.
- No WS-1 closure is declared; no R5 acceptance is declared; no XM8 re-freeze is executed.

---

Sign-off (Executor): Zed
Recommendation: PHASE 5 PASS WITH RESIDUAL CONCERNS · SP-15: PASS · R5: DEMONSTRATED WITH QUALIFICATIONS (recommended, not accepted) · WS-1 closure: RESERVED TO AUTHORITY

End of WS1-PHASE5-RECORD
