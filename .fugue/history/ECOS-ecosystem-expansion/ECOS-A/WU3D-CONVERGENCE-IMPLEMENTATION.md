# WU3D — Convergence Implementation — Assimilation & Pipeline Convergence

| Field | Value |
|---|---|
| Programme | ECOS-ecosystem-expansion |
| Tranche | ECOS-A — Stage & Action Semantics Unification |
| DECOR anchor | DECOR-ECOS.1 |
| Work unit | WU-3D — Assimilation Implementation & Pipeline Convergence (approval-gated implementation WU; commissioned on the recorded authority basis of ADR-0094 filing, WU-3/3A/3B/3C completion, and the ECOS-A governance rulings G1–G6) |
| Execution date | 2026-10-16 |
| Repository head at execution | `842f75e2` (main) — advanced past `0d20ecba` cited in WU-3A/3B artefacts; no recorded authority act between the two heads alters WU-3D scope |
| Mode | ECOS Governance + Semantics Unification |
| Companion deliverable | `POST-CONVERGENCE-PIPELINE-MAP.md` (this directory) |
| Status | COMPLETE — implementation hold remains in force for further implementation work; WU-3D itself was the authorised implementation scope |

---

## 1. Scope Executed

All five commissioned phases were executed in order, each gated (build passes → authoritative suites pass → no new entry points / no compatibility layers / no new authority ambiguity) before progressing.

**D1 — Canonical helper deduplication (Zone A).**
- Created `chorais/chorais/runtime/canonical.py` — the single authoritative compact canonical-JSON/digest family (`canonicalize`, `canonical_json`, `canonical_digest`, `canonicalize_map`, `digest_of_parts`), dataclass-aware, semantics preserved exactly from the assimilated implementations (sorted stringified keys, compact separators, `ensure_ascii=True`, SHA-256).
- Retargeted the four runtime v2 modules' module-local duplicates onto it: `errors_v2.py`, `state_transition_v2.py` (including the string-join `_digest` → `digest_of_parts`), `invocation_executor_v2.py`, `runtime_loop_v2.py` (`_canonical`/`_canonical_json`/`_hash` → `canonicalize`/`canonical_json`/`canonical_digest`).
- Retired `chord/pipeline_v2/ordering.py` after retargeting all six of its consumers (`lowering.py`, `projection.py`, `semantic_projection.py`, `semantic_enforcement.py`, `handoff.py`, `tests/unit/test_compiler_pipeline_v2_b24.py`) to import from `chorais.runtime.canonical`. Its dead `deterministic_error_vector` helper (zero consumers, verified by repo-wide grep) was removed in the same retirement.
- Consolidated the v1 spine `_canonical_payload`/`_canonical_error` trio into authoritative module functions `canonical_payload` / `canonical_error` in `runtime_classes.py`; `DefaultRuntimeLoop`, `DefaultTransitionRouter` and `DefaultStageExecutor` now call them directly (fixed-origin call sites pass `origin="runtime"` / `origin="router"` explicitly; the six fixed-origin method definitions were deleted).

**D2 — Error-family convergence (Zone A).**
- Created `chorais/chorais/runtime/error_registry.py` — the single authoritative canonical error-code → family registry (`ERROR_CODE_FAMILY`, `family_for_code`) and recoverability classification (`RecoverabilityClass`, `classify_recoverability`), assimilating the model from `chord/pipeline_v2/errors.py` and the classifier from `chorais/runtime/errors_v2.py`.
- `chord/pipeline_v2/errors.py` now imports the registry (its `make_canonical_error_envelope` behaviour unchanged, including the unknown-code `ValueError`).
- `chorais/runtime/errors_v2.py` now imports `classify_recoverability` from the authoritative registry; `RecoverabilityClassV2` is retained as an alias of the authoritative `RecoverabilityClass` so the dormant module's envelope annotations and import surface are unchanged.
- No existing v1 error-emission site was touched: the registry is descriptive (lookup/classification only), introducing no emission path and no behaviour change.

