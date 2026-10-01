# S8 Implementation Report — Provider-Invoker Authority Retirement

| Field | Value |
|---|---|
| **Status** | S8 COMPLETE · PAUSED — awaiting tech-lead review; final M.4 status assessment included; no further M.4 stages self-authorised |
| **Date** | 2026-09-30 |
| **Batch / Tranche** | HITL-3 / Batch M — Phase M.4.4 (Implementation Mode) |
| **Stage** | S8 — Provider-invoker authority retirement (R2; R3; approved sequencing position 8 — FINAL stage) |
| **Authority** | Calum (figurativelycthulhu, tech lead) |
| **Executor** | Zed (GC) |
| **Authorisation** | M.4.4 implementation directive (S5-acceptance advancement ruling, 2026-09-30): S8 authorised under the binding S8 conditions (one runtime / one bridge / one provider authority / one execution authority; retire only after ownership verified; friction → extend authoritative ownership); M-S7 lifted for authorised surfaces only; M.4.2 ownership review authoritative |

---

## 1. Scope Executed

S8 retired the R2 provider-execution authority — `cognition/invocation/provider_invoker.py`
(CEIT-1.5, 106 LOC) — together with its now-empty `cognition/invocation/` namespace
directory and its dedicated test file `tests/cognition/test_provider_invoker.py`
(14 tests). After S8 there is exactly ONE provider-execution authority: the Chorais
runtime (R3). CEIT discipline (CEIT-1.8/1.9 `crc_assembler`/`execution_wrapper`;
text renderer) is preserved untouched per R2. **F1 (the `invoke_provider` name
collision) is now fully resolved**: the name exists only on the authoritative
X.9-gated surface.

### Success criteria

| Criterion | Result |
|---|---|
| `cognition/invocation/provider_invoker.py` retired (module unimportable; namespace directory gone) | ✅ (deleted; `find_spec` gone for module and namespace; import → `ModuleNotFoundError`) |
| R9 extraction review performed before retirement (nothing useful remained to extract) | ✅ (§2.1 — all four module intents rejected with live-replacement evidence) |
| Standing-note retirement evidence recorded (callers / purpose / why-exists / for-against) | ✅ (§2.2 — the binding standing principle, applied) |
| F1 name collision resolved (`invoke_provider` = sole authoritative signature) | ✅ (golden proves the runtime signature; dark proves the CEIT-1.5 convention is gone) |
| CEIT discipline preserved (crc_assembler / execution_wrapper / replay_envelope skeleton / text renderer) | ✅ (golden + unit prove importability and byte-determinism) |
| One provider-execution authority (R3 surfaces untouched, functional, X.9-gated) | ✅ (integration proves happy path, stability, loud X.9 block with immutability) |
| Bridge demonstrability preserved post-retirement (Request → Delegation → Cognition → Response) | ✅ (golden + integration re-proofs; facade capture: ONE bridge) |
| No behavioural runtime change outside the retired surface | ✅ (cognition regression 3524/3524; full regression 17,933/17,933) |
| Validation green (unit, integration, golden, dark) | ✅ 61/61 |
| Rollback path documented and real | ✅ §6 (exact HEAD restore — **no drift caveat needed this stage**) |
| Pause discipline honoured; final M.4 status assessment returned | ✅ §8 |

## 2. Ruling Carriage

| Ruling | Carriage in S8 |
|---|---|
| **R2** | Retire authority, preserve discipline — executed exactly: the CEIT-1.5 provider-execution authority is deleted; the CEIT-1.8/1.9 deterministic discipline (`cognition/crc/`) and the text renderer are untouched and proven intact (golden + unit). |
| **R3** | Chorais owns provider execution — no second provider-routing authority was created or retained. The authoritative surfaces (`chorais/runtime/provider_runtime.py`, `chorais/provider/backend/interface.py`, `chorais/execution/provider/execution_runtime.py`) were verified live, X.9-gated, and re-proven functional post-retirement (integration). |
| **R9 / R12** | Extract-then-retire honoured (§2.1); mutation > extension > creation: production file count **decreased** by two (authorised deletions only); **zero new production files**. |
| **M-S8** | Surgical: only the two authorised deletions + the four authorised S8 validation files; no collateral mutation. |
| **M-S9** | No mutation of contract, identity, or query semantics. |
| **§16.25.2 (cluster deferral)** | No cluster-specific work: the retired module contained no cluster surfaces; no cluster tests touched; no `ActorType.CLUSTER` changes; none discovered. |
| **Standing principle (retirement evidence)** | The recommendation carries full non-biased evidence — connections/callers, what the file does, why it exists, for/against (§2.2). Retirement was executed only after the M.4.2/R2/R3 ownership verdict, and evidence is recorded here per the standing principle. |
| **F1 (HIGH RISK, M.4.3 §7)** | `invoke_provider` name collision — **RESOLVED by this stage**, exactly as pre-disposed: "RESOLVED by R2/S8 — provider_invoker authority retired; Chorais runtime is the sole provider-execution authority". |

