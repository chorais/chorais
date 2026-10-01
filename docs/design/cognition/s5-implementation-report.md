# S5 Implementation Report — Pseudo-Envelope Retirement

| Field | Value |
|---|---|
| **Status** | S5 COMPLETE · PAUSED — awaiting tech-lead review; S8 not started, not self-authorised |
| **Date** | 2026-09-30 |
| **Batch / Tranche** | HITL-3 / Batch M — Phase M.4.4 (Implementation Mode) |
| **Stage** | S5 — Pseudo-envelope retirement (D-10; R6; R9; approved sequencing position 7) |
| **Authority** | Calum (figurativelycthulhu, tech lead) |
| **Executor** | Zed (GC) |
| **Authorisation** | M.4.4 implementation directive (S7-acceptance advancement ruling, 2026-09-30): S5 authorised under the binding S5 conditions (extract-then-retire; replace-not-preserve); M-S7 lifted for authorised surfaces only; M.4.2 ownership review authoritative |

---

## 1. Scope Executed

S5 retired the D-10 pseudo-envelope surface — `cognition/execution_integration.py`
(`CognitionContext`, `CognitionSemanticPipeline` with its fabricated envelope
stage, six fabricated command handlers, `CognitionIntegrationRegistry`) — and
surgically excised its tests from `tests/phase8b9_integration_tests.py`,
preserving that file's four live surfaces (Abyss / Governance / Mesh /
Provider). Cognition continues to execute exclusively through the ONE ADR-0092
delegation bridge; the retirement removes the last stale parallel cognition
implementation surface.

### Success criteria

| Criterion | Result |
|---|---|
| `cognition/execution_integration.py` retired (module unimportable) | ✅ (deleted; `find_spec` → `None`; import → `ModuleNotFoundError`) |
| R9 extraction performed before retirement (useful ownership/semantics adopted or explicitly rejected) | ✅ (§2.1 — all six rejected with live-replacement evidence) |
| No fabricated handlers / traces / registry output / replay paths preserved | ✅ (module deleted; nothing extracted into replacements) |
| Live Phase 8B.9 surfaces untouched (Abyss / Governance / Mesh / Provider) | ✅ (surgical excision only; 13 tests remain, 11 pass) |
| `cognition_commands.py` final disposition surfaced for tech-lead ratification | ✅ (§5.2 — RETAIN recommendation with standing-note evidence) |
| Bridge demonstrability preserved post-retirement (Request → Delegation → Cognition → Response) | ✅ (golden + integration re-proofs) |
| No behavioural runtime change outside the retired surface | ✅ (cognition regression 3538/3538; full regression 17,886/17,886) |
| Validation green (unit, integration, golden, dark) | ✅ 37/37 |
| Rollback path documented and real | ✅ §6 (with git-HEAD drift caveat) |
| Pause discipline honoured | ✅ §8 |

## 2. Ruling Carriage

| Ruling | Carriage in S5 |
|---|---|
| **D-10** | Retire-when-real: `cognition/execution_integration.py` deleted. The pseudo-envelope it fabricated (`envelope()` stage emitting `envelope_type: cognition.<cli_source>` dicts) is replaced, not preserved — delegation output is the real V1 delegation response envelope. |
| **R6** | Final consolidation disposition resolved per R9: the duplicate-intent pair is now one registered surface (`cognition_integration.py`) plus the retained file-ergonomics surface (`cognition_commands.py` — disposition at §5.2). |
| **R9** | Extract-then-retire honoured: §2.1 documents the extraction review. Everything useful was already superseded by live, authoritative replacements; nothing fabricated was adopted or preserved. |
| **R12** | Mutation > extension > creation. Production file count **decreased** by one (authorised sole deletion). No new production files created. |
| **M-S8** | Surgical excision of the retirement target only; the trimmed test file retains all four live surfaces rather than being deleted wholesale. |
| **M-S9** | No mutation of contract, identity, or query semantics. |
| **§16.25.2 (cluster deferral)** | No cluster-specific work: the retired module contained no cluster surfaces; no cluster tests touched; no `ActorType.CLUSTER` changes. |
| **Standing principle (tech-lead directive)** | The retirement recommendation carries full non-biased evidence: connections/callers, purpose, reason-for-existence, for/against (§2.2, §5.2). Recorded as a binding standing principle in session log §16.27.2. |