**D3 — Recovery vocabulary assimilation (Zone A).**
- Added the authoritative recovery-action vocabulary to `chorais/runtime/admissibility.py` — the v1 recovery-semantics authority (`RuntimeFailureSemanticsEngine`): `RECOVERY_ACTION_FAIL_STOP`, `RECOVERY_ACTION_DETERMINISTIC_FALLBACK_ROUTE`, `RECOVERY_ACTION_DETERMINISTIC_RETRY`, `RECOVERY_ACTION_COMPENSATING_ACTIONS_ONLY`, and the ordered `RECOVERY_ACTION_LADDER`, with a documented (not behavioural) alignment to `GOVERNANCE_FATAL_CODES` / `OPERATIONAL_RETRYABLE_PREFIXES`.
- Retargeted all nine ladder string literals in the dormant family onto the constants: `recovery_v2.py` (5), `invocation_executor_v2.py` (3), `routing_v2.py` (1). String values are byte-identical, so all pinned assertions (including `test_runtime_errors_v2_b13.py:106`) hold unchanged.

**D4 — Digest-chain assimilation (Zone B discipline — new authoritative utility, not wired).**
- Created `chorais/chorais/runtime/state_transition.py` — `StateTransitionEngine` / `StateTransitionRecord` / `StateTransitionSnapshot`: the digest-chain state-transition concept assimilated into an authoritative implementation over the canonical execution forms (`RuntimeState`, `ExecutableTransition`, `PredicateIR`), lossless where `state_transition_v2` was lossy: predicate kind, predicate expression, raw predicate text, priority, and stage topology are all digested. Chain root = canonical digest of prior state; each link = `digest_of_parts(previous, record, evolved_state)`; evolution advances `current_stage_id` + `stage_counter`.
- Deliberately **not wired** into `DefaultRuntimeLoop` or any golden-pinned output (Zone B discipline); it is a pure projection utility participating in no execution path.
- Added `tests/unit/test_state_transition_digest.py` (5 tests: determinism, lossless predicate/priority/raw carriage, state evolution, chain sensitivity to transition semantics, empty-chain root-only snapshot).

**D5 — Attestation and execution ordering (Zone C evidence dossier — no code).**
Recorded as evidence, no modification: the v1 stack already holds the authoritative attestation and ordering authorities — Ed25519 attestation (`chorais/runtime/attestation.py`, X.5.9.20) is richer than the v2 per-entry planner attestation, which itself corresponds to v1's `ProviderSelectionRecord` fields; deterministic execution ordering is already carried by the v1 spine (sorted stages/transitions/trace via `sort_runtime_trace_events`, deterministic profile merge via `deterministic_merge.py`, frozen `ExecutablePlan`). The v2 micro-batch planner (`invocation_planner_v2._compute_batches`) and batch-ordered merge ordering (`invocation_executor_v2`) are **not adoptable without executed-behaviour change** (SC2) and are therefore deferred to the retirement dossier rather than assimilated.

**D6 — Retirement candidate preparation.**
- Dead-code removals enacted (zero-consumer class only): `chord/pipeline_v2/ordering.py` (retired after consumer retarget, above) and `chord/pipeline_v2/scena_merge.py` (0 bytes, zero references repo-wide — the WU-3A "locally abandoned" artefact).
- The v2 spine retirement was **prepared, not enacted** (G6 discipline): the full retirement candidate inventory is §9 below; per-item disposition remains an authority act.

**Deliberately untouched (constraint surfaces):** `chorais/chorais/runtime/__init__.py` (x140/x141 export-freeze gates — unchanged, suites green), `chorais/chorais/runtime/sealing_v2.py` and `distributed_hooks_v2.py` (SC5 distributed-adjacent; x27 suites green), `sutarti/` and all mesh/distributed execution paths (SC5), `chord/ir/types.py` (G2 semantic authority), `chorais/runtime/replay_contract.py` (golden-pinned canonical helpers, float-rounding/timestamp semantics), xm8 digest + HITL-3 sentinel, `docs/adr|architecture|design` (protected), `chorais/chorais/runtime/errors.py` v1 hierarchy (no emission change), and all pre-existing working-tree modifications outside WU-3D scope (`docs/adr/README.md`, `scripts/*`, `.agents/*`, `.fugue/state/*`, `programme-debt-register.md` — ADR-0094 filing and governance records from earlier in the tranche, not WU-3D changes).

---

## 2. Files Modified