### 2.1 R9 extraction review (evidence from the retired module, 106 LOC)

| Retired surface | Evidence lines | Disposition | Live replacement (already authoritative) |
|---|---|---|---|
| Deterministic JSON payload construction (persona/query/context/behaviour_state; CRC-field stripping) | `provider_invoker.py:37-72` | **REJECT** | Deterministic request-payload construction is owned by `PersonaExecutor._normalize_request` (`chorais/runtime/persona_executor.py`) on the seam path and by the frozen S1 delegation contract family at the boundary; strict non-mutation semantics are proven on the authoritative path (fastlane immutability dark test). |
| CIC-mode validation + dispatch (json/text; `render_text_mode` call) | `:72-84` | **REJECT** | Text-mode rendering itself is R2-preserved discipline (`cognition/renderer/text_renderer.py` — untouched, still byte-deterministic per DR-S6-4); the CEIT-1.5 dispatch wrapper around it has no live consumer. |
| Placeholder adapter invocation (`raw_response = adapter(request_payload)` — "In a real implementation, this would be the actual provider logic") | `:91-99` | **REJECT** | Real provider execution = X.9-gated `chorais.runtime.provider_runtime.invoke_provider` → `ProviderExecutionRuntime.invoke_request` → `invoke_provider_backend` (R3). This placeholder is precisely the M.5-classified "fabricated execution" family — retired, not extracted. |
| Error accumulation without raising (silent success-with-errors `errors` list) | `:52-98` | **REJECT** | The authoritative path fails loudly (`ProviderInvocationRuntimeError`, `PersonaProviderError`, X.9 enforcement messages) per the S1 loud-fail doctrine; error envelopes are owned by `chorais/runtime/errors.py` + the provider error-mapping family. |

Nothing useful remained to extract: every module intent is owned by a live
authoritative surface. **Nothing was adopted; nothing fabricated was preserved.**

### 2.2 Standing-note evidence for the retirement (non-biased for/against)

**Target:** `cognition/invocation/provider_invoker.py`

- **Connections/callers (repo-wide census, verified before deletion):**
  production callers = **0**. Test callers = **1 file**
  (`tests/cognition/test_provider_invoker.py` — 14 tests, g1–g6 golden + d1–d8
  dark, 100% dedicated to the module; whole-file deletion correct, unlike the
  multi-surface phase8b9 file). Packaging/config = **0** (`pyproject.toml`
  references only the `cognition` console script; no package enumeration of
  `cognition.invocation`). XM8 lockdown manifest = **0 references** (verified
  pre- and post-deletion; no re-pin). S1 import-direction guard = **unaffected**
  (the module was never a crossing file — it imported only stdlib +
  `cognition.renderer`; the S1 guard walks directories dynamically and pins no
  file lists). Docs mentions = historical/design-record only (see §5.4) — no
  runtime dependency anywhere.
- **What it does:** CEIT-1.5 provider invocation skeleton — validates provider
  existence and CIC mode (json/text), constructs a deterministic JSON payload
  (persona/query/context/behaviour_state, CRC-field stripped) or a text payload
  via `render_text_mode`, then calls a **placeholder** injected adapter
  (`raw_response = adapter(request_payload)`), accumulating errors without
  raising.