### 2.1 R9 extraction review (evidence from the retired module, 514 LOC)

| Retired surface | Evidence lines | Disposition | Live replacement (already authoritative) |
|---|---|---|---|
| `CognitionContext` | `execution_integration.py:20-52` — version-carrier dataclass with wall-clock default timestamp | **REJECT** | CLI version context (`CLIVersionContext`) + S1 contract fields own version/namespace/execution-id carriage; wall-clock-in-context contradicts D-8 |
| `CognitionSemanticPipeline` | `:59-296` — normalize/analyze/infer/aggregate heuristic stubs; `envelope()` stage `:247-275` is the D-10 pseudo-envelope itself | **REJECT** | Replaced by S1 contracts + S2 NATOS delegation kinds + S3/S4 bridge; real trace generation lives in the hash-chained `cognition/trace/engine.py` |
| Six fabricated handlers (trace/profile/replay/determinism/lineage/distributed) | `:303-463` — each wraps the same stub pipeline and fabricates its own envelope | **REJECT** | Live observability tools in `chorais/observability/`: `TraceViewerV1`, `ProfilerV1`, `ReplayInspectorV1`, `DeterminismVisualiserV1`, `LineageDebuggerV1`, `DistributedVisualiserV1` (golden-tested post-retirement) |
| `CognitionIntegrationRegistry` + `get_cognition_registry` | `:470-514` — global registry mapping command names to fabricated handlers | **REJECT** | Routing is owned by the standard CLI dispatch (`chorais/cli/main.py`); the S7 registered Mode B surface replaces the registration concept |

No useful ownership, command semantics, or CLI alignment behaviour remained to
extract: every retired class duplicates an intent already owned by an
authoritative live surface. **Nothing was adopted; nothing fabricated was
preserved** — consistent with D-10 and the S7 clarification binding.

### 2.2 Standing-note evidence for the retirement (non-biased for/against)

**Target:** `cognition/execution_integration.py`

- **Connections/callers (post-S7, verified by repo-wide census):** production
  callers = **0** (`chorais/cli/cognition_commands.py` referenced it in a
  docstring only — no import; no XM8 pin references it; no production module
  imports it). Test callers = **1** file (`tests/phase8b9_integration_tests.py:23-25`).
  Docs/scripts mentions = historical narrative only (`PHASE-8B.9` guides,
  M.3/M.4 analysis docs, `scripts/run_phase8b10_cli_surface_audit.sh` GAP-014
  report text) — documentation drift, no runtime dependency.
- **What it does:** Phase 8B.9-era "cognition integration" module: a heuristic
  semantic pipeline (normalize → analyze → infer → aggregate → envelope) plus
  per-command wrappers and a global registry. Its envelope stage fabricates a
  pseudo-envelope; its handlers fabricate trace/registry output.
- **Why it exists:** built for Phase 8B.9 to simulate cognition-enhanced
  diagnostics; superseded by the ADR-0092 bridge family (S1–S7) and the live
  observability tools; retained post-S7 only because its test file still
  imported it.
- **FOR retirement:** single test-only consumer; all six intents have live
  authoritative replacements; it is the D-10 retirement target ratified in
  M.4.2 and re-confirmed at S7 advancement; keeping it preserves a fabricated
  parallel cognition implementation — precisely what M.4.2 prohibited.
- **AGAINST retirement:** it is a "working" module in the sense that it imports
  and its stub pipeline executes (its tests pass, minus two pre-existing
  failures); deletion is irreversible without rollback; the one consuming test
  file requires surgical repair (performed).

**Verdict:** retirement proceeds (D-10/R6/R9 authorised); evidence recorded
here per the standing principle so the tech lead can ratify with full sight.

## 3. Mutation Inventory

### 3.1 Production mutations (1 deletion; 0 new production files)

| File | Mutation | Substance |
|---|---|---|
| `cognition/execution_integration.py` | **DELETED** (514 LOC) | The D-10 pseudo-envelope surface. sole authorised production deletion. |
| `chorais/cli/cognition_commands.py` | **NO MUTATION** (RETAIN recommendation, §5.2) | Post-S7 state kept: real file-ergonomics surface + unwired alternate registration awaiting tech-lead ratification. |