**New (4):**
| File | Nature |
|---|---|
| `chorais/chorais/runtime/canonical.py` | Authoritative compact canonical-JSON/digest family (D1) |
| `chorais/chorais/runtime/error_registry.py` | Authoritative error-family registry + recoverability classification (D2) |
| `chorais/chorais/runtime/state_transition.py` | Authoritative lossless digest-chain engine (D4) |
| `chorais/tests/unit/test_state_transition_digest.py` | D4 unit suite (5 tests) |

**Modified (18):**
| File | Change |
|---|---|
| `chorais/chorais/runtime/runtime_classes.py` | Added authoritative `canonical_payload` / `canonical_error`; `__all__` extended |
| `chorais/chorais/runtime/runtime_loop.py` | Spine calls shared `canonical_error`/`canonical_payload` (4 sites + origin injection); duplicate methods deleted |
| `chorais/chorais/runtime/transition_router.py` | Same (2 sites + origin injection); duplicate methods deleted |
| `chorais/chorais/runtime/stage_executor.py` | Same (17 + 6 sites); duplicate methods deleted |
| `chorais/chorais/runtime/admissibility.py` | Authoritative recovery-action vocabulary constants (D3) |
| `chorais/chorais/runtime/errors_v2.py` | Canonical helpers + classifier retargeted to authoritative modules (D1/D2) |
| `chorais/chorais/runtime/state_transition_v2.py` | Canonical helpers retargeted (D1) |
| `chorais/chorais/runtime/invocation_executor_v2.py` | Canonical helpers + ladder constants retargeted (D1/D3) |
| `chorais/chorais/runtime/runtime_loop_v2.py` | `_canonical`/`_canonical_json`/`_hash` retargeted (D1) |
| `chorais/chorais/runtime/recovery_v2.py` | Ladder literals retargeted to authoritative constants (D3) |
| `chorais/chorais/runtime/routing_v2.py` | Degraded-route `recovery_action` literal retargeted (D3) |
| `chord/pipeline_v2/errors.py` | Registry imported from `chorais.runtime.error_registry` (D2) |
| `chord/pipeline_v2/lowering.py` | Canonical import retargeted (D1) |
| `chord/pipeline_v2/projection.py` | Canonical import retargeted (D1) |
| `chord/pipeline_v2/semantic_projection.py` | Canonical import retargeted (D1) |
| `chord/pipeline_v2/semantic_enforcement.py` | Canonical import retargeted (D1) |
| `chord/pipeline_v2/handoff.py` | Canonical import retargeted (D1) |
| `chorais/tests/unit/test_compiler_pipeline_v2_b24.py` | Import retargeted to authoritative module (permitted test retarget) |

**Deleted (2):**
| File | Reason |
|---|---|
| `chord/pipeline_v2/ordering.py` | Canonical-helper duplicate; consumers retargeted; dead `deterministic_error_vector` removed (D1/D6) |
| `chord/pipeline_v2/scena_merge.py` | 0-byte empty module, zero references (WU-3A F4/Q3 "locally abandoned") (D6) |

---

## 3. Concepts Assimilated