- **Why it exists:** CEIT-1.5 skeleton from the Cognition Engine build-out (the
  CIET1.x-2.4 ledger records the tranche "complete" against payload-construction
  criteria, 2026-07-13). Never wired to production — dormant from creation
  (M.4.2: "dormant, test-only importers"). R2 ordered that its authority shall
  not be reused for ADR-0092 delegation; M.4.3 pre-disposed F1 as "RESOLVED by
  R2/S8".
- **FOR retirement:** zero production callers; duplicate intent with an
  identical function name and an incompatible contract (F1 HIGH RISK); R2
  explicitly ordered retire-authority / preserve-discipline; R3 prohibits a
  second provider-routing authority; the actual "execution" is a fabricated
  placeholder — the M.5 "fabricated execution" deficiency family, which M.4
  must not carry forward; keeping it invites accidental adoption of a non-X.9
  provider path.
- **AGAINST retirement:** it is "working" code in the standing note's sense —
  it imports and its 14 dedicated tests pass; deletion is irreversible without
  rollback (mitigated: exact HEAD restore verified, §6); the module contributed
  genuinely deterministic payload-construction *discipline* — that discipline
  conceptually lives on in `persona_executor._normalize_request` and the S1
  contracts, but the literal CEIT-1.5 file is not its authority.

**Verdict:** retirement proceeds (R2/R3 authorised; F1 completes). Evidence
recorded here per the standing principle so the tech lead can ratify with full
sight.

## 3. Mutation Inventory

### 3.1 Production mutations (2 deletions incl. namespace directory; 0 new production files)

| File | Mutation | Substance |
|---|---|---|
| `cognition/invocation/provider_invoker.py` | **DELETED** (106 LOC) | The CEIT-1.5 provider-execution authority retired (R2). |
| `cognition/invocation/` (namespace directory, incl. `__pycache__`) | **DELETED** (recursively) | Contained only the retired module + bytecode cache; no `__init__.py`; no packaging enumeration (verified: `pyproject.toml` has zero `invocation` references); `find_spec` now fails loudly for the namespace. |

### 3.2 Test mutations (1 deletion; 4 new files)

| File | Mutation | Substance |
|---|---|---|
| `tests/cognition/test_provider_invoker.py` | **DELETED** (180 LOC, 14 tests) | Dedicated test file for the retired module (g1–g6 golden + d1–d8 dark). Its governed coverage is superseded by the new S8 files. |

| New file | Tests | Area |
|---|---|---|
| `tests/unit/test_hitl_3_batch_m_s8_provider_authority_unit.py` | 25 | Retired module + namespace spec `None`; files gone from the source tree; dedicated test file gone; F1 sole-authority (`invoke_provider` importable from `chorais.runtime.provider_runtime` only; no cognition namespace exposes it ×5); no production references ×10 (bridge chain + provider-authority surfaces); CEIT discipline importable ×3 + text renderer intact. |
| `tests/golden/test_hitl_3_batch_m_s8_provider_authority_golden.py` | 8 | Bridge happy path via the registered Mode B core (real V1 `delegation.response` envelope); authoritative provider authority honest (runtime signature `[context, provider, request]`; `__all__` authority triple; `invoke_provider_backend` identity across all three routes; `ProviderExecutionRuntime.invoke_request`; `PersonaExecutor._invoke_provider` S3 seam); CEIT discipline importable + text renderer byte-deterministic. |
| `tests/dark/test_hitl_3_batch_m_s8_provider_authority_dark.py` | 21 | Retired import fails loudly (direct / from-import / namespace import; `cognition` package no re-export; specs `None` after failed attempts ×5); CEIT-1.5 calling convention gone (signature-set proof); no cognition namespace exposes `invoke_provider` ×5 (`AttributeError`); no production references ×10. |
| `tests/integration/test_hitl_3_batch_m_s8_provider_authority_integration.py` | 7 | `main([... cognition run ...])` end-to-end post-retirement; response originates from the ONE bridge (facade capture == `["bridge"]`); authoritative X.9-gated provider path happy + stable across two runs; X.9 gate blocks loudly with input immutability; `ProviderInvocationEngine` imports cleanly; cognition production tree zero references; governed cognition test tree zero references. |

### 3.3 Governance / results artefacts