### 3.2 Test mutations (1 surgical edit; 4 new files)

| File | Mutation | Substance |
|---|---|---|
| `tests/phase8b9_integration_tests.py` | Surgical excision (444 → 386 lines) | Removed: the `cognition.execution_integration` import block; the `TestCognitionIntegration` class + section banner (3 tests incl. the pre-existing `KeyError: 'cli_source'` failure); the e2e workflow's cognition step + `inference` assertion; docstring renumbered 5 → 4 components with a retirement note. Retained: all four live surfaces + `TestPhase8B9Integration` (e2e sans cognition step). |

| New file | Tests | Area |
|---|---|---|
| `tests/unit/test_hitl_3_batch_m_s5_retirement_unit.py` | 11 | Module spec `None`; source-tree absence; CLI surfaces carry no retired names and no `execution_integration` references (incl. `main.py`); trimmed file: no retired import/class/test-class, live components retained. |
| `tests/golden/test_hitl_3_batch_m_s5_retirement_golden.py` | 7 | Post-retirement bridge happy path through the registered Mode B core (real V1 response envelope); the six live observability replacements import, instantiate, identify honestly. |
| `tests/dark/test_hitl_3_batch_m_s5_retirement_dark.py` | 12 | Retired-module import fails loudly (direct + from-import; nothing left in `sys.modules`); `cognition` stub does not re-export; old handler path raises `AttributeError`; bridge-chain production sources carry zero retired references. |
| `tests/integration/test_hitl_3_batch_m_s5_retirement_integration.py` | 7 | `main([... cognition run ...])` end-to-end post-retirement; response originates from the ONE bridge (facade capture); trimmed 8B.9 module imports cleanly post-excision and exposes only live classes; live Abyss round-trip + governance/mesh importability. |

### 3.3 Governance / results artefacts

`tests/results/HITL-3/Batch-M/`: `s5-validation.json`, `s5-golden-census.json`,
`s5-cognition-regression.json`, `testsuite-M4.json` (tranche aggregation
target, regenerated at S5 final state). Session log §16.27.2 appended.
**XM8: no re-pin required** (verified: `lockdown_manifest.json` contains zero
references to `execution_integration` or `phase8b9`; no pinned file mutated).

## 4. Validation Report

### 4.1 Scoped S5 validation

`FASTLANE_SLA_SEC=8 python3 chord/tools/chord_test_runner.py --test-dir tests --pattern "test_hitl_3_batch_m_s5_*.py" --json --output …/s5-validation.json --max-workers 4`

**37/37 passed, 0 failed, 0 skipped, 0 errors** (unit 11, golden 7, dark 12,
integration 7).

### 4.2 Golden census

`--test-dir tests/golden --pattern "test_*.py" … --output …/s5-golden-census.json --max-workers 4 --only-failures`

**364/364 passed** = 357 pre-S5 baseline + 7 new S5 golden tests. Zero
regressions.

### 4.3 Cognition regression

`--test-dir tests/cognition --pattern "test_*.py" … --output …/s5-cognition-regression.json --max-workers 4 --only-failures`

**3538/3538 passed** — unchanged from the S7 baseline (the retired module was
not part of `tests/cognition`; the cognition suite is unaffected).

### 4.4 Full regression (tranche aggregation)

`--test-dir tests --pattern "test_*.py" … --output …/testsuite-M4.json --max-workers 4 --only-failures`

**17,886 passed, 0 failed, 17 skipped (standing)** — exactly the S7 baseline
(17,849) + 37 new S5 tests.

### 4.5 Trimmed-file direct state (evidence, not a governed-suite run)

`tests/phase8b9_integration_tests.py` remains outside the governed discovery
set (see §5.1) and was additionally run directly post-excision:
**13 tests — 11 passed, 2 failed**. Both failures are the pre-existing,
M.2-classified ones, unchanged by S5:
`TestProviderIntegration::test_version_negotiation` (`NameError:
CompatibilityStatus` — R-E.2 M.2 consequence) and
`TestPhase8B9Integration::test_end_to_end_workflow` (`AssertionError:
'violation' != 'compliant'` — ComplianceAuditor drift, M.2 §3.2 disposition).
As predicted during investigation, the cognition trim does **not** alter these
failures: the cognition step's own assertions passed before excision and the
two failures live elsewhere in the file.

