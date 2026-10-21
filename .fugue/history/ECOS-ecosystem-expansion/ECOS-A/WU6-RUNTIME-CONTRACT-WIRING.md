# WU-6 — Runtime Contract Wiring — Implementation Record (ECOS-A)

**Work unit:** WU-6 "Runtime Contract Wiring" — commissioned 2026-10-16 (AD-12/AD-13) · implementation work unit executed under the lifted hold
**Programme:** ECOS-ecosystem-expansion · **Tranche:** ECOS-A — Stage & Action Semantics Unification · **DECOR anchor:** DECOR-ECOS.1
**Tech Lead:** figurativelycthulhu · **Date:** 2026-10-16
**Authority basis:** AD-12 commissioning (consume the ratified ADR-0094 / ADR-0078 contract; wire authoritative runtime surfaces to the converged contract model); AD-13 scope (8 items); bound by AO-1…AO-5, ADR-0078 C1–C5, WU-4 spec §4.4/§5, SC1–SC8, golden-surface obligations, x140/x141 export gates, AD-14 exclusions, AD-15 R-item discipline.
**Specification consumed:** `WU4-FORK-RECONCILIATION-CONVERGENCE-SPECIFICATION.md` §4.4 (runtime consumption obligations), §5 (D1–D6), §2.3 bridge obligation (of WU-2 contract) — Reference Document per AD-16.
**Commit:** deferred to tranche-close (standing rule).

---

## 1. Scope Executed

All eight AD-13 items addressed; six with implementation, two with evidence-first disposition per the SC discipline:

| # | AD-13 item | Delivery | Phases |
|---|---|---|---|
| 1 | entry_stage_id consumption | **Implemented** — bridge consumes the declared L2 `entry_stage` | W6-1 |
| 2 | state_transition.py wiring | **Implemented** — canonical digest chain wired into the executed state-advance path | W6-2 |
| 3 | D2 digest obligations | **Implemented via item 2 + verified** — executed-path transition vectors/digests carry predicate + priority | W6-2 |
| 4 | D3 digest obligations | **Verified conformant** — executed ordering digests hash the authored-order derivation; non-conformant digesters are dormant v2 (untouched) | evidence |
| 5 | never-leg predicate handling | **Implemented** — canonical `never` lowers to the reserved never predicate; never scheduled | W6-1 |
| 6 | S7 bypass removal | **Partially implemented (S7(b))** — ScenaBuilder context now derives the L2 artefact through the chain; **S7(a) transport surface = evidence + escalation** (full lift provably breaches SC2) | W6-4, W6-5 |
| 7 | R9 envelope wiring | **Implemented** — `build_scena_execution_envelope` wired into executor preflight for hub-resolved scena subjects | W6-3 |
| 8 | T5 envelope wiring | **Implemented** — same wiring (R9/T5 are one obligation: capability envelope into preflight) | W6-3 |

Phases were executed WU-3D-style: independently reviewable, each gated by targeted suites before proceeding, each reversible; the full suite ran after W6-4 and triaged clean against the known-red baseline.

---

## 2. Files Modified