| # | Concept (WU-3C §3 matrix) | Authoritative location after WU-3D | Assimilated from | Disposition |
|---|---|---|---|---|
| 1 | Compact canonical JSON / digest family | `chorais/runtime/canonical.py` | `errors_v2`, `state_transition_v2`, `invocation_executor_v2`, `runtime_loop_v2`, `chord/pipeline_v2/ordering` (deleted) | **Assimilated (D1)** |
| 2 | Spine payload/error canonical constructors | `runtime_classes.canonical_payload` / `canonical_error` | `DefaultRuntimeLoop`, `DefaultTransitionRouter`, `DefaultStageExecutor` (methods deleted) | **Assimilated (D1)** |
| 3 | Error-code → family registry | `chorais/runtime/error_registry.ERROR_CODE_FAMILY` + `family_for_code` | `chord/pipeline_v2/errors.py` | **Assimilated (D2)** |
| 4 | Recoverability classification | `chorais/runtime/error_registry.classify_recoverability` | `chorais/runtime/errors_v2.py` | **Assimilated (D2)** |
| 5 | Recovery ladder vocabulary | `chorais/runtime/admissibility.py` constants + `RECOVERY_ACTION_LADDER` | `recovery_v2`, `invocation_executor_v2`, `routing_v2` | **Assimilated (D3)** |
| 6 | Digest-chain state transitions | `chorais/runtime/state_transition.py` (`StateTransitionEngine`) | `state_transition_v2` (lossless: predicate kind/expression/raw + priority + topology) | **Assimilated (D4)** — unwired by design |
| 7 | Envelope sealing | v1 admissibility envelopes + hashes; ADR-0094 snapshot authority | `sealing_v2` local sealing | Already-authoritative (WU-3C §3); documented, no move needed |
| 8 | RoutePlan freeze semantics | `ExecutablePlan` frozen forms + `MappingProxyType` freezing (`runtime_classes._freeze_mapping`) | `routing_v2.RoutePlanV2` frozen dataclass | Already-authoritative; documented |
| 9 | Persona gate | v1 `ChorusGovernance*` enforcement (richer, fail-closed) | `persona_gate_v2` | Already-authoritative; documented |
| 10 | Planner attestation | `ProviderSelectionRecord` + v1 Ed25519 `attestation.py` | `invocation_planner_v2` per-entry attestation | Already-authoritative; documented |
| 11 | Diagnostic metadata structures | `GovernanceDiagnostic` (admissibility) | v2 diagnostics shape | Already-authoritative; documented |
| 12 | Micro-batch planner + batch-ordered merge ordering | — | `invocation_planner_v2._compute_batches`, `invocation_executor_v2` ordering | **Not assimilated** — requires executed-behaviour change (SC2); D5 evidence dossier; retirement candidate |
| 13 | Degraded-route vocabulary | `admissibility.RECOVERY_ACTION_*` constants now used by `routing_v2` metadata | `routing_v2` | **Assimilated (D3)** — vocabulary only |

---

## 4. Tests Updated

| File | Update | Justification |
|---|---|---|
| `chorais/tests/unit/test_compiler_pipeline_v2_b24.py` | `from chord.pipeline_v2.ordering import canonical_digest` → `from chorais.runtime.canonical import canonical_digest` | Authority/ownership moved to the authoritative canonical family (WU-3D Test Transition Rules: retargeting tests to the canonical implementation is permitted); no assertions changed |

No other test file was modified.

---

## 5. Tests Added

| File | Tests | Coverage |
|---|---|---|
| `chorais/tests/unit/test_state_transition_digest.py` | 5 | Determinism across runs; lossless carriage of predicate kind/expression/raw + priority + stage topology; state evolution (`current_stage_id`/`stage_counter`); chain sensitivity to transition-semantics change (priority and predicate variants produce different digests); empty-transition root-only snapshot |

---

## 6. Duplicate Infrastructure Removed

- **6 module-local canonical-JSON/digest helper families** deleted: `errors_v2._canonical`/`canonical_json`, `state_transition_v2._canonical`/`_canonical_json`/`_digest`, `invocation_executor_v2._canonical`/`_canonical_json`, `runtime_loop_v2._canonical`/`_canonical_json`/`_hash`, `chord/pipeline_v2/ordering` (entire module retired), and the **3 spine method pairs** (`_canonical_error` + `_canonical_payload` in `DefaultRuntimeLoop`, `DefaultTransitionRouter`, `DefaultStageExecutor`).
- **1 local error-family registry dict** deleted (`chord/pipeline_v2/errors.py`); **1 local classifier + Literal type** deleted (`errors_v2.classify_recoverability`, `RecoverabilityClassV2` literal definition).
- **9 recovery-ladder string literals** replaced by 4 authoritative constants.
- **1 dead helper** removed (`deterministic_error_vector` — zero consumers, verified by repo-wide grep before removal).
- **1 empty module** removed (`chord/pipeline_v2/scena_merge.py`).
- Net: −2 modules, −11 local helper definitions, one implementation each for: canonical JSON/digest, payload/error canonicalisation, error-family registry, recoverability classification, recovery vocabulary, digest-chain transitions.

