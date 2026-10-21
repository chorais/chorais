# HITL-3 — Successor Tranche Charter (post-Batch K)

**Status:** Chartered by user ruling **K-R4 (4a)** — Batch K closes after P2-C + P3; Batch K remains persona-scoped.
**Date:** 2026-09-23
**Parent:** HITL-3 / Batch K — Persona Grammar Hardening & Persona Lowering
**Name:** TBD by tech lead (working title: *Batch L — Domain Remediation & RC Stabilization*)

---

## 1. Mandate

Take the remainder of the run-2 full-suite failure taxonomy to zero **after**
Batch K's scope closes. Per §15.3 attribution verdict and §17.8 evidence,
**none of these records are Batch-K-attributable** — they are whole-domain
failures (web runtime, distributed runtime), pre-existing fixture/golden
drift, and environment-dependent items that deserve dedicated tranche-level
investigation rather than persona-grammar scope.

**Authoritative baseline:** the next full-suite run
(`chord-test-all --max-workers 8 --verbose --output testsuite-k5.json`).
The counts below derive from run-2 (`testsuite-k4-failed-run2.json`, 91
records) minus Batch-K resolutions; k5 supersedes them.

## 2. Starting taxonomy

Derived from §15.2 (165-record post-K.5/K.6 categorization), §17.2/§17.7/§17.8
(run-2 re-categorization + empirical per-file recount), and the P2-C execution
findings (§17.10).

### 2.1 Residual out-of-family items surfaced by P2-C (5 files) — **spec decisions required**

These were P2-C targets whose failures proved **not** snapshot-caused once the
snapshot family was fixed. Each needs a ruling before work:

| # | File | Failing tests | Signature | Decision needed |
|---|---|---|---|---|
| 1 | `tests/mvp/scena/test_scena_provider_policy_golden_x113.py` | 2 (`test_retry_backoff_policy_happy_path` :139, `test_retry_backoff_policy_records_retry_metadata` :107) | Tests encode retryable kind in exception **message**; `ProviderInvocationEngine._retry_allowed_for_error` (`chorais/runtime/scena_invocation.py:441-453`) matches `error_code`/`error_type`/type-name only → retry disallowed → `raise last_invocation_error`. | Test-side coded-error subclass (preferred) vs production matching change |
| 2 | `tests/mvp/scena/test_scena_provenance_dark_x116.py` | 1 (`test_failed_node_still_has_failed_provenance_record`, `:148`) | Expects provenance `error_type == "RuntimeError"`; executor now wraps non-typed provider-node failures as `TypedProviderError` (`scena_executor.py:2353-2354`), raw type preserved in `details["source_error_type"]`. Previously masked — test died at snapshot capture before the assertion. | Authorize expectation update to `TypedProviderError` (equivalent-or-stronger) |
| 3 | `tests/scena/expansion/regression/test_governance_surface.py` | 3 | `FileNotFoundError`: `conversation_history/2026-04-04-branch-0-task-x5-2-expansion-engine-session-log.md` missing (`:21,:29,:41`) | Restore/replace fixture file vs retire the assertions' dependency |
| 4 | `tests/mvp/integration/test_scena_cli_dark_x1110.py` | 3 | CLI now prints canonical MCP error JSON to **stdout** for `ScenaIntegrationError`/`ChordValidationTransportError` (`chorais/cli/main.py:1709-1717`, Batch E contract, pinned by `tests/test_hitl_3_batch_e_cli_errors.py`); test asserts stdout empty + stderr marker. Exit codes/types already correct. | Which output contract is authoritative (Batch E stdout-JSON is the production contract) |
| 5 | `tests/test_golden_ingestion.py` | 1 (`test_canonical_scena_matches_golden`, fixture `invocations`, `:71`) | Committed golden `tests/golden/invocations/canonical_scena.json` stale vs `chord/ir` builder drift (`hash`, `stages`, `trace` keys). Reproducibility test passes. | Re-record golden once the `chord/ir` workstream settles (read-only zone during Batch K) |