## 5. Observations & Ratification Requests

### 5.1 Discovery-set correction (evidence correction, S1 precedent)

During investigation it was proven that the prior expectation "excision
removes 3 failing tests from the full-suite count (−3 → 17,846)" was an
**assumption error**:

- `pyproject.toml` `[tool.pytest.ini_options]` defines only `markers` — no
  `python_files` override; pytest default collection matches `test_*.py` /
  `*_test.py` only, and `phase8b9_integration_tests.py` matches neither.
- `chord/tools/chord_test_runner.py` `discover_tests()` (`:133-146`) globs
  `test_*.py` — the file is not discovered there either.
- Empirical proof: the S7-regenerated `testsuite-M4.json` recorded
  17,849 passed / 0 failed while the phase8b9 file carried 3 failing tests.

Therefore the file is **outside the governed discovery set** (consistent with
the M.2 closure §3.2), the excision contributes **delta 0** to the full-suite
count, and the correct expectation — 17,849 + 37 = 17,886 — was confirmed
empirically (§4.4). Recorded per the S1 precedent: correct the baseline with
evidence; no design-doc amendment in S1–S8 scope (M.4.2/ownership docs that
say "retire the test file in the same mutation" are documentation drift →
M.6; the file is trimmed, not deleted, and remains outside discovery — no
ownership decision changes). Do **not** "fix" discovery to include the file:
that would import 2 pre-existing failures into the governed suite.

### 5.2 `chorais/cli/cognition_commands.py` — final disposition: RETAIN (recommendation)

Per R6/R9 and the standing principle, the disposition is presented with
non-biased evidence for tech-lead ratification:

- **Connections/callers:** production callers = **0** (not registered in
  `main.py`; the authoritative registration is
  `cognition_integration.register_cognition_subcommand`). Test callers =
  **4 files**: S7 unit (`:31-40`; `TestFileErgonomics` patches
  `chorais.cli.cognition_commands.run_cognition_delegation`), S7 golden
  (`:22-28`), S7 integration (`:27-31`), plus S1/S2 baseline-guard sets
  (`CHORAIS_COGNITION_BASELINE` in `test_hitl_3_batch_m_s1_contracts_integration.py:62-66`,
  `test_hitl_3_batch_m_s2_natos_integration.py:57-60`).
- **What it does (post-S7, 114 lines):** Mode B file ergonomics —
  `handle_cognition_file_run` reads file content verbatim as the canonical
  task query (M-S9), delegates through the shared core
  `run_cognition_delegation`, emits the real V1 delegation response envelope,
  errors via the canonical CLI error surface with exit 1.
  `setup_cognition_commands` is the retained unwired alternate registration
  (argparse rejects a second `cognition` subparser).
- **Why it exists:** Phase 8B.10 file ergonomics (GAP-012); R6 ruled the files
  "not retired at this time; command-surface concept retained"; S7 uplifted
  the stale handlers into real bridge-backed implementation.
- **FOR retention:** real, non-fabricated, bridge-backed functionality,
  exercised and validated by S7 golden + unit tests; R8 shared-core
  compliance (one implementation, two entry contexts); file-as-query is a
  distinct, useful CLI semantic; deletion would remove validated
  functionality and churn S7 tests + S1/S2 baselines for no architectural
  gain (M-S8 conservatism; R12 mutation>extension>creation).
- **AGAINST retention:** the unwired `setup_cognition_commands` is a dead
  registration surface; two registration surfaces in one command family
  could drift.

**Recommendation: RETAIN — no mutation.** If the tech lead instead rules to
trim the dead `setup_cognition_commands` registration function, that is a
small follow-up mutation inside an already-authorised surface.

### 5.3 Git-HEAD drift caveat (rollback-critical; S3-incident pattern)

`git diff HEAD` conflates S5 excision with **pre-existing uncommitted drift**
in `tests/phase8b9_integration_tests.py`: HEAD (506 lines) carries 62 lines of
M.2-era provider-authority content that the pre-S5 working tree had already
trimmed (the `ProviderRegistry`/`ProviderInvoker` import names, the
`test_provider_registry` / `test_provider_invoker` tests, and the e2e
provider step). Consequences:

- The pre-S5 working tree (444 lines) — not HEAD — was the authoritative
  baseline (same lesson as the S3 XM8 manifest recovery).
- Rollback for the test file must **reverse-apply the five S5 edits** (§6);
  `git checkout HEAD -- tests/phase8b9_integration_tests.py` would resurrect
  62 lines of already-retired drift and is prohibited.
- For `cognition/execution_integration.py`, HEAD ≡ pre-S5 working state
  (verified: pure 514-deletion, 0 insertions), so `git checkout HEAD --` is
  exact for the module.

### 5.4 Documentation-drift register (M.6; no runtime dependency)

Historical references to the retired module (recorded, not amended):
`docs/phases/PHASE-8B/PHASE-8B.9-IMPLEMENTATION-GUIDE.md`,
`PHASE-8B.9-QUICK-REFERENCE.md`, `docs/design/cognition/m3-state-of-the-union.md`,
`cognition-entrypoint-analysis.md`, `implementation-surface-ownership-review.md`,
`m4-vs-m5-boundary-analysis.md`, `conversation_history/*` (historical records —
never touched), and the GAP-014 narrative inside
`scripts/run_phase8b10_cli_surface_audit.sh`. Documentation-truthing is M.6
work.

### 5.5 Deferred items

- **Cluster concerns:** none discovered; §16.25.2 deferral unaffected.
- **LC-M4-S6-INGRESS:** unchanged, informational only; no repair authorised.
- **x499:** unchanged latent concern; not attributable to S5; monitoring only.
- **S8 territory:** `cognition/invocation/provider_invoker.py` provider-authority
  retirement and provider-dispatch surfaces (R2/R3) — untouched by S5; the
  pre-existing `CompatibilityStatus` NameError in the trimmed file also
  remains S8/provider-surface territory, unchanged.

## 6. Rollback Verification

| Mutation | Rollback procedure | Status |
|---|---|---|
| `cognition/execution_integration.py` deleted | `git checkout HEAD -- cognition/execution_integration.py` | ✅ exact (HEAD ≡ pre-S5 state, verified) |
| `tests/phase8b9_integration_tests.py` excised | Reverse-apply the five documented edits (restore import block; restore `TestCognitionIntegration` + banner; restore e2e cognition step + assertion + step-4 comment; restore 5-component docstring). **Do NOT** `git checkout HEAD --` (would resurrect 62 lines of pre-existing M.2 drift — §5.3) | ✅ deterministic reverse documented |
| 4 new S5 test files | Delete the four `test_hitl_3_batch_m_s5_retirement_*.py` files | ✅ additive, trivially reversible |
| `testsuite-M4.json` etc. | Regenerate from the pre-S5 state; prior S7 artefacts remain in tranche history | ✅ |

## 7. Behavioural Statement

No behavioural runtime change outside the retired surface:

- The retired module had **zero production callers**; its only consumer was a
  test file outside the governed discovery set.
- The bridge chain (`persona_executor.py` seam → `execution_identity.py` →
  `cognition/engine/runtime.py` facade → Mode B CLI core) is untouched and
  re-proven green post-retirement (golden + integration + full regression).
- Cognition regression 3538/3538 and full regression 17,886/17,886 (0 failed,
  17 standing skips) confirm no unintended behavioural impact.
- After S5, no parallel cognition implementation surface remains: one bridge,
  one contract family, one ingress path, one response path, one replay path,
  one authoritative implementation (M.4.2 authoritative end state, advanced).

## 8. Pause Statement

**S5 is COMPLETE. PAUSED.** Mutation inventory, validation report, rollback
verification, and session-log update (§16.27.2) are delivered. S8
(provider-authority disposition / CEIT-chain authority retirement) has NOT
been started and is NOT self-authorised. Awaiting tech-lead review of:

1. S5 acceptance (including the §2.2 standing-note retirement evidence).
2. §5.2 `cognition_commands.py` RETAIN disposition ratification.
3. §5.1 discovery-set correction acknowledgement.
4. §5.3 git-HEAD drift caveat acknowledgement (rollback discipline).
5. Advancement ruling: S8 per the approved sequencing.

---

**Prepared By:** Zed (GC)
**For:** Calum (figurativelycthulhu, tech lead)