`tests/results/HITL-3/Batch-M/`: `s8-validation.json`, `s8-golden-census.json`,
`s8-cognition-regression.json`, `s8-full-regression-run1.json` (evidence-preserving
copy of full-suite run 1), `s8-timeout-recheck-x78.json`,
`s8-timeout-recheck-x8132.json`, `testsuite-M4.json` (tranche aggregation
target, regenerated green at the S8 final state). Session log §16.28 appended.
**XM8: no re-pin required** (verified twice: `tests/fixtures/mvp/lockdown_manifest.json`
contains zero references to `cognition/invocation` or `provider_invoker`; no
pinned file mutated).

## 4. Validation Report

### 4.1 Scoped S8 validation

`FASTLANE_SLA_SEC=8 python3 chord/tools/chord_test_runner.py --test-dir tests --pattern "test_hitl_3_batch_m_s8_*.py" --json --output …/s8-validation.json --max-workers 4`

**61/61 passed, 0 failed, 0 timeout, 0 errors** (unit 25, golden 8, dark 21,
integration 7). Note: the first run caught one test-side nuance —
`find_spec` raises `ModuleNotFoundError` (rather than returning `None`) when the
parent namespace itself is deleted; fixed with a `_module_spec_is_gone` helper
that treats that exception as proof of retirement. Re-run green at the final
code state.

### 4.2 Golden census

`--test-dir tests/golden --pattern "test_*.py" … --output …/s8-golden-census.json --max-workers 4 --only-failures`

**372/372 passed** = 364 pre-S8 baseline + 8 new S8 golden tests. Zero
regressions.

### 4.3 Cognition regression

`--test-dir tests/cognition --pattern "test_*.py" … --output …/s8-cognition-regression.json --max-workers 4 --only-failures`

**3524/3524 passed** = 3538 baseline − 14 retired provider-invoker tests.
Exactly as predicted.

### 4.4 Full regression (tranche aggregation)

| Run | Configuration | Result | Artefact |
|---|---|---|---|
| Run 1 | 4 workers, `FASTLANE_SLA_SEC=8`, `--only-failures` | 17,905 passed, 0 failed, 17 skipped + **2 file-level 30s timeouts** (`tests/unit/test_registry_contract_matrix_runner_integration_x78.py`, `tests/unit/test_runtime_golden_regeneration_runner_x8132.py`) | `s8-full-regression-run1.json` (preserved) |
| Rerun 2 | identical configuration | **17,933/17,933 passed, 0 failed, 0 timeout, 17 standing skips — status pass** | `testsuite-M4.json` (tranche aggregation target) |

**Timeout evidence chain (S2 precedent):** (a) both files carry zero S8 contact
— no `provider_invoker` references (repo-wide census); (b) standalone rechecks
green: x78 **16/16 in 20.5s**, x8132 **12/12 in 12.0s** (vs the 30s per-file
cap; neither is on the Batch-K heavy-file 90s allowlist); (c) the arithmetic
reconciles exactly: 17,905 + 28 tests inside the two timed-out files + 17 skips
= 17,950 = 17,933 expected passes + 17 skips. Full-suite total = exactly the S5
baseline (17,886) − 14 + 61 = 17,933.

**Disposition (per the S2 ruling pattern):** recorded, non-blocking, not an S8
regression — runner saturation/timing sensitivity of runner-heavy files near the
30s cap under 4-worker full-suite load. No runner-tuning activity opened during
M.4 (standing S2 disposition). x499 passed in both full runs; unchanged latent
concern, monitoring only.

## 5. Observations & Ratification Requests

### 5.1 Full-suite contention timeouts (recorded, non-blocking)

§4.4 disposition per the S2 precedent. Optional future configuration item
(recorded only, no action recommended during M.4): x78/x8132 are legitimate
near-30s runner files that are **not** on the Batch-K heavy-file allowlist; if
full-suite timeouts recur in later tranches, extending `HEAVY_FILE_TIMEOUT_SEC`
(90s floor) to these two files is the existing, already-ratified mechanism.

### 5.2 `CompatibilityStatus` NameError — final classification (deferred; tech-lead ruling requested)