### 2.2 Domain buckets (k6 full-suite recount, 2026-09-24 — supersedes run-2 estimates)

k6: 1192 files, 16612 executed, 51 failed + 2 timed out, 99.7% pass.
The 2 TIMEOUT files and the fastlane SLA test were fixed in Batch K closure
(§17.13/§17.14): `test_routing_schema_integration_x27.py` (unbounded fallback
recursion from an auto-mocked `fallback_plan`), `test_providers_dark.py`
(non-exhaustible `_MockResponse` + curl-fallback env leakage),
`test_fastlane_cli.py` (FASTLANE_SLA_SEC env knob, mirroring TEST_TIMEOUT_SEC).
All three validated green standalone. Post-fix remainder: **50 file records**.

| Bucket | Files | Evidence signatures (k6) |
|---|---|---|
| Web/security/live/mesh/plugins/presence | 23 | `Session.__init__() unexpected 'user_email'` (live_websocket, plugin_metadata_endpoint); `SecurityEnvelopeRequest unexpected 'roles'` (mesh_live_ws); `ArtifactsEvent`/`BackgroundJobsEvent` kwargs (live_events); `TLSConfig` drift (deployment_tls); `SessionManager.generate_fingerprint` missing (security_session); `401 == 200` auth (web_runtime_endpoints golden, web_app); RBAC/permission asserts; live-manager subscriptions empty; ConnectionRefused/JSONDecode harness bootstrap (web_embedded, web_standalone) |
| Distributed | 10 | `DistributedError` not accepted by pytest.raises — exception-model drift (endpoints execution + rbac); 404 provenance endpoint; digest mismatch (base); SchemaVersion ordering unimplemented (`'<' not supported`); chaos `create_rbac_denial() unexpected 'cascade_denials'`; consistency INFO vs WARN; test-side NameError `component_a` (schema_versioning). **k7 note:** distributed_base and drift_detection actual-side digests differ between k6 and k7 runs — nondeterministic digest inputs (timestamp/uuid?) on top of the stale expectations |
| Runtime contract / replay consolidation | 7 | **Cross-batch contract collision (§2.3)**: Batch D full-envelope replay validation vs b12/b13 digest-only references → `E-REPLAY-VALIDATION-FAILED` on all strict/validating replay tests (loop_v2_b12 ×3, errors_v2_b13 ×2); replay_engine_x8133 canonicalization determinism dict mismatch (k6; passed
standalone 11/11 during run-2 — contention-order sensitivity or latent drift,
confirm during L.5); api_freeze_x141 CLI schema snapshot shape (`'list' has no 'items'`); data_model_x5400 missing `docs/specs/runtime_trace_schema.json` (reorganised); fastlane_caches_x30 `put_certificate_chain` missing; stress_alignment_x1023 metadata normalization nondeterminism |
| CLI/MVP/goldens | 3 | `argparse.ArgumentError: argument command: invalid` (cli_golden_x104, x10n2_migration — CLI command surface changed); onboarding_golden_x108 missing `ensemble/onboarding/examples` assets (§3 decision item) + determinism assert |
| Governance/audit/drift | 3 | bootstrap_governance_x881 `_GovernedBootstrapStageExecutor.__init__() missing 'stage_executor'`; cross_engine_audit_x2021 `capability_matrix_hash` 62-char vs 64; drift_detection_framework_x28 digest mismatch |
| Provider | 1 | provider_systems_x286 `'str' object has no attribute 'value'` (enum drift) |
| Out-of-family (spec decisions) | 3 | `test_golden_ingestion.py` (§2.1 #5, ratified successor); `test_golden_runtime.py` (§17.13.3: stale golden pins normalized `"timeout": 30` vs current verbatim `default_timeout: 30` lowering + Batch-E `__last_error__` result shape); `tests/unit/test_ast.py` inline-`timeout` grammar fixture (pre-existing, grammar gate CLOSED) |

Total: 23 + 10 + 7 + 3 + 3 + 1 + 3 = 50, **plus 1 configuration item**:
`test_fastlane_cli.py` re-failed under k7 contention (4.72s vs 2.0 default,
both retry attempts) — per the ratified ruling this is configuration, not
flakiness: full-suite runs should set `FASTLANE_SLA_SEC` (runner env), or the
successor L.3 phase decides a contention-aware default. Standalone: 0.99s.

k7 confirmation (failure-only report, 2026-09-24): 51 records = 50 bucket
files + fastlane config item, **zero Batch-K-scope residuals, zero timeouts**,
all signatures identical to k6 (1:1 map verified).

### 2.3 Spec decision required — replay reference contract (Batch D vs Batch B/E)

Discovered during k6 freeze analysis (§17.13). `RuntimeLoopV2` applies
`_validate_replay_envelope` (`chorais/runtime/runtime_loop_v2.py:460–486`,
Batch D `ReplayValidationPipeline`) to the replay reference **before** digest
comparison (`E-REPLAY-VALIDATION-MISMATCH` path, `runtime_loop_v2.py:623`).
The b12/b13 tests construct **digest-only** references
(`test_runtime_loop_v2_b12.py:88–96`: route_plan_digest, transition chain,
execution order vector, output_digest, final_state_hash), which the pipeline
rejects (`SCENA_MISSING_REQUIRED` etc.) with `E-REPLAY-VALIDATION-FAILED`.
Persona-missing is a warning only (`replay_validation.py:269–279`) — **not
Batch-K-caused**. Resolution requires a ruling: (a) tests build full-envelope
references from the baseline result, or (b) the loop applies pipeline
validation only to full-envelope replay mode and digest comparison to
digest-only references. Affects ~5–6 replay tests across loop_v2_b12,
errors_v2_b13, replay_engine_x8133.

## 3. Entry criteria

1. Batch K closure record (§18) + fresh full-suite run (`testsuite-k7.json`).
2. Decision on the replay reference contract (§2.3).
3. Decision on the missing `ensemble/onboarding/examples/*` authoring assets
   (§17.2 P4 provider bucket — no git history to restore from).

## 4. Inherited constraints (unchanged)

- Grammar gate CLOSED (`spec/chord.ebnf`, `chord/grammar/Chord.g4`, parser surfaces).
- Batch K provenance surfaces read-only: `chord/ir/types.py`,
  `chord/ir/builder.py`, `chord/ir/effective_builder.py`, `chord/ir/raising.py`,
  `chorais/runtime/hydration.py`.
- Impasse protocol: raise test + issue + code/contract location; retrofit >
  rewrite > remove (removals need evidence); never gut assertions.
- No commits without explicit user direction.
- Real-wired-test preference (Batch H.5 precedent); deterministic stubs follow
  the `tests/mvp/scena/_snapshot_hub_stub.py` mixin precedent.

## 5. Suggested phasing (for tech-lead approval; simple/shared-cause first, complex investigation last)

1. **L.0** — k7 re-baseline + §2.3 replay-contract decision + onboarding-assets
   decision.
2. **L.1** — web runtime domain (23 files; shared Session/model kwarg drift and
   auth wiring give high fix-leverage).
3. **L.2** — distributed domain (10 files; exception-model + endpoint/schema
   drift).
4. **L.3** — CLI command surface + MVP goldens (3 files; argparse surface
   inventory, then golden re-records).
5. **L.4** — governance/audit/drift + provider (4 files).
6. **L.5** — replay contract consolidation (§2.3 decision applied; loop_v2,
   errors_v2, replay_engine, remaining runtime-misc: fastlane_caches,
   api_freeze, data_model, stress_alignment) — most complex, contract-level.
7. **L.5b** — out-of-family golden re-records (golden_ingestion,
   golden_runtime) once `chord/ir` workstream settles; `test_ast.py`
   inline-grammar fixture retirement (grammar gate owner).
8. **L.6** — full-suite zero + RC-stabilization handoff.