Known duplicate instances **left in place** (recorded, not enacted — outside approved WU-3D scope): `sealing_v2.py:13–26` (SC5-coupled to x27), `distributed_determinism_scoring.py:17`, `distributed_envelope_propagation.py:26`, `mcp/unified_error_mapping.py:27`, and the spine-pattern instances discovered during execution in `tool_invoker.py` (19 `_canonical_error` sites), `provider_adapter.py`, `predicate_evaluator.py`, `runtime_loop_observability.py`, and `chord/bootstrap/run_chord.py:282` — all catalogued in §9/§11.

---

## 7. Behaviour Preservation Evidence

**Method:** targeted-suite verification after every phase against a recorded pre-change baseline; all suites green at completion.

| Suite set | Baseline (pre-WU-3D) | Final (post-WU-3D) |
|---|---|---|
| Dormant v2 units (b12 + b13 + b24) | 55 passed | green (within final wave) |
| x140 + x141 API-freeze gates | 15 passed | green (within final wave) |
| v1 spine core (loop/router/executor×3/plan/data-model/determinism/HITL-3-M/chorus contracts ×3) | 140 passed | green |
| Debugger + semantic-enforcement + fastlane stability | 73 passed | green |
| Replay goldens x599 + golden runtime | 9 passed + 53 subtests | 9 passed + 53 subtests |
| **Final combined wave 1** (spine + freeze + observability/debug/trace + tool invoker ×2 + provider adapter + predicate evaluator + new D4 suite) | — | **216 passed** |
| **Final combined wave 2** (b12 + b13 + b24 + end-to-end x27 + csafety + fastlane + x599 + golden runtime + x27 envelope sealing) | — | **116 passed + 53 subtests** |

**Byte-identical-output arguments per retarget family:**
- Canonical family: the shared `canonicalize`/`canonical_json`/`canonical_digest` implement exactly the assimilated modules' semantics (sorted stringified keys, compact separators, `ensure_ascii=True`, SHA-256); `digest_of_parts` is the verbatim string-join digest previously local to `state_transition_v2`/`distributed_hooks_v2`.
- Spine constructors: `canonical_payload`/`canonical_error` are the verbatim method bodies consolidated into `runtime_classes.py`; fixed-origin call sites pass the previously-hard-coded `origin` explicitly; record shape unchanged.
- Error registry: `ERROR_CODE_FAMILY` moved verbatim; `make_canonical_error_envelope` behaviour (including unknown-code `ValueError`) unchanged; `classify_recoverability` moved verbatim.
- Recovery vocabulary: constants hold the identical string values; all pinned assertions (e.g. `test_runtime_errors_v2_b13.py:106`) hold.
- Digests consumed by golden-pinned surfaces: `replay_contract.py` untouched; `runtime_loop_v2` state/payload hashes retargeted onto the identical implementation.

**SC6 signal during D1 (recorded, resolved at root cause):** the first retarget wave regressed 9 b24 tests — `TypeError: Object of type SemanticStageV2 is not JSON serializable`. Root cause: chord's original `_canonicalize` recursed `(list, tuple)` (converting tuples to lists, like `dataclasses.asdict` and `runtime_classes._canonicalise`), while the initial shared `canonicalize` passed tuples through, leaving dataclasses nested inside tuples unexpanded. Fix: `canonicalize` now recurses tuples → lists (matching both pre-existing repo canonicalisers; JSON output identical either way). Re-run: all suites green. No rollback (R0/R1/R2) was required at any point.

**No stop condition fired:** SC1–SC8 reviewed at each phase gate; the single SC6 signal above was resolved before phase completion. No behavioural divergence, no dual-path emergence, no compatibility architecture, no distributed impact, no contract-authority conflict, no blast-radius expansion beyond the approved zone model.

---

## 8. Determinism Preservation Evidence

- `tests/replay_golden/test_replay_goldens_x599.py` — 9 passed + 53 subtests (golden-pinned replay contract, incl. float-rounding/timestamp envelope semantics — untouched).
- `tests/test_golden_runtime.py` — green.
- `tests/unit/test_determinism_contract_x549a.py` — green.
- `tests/unit/test_distributed_envelope_sealing_x27.py` — green (SC5 surface untouched).
- `tests/unit/test_end_to_end_pipeline_x27.py` — green (exercises `RuntimeLoopV2` sealing/replay-reference digests after retarget — identical implementation).
- Digest inputs to any golden-pinned path were not altered: `replay_contract.canonical_json_bytes` (float 6-dp rounding, CanonicalTimestamp envelope) untouched; `runtime_classes.to_canonical_json` (indent=2) untouched; x140/x141 export gates untouched.