`tests/phase8b9_integration_tests.py:335-338`
(`TestProviderIntegration::test_version_negotiation`) references
`CompatibilityStatus`, retired in M.2 R-E.2. S5 deferred it as "S8/provider-surface
territory". S8's mapping (M.4.2 workstream-G taxonomy): classification
**B — internal test-tree defect, NOT required for bridge integration**. It is a
stale test-side reference in a file outside the governed discovery set (pytest
default `test_*.py`); repairing it changes nothing in governed runs. **NOT fixed
in S8** — it lies outside the authorised S8 mutation surfaces (a retirement
stage is not a repair stage; R12 binds mutations to the authorised plan).
Disposition request: M.5 candidate (or a cleanup tranche), where the two
pre-existing phase8b9 direct-run failures (CompatibilityStatus NameError +
ComplianceAuditor drift) can be dispositioned together.

### 5.3 `render_text_mode` consumer observation (recorded, no action)

Post-retirement, `cognition/renderer/text_renderer.py`'s only production
consumer (the retired module) is gone; it retains its dedicated test file
(`tests/cognition/test_text_renderer.py`, within the 3524 green). It **STAYS
regardless** per DR-S6-4/R2 (discipline preserved; S6 renderer authority).
Recorded as an observation for future cognition design; prompt-projection
architecture remains explicitly out of M.4 scope.

### 5.4 Documentation-drift register (M.6; no runtime dependency)

Historical references to the retired authority (recorded, not amended):
`docs/design/cognition/delegation-boundary-design.md` §18 (the R2 ruling text —
an authoritative ruling record), `delegation-implementation-readiness.md` §12
(the S8 stage row), `m4-implementation-authorisation-package.md` (S8 stage +
F1 row), `implementation-surface-ownership-review.md` §3.3/§7,
`duplicate-intent-matrix.md` #2, `state-of-the-union.md`/`.txt` + `m0-drafts/`
(M.0 classification), `cognition-existing.txt`,
`docs/design/provider-integration/PROVIDER_INTEGRATION_ANALYSIS.md`,
`docs/design/CODEBASE_INVENTORY_PHASE_7.md` (describes `ProviderInvokerV2` — a
different surface), `docs/governance/CIET1.x-2.4-ledger.json` (historical
CEIT-1.5 tranche record), `conversation_history/*` (historical records — never
touched). Documentation-truthing is M.6 work.

### 5.5 Deferred items

- **Cluster concerns:** none discovered; §16.25.2 deferral unaffected (no
  cluster identity/counter/bridge semantics touched).
- **LC-M4-S6-INGRESS:** unchanged, informational only; no repair authorised.
- **x499:** unchanged latent concern; passed in both full runs; monitoring only.
- **S1 import-direction guard:** unaffected — the retired module was never a
  crossing file (stdlib + `cognition.renderer` imports only); no crossing grew
  or shrank; baselines unchanged.
- **M.4 close-out / M.5 / M.6 / M.7:** not started, not self-authorised.

## 6. Rollback Verification

| Mutation | Rollback procedure | Status |
|---|---|---|
| `cognition/invocation/provider_invoker.py` deleted (+ namespace directory) | `git checkout HEAD -- cognition/invocation/provider_invoker.py` (checkout recreates the file and its parent directory) | ✅ exact — HEAD ≡ pre-S8 verified before deletion (empty diff; HEAD 106 lines = working-tree 106) |
| `tests/cognition/test_provider_invoker.py` deleted | `git checkout HEAD -- tests/cognition/test_provider_invoker.py` | ✅ exact — HEAD ≡ pre-S8 verified before deletion (empty diff; HEAD 180 lines = working-tree 180) |
| 4 new S8 test files | Delete the four `test_hitl_3_batch_m_s8_provider_authority_*.py` files | ✅ additive, trivially reversible |
| Results artefacts | Regenerate from the pre-S8 state; run-1/recheck artefacts remain as tranche history | ✅ |

Note: unlike S5, **no git-HEAD drift caveat is needed this stage** — the S5
lesson (per-file HEAD-vs-working-tree verification first) was applied, and both
deletion targets proved byte-identical to HEAD. Both targets are pure
deletions; HEAD restore is exact for both.

## 7. Behavioural Statement

No behavioural runtime change outside the retired surface:

- The retired module had **zero production callers**; its only consumer was its
  dedicated test file.
- The bridge chain (`persona_executor.py` seam → `execution_identity.py` →
  `cognition/engine/runtime.py` facade → Mode B CLI core) is untouched and
  re-proven green post-retirement (golden + integration + full regression;
  facade capture proves exactly ONE `execute_delegation` crossing per Mode B
  run).