| File | Pinned? | Change |
|---|---|---|
| `chorais/runtime/executable_plan.py` | **YES** (E3) | `_resolve_entry_stage` consumes declared `scena.entry_stage` (validated against plan stages; falls back to the legacy chain when the field is absent — behaviour identical for pre-WU-5 forms). `_normalise_predicate` maps canonical `never` → `PredicateIR(kind="never")` before the condition fall-through (previously a never edge silently became always-firing) |
| `chorais/runtime/runtime_loop.py` | **YES** (E3) | A5/D5 wiring: loop snapshots the entry state, records every executed transition (lossless carrier recovered from the plan by the router-attributed `transition_id`; incomplete carriers contribute no record), folds `StateTransitionEngine.apply` at each result construction, and surfaces the snapshot on the additive `RuntimeResult.state_transition_snapshot` field. Helper methods `_snapshot_runtime_state` / `_record_state_transition` |
| `chord/bootstrap/run_chord.py` | **YES** (E3) | `_GovernedBootstrapTransitionRouter.route` now attributes the selected transition in `NextStep.routing_metadata` (`transition_id`, `route_kind: "bootstrap"`) — root-cause fix: without attribution the executed state-advance chain on the primary spine was empty (lossless carriers unrecoverable) |
| `chorais/runtime/state_transition.py` | no | Docstring updated: the engine is now wired into the executed state-advance path (A5/D5); mutable accumulation stays adapter-internal |
| `chorais/runtime/scena_executor.py` | no | R9/T5: `_resolve_scena` detects a conformant scena subject (hub entry bound to a real `ScenaConfig` adapter — the same bindability rule `ScenaRegistry.get_scena` enforces); `_evaluate_execution_envelope` routes subjects to `_build_contract_execution_envelope` (`build_scena_execution_envelope` with a `RuntimeBindingContext`), replacing the synthetic-subject hub path for scena subjects; ad-hoc transport specs (no registry subject) keep the legacy evaluator gate (open authority question recorded, §9). Fail-closed: builder violations flow through the existing `GovernanceBlockedError` → `status="blocked"` path |
| `chord/bootstrap/chord_to_scena.py` | **YES** (E3) | Steps 3–7 extracted into the public shared helper `canonical_scena_from_file_ir(file_ir, scena_ir, *, filename=None)` (single authoritative chain, identical error family); `chord_to_scena` delegates — one chain, two entries |
| `chorais/runtime/scena_persona_builder.py` | no | S7(b): `ScenaExecutionContext` gains additive `canonical_scena` / `canonical_scena_error` fields; `ScenaBuilder.build_context` derives the L2 artefact through the shared chain (best-effort with explicit failure evidence — the routing surface is advisory and the execution spine re-derives the chain) |
| `chorais/cli/exec_scena.py` | no | `build_integration_hub` gains opt-in `default_governance_schema_version` parameter (purely additive; existing callers unchanged — production posture unchanged) |
| `chorais/tests/unit/test_executable_plan_builder_x541b.py` | no | +5 tests: declared entry consumed (differs from fallback derivation), declared-beats-hint precedence, unknown declared raises, `never` kind mapping, `never`+condition does not promote |
| `chorais/tests/unit/test_runtime_loop_x546a.py` | no | +2 tests: never-edge never scheduled (router exclusion, executor called only on entry stage); state-transition snapshot carries predicate kind/expression/priority records with deterministic hex digests across runs |
| `chorais/tests/unit/test_scena_persona_builder_canonical_x6s7.py` | no | NEW: context carries the canonical artefact from the real chain (transitions golden fixture; schema_version 2.0.0, entry_stage declared); chain failure recorded as evidence (mock IR) |
| `tests/fastlane/x1011/_helpers.py` | no | Test-infrastructure retarget (authority change): `EnvelopeHubProxy.evaluate_scena_execution_envelope` now **delegates to the real hub evaluator** instead of fabricating `({"allowed": True}, …)` (the builder consumes the hub's declared return contract `(EvaluatorResult, EvaluatorPipelineTrace)`); `build_registered_hub` configures the hub with governance defaults and the conformant contract-metadata shape |

**Regenerated pins (sanctioned convergence outputs — structural proof recorded in §4):** 7× `tests/golden/{simple,multi_stage,transitions,invocations,governance,expansions,host_style}/runtime_result.json` · `tests/fixtures/mvp/golden_artifact_fingerprints.json` (runtime_result fingerprint only) · 3× `ensemble/onboarding/examples/*/expected_canonical.json` (runtime digest only).

---

## 3. Concepts Assimilated / Contract Obligations Landed

1. **A5 state advance (ADR-0094 §8 posture):** the executed state advance now runs through the canonical lossless engine (`chorais/runtime/state_transition.py` — predicate kind/expression/raw + priority + topology); the loop's mutable `RuntimeState` remains adapter-internal and never enters hashes — the fold binds the loop-entry state snapshot plus the lossless transition records. Exact ADR-0094 §8 / WU-4 §4.4 item 2 wording.
2. **D2 in the runtime spine:** each chain record carries `predicate_kind`, `predicate_expression`, `predicate_raw`, `priority` — the transition vector is no longer predicate-blind anywhere in the executed path (evidence table §5).
3. **D3:** executed ordering digests hash the authored-order derivation — `transition_graph_hash` digests `RuntimeTransition` vectors ordered by `(source_order, target_stage)` with predicate + `source_order` in the record; scena L2 canonical hashing (post-WU-5) is the authoritative ordering-hash surface the runtime consumes transitively.
4. **S10/§2.2 entry stage:** the L2→L3 bridge consumes the declared canonical `entry_stage`; the bridge's own chain survives only as the legacy fallback for forms without a declared value — `derive_entry_stage` remains the only conformant entry rule.
5. **§4.1 never posture:** canonical `never` is reserved-but-unused — error-precedence unreachable, never scheduled (R6 retirement remains per-item G6, not enacted here).
6. **§5.2 capability envelope (R9/T5):** scena subjects bind through `build_scena_execution_envelope` at preflight — real capability contract, fail-closed governance/trust/registry-integrity/determinism gates; the synthetic-subject hub path is replaced for subjects.
7. **S7(b) §2.3 bridge obligation:** the routing context derives its L2 artefact through the single chain (one chain, two entries — no second lowering path); the chord path's actual execution continues through `run_chord_source` → `chord_to_scena` → `ExecutablePlanBuilder` (AO-3 intact).

---

## 4. Behaviour-Preservation Evidence (SC2/SC6)

1. **Structural golden proof (WU-5 method):** a leaf-path diff of all 7 `runtime_result.json` goldens against their pre-wiring forms proved **zero non-snapshot deltas** — no removed leaves, no changed leaves, no additions outside `state_transition_snapshot.*`. Regenerated with `json.dumps(payload, indent=2, sort_keys=True) + "\n"`; scratch script deleted after use.
2. **xm7 fingerprints:** structural proof that only `runtime_result.fingerprint` changed (`a7b0bd89…` → `9b32b6e2…`); all other fingerprints (canonical_scena, effective_ir, runtime_context, executable_plan, x8/x9 reports) unchanged. Fixture updated in place.
3. **x108 onboarding digests:** `canonical_scena_digest` UNCHANGED for all three examples; only `runtime_result_digest` regenerated. Serial re-verify green (3 passed / 3 subtests).
4. **Full suite:** `tests/results/ECOS/ECOS-A/WU-6-full-testrun.json` — **18,862 executed · 18,860 passed · 2 failed files (both known-red) · 0 timeouts · 17 skipped · 0 errors · pass rate 100.0% · 248.81s**. The two failed files are exactly the WU-5 baseline: xm8 lockdown (54 subfails, E3) + S7 CLI Mode B (`handle_cognition_trace`, 1, FC-E1/E1). m5s4a/x4914 timeouts did not reproduce (E2 environment-sensitive; 0 reproduced in this run, consistent with the WU-5 final run).
5. **Phase gates (targeted suites, all green before proceeding):** W6-1 builder/loop/mapping suites 163 passed; W6-2 loop/determinism/trace suites 45 passed → golden cascade; W6-3 executor/hub/fastlane/CLI-transport suites 143 passed (after the evidence-gated triage in §6); W6-4 chord-executor/persona-builder suites 46 passed.
6. **New entry points / compatibility layers:** none — no new execution entry point (single spine `run_chord_source` → `DefaultRuntimeLoop` unchanged), no shims/wrappers/forwarders introduced (WU-3D Rules 1–4; AC2/AC3). The two preflight gate implementations (contract envelope for subjects, legacy evaluator gate for ad-hoc transport specs) are **gate variants scoped by subject existence, not execution paths** — the boundary is recorded as an open authority question (§9).
7. **Determinism:** the digest chain is stable across repeated runs (asserted in test); the fold binds the entry-state snapshot, so mutable accumulation cannot enter hashes; D6 intact (logical tick remains the only hashed time in the loop; the envelope builder's timestamp falls back to the registration-frozen `ScenaConfig.created_at`).

---

## 5. Digest-Surface Evidence (D2/D3 verification, from the read-only survey)

| Executed-path surface | Digests | Predicate? | Ordering? | Verdict |
|---|---|---|---|---|
| `runtime/envelope.py:620-624` `transition_graph_hash` over `RuntimeTransition.to_canonical_dict()` | predicate + source_order + origin | ✓ | ✓ (hydration orders `(source_order, target_stage)`, `hydration.py:1049-1084`) | **D2 ✓ D3 ✓** |
| `runtime/envelope.py:636-661` envelope construction/determinism hashes | inherit #1 | ✓ | ✓ | **✓✓** |
| `runtime/state_transition.py` chain (now wired, W6-2) | predicate kind/expression/raw + priority per record | ✓ | ✓ (caller sequence order) | **D2 ✓ (spine)** |
| `scena/canonicalisation/passes/hashing.py` + `ordering.py` (L2, post-WU-5) | condition + index (authored order) | ✓ | ✓ | **✓✓** (pinned; unchanged) |
| `chord/pipeline_v2/handoff.py:54-63,101` `{from,to,kind}` vectors | ✗ | ✗ | **DORMANT v2 (E6 retirement candidate) — untouched per AD-14** |
| `chord/pipeline_v2/semantic_projection.py:99-103` names-only ordering digest | ✗ | ✗ | **DORMANT v2 — untouched** |
| `scena/canonical.py:433-440` `ordering_hash()` names-only stub | ✗ | ✗ | **test-only legacy stub; zero executed-path consumers; pinned — recorded for the retirement stream, not touched** |

---

## 6. Triage Record (evidence-gated findings during W6-3)

The initial subject predicate (any hub-resolved entry) blocked 48 executor tests. Root-cause chain, each resolved at the source:

1. **Test fakes without adapter bindings** (`DeterministicStressHub` `_Entry` has no `adapter_config`): not conformant scena subjects — the R9 predicate narrowed to "entry bound to a real `ScenaConfig` adapter" (mirrors `ScenaRegistry.get_scena`). Fakes returned to the legacy gate; behaviour preserved.
2. **`EnvelopeHubProxy` fabricated `({"allowed": True}, {"trace": []})`** — a contract violation written against the old discard-result consumer; the builder consumes the hub's declared return contract. Proxy now delegates to the real hub evaluator (test-infrastructure retarget under the WU-3D test rules — authority changed, tests follow).
3. **X7G01 deny (missing governance contract)** — the real evaluator runs for the first time in these tests. The hub's designed posture (G3-R1) is deny-by-default for ungoverned subjects unless hub governance defaults are configured; the production CLI posture is unchanged (the x1110 goldens already accept `blocked`). The fastlane helper's hub is configured with `default_governance_schema_version="chorais-governance:1.0.0"` — the designed accommodation, test-infra only.
4. **X7P13 deny (invalid precedence source_type)** — the registered subjects' `provenance_contract.source_type: "runtime"` is outside the precedence vocabulary `{workspace, stdlib, plugin, remote}`. The fastlane registration now carries the conformant contract-metadata shape (matching the production-proven replay-engine registration: workspace provenance, federation boundary local, precedence source-type priority, ACTIVE lifecycle).

No production behaviour was changed to make tests pass; every fix either conformed the predicate to the contract or conformed test infrastructure to the hub's declared contracts.

---

## 7. XM8 Freeze-Drift Record (E3 — Expected Freeze Event, programme-close owned)

Newly drifted pinned surfaces this work unit (drift count 44 → 54):

- Source files: `chorais/runtime/executable_plan.py` · `chorais/runtime/runtime_loop.py` · `chord/bootstrap/chord_to_scena.py` · `chord/bootstrap/run_chord.py`
- Regenerated golden/fixture pins: 7× `tests/golden/*/runtime_result.json` · 3× `ensemble/onboarding/examples/*/expected_canonical.json` · `tests/fixtures/mvp/golden_artifact_fingerprints.json`

No re-freeze performed; no manifest modifications. Programme-close re-freeze must rehash the drifted entries AND drop the deleted `scena/expanded.py` manifest entry (WU-5 carry-forward). Drift trajectory: 6 (WU-3D) → 33 (WU-5 scena) → 44 (WU-5 pins) → 54 (WU-6 wiring) — expected within an active convergence programme (AD-11 reaffirmed).

---

## 8. SC Record

No SC1–SC8 stops. SC1: no semantic erosion (lossless carriers preserved end-to-end; never-leg closes an erosion vector). SC2: behaviour deltas are confined to the commissioned conformant gates (R9 subjects) — evidence table §4; golden deltas proven sanctioned-only. SC3: no dual execution path (one spine; two gate variants recorded for authority, §9). SC4: no compatibility architecture (the best-effort L2 derivation in `ScenaBuilder` records failure evidence explicitly; it is advisory routing-context consumption, not a shim). SC5: distributed substrate untouched (`distributed_hooks_v2`, sealing, x27 suites green). SC6: all failures triaged to documented root cause (§6) before remediation; no test reinterpretation. SC7: no ADR/WU-2 contract conflict surfaced. SC8: blast radius confined to the approved runtime/lowering/contract-chain scope; no retirement actions, no XM8 modification, no sentinel modification, no distributed surfaces.

---

## 9. Findings and Open Items for Authority

1. **S7(a) transport surface — evidence + escalation (W6-5):** the executor's raw-dict normalisation (`_normalize_scena`) consumes CLI/LSP transport specs that are **not authored scenas** (executor node vocabulary incl. `provider-direct`/`memory-*`; `depends_on` DAG dataflow edges vs contract transition predicates; multi-root parallel execution vs single `entry_stage_id`; empty-steps fabricated default node). A full lift through the canonical chain provably breaches SC2 (validation gates reject transport specs; multi-root collapses; no dict→L2 entry exists) and would hand-build a `CanonicalScena` outside the single L2 engine — the very bypass S7 exists to remove. **Disposition-ready options for authority:** (i) commission a transport-spec→L1 lowering surface (new lowering authority question); (ii) route the executor DAG surface through the G6 retirement stream (per-item); (iii) accept the transport normalisation as a recorded non-contract transport shim with an explicit owner. WU-6 did not enact any of these (AD-15 discipline).
2. **`_build_execution_graph` shim** (`scena_executor.py:493-501`, "retained for X.11.1 tests/surfaces") has **zero test hits** — retirement candidate for the E6 stream (recorded; not retired).
3. **Ad-hoc spec-only posture:** `execute_spec` runs without a registry subject keep the legacy evaluator gate. A spec-only governance posture (defaults? registration requirement?) is an open authority question — recorded, not resolved.
4. **Envelope evidence surface:** the builder records envelope evidence on the hub runtime-envelope cache (its own existing side effect); no new result-surface fields were added (provenance-chain goldens untouched). If authority wants the envelope hash surfaced on `ScenaExecutionResult`, that is a new golden-cascade decision (x116 provenance pins).
5. **`ScenaConfig.created_at` default_factory is wall-clock** (`datetime.now`) — deterministic per registration, but the envelope determinism timestamp inherits registration-time wall-clock. Flagged for the D6/CDC posture owner; not modified (pinned builder).
6. **D3 residual:** `CanonicalScena.ordering_hash()` names-only stub is test-only with zero executed-path consumers — candidate for retirement-stream cleanup alongside the E6 inventory.

---

## 10. Acceptance Criteria Assessment (WU-3D-style, adapted to WU-6)

| AC | Requirement | Verdict |
|---|---|---|
| AC1 | Useful contract concepts assimilated into authoritative implementations | **MET** — §3 (state advance, entry stage, never posture, envelope binding, chain-derived context) |
| AC2 | No new compatibility layer | **MET** — no shims/wrappers/forwarders; lazy imports are cycle-safety, not indirection |
| AC3 | No hidden v2 execution path | **MET** — v2 modules untouched and dormant; zero new paths |
| AC4 | No additional canonicality ambiguity | **MET** — one chain (two entries, one authority); one bridge; subjects gate through the contract envelope |
| AC5 | Authoritative tests green | **MET** — 18,860/18,862; failures = known-red baseline only |
| AC6 | Deterministic behaviour preserved | **MET** — chain deterministic across runs; golden structural proof; D6 intact |
| AC7 | Fewer semantic duplicates | **MET** — predicate-blind transition vectors no longer exist in the executed path; one canonical chain (two entries); entry rule consumed from L2 |
| AC8 | Post-convergence architecture simpler | **MET** — the executed state advance is the canonical engine; the bridge consumes the declared L2 entry; subjects bind through the contract envelope |
| AC9 | Single authoritative path identifiable without governance history | **MET** — `run_chord_source` → `DefaultRuntimeLoop` with the digest chain visible on `RuntimeResult` |
| AC10 | WU-3A/B conclusions hold on the cleaner architecture | **MET** — executed-path digest surfaces verified conformant (§5); no authority-path count change |

---

## 11. Follow-On Work

1. **Authority checkpoint (recommended next):** rule on the four open items in §9 (S7(a) disposition; spec-only posture; envelope-evidence surfacing; created_at D6 posture) — S7(a) is disposition-ready with evidence.
2. **WU-7+ candidates (per WU-4 §6, individually commissioned):** tool-invocation family (R7/R8/R10; T4/T6/T8); orchestration (R11; O4 projection); retirement stream per-item G6 acts (now including the §9.2 shim and §9.6 stub); E8 naming normalisation; E7 blueprint correction.
3. **ADR-0078 C1–C4 evidence accumulation:** the wired digest chain + conformant digest surfaces are evidence toward the conditioned obligations; pipeline_v2 remains non-authoritative until C1–C4 are evidenced (ratified clause 3) — unchanged by this work unit.

---

## 12. Constraints Honored

- AD-14 exclusions: no pipeline_v2 promotion, no RuntimeLoopV2 activation, no compatibility shims/adapter runtimes, no E-series consumption, no retirement actions, no XM8 modification, no sentinel modification, no distributed-substrate surfaces.
- AD-15: R-items encountered (never-retirement R6, retirement candidates) were recorded, evidenced and escalated — none enacted.
- Standing gates §6 of the WU-4 spec: suite-green clause satisfied (failures = known-red baseline, surfaced immediately); golden-pinned surfaces respected (regenerations recorded with structural proof; xm8 untouched); x140/x141 export gates untouched (no `runtime/__init__.py` export changes); C1–C5 binding honored; no new entry points/compat layers; E-series non-absorption.
- No WU-3 reopening; no closure acts — ECOS-A remains active. Commit deferred to tranche-close.
- Writes this session: files in §2 + this deliverable + session-log entry.