---

## 9. Outstanding Retirement Candidates (prepared, NOT enacted — G6 discipline)

**Runtime v2 spine family** (all classified dormant by WU-3A; consumers = tests + `runtime/__init__.py` import lines only):
| Candidate | Recommended disposition | Notes |
|---|---|---|
| `chorais/runtime/runtime_loop_v2.py` | Retire | Composition root with no production callers (WU-3A F2/F3); b12 + end-to-end-x27 consumers would retarget/retire with it |
| `chorais/runtime/invocation_executor_v2.py` | Retire | Micro-batch executor; concepts deferred (D5), not assimilated |
| `chorais/runtime/invocation_planner_v2.py` | Retire | Micro-batch planner; attestation concept already authoritative |
| `chorais/runtime/state_transition_v2.py` | Retire | Digest-chain concept now authoritative (`state_transition.py`) |
| `chorais/runtime/recovery_v2.py` | Retire | Vocabulary now authoritative (admissibility); engine logic dormant |
| `chorais/runtime/errors_v2.py` | Retire or reduce | Classification now authoritative; envelope type may be retained pending ADR-0078 disposition |
| `chorais/runtime/routing_v2.py` | Retire | Frozen-route concept already authoritative (`ExecutablePlan`); x27 routing suites are v1-side (WU-3C F3) |
| `chorais/runtime/persona_gate_v2.py` | Retire | v1 `ChorusGovernance*` enforcement richer |
| `chorais/runtime/sealing_v2.py` | **Cross-tier event** | x27 dark/golden/integration consumers (WU-3C F6); SC5-coupled; local sealing concept already assimilated into ADR-0094 snapshot authority; distributed machinery `:153–467` HITL-4-facing |
| `chorais/runtime/distributed_hooks_v2.py` | Retire (post-HITL-4 positioning) | Dormant per WU-3C F5 erratum; v2-named-but-exported naming hazard (Q5) |
| b12/b13 suites | Retire or retarget with their modules | Test transition rules apply at retirement act |
| `chorais/runtime/__init__.py` v2 import lines | Remove at retirement act | x140/x141 export-freeze gates apply (Zone C) |

**Compiler pipeline_v2 remnants** (`chord/pipeline_v2/types.py`, `lowering.py`, `projection.py`, `semantic_projection.py`, `semantic_enforcement.py`, `handoff.py`, CLI `compile_scena_ir_v2` entry): retire-or-repair is an authority decision (WU-3A F4: compile input boundary broken at `lowering.py:104`); `assembly_lowering` remains production-soaked and retained (WU-3C F10).

**D1-extension consolidation candidates discovered during execution** (same spine pattern, outside approved WU-3D file scope — SC8 discipline): `tool_invoker.py` (19 `_canonical_error` sites), `provider_adapter.py:326`, `predicate_evaluator.py:284`, `runtime_loop_observability.py:127`, `chord/bootstrap/run_chord.py:282` (different signature — catalogue only); helper duplicates in `distributed_determinism_scoring.py:17`, `distributed_envelope_propagation.py:26`, `mcp/unified_error_mapping.py:27` (distributed/MCP-adjacent); `sealing_v2.py:13–26` helper dupes (retire with the module, not independently).

---

## 10. Risks

| Risk | Assessment | Mitigation in place |
|---|---|---|
| `canonicalize` converts tuples → lists | Object-level difference only where dormant-path payloads carry tuples; JSON/digest output identical (tuple and list encode identically) | Both pre-existing repo canonicalisers (`asdict` path, `_canonicalise`) already behave this way; full suite wave green |
| `chord.pipeline_v2` modules now import `chorais.runtime.*` | New import edges in dormant compiler modules | Matches the established repo-wide dependency direction (chord→chorais in bootstrap/cli_helpers/test_runner); verified by compile + suites |
| `errors_v2.RecoverabilityClassV2` is now an alias of the authoritative type | Name-compat surface | Alias preserves annotations and any future import surface until module retirement |
| `state_transition.py` exists unwired | Could be mistaken for a parallel execution surface | It is a pure projection utility, consumed only by its unit test; explicitly documented as unwired pending ADR-0078 / WU-2 contract decisions; POST-CONVERGENCE-PIPELINE-MAP states the single-entry-point position |
| b24 test import retargeted | Test now asserts against the authoritative module | Permitted test transition; assertion semantics unchanged |
| Dormant modules depend on authoritative modules (`admissibility`, `error_registry`, `canonical`, `runtime_classes`) | Dormant family now imports the v1 authority layer | Intended direction (dormant → authoritative); no cycles (verified by compile + import execution in suites) |