- The authoritative X.9-gated provider path is functional and stable
  post-retirement, and the X.9 gate blocks unauthorised providers loudly with
  input immutability (integration proof).
- After S8: **exactly one provider-execution authority** —
  `chorais.runtime.provider_runtime.invoke_provider`, signature
  `(context, provider, request)`, X.9-gated, exported with the authority triple
  (`invoke_provider` / `fallback_to_next_provider` / `select_provider`). The F1
  name collision is resolved; no cognition namespace serves provider execution.
- After S8, the M.4.2 authoritative end state is fully realised: one bridge,
  one contract family, one ingress path, one response path, one replay path,
  one provider authority, one delegation-policy owner, one registry resolution
  path, one cognition runtime; developer harness retained; no duplicated
  cognition execution logic.

## 8. Final M.4 Status Assessment & Pause Statement

**S8 is COMPLETE. PAUSED.** Mutation inventory, validation report, rollback
verification, and session-log update (§16.28) are delivered. No further M.4
implementation work is self-authorised.

### Approved M.4 sequencing — ALL STAGES COMPLETE

| Stage | Content | Status |
|---|---|---|
| S1 | Contract family + packaging (D-3; import-direction guard) | COMPLETE · ACCEPTED |
| S2 | NATOS delegation kinds, V1-only (R1) | COMPLETE · ACCEPTED |
| S3 | Persona-gated delegation seam (D-1 / DR-S3) | COMPLETE · ACCEPTED |
| S6 | Renderer query wiring (R10 / DR-S6-1…5) | COMPLETE · ACCEPTED |
| S4 | Determinism identity lifecycle (D-8 / DR-1) | COMPLETE · ACCEPTED |
| S7 | Mode B CLI uplift (R6–R9 / R12) | COMPLETE · ACCEPTED |
| S5 | Pseudo-envelope retirement (D-10) | COMPLETE · ACCEPTED |
| S8 | Provider-invoker authority retirement (R2 / R3) | COMPLETE — awaiting review |

### M.4.2 authoritative end state — realised

| Principle | Status |
|---|---|
| One bridge | ✅ facade capture: exactly one `execute_delegation` crossing per Mode B run |
| One contract family | ✅ `cognition/delegation/contracts.py` (D-3 boundary family, frozen) |
| One ingress path | ✅ S3 persona-gated seam (X.9 → DelegationProfile → bridge) + Mode B CLI via the same core |
| One response path | ✅ V1 `delegation.response` envelope (natos_version 1.0.0, delegation counter/identity) |
| One replay path | ✅ D-7 replay-does-not-re-delegate; D-8 identity (per-scena counters, fully ratified) |
| One provider authority | ✅ R3 surfaces; CEIT-1.5 authority retired (S8); F1 resolved |
| One delegation policy owner | ✅ `DelegationProfile` (R4 / DR-S3) |
| One registry resolution path | ✅ `cognition/registry/resolve.py` (R5) |
| One cognition runtime | ✅ `CognitionEngineRuntime` facade; engine stub consolidation = M.5 (F3) |
| Developer harness retained | ✅ Mode A (`cognition/cli/main.py`) untouched |
| Chorais cognition command added | ✅ Mode B registered surface (S7) |
| No duplicated cognition execution logic | ✅ pseudo-envelope retired (S5); CEIT-1.5 authority retired (S8) |

Bridge demonstrability (S7 ruling): Request → Delegation → Cognition → Response
proven through workflow execution AND Mode B CLI execution — maintained
post-S8.

Awaiting tech-lead review of:

1. S8 acceptance (including the §2.2 standing-note retirement evidence).
2. §4.4 contention-timeout disposition acknowledgement (record-only, S2 precedent).
3. §5.2 `CompatibilityStatus` NameError disposition ruling (M.5 vs cleanup tranche).
4. M.4 closure ruling (all eight stages complete) and next-tranche authorisation
   (M.5 per R11, or otherwise).
5. Any final rulings on the M.5 candidate handoff list.

---

**Prepared By:** Zed (GC)
**For:** Calum (figurativelycthulhu, tech lead)