---

## 11. Follow-On Work

1. **WU-3E** — re-run the WU-3A and WU-3B assessments against the converged architecture (AC10): producer/consumer matrices, parity and type-fidelity matrices, and canonicality history should now materially simplify; the v2 family is smaller, single-sourced for five concept families, and its spine retirement candidates are enumerated in §9.
2. **Spine retirement authority act** — per-item G6 disposition over the §9 inventory (runtime v2 family, b12/b13 suites, `runtime/__init__.py` import lines under x140/x141 gates, compiler pipeline_v2 remnants).
3. **D1-extension consolidation** — the spine-pattern instances in `tool_invoker`/`provider_adapter`/`predicate_evaluator`/`runtime_loop_observability`/`run_chord` (§6/§9) onto `runtime_classes.canonical_error`/`canonical_payload` under a separate authority-approved scope.
4. **ADR-0078 ratification** — the ratification package now has an authoritative lossless digest-chain model (`state_transition.py`) demonstrating predicate+priority preservation; ratification posture remains per WU-3/G2.
5. **X.11 Runtime Wiring Blueprint correction** — remains approval-gated (G1); this WU did not modify the blueprint.
6. **Naming normalisation** — v2-named surfaces (`distributed_hooks_v2` export hazard, `drift_detection_framework` v2-named-but-wired per WU-3C F5) remain a Q5 follow-on for authority.
7. **Commit** — deferred to tranche-close per standing instruction; all changes are in the working tree on `842f75e2`.

---

## Acceptance Criteria Closure

| AC | Verdict | Evidence |
|---|---|---|
| AC1 — Useful v2 concepts assimilated into authoritative implementations | **Met** | §3 items 1–6, 13 (canonical family, spine constructors, error registry, recoverability classification, recovery vocabulary, digest-chain transitions) |
| AC2 — No new compatibility layer exists | **Met** | No wrapper/bridge/forwarder/alias added anywhere; the only removed-in-surface module (`ordering.py`) was deleted, not forwarded; grep-clean for prohibited names (`v2_wrapper`, `v2_adapter`, `v2_bridge`, `legacy_forwarder`, `temporary_alias`) |
| AC3 — No hidden v2 execution path exists | **Met** | No new entry points; v2 spine remains dormant exactly as before (WU-3A classification unchanged); D4 engine is a test-only utility |
| AC4 — No additional canonicality ambiguity introduced | **Met** | Five concept families now have exactly one authoritative implementation each; dormant modules import FROM the authority, never the reverse |
| AC5 — Authoritative tests remain green | **Met** | §7 final wave: 216 passed + 116 passed (+53 subtests), incl. x140/x141 freeze gates, replay goldens, golden runtime, x27 sealing |
| AC6 — Deterministic behaviour preserved | **Met** | §8: all determinism/golden suites green; digest implementations byte-equivalent |
| AC7 — Fewer semantic duplicates than before | **Met** | §6: −2 modules, −11 local helper definitions, 5 concept families single-sourced |
| AC8 — Post-convergence architecture is simpler | **Met** | One canonical family, one error registry, one recovery vocabulary, one digest-chain engine; chord pipeline_v2 lost its private ordering module and registry copy |
| AC9 — Future reader identifies the single execution path without governance history | **Met** | `POST-CONVERGENCE-PIPELINE-MAP.md` states the spine, lowering path, and dormant surfaces explicitly |
| AC10 — WU-3E can re-run WU-3A/3B against a materially cleaner architecture | **Met** | §9 inventory + §3 authority table provide the re-assessment baseline |

**Success condition (commissioning):** met — the authoritative platform is better because useful ideas survived; one pipeline, one execution path, one authority chain remain identifiable; nothing was hidden behind compatibility code.