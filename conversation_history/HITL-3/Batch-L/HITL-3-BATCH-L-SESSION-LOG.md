# HITL-3 Batch L: Domain Remediation & RC Stabilization — Session Log

**Session:** HITL-3-BATCH-L-DOMAIN-REMEDIATION-RC-STABILIZATION
**Date of opening:** 2026-09-24
**Mode:** HITL-3 (Governance + Runtime + Remediation)
**Status:** 🟡 OPEN — PHASE L.0 COMPLETE (AWAITING USER-RUN FULL-SUITE RE-BASELINE)

---

## 1. Tranche Identity & DECOR Anchor

| Field | Value |
|---|---|
| Tranche | Batch L |
| Formal name | **Batch L — Domain Remediation & RC Stabilization** |
| Persona | Governance Architect |
| Mode | HITL-3 (Governance + Runtime + Remediation) |
| Purpose | Drive the k7 remainder (50 domain-scope records + 1 configuration item) to zero; stabilize runtime contracts; resolve drift; prepare platform for Batch M (Grammar Unification) |
| Anchor | **DECOR-X.9.1 (HITL-3 Successor Tranche Activation)** |
| Lineage | First successor tranche following Batch K closure |
| Predecessor batch | K (Persona Grammar Hardening & Persona Lowering) — **CLOSED 2026-09-24, zero residuals** (`testsuite-k7.json`) |
| Successor batches | M (Grammar Unification) |

### Batch L Firsts

- **Batch L is the first tranche activated under DECOR-X.9.1 (HITL-3 Successor
  Tranche Activation)** — chartered by Batch K ruling K-R4 (4a), formally
  named by tech-lead mandate at activation.
- **Batch L is the first tranche governed by the user-run full-suite
  protocol:** GC MUST NOT execute the full test suite itself. When tests have
  been amended and a full-suite re-run is required, GC requests the user to
  run the suite and provide the output files.
- **Batch L implements the hybrid replay reference contract** (digest-only vs
  full-envelope replay references), closing the Batch D vs Batch B/E
  cross-batch contract collision recorded as successor charter §2.3.

---

## 2. Governance & Documentation Requirements

GC MUST:

- Maintain the Batch L session log at:

      conversation_history/HITL-3/Batch-L/HITL-3-BATCH-L-SESSION-LOG.md

- Create design documents under `docs/design/<theme>/` as needed
  (`persona`, `runtime`, `architecture`, `grammar`, `capabilities`,
  `registry` themes).
- Record architectural decisions as ADRs at `docs/adr/ADR-L-*.md` when
  contract-level changes warrant them.
- Use governance contracts from `governance/concurrency/` and
  `docs/governance/` (replay, canonicalization, determinism, drift,
  governance envelope specifications).
- Re-baseline the suite from `tests/results/HITL-3/Batch-K/testsuite-k7.json`.

### Clarification & Conflict-Surfacing Obligation

GC MUST pause and raise any clarification or contradiction with the user
before proceeding on an ambiguous or conflicting surface. Contracts and specs
are valuable context, but the language and implementation may have evolved
since they were defined; conflicts must be surfaced with evidence, not
silently resolved.

### Full-Suite Validation Protocol (user-run, binding)

- When tests have been amended and GC wants the full test suite re-run, GC
  **MUST request the user** to re-run the suite and provide the output files.
- GC runs targeted/standalone validations directly (Batch K precedent);
  full-suite runs are user-executed.
- Full-suite outputs are recorded under `tests/results/HITL-3/Batch-L/`.

### Standing Ratification — Test Modernization (user ruling, 2026-09-24)

> New implementations and contracts may not have been accounted for in older
> tests. Modernising tests to their new counterparts, or to take account of
> new data fields and outdated hashes, **is approved** (Batch-L-wide standing
> ruling).

This ratifies expectation/digest/field modernization as the standard retrofit
for stale pins, subject to the inherited constraint: equivalent-or-stronger
expectations, never gutted assertions.

---

## 3. Batch L Opening Rulings (recorded at activation, binding)

| # | Ruling | Content |
|---|---|---|
| **L-R1** | Replay reference contract — hybrid mode (Gap 1) | Digest-only replay remains valid and unchanged. Full validation pipeline runs **only** in full-envelope mode; digest-only mode bypasses pipeline validation. Add 2–3 strong full-envelope replay tests validating the complete replay pipeline (persona metadata, IR, EffectiveIR, runtime envelope, digests, provenance, transitions, execution order). No rewrite of existing digest-only tests. |
| **L-R2** | Onboarding assets & directory intent (Gap 2) | Before retiring any onboarding tests: full directory intent analysis of `ensemble/` vs `ecosystem/` (intended purpose, conceptual overlap, relocation/rename history, correct long-term home). Search for relocated assets; update references if found. If confirmed missing: retire tests and capture intent for ECOS-F reconstruction. Record findings in this log. |
| **L-R3** | Fastlane contention configuration (Gap 3) | Full-suite runs MUST set `FASTLANE_SLA_SEC` via the runner environment knob. Contention is **configuration, not correctness** (nor flakiness). Batch L configuration rule. |
| **L-R4** | Cluster grammar boundary (Gap 4) | Cluster grammar unification is **ECOS-B scoped**. Batch L and Batch M do not modify cluster grammar surfaces. |
| **L-R5** | `runtime_trace_schema.json` relocation (Gap 5) | Locate the new path; update all references in tests and runtime contract surfaces; record the relocation baseline. |
| **L-R6** | Formal name | "Batch L — Domain Remediation & RC Stabilization" |
| **L-R7** | Scope | Successor-charter scope: web/live/mesh/security/plugins/presence (23), distributed runtime (10), runtime contract/replay consolidation (7), CLI/MVP/goldens (3), governance/audit/provider (4), out-of-family goldens (3), inline grammar fixture (`test_ast.py`), fastlane contention configuration item. |
| **L-R8** | Closure criteria | Full-suite run with zero unratified failures; all drift fixed or explicitly ratified; replay hybrid mode implemented; onboarding intent analysis completed; schema relocation resolved; session log contains all rulings and evidence. |
| **L-R2a** | Onboarding asset restoration (user, during L.0) | "If they are detected in archive move them back" — relocated assets located in `archive/examples-legacy/ensemble_onboarding_examples/` → restored to `ensemble/onboarding/examples/`. |
| **L-R9** | Test modernization standing ruling (user, during L.0) | Modernising tests to new counterparts / new data fields / outdated hashes is approved Batch-L-wide (recorded in §2). |

---

## 4. Batch L Scope Declaration (L-R7)

| Bucket | Files | Representative signatures (k7) |
|---|---|---|
| Web/live/mesh/security/plugins/presence | 23 | `Session.__init__() unexpected 'user_email'` (live_websocket, plugin_metadata_endpoint); `SecurityEnvelopeRequest unexpected 'roles'` (mesh_live_ws); `ArtifactsEvent`/`BackgroundJobsEvent` kwargs (live_events); TLSConfig drift; 401==200 auth (web_runtime_endpoints golden, web_app); RBAC/permission asserts; harness bootstrap (web_embedded, web_standalone) |
| Distributed runtime | 10 | `DistributedError` not accepted by pytest.raises (exception-model drift); 404 provenance endpoint; digest mismatches (base, drift — nondeterministic actual-side digest inputs atop stale expectations); SchemaVersion ordering unimplemented; chaos `create_rbac_denial() unexpected 'cascade_denials'`; consistency INFO vs WARN; test-side NameError |
| Runtime contract / replay | 7 | Replay contract collision (L-R1); replay_engine_x8133 canonicalization determinism; api_freeze_x141 CLI schema snapshot shape; data_model_x5400 schema relocation; fastlane_caches_x30; stress_alignment_x1023 metadata normalization |
| CLI/MVP/goldens | 3 | argparse command-surface drift (cli_golden_x104, x10n2_migration); onboarding assets + digests (onboarding_golden_x108) |
| Governance/audit/provider | 4 | bootstrap_governance_x881 stage executor signature; cross_engine_audit_x2021 capability matrix hash length (62 vs 64); drift_detection_framework_x28 digest; provider_systems_x286 enum drift |
| Out-of-family goldens | 3 | `test_golden_ingestion.py` (stale `chord/ir` golden); `test_golden_runtime.py` (verbatim `default_timeout` lowering + `__last_error__` shape); `tests/unit/test_ast.py` inline-`timeout` grammar fixture (grammar gate CLOSED) |
| Configuration item | 1 | `test_fastlane_cli.py` — full-suite contention SLA (L-R3) |

### Out of Scope (MUST NOT)

Batch L MUST **NOT** modify:

- **Cluster grammar surfaces** (L-R4 — ECOS-B scoped; Batch M boundary).
- **Persona grammar** (`spec/chord.ebnf`, `chord/grammar/Chord.g4`, parser
  surfaces) — Batch K grammar gate remains CLOSED.
- Batch K provenance surfaces (read-only): `chord/ir/types.py`,
  `chord/ir/builder.py`, `chord/ir/effective_builder.py`, `chord/ir/raising.py`,
  `chorais/runtime/hydration.py`.
- **Runtime determinism semantics.** The hybrid replay contract (L-R1) changes
  validation gating, not digest computation or determinism behavior.

Inherited constraints (unchanged): impasse protocol (raise test + issue +
code/contract location; retrofit > rewrite > remove; removals need evidence;
never gut assertions); no commits without explicit user direction;
real-wired-test preference (Batch H.5 precedent) with deterministic stubs
following the `tests/mvp/scena/_snapshot_hub_stub.py` mixin precedent.

---

## 5. Batch L Phase Structure

| Phase | Content | Status |
|---|---|---|
| **L.0** | Re-baseline (k7) + gap implementation (L-R1, L-R2, L-R3, L-R5) | ✅ COMPLETE |
| L.1 | Web runtime domain (23 files; shared Session/model kwarg drift + auth wiring give high fix-leverage) | pending |
| L.2 | Distributed domain (10 files; exception-model + endpoint/schema drift) | pending |
| L.3 | CLI command surface + MVP goldens (3 files; argparse surface inventory, golden re-records, fastlane default decision) | pending |
| L.4 | Governance/audit/drift + provider (4 files) | pending |
| L.5 | Replay contract consolidation (loop_v2, errors_v2, replay_engine, fastlane_caches, api_freeze, data_model, stress_alignment) | pending |
| L.5b | Out-of-family golden re-records (golden_ingestion, golden_runtime, test_ast.py inline-grammar fixture retirement) | pending |
| L.6 | Full-suite zero + RC-stabilization handoff | pending |

Phase semantics: simple/shared-cause first, complex investigation last
(charter §5, ratified by activation mandate). The runtime_trace_schema
relocation and onboarding-asset work were pulled forward into L.0 by mandate.

---

## 6. Batch L Closure Criteria (L-R8)

1. Full-suite run with **zero unratified failures**.
2. All drift either fixed or explicitly ratified.
3. Replay contract hybrid mode implemented (L-R1). ✅ L.0
4. Onboarding directory intent analysis completed (L-R2). ✅ L.0
5. `runtime_trace_schema.json` relocation resolved (L-R5). ✅ L.0
6. Batch L session log contains all rulings and evidence. ✅ maintained

---

## 7. Phase L.0 — Re-baseline & Gap Implementation (execution record)

**Date:** 2026-09-24

### 7.1 k7 re-baseline (authoritative)

Baseline: `tests/results/HITL-3/Batch-K/testsuite-k7.json` (Batch K closure
run, failure-only report). Metrics: 1192 files discovered, 16630 executed,
16579 passed, **51 failed**, 0 timeouts, 0 errors, 99.7% pass, 250.9s.

The 51 records map 1:1 onto the L-R7 scope (verified against the report's
failure ledger):

| Bucket | Count | Files |
|---|---|---|
| Web/live/mesh/security/plugins/presence | 23 | plugin_web_yaml_schema_x27, plugin_web_rbac_x27, plugin_web_metadata_endpoint_x27, security_session_x27, security_rate_limit_x27, security_csrf_x27, deployment_tls_x27, plugin_metadata_endpoint_x27, mesh_live_ws_x33, mesh_endpoints_x31, live_websocket_x27, live_rbac_x27, live_polling_x27, live_manager_x27, live_events_x27, live_dark_golden_x27, web_app_x27, hitl_2_presence_websockets, web_standalone_x27, web_embedded_x27, mesh_chaos_e2e_x35, mesh_chaos_dashboard_x35, web_runtime_endpoints_x27 |
| Distributed | 10 | distributed_consistency_x29, schema_versioning_x27, schema_compatibility_x27, distributed_safety_x27, distributed_rbac_x27, distributed_provenance_x27, distributed_governance_x27, distributed_execution_x27, distributed_base_x27, distributed_chaos_x39 |
| Runtime contract / replay | 7 | runtime_replay_engine_x8133, runtime_loop_v2_b12, runtime_errors_v2_b13, runtime_data_model_x5400, runtime_api_freeze_x141, fastlane_caches_x30, stress_test_alignment_pass_3_x1023 |
| CLI/MVP/goldens | 3 | cli_golden_x104, x10n2_migration_integration, onboarding_golden_x108 |
| Governance/audit/provider | 4 | bootstrap_governance_x881, cross_engine_audit_x2021, drift_detection_framework_x28, provider_systems_x286 |
| Out-of-family goldens | 3 | golden_ingestion, golden_runtime, test_ast.py |
| Configuration item | 1 | fastlane_cli (L-R3) |

**L.0 remediated 4 of 51 records outright** (§7.2–§7.4): runtime_loop_v2_b12,
runtime_errors_v2_b13, runtime_data_model_x5400, onboarding_golden_x108.
Expected post-L.0 remainder: **47 records** (pending user-run confirmation).

### 7.2 Gap 1 — Replay reference contract hybrid mode (L-R1)

**Root cause (charter §2.3; Batch K §17.14):** `RuntimeLoopV2` applied the
Batch D `ReplayValidationPipeline` to *every* non-empty replay reference
before digest comparison (`runtime_loop_v2.py:116-118`). The b12/b13 tests
construct **digest-only** references (route_plan_digest,
transition_digest_chain, execution_order_vector, output_digest,
final_state_hash, error_chain_digest, error_codes) which the pipeline rejects
(`SCENA_MISSING_REQUIRED`) with `E-REPLAY-VALIDATION-FAILED` — 5
strict/validating replay tests failing across loop_v2_b12 (×3) and
errors_v2_b13 (×2).

**Implementation** (`chorais/runtime/runtime_loop_v2.py`):

- Added `_REPLAY_FULL_ENVELOPE_COMPONENTS = ("scena", "governance", "persona",
  "registry", "effective_ir")` and
  `_is_full_envelope_replay_reference()` — a replay reference is
  full-envelope iff it carries any non-empty mapping pipeline component;
  otherwise it is digest-only.
- `_validate_replay_envelope()` now gates on that detection:
  - **Full-envelope mode** → complete `ReplayValidationPipeline` validation
    (scena + governance + persona + registry + EffectiveIR phases), then
    digest comparison post-seal via `_enforce_replay_mode` (unchanged).
  - **Digest-only mode** → pipeline bypassed entirely; integrity enforced
    solely by post-seal digest comparison (unchanged semantics).

**Design note (recorded for appraisal):** the digest-only/full-envelope
boundary is detected by envelope-component presence, not by an explicit mode
field. This preserves all existing callers (digest-only references carry no
pipeline components) and requires no request-schema change. Partial envelopes
(e.g. `persona` only) are treated as full-envelope claims and
pipeline-validated as such — the conservative direction.

**New full-envelope tests** (`tests/unit/test_runtime_loop_v2_b12.py`,
appended; existing digest-only tests untouched per L-R1):

1. `test_full_envelope_replay_reference_passes_validation_pipeline` — valid
   full envelope (scena, governance, persona, registry, effective_ir,
   runtime_envelope, provenance + all digest fields) → STRICT_REPLAY seals;
   sealed digests equal reference digests.
2. `test_full_envelope_replay_reference_rejects_invalid_envelope` — full
   envelope missing required `scena.transitions` → `E-REPLAY-VALIDATION-FAILED`
   with pipeline error `E-REPLAY-VAL-SCENA-REQUIRED` surfaced in metadata
   (proves the pipeline runs in full-envelope mode).
3. `test_full_envelope_replay_reference_digest_mismatch_still_enforced` —
   valid full envelope + tampered `output_digest` → VALIDATING_REPLAY →
   `E-REPLAY-VALIDATION-MISMATCH` (digest comparison remains active after
   pipeline acceptance in full-envelope mode).

**Validation:** 69 passed across `test_runtime_loop_v2_b12.py` (19 tests
incl. 3 new), `test_runtime_errors_v2_b13.py` (the 2 previously-failing
digest-only replay tests now pass **unmodified**),
`test_hitl_3_batch_d_replay_validation.py` (pipeline direct — unchanged),
`test_runtime_replay_engine_x8133.py` (standalone green; k6 contention item →
confirm under L.5 per charter §2.2).

### 7.3 Gap 2 — Directory intent analysis & onboarding assets (L-R2)

**ensemble/ vs ecosystem/ intent analysis:**

| Directory | Intended purpose | Evidence |
|---|---|---|
| `ensemble/` | **Product/CLI surface** — the user-facing Chorais ensemble application: `cli/` (CLI incl. the `onboard` command), `docs/` (docs-site builder + versioned bundles), `lsp/`, `onboarding/` (first-run walkthrough assets), `personas/`, `providers/`, `scena_library/`, `workspace/`, plus `index.json` and the x10/x10n2 freeze manifests | `ensemble/cli/onboard.py` reads `ensemble/onboarding/`; freeze manifests pin `ensemble/**` paths; docs bundles under `ensemble/docs/bundles/` |
| `ecosystem/` | **Ecosystem content libraries** — authoring/publishing bundle content: agent-context-bundles, blueprints, provider-capability-catalogue, runtime-contract-suite, scena-pattern-library, agent-bundle-publishing | per-bundle `README.md`/`taxonomy.md`/`usage.md`/`maintenance.md`; bundle-namespace layout |

**Conceptual overlap:** both trees can host "examples", but of different
kinds — `ensemble/onboarding/` = curated first-run teaching examples wired
into the CLI `onboard` command and docs site; `ecosystem/*/examples/` =
publishable pattern/bundle exemplars for ecosystem consumers. No functional
collision; no further deduplication action required.

**Relocation history (onboarding examples):**

1. X.108 era: assets authored at `ecosystem/onboarding/examples/`
   (BRANCH-0 x108 session log, 2026-05-29).
2. x10n2 migration: moved to `ensemble/onboarding/examples/`; freeze
   manifests x10 + x10n2 pin all 9 files (input.chord, expected_canonical.json,
   walkthrough.md × 3 examples).
3. X13-t7 documentation/examples cleanup: legacy examples archived into
   `archive/examples-legacy/` namespaced buckets
   (`ensemble_onboarding_examples/` and the older-generation
   `ecosystem_onboarding_examples/`).
4. Tests + `ensemble/cli/onboard.py` registry were never re-pointed — they
   pin `ensemble/onboarding/examples/`, which is the **correct long-term
   home** (ensemble owns onboarding; the CLI, docs, manifests, and tests
   agree).

**Asset search & restoration (L-R2a ruling: "move them back"):**

- Relocated assets **found** at
  `archive/examples-legacy/ensemble_onboarding_examples/` — all 9 files
  **byte-identical to both freeze-manifest pins** (sha256 verified 9/9 MATCH
  against `ensemble/freeze_manifest_x10.json` and
  `ensemble/freeze_manifest_x10n2.json`).
- Restored by move (no copies left behind): the three example directories now
  live at `ensemble/onboarding/examples/{example1_basic,
  example2_provider_persona, example3_scena_library}/`. The now-empty archive
  bucket `archive/examples-legacy/ensemble_onboarding_examples/` was removed.
  `archive/examples-legacy/ecosystem_onboarding_examples/` **retained** — the
  older pre-x10n2 generation (walkthrough/expected content differs), kept as
  historical evidence only.
- Result: `test_onboard_command_runs_and_is_deterministic` **now passes**
  (previously FileNotFoundError → CLI exit 1);
  `test_docs_site_includes_onboarding_pages` passes.
- Note: `ensemble/onboarding/example_walkthroughs/*.txt` are distinct CLI
  narration assets (hashes differ from the manifest-pinned `walkthrough.md`
  files); both asset families coexist by design.

**Digest modernization (L-R9 standing ruling):** the restored
`expected_canonical.json` pins were x10n2-era and stale against the current
(Batch-K-hardened) pipeline. Internal determinism asserts pass (the current
pipeline is deterministic for all three sources — run A == run B); only the
pinned digests drifted. Re-recorded via the test's own double-run
deterministic protocol:

| Example | canonical_scena_digest | runtime_result_digest |
|---|---|---|
| example1_basic | `4e35f413c12e8658…` (unchanged) | `b98dd5dbc9ed55c2…` → `7fc426ec680fff25…` |
| example2_provider_persona | `e87fb59477fdab6a…` → `f37acd1aa9eea08a…` | → `c9e4416582994dfb…` |
| example3_scena_library | `aa25f0266bcab15f…` (unchanged) | → `9759fbc93cce70a7…` |

All three `expected_canonical.json` files updated (keys preserved, values
re-recorded). `tests/mvp/onboarding/test_onboarding_golden_x108.py`: **3
passed + 3 subtests** post-restoration.

**Residual:** `tests/mvp/ensemble/test_x10n2_migration_integration.py` — the
onboarding-asset dependency is resolved (2/3 tests pass); the remaining
failure is the argparse CLI command-surface drift (same family as
`cli_golden_x104`) → **L.3 item**, unchanged.

### 7.4 Gap 5 — `runtime_trace_schema.json` relocation baseline (L-R5)

**Relocation baseline:** the historical path
`docs/specs/runtime_trace_schema.json` was retired in the docs
reorganisation. Current canonical surfaces (byte-identical, verified):

- **Runtime contract surface (canonical):**
  `chorais/runtime/runtime_trace_schema.json`
- **Docs mirror:** `docs/spec/runtime/runtime_trace_schema.json`
- Historical archived copy: `archive/pre_x144/docs copy/specs/…` — not a
  contract surface.

**References updated:**

| File | Change |
|---|---|
| `chorais/runtime/determinism_contract.py` | docs fallback retargeted `docs/specs/` → `docs/spec/runtime/` (primary remains the package-local schema) |
| `chorais/execution/runtime_cache.py` | resolution order flipped: runtime-package schema preferred, docs mirror fallback; stale `docs/specs/` removed |
| `tests/unit/test_runtime_data_model_x5400.py` | `test_trace_schema_enum_matches_runtime_contract` now resolves the schema from the runtime contract surface (repo-root-relative, cwd-stable) |

**Validation:** `test_runtime_data_model_x5400.py` 9 passed;
`test_determinism_contract_x549a.py`, `test_runtime_caching_x836.py`,
`test_runtime_replay_semantics_x838.py`, `test_trace_compactor_x547c.py`,
`test_runtime_orchestrator_integration_x839.py`,
`test_end_to_end_pipeline_x27.py` — 71 passed (schema fingerprint unchanged:
identical bytes).

### 7.5 Gap 3 — Fastlane contention configuration rule (L-R3)

Recorded as a **Batch L configuration rule**: full-suite runs MUST set
`FASTLANE_SLA_SEC` via the runner environment knob (Batch K §17.14
implementation; default 2.0 documented SLA; standalone 0.99s; k6 contention
observation 4.72s). Runner value adopted for Batch L full-suite runs:
`FASTLANE_SLA_SEC=8` (~1.7× headroom over worst observed contention value).
Contention is configuration, not correctness or flakiness. L.3 may revisit a
contention-aware default; the knob governs until then.

### 7.6 Gap 4 — Cluster grammar boundary (L-R4)

Recorded: **cluster grammar unification is ECOS-B scoped.** Batch L and
Batch M do not modify cluster grammar surfaces. No cluster grammar surface
was touched in L.0.

### 7.7 L.0 acceptance mapping

| L.0 mandate item | Status |
|---|---|
| Re-baseline suite using `testsuite-k7.json` | ✅ §7.1 (51-record ledger verified 1:1) |
| Implement replay contract hybrid mode | ✅ §7.2 (L-R1; 69/69 targeted) |
| Begin ensemble/ vs ecosystem/ directory intent analysis | ✅ §7.3 (completed) |
| Begin onboarding asset search | ✅ §7.3 (found → restored per L-R2a → digests modernized per L-R9) |
| Begin runtime_trace_schema.json relocation | ✅ §7.4 (completed) |
| Produce L.0 summary | ✅ §7.7–§7.9 |

### 7.8 Halt-Clause status

No impasses raised in L.0. No contradictions encountered: no test or contract
surface depends on the pre-L.0 digest-only rejection behavior
(`E-REPLAY-VALIDATION-FAILED` carried zero test-side assertions — Batch D
exercises the pipeline directly, unchanged), and the restored onboarding
assets matched every freeze-manifest pin byte-for-byte.

### 7.9 Full-suite re-baseline request (user-run protocol, §2)

Tests and runtime surfaces were amended in L.0; per the governance protocol
GC does not run the full suite. **Request to user:** re-run the full suite
and provide the output file, e.g.:

    FASTLANE_SLA_SEC=8 chord-test-all --max-workers 8 --verbose \
        --output tests/results/HITL-3/Batch-L/testsuite-l0.json

Expected result: **47 failing records** (51 − runtime_loop_v2_b12 −
runtime_errors_v2_b13 − runtime_data_model_x5400 − onboarding_golden_x108),
zero timeouts, zero Batch-L regressions. L.0 closes when the output file
lands; L.1 (web runtime domain) opens on the re-baselined ledger.

#### 7.9.1 L0 run received & diff vs k7 (user-executed, 2026-09-24)

Output: `tests/results/HITL-3/Batch-L/testsuite-L0.json` — 1192 files
(same discovery as k7), 16591 executed (k7: 16630, −39 — unexplained, immaterial;
skip count stable at 17 both runs), **48 failed**, 0 timeouts, 0 errors, 99.7%.

Diff vs the k7 ledger (51 records incl. the fastlane config item):

- **Fixed (5):** `runtime_loop_v2_b12`, `runtime_errors_v2_b13`,
  `runtime_data_model_x5400`, `onboarding_golden_x108`, `test_fastlane_cli`
  (config item resolved by runner env `FASTLANE_SLA_SEC=8` — confirms L-R3:
  contention is configuration, not correctness).
- **New (2):** `tests/mvp/test_xm8_lockdown.py`,
  `tests/test_roundtrip_validation_g26.py`. Neither is Batch-L-work-surfaced
  code drift; dispositions below. Corrected actionable remainder: **46**
  k7-scope records + 1 residual case (g26, pending L-Q1).

#### 7.9.2 New record 1 — xm8 lockdown manifest (RESOLVED)

- Cause: the xm8 lockdown manifest (`tests/fixtures/mvp/lockdown_manifest.json`,
  405 pinned entries) pins sha256 of runtime surfaces; the Gap 5 relocation
  edits changed `chorais/execution/runtime_cache.py` and
  `chorais/runtime/determinism_contract.py`. Verified `runtime_loop_v2.py` is
  NOT manifest-pinned.
- Disposition per Batch K §17.7 (P2-B) precedent: re-pinned current sha256 for
  the two entries; format preserved (single-line compact JSON, `sort_keys`,
  `,`/`:` separators); `version: X.M.8`, `status: locked`, `locked_surfaces`
  untouched.
- Validation: `tests/mvp/test_xm8_lockdown.py` → **3 passed, 411 subtests**.
- Standing note: the xm8 manifest is a live tripwire — any further Batch-L
  edits to manifest-pinned files require re-pinning before suite runs.

#### 7.9.3 New record 2 — roundtrip g26 (identity fixed; residual pending L-Q1)

- Provenance: fixture `tests/fixtures/persona/test_inheritance.chord` was
  added in commit `5783ac6` ("test results") together with the k7 report — it
  post-dates the k7 run; L0 is its first full-suite appearance. Post-k7 commit
  `178a137` touched only `cognition/ui/cli.py` + ecosystem templates (no
  `chord/ir`). Not Batch-L-caused.
- **Part 1 (fixed, L-R9 modernization):** legacy persona config declared
  `identity: "support-agent"` (string); Batch K unified-persona lowering
  requires a map (`chord/ir/builder.py:303 _extract_map_block` → `ValueError:
  identity must be a map`). Modernized to the sibling-fixture map form:
  `identity { role "support-agent" }`. Verified: IR builds; the two legacy
  `persona > cognition/config` split declarations collate to a single unified
  persona on raising.
- **Part 2 (OPEN — ruling L-Q1 requested):**
  `test_roundtrip[...test_inheritance.chord]` → semantic mismatch:
  `Stages in IR1 but not IR2: {'escalate__1'}` / `Stages in IR2 but not IR1:
  {'escalate__2'}`.
  - Root cause — lowering/raising asymmetry for scena-level `extends`:
    stage keys are `{slug}__{source_order}` (`builder.py _canonical_stage_id`);
    the child's own stages get own-source indices (Start=0, Escalate=1) while
    the inherited `End` keeps the parent slot (1). The raiser
    (`raising.py:276–279`) emits **all merged stages — including inherited
    ones — inside the `extends` header**; re-parse assigns fresh sequential
    source_order (0,1,2) → `escalate__2` ≠ `escalate__1`.
  - Systematic, not fixture-specific: any `extends` scena that adds a stage
    while inheriting parent stages asymmetries on round-trip; `extends`
    scenas adding no stages round-trip clean. `test_inheritance.chord` is the
    only suite fixture exercising scena-level `extends` with inherited stages
    (`unified_persona_full.chord` is persona-level inheritance).
  - Fix locus: `chord/ir/raising.py` (emit only child-own stages for
    `extends` scenas, preserving the `extends` header — re-parse then
    recomputes inheritance and reproduces IR1 exactly) or `chord/ir/builder.py`
    (assign new-stage source_order = next merged slot). **Both are Batch K
    provenance surfaces, read-only for Batch L (L-R4/L-R7)** → ruling
    requested before any touch.
  - Adjacent evidence (same surface, not g26-exercised): the raiser drops
    assemblies entirely — raised output lacks `assembly BaseAssembly@1.0` /
    `ChildAssembly@1.0` (g26 compares scenas only, so this is latent).
  - **Ruling L-Q1 (user, 2026-09-24): Option (a) authorised** — Batch L
    retrofits `chord/ir/raising.py` (one-shot exception to the L-R4/L-R7
    read-only constraint on that file; `builder.py` and other Batch K
    provenance surfaces remain untouched).
- **Implementation (Option a):** `chord/ir/raising.py` stage emission now
  filters out stages the ScenaMerger marked as inherited
  (`origin.startswith("extends:")`; marking defined at
  `chord/lowering/scena_merge.py:107-112` vs `fragment:{idx}` for
  child-declared stages at `:194-198`). Inherited stages are re-derived by the
  merger on re-parse instead of being re-declared inside the child —
  re-declaring assigned fresh own-source source_order that could not
  reproduce the merged IR (stage ids embed source_order). No-op for ScenaIRs
  not produced by ScenaMerger (origin=None). Verified `test_inheritance.chord`
  is the only suite fixture exercising scena-level `extends`.
- Validation: g26 full file → **77 passed** (was 76+1); G-series raising
  consumers (`test_g2c_implicit_metadata`, `test_g2d_semantic_auditor`,
  `test_g3_parallel_aggregate`, `test_g4_with_blocks`,
  `test_g5_timeout_semantics`) → **70 passed**; no goldens pin raised
  `extends` output (repo grep); xm8 manifest unaffected (`raising.py` not
  manifest-pinned; `builder.py` untouched).
- Adjacent observation (same surface, deferred): the raiser does not emit
  `assembly` blocks at all — latent, not g26-exercised; noted for the
  chord/ir surface owner.
- Record 2 disposition: **RESOLVED**. Suite-level confirmation of both
  amendments (raising fix + xm8 re-pin) rides on the next user-run full suite.

#### 7.9.4 L.0 closure

- **L.0 CLOSED.** Criteria: re-baseline ledger produced (§7.9.1); replay
  contract hybrid mode implemented (§7.x, `runtime_loop_v2.py` + 3
  full-envelope tests); onboarding directory intent analysis complete with
  assets restored from archive (§7.x); `runtime_trace_schema.json`
  relocation resolved (§7.x); all rulings and evidence recorded in this log.
- Remaining actionable ledger: **46 k7-scope records** (L.1–L.6 scope).
- Protocol: fixture + `raising.py` amended since the L0 run → **request
  user re-run** of the full suite (output e.g.
  `tests/results/HITL-3/Batch-L/testsuite-L1.json`). Expected: **46 failing
  records**, zero timeouts, zero new records. That output is the L.1 (web
  runtime domain) opening baseline; L.1 scoping/analysis may proceed against
  the L0 ledger while the run is pending.

### 7.10 Phase L.1 — Web runtime domain (opening record)

#### 7.10.1 LQ1 baseline received & diff vs L0 (user-executed, 2026-09-24)

Output: `tests/results/HITL-3/Batch-L/testsuite-LQ1.json` — 1192 files
(same discovery as L0/k7), 16679 executed (L0: 16591, +88 — parametrization
drift introduced by the Batch-L amendments; immaterial), **45 failed**,
0 timeouts, 0 errors, 17 skipped (stable across k7/L0/LQ1), 99.7%.

Diff vs the L0 ledger (48 records):

- **Fixed (3):**
  - `tests/mvp/test_xm8_lockdown.py` — manifest re-pin (§7.9.2) confirmed
    suite-validated.
  - `tests/test_roundtrip_validation_g26.py` — identity modernization (§7.9.3
    part 1) + L-Q1 raising fix (§7.9.3 implementation) confirmed
    suite-validated. Both Batch-L amendments passed their first full-suite
    appearance; **zero regressions from either**.
  - `tests/unit/runtime/test_runtime_replay_engine_x8133` — documented k6
    multi-file contention flake (passes standalone) did not fire in LQ1.
    This explains 45 vs the 46 expected actionable records. **L.5
    confirmation rider stands**: its LQ1 absence is not a fix; do not chase.
- **New: 0.** Actionable remainder: **45 k7-scope records** (one per file,
  all multi-test), bucketing exactly to the charter phases below.

#### 7.10.2 LQ1 ledger bucketing (L.1–L.6)

| Phase | Files | Membership |
|---|---|---|
| L.1 web/live/mesh/security/plugins/presence | 23 | `golden/test_web_runtime_endpoints_x27`, `integration/test_web_embedded_x27`, `integration/test_web_standalone_x27`, `integration/test_mesh_chaos_dashboard_x35`, `integration/test_mesh_chaos_e2e_x35`, `test_hitl_2_presence_websockets`, 6× `unit/web/live/*` (events, rbac, polling, manager, websocket, dark_golden), `unit/test_web_app_x27`, 2× `unit/web/mesh/*` (endpoints_x31, live_ws_x33), 4× `unit/web/security/*` (deployment_tls, security_csrf, security_rate_limit, security_session), 4× plugin (`unit/web/plugins/test_plugin_metadata_endpoint_x27`, `unit/web/test_plugin_web_rbac_x27`, `test_plugin_web_yaml_schema_x27`, `test_plugin_web_metadata_endpoint_x27`) |
| L.2 distributed runtime | 10 | `test_distributed_chaos_x39`, 6× `unit/distributed/endpoints/*_x27` (base, provenance, rbac, governance, safety, execution), 2× `unit/distributed/schema/*_x27` (compatibility, versioning), `test_distributed_consistency_x29` |
| L.3 runtime-contract/fastlane | 4 | `test_fastlane_caches_x30`, `test_runtime_api_freeze_x141`, `test_drift_detection_framework_x28`, `test_stress_test_alignment_pass_3_x1023` |
| L.4 CLI/MVP/goldens | 4 | `test_cli_golden_x104`, `test_x10n2_migration_integration`, `test_golden_ingestion`, `test_golden_runtime` |
| L.5 governance/audit/provider | 3 (+x8133 rider) | `test_bootstrap_governance_x881`, `test_cross_engine_audit_x2021`, `test_provider_systems_x286` |
| L.6 inline grammar | 1 | `tests/unit/test_ast.py` |

#### 7.10.3 L.1 mandate & shared-cause family map

L.1 charter scope (23 files above). `--tb=line` sweeps of all 23 files group
the failures into shared-cause families:

| Fam | Signature (count) | Production surface (verified) |
|---|---|---|
| **A. Session** (~33) | `create_session() unexpected 'user_id'` (15), `Session.__init__() unexpected 'user_email'` (12), `generate_fingerprint` missing (6), `assert SessionInfo is None` @ security_session_x27:158 | Two SessionManagers exist: `chorais/web/security/session.py` = STUB (`create_session()` no args, bare `SessionInfo`, `get_session_manager`/`reset_session_manager`); REAL = `chorais/web/session/manager.py` (module fn `compute_session_fingerprint(ip, ua)`, frozen `SessionContext`, `SessionManager.create_session(user_id, ip_address, user_agent, timeout_minutes=None)`, `validate_session→(bool, err_msg)`, refresh/revoke/cleanup). Tests import the STUB. `user_email` has **zero** matches in `chorais/chorais` — stale test-side kwarg; stub importers to be checked before disposition. |
| **B. Auth 401** (16) | `assert 401 == 200` (endpoints golden, web_app, web_standalone:116,152) | auth wiring — diagnose test-side auth setup vs production enforcement before editing |
| **C. CSRF** (14) | `CSRFTokenManager has no 'issue_token'` | renamed token API — current API to be located |
| **D. TLS** (18) | `TLSConfig unexpected 'enabled'/'min_version'/'cert_path'` (9), `validate_certificate() unexpected 'key_path'` (4), no `ciphers` (3) | TLSConfig surface drift |
| **E. Live events** (11) | `ArtifactsEvent unexpected 'artifacts'` (4) / missing 3 positionals (5), `BackgroundJobsEvent unexpected 'jobs'` (2) | `chorais/web/live/events.py` — ArtifactsEvent now fields `id, name, created_at, size, action, timestamp` |
| **F. Plugin UI** (9) | `PluginUIService has no 'plugins_cache'` @ plugin_ui_service.py:42 (5), `routes.runtime has no 'get_plugin_ui_service'` (3), `404 == 200` (5), rbac `3 == 4` @ test_plugin_web_rbac:124 | plugin family drift |
| **G. Envelope** (3) | `SecurityEnvelopeRequest unexpected 'roles'` | real field is **`caller_roles`** (`web/security/envelope.py`) — textbook L-R9 |
| **H. Integration boot** | mesh dashboard `'critical' == 'warning'` + `ChaosTestStats unexpected 'active_scenarios'`; mesh e2e `ChaosScenario has no 'affected_nodes'`; web_embedded `ConnectionRefused` ports 18080-18083 + JSONDecodeError; presence `assert False` @ :193 + `SystemExit: 0` | server-boot/argparse issues likely test-side; read test setup first |
| **Misc** (~25) | `assert False` (15), JSON-not-str (3), `KeyError 'total_clients'` (2), `'str' has no 'get'` (2) | file→family mapping incomplete from truncated sweep output; resolves during per-file work |

Execution order (cheapest/most-certain first): G → E → C → D → A → F → B →
H, with per-family targeted pytest validation and a full 23-file sweep to
close L.1. Standing rules: L-R9 (modernize to real counterparts,
equivalent-or-stronger), §2 (full suite user-run), pause-and-raise on
contradictions.

#### 7.10.4 L.1 implementation record (2026-09-24)

**Status (updated 2026-09-24): SUPERSEDED — L.1 CLOSED 23/23 files, full
family sweep 760 passed / 0 failed (see §7.10.6). Historical record at the
time of the 18-file milestone: sweep 552 passed / 0 failed (targeted pytest,
`--tb=line`, 2026-09-24); 5 files held pending rulings (§7.10.5).**

| File | Result | Fix summary |
|---|---|---|
| `unit/web/mesh/test_mesh_live_ws_x33` | 13 ✓ | Fam G: `SecurityEnvelopeRequest(roles=)` → `caller_roles=`; retired `permissions=` kwarg dropped |
| `unit/web/live/test_live_events_x27` | 20 ✓ | Fam E: rewritten to real event schemas (`web/live/events.py`); `deserialize_event` returns **dict**; PluginEvent type `'plugin'` |
| `unit/test_web_app_x27` | 17 ✓ | Fam B: real-app authed fixtures (bcrypt seed → `/auth/login`); root serves SPA (`text/html`) |
| `golden/test_web_runtime_endpoints_x27` | 11 ✓ | Fam B: runtime endpoints switched to `auth_client` |
| `integration/test_web_standalone_x27` | 5 ✓ | yaml `admin_password_file` seeding (verified honored by `run_unified_web` → `WebConfig.load_from_file`); login + explicit `cookies={"session_id": sid}`; root → SPA |
| `unit/web/security/test_deployment_tls_x27` | 25 ✓ | Fam D: `ciphers`→`cipher_suites`, kwarg-ctor → attribute fields, boolean validator contract, HSTS via `SecurityHeadersMiddleware` |
| `unit/web/security/test_security_csrf_x27` | 20 ✓ | Fam C: remapped to `web/auth/csrf.py` (`CSRFToken.generate/validate`, `CSRFProtection.*`); exact-error-string rejection asserts strengthened |
| `unit/web/security/test_security_rate_limit_x27` | 17 ✓ | `get_rate_limit_error(reset_after=)` signature; token-bucket refill-on-consume semantics |
| `unit/web/security/test_security_session_x27` | 22 ✓ | Fam A: retargeted STUB → REAL `web/session/manager.py` (`compute_session_fingerprint`, `validate_session→(bool, err)`, refresh/revoke; forced-expiry replaces sleeps) |
| 4× plugin files | 133 ✓ | Fam F: `__new__`/`_plugins` injection → real ctor + `plugins_cache`; endpoint tests on real app w/ auth; wrong patch targets fixed (`routes.runtime` has no `get_plugin_ui_service` — function-local import); bare-app mount prefix `/api` → `/api/runtime` (the old `404==200` symptom) |
| `unit/web/mesh/test_mesh_endpoints_x31` | 16 ✓ | `nodes` is a list: `len(nodes) == 3` / `== []` |
| `integration/test_mesh_chaos_dashboard_x35` + `_e2e_x35` | 31 ✓ | Fam H: `ChaosTestStats` real fields (`total_events`, `failed_scenarios`, `subsystem_failures`); dashboard severity band documented >25% (both sides asserted); affected nodes via `result.events` |
| `integration/test_web_embedded_x27` | 4 ✓ | Fam H: boot via real entry `run_embedded(config_path)` — `-m chorais.web.embedded` never had a `__main__` (ConnectionRefused root cause); auth + SPA adaptations as standalone |
| `test_hitl_2_presence_websockets` | 19 ✓ | argparse `parse_args` without `--help` (old tests triggered documented `SystemExit: 0` uncaught); WS handler real surface (`broadcast_presence_event`) |

**Production changes (L.1, justified, verified not xm8-pinned):**

1. `chorais/web/routes/runtime.py::get_plugins` — `Depends(get_session)`
   turned `session_id` into a required **query param** (422); replaced with
   `request.state.session` lookup (middleware-attached); `session.user_roles`
   → `session.roles` (field never existed on the dataclass).
2. `chorais/web/plugin_metadata.py` — non-dict `'ui'`/`'live'` values crashed
   with `AttributeError` (only `KeyError`/`TypeError` were caught); explicit
   `isinstance(..., dict)` guards now raise `PluginMetadataError` (which the
   yaml-schema tests expected all along).
3. `chorais/web/security/rate_limit.py::reset_rate_limiter` — cleared a
   nonexistent `buckets` attribute and left the stale singleton (so
   `get_rate_limiter(custom_config)` silently ignored the new config); now
   nulls the singleton.

**CIET-2.9.24 hollow-stub finding (root cause of families C/D/A):**
`conversation_history/CIET-2.9…/CIET-2.9.24-collection-error-remediation.md`
confirms `web/security/csrf.py`, `web/security/session.py`,
`chorais/deployment/tls.py` were created **only** to fix collection errors.
Residual hazards recorded, NOT fixed (outside test modernization; raised to
user):

- `web/security/csrf.py` — `generate_csrf_token()` returns the constant
  `"token"`; validators return `True` unconditionally (silent zero-CSRF for
  any importer). Recommend deletion or a re-export shim of `web/auth/csrf.py`.
- `chorais/deployment/tls.py` — constant-`True` validators (no weak-version,
  expiry, or cert/key checks); `deployment/__init__.py` shadows the real
  `TLSConfig` with an empty class.
- `web/security/session.py` — hollow stub; tests now retargeted to the real
  `web/session/manager.py`; the stub has **zero remaining importers**
  (retirement recommended).
- `web/csrf/protector.py` (`CSRFProtector`) appears unused by the auth
  middleware/endpoints, which use the stateless `auth/csrf.py` — unification
  ambiguity noted.

**Transport quirk (standing note for all future web tests):** httpx
`TestClient` over `http://testserver` carries the Secure-flagged `session_id`
cookie only on the first request; use `TestClient(app,
base_url="https://testserver")` (or explicit cookies over real http).

**Held files (5) pending rulings:** `test_live_rbac_x27` (→ L-Q2),
`test_live_polling_x27` + `test_live_manager_x27` (→ L-Q3),
`test_live_websocket_x27` + `test_live_dark_golden_x27` (→ L-Q4).

#### 7.10.5 USER RULINGS — RULED (user, 2026-09-24; was PENDING, pause-and-raise §2)

**L-Q2 — Web RBAC permission matrix.** Tests (`test_live_rbac_x27`, websocket
RBAC tests) expect `governance.read`/`routing.read` to exist and viewer to
LACK `background.read`/`plugins.read`. Production `web/auth/rbac.py`: no role
has `governance.read`/`routing.read`; viewer HAS `background.read` +
`plugins.read`. Additionally `web/live/websocket.py::_check_permission` maps
`determinism`/`replay` → `governance.read` and `routing` → `routing.read`, so
those live channels are unreachable for **all** roles (internal production
inconsistency). Options: (a) modernize tests to the production matrix and fix
`_check_permission`'s mapping to existing permissions; (b) add
`governance.read`/`routing.read` to the matrix (admin at minimum) and keep the
tests' intent. Ruling required.

**L-Q3 — LiveFeedManager semantics (also gates `test_live_polling_x27`).**
Tests (`test_live_manager_x27`, `test_live_polling_x27`) assume client-keyed
subscriptions, a `total_clients` stat, and last-broadcast retention via
`get_latest_event`. Production: channel-keyed (`subscriptions: channel →
set(client_ids)`), stats keys `connected_clients`/`channels`/`subscriptions`,
and `broadcast_event` **drains** the queue on success so `get_latest_event`
returns `None` after a broadcast (verified: polling test asserts
`get_latest_event` non-None immediately after a broadcast and gets None).
`PollingHandler` sits on top, so polling is likely broken in production, and
the singleton manager leaks state across tests (order-dependent failures).
Test modernization vs production bug fix: Ruling required.

**L-Q4 — websocket Session construction + `websocket.py:104`.**
`web/live/websocket.py:104` reads `session.user_roles` — field does not exist
(real field: `roles`) → same production-bug class as `runtime.py:231`
(already fixed). Test-side: `test_live_websocket_x27` fixture and
`test_live_dark_golden_x27` construct `Session(user_email=, user_roles=)` —
stale kwargs for the real dataclass (`session_id, user_id, email, roles,
csrf_token, created_at, last_activity, expires_at`). Proposed: one-word prod
fix (`user_roles` → `roles`) + test-side fixture modernization, applied
together. Not xm8-pinned. Confirmation requested.

**Rulings as issued (binding):**

- **L-Q2 → Option (b).** "Add `governance.read` and `routing.read` to the RBAC
  permission matrix (admin at minimum; viewer only where appropriate), keep
  the tests' intent: governance/routing channels should be gated by those
  permissions, and fix `_check_permission` to map
  determinism/replay→`governance.read` and routing→`routing.read` in a way
  that actually works with the updated matrix. This preserves the governance
  model, fixes a real bug, and keeps tests aligned with meaningful
  semantics."
- **L-Q3.** "Fix production to retain a last-event snapshot per channel. Keep
  the queue for broadcast semantics. Add a per-channel `last_event` snapshot
  that `get_latest_event` returns. Modernize tests to assert the corrected
  semantics: broadcast delivers, latest returns the last event, stats reflect
  real channel usage."
- **L-Q4.** "Accept the one-word prod fix + modernize fixtures. Change
  `user_roles` → `roles` in `web/live/websocket.py`. Update test fixtures to
  match the real `Session(session_id, user_id, email, roles, …)` shape.
  Treat this as a single atomic change: production + tests together."

#### 7.10.6 L.1 closure record — rulings implemented (agent, 2026-09-24)

**Status: L.1 CLOSED — 23/23 files. Full 23-file family sweep
(`--tb=line`, targeted pytest, 2026-09-24): 760 passed / 0 failed.**

| File (previously held) | Result | Implementation |
|---|---|---|
| `unit/web/live/test_live_rbac_x27` | 34 ✓ | L-Q2: matrix + assertion modernization (below) |
| `unit/web/live/test_live_websocket_x27` | 22 ✓ | L-Q4 + L-Q2 assertions (below) |
| `unit/web/live/test_live_dark_golden_x27` | 23 ✓ | L-Q4 fixtures + L-Q3 semantics (below) |
| `unit/web/live/test_live_manager_x27` | 20 ✓ | L-Q3 test modernization (below) |
| `unit/web/live/test_live_polling_x27` | 17 ✓ | L-Q3 retention (below) |

**Production changes (ruling-mandated, verified not xm8-pinned):**

1. `chorais/web/auth/rbac.py` (L-Q2) — `governance.read` and `routing.read`
   added to **admin only**; `plugins.read` and `background.read` removed from
   **viewer** (now `{runtime.read}` — the tests' documented intent). Operator
   unchanged. `_check_permission`'s existing mapping
   (determinism/replay→`governance.read`, routing→`routing.read`) now
   resolves against the matrix. Verified empirically: string-key lookups on
   the `Role` str-Enum matrix work in this runtime (`hash('admin') ==
   hash(Role.ADMIN)` is True), so no role-normalization change was needed.
   Impact note: viewer loses HTTP access to plugin/background endpoints that
   gate on those permissions; plugin endpoint tests run as admin
   (`auth_client`) and `test_plugin_web_rbac_x27` checks service-level role
   lists — both unaffected (sweep green).
2. `chorais/web/live/manager.py` (L-Q3) — added `last_events:
   Dict[str, LiveEvent]` per-channel snapshot, updated on **every**
   `broadcast_event` call (throttled or not, inside the lock);
   `get_latest_event` returns the snapshot (`None` for never-broadcast
   channels — plain dict, no defaultdict). Queue/coalescing/throttle
   broadcast semantics unchanged. `PollingHandler` (`polling.py`) consumes it
   unmodified — polling retention now real.
3. `chorais/web/live/websocket.py:104` (L-Q4) — `session.user_roles` →
   `session.roles` (field never existed on `Session`).

**Test modernization details (L-R9: equivalent-or-stronger):**

- `test_live_rbac_x27` — `test_permissions_are_strings` asserted
  `isinstance(perms, list)`; production uses sets — modernized to accept any
  string-collection `(list, set, tuple)` (assertion on members unchanged).
- `test_live_websocket_x27` — Session fixture → real dataclass shape;
  `session.user_roles = []` → `session.roles = []`; the three
  `admin_commands` assertions (unknown channel, meaningless for any role)
  modernized to real channels per intent: viewer denied `replay` (governance
  gate), admin granted `routing`; `test_heartbeat_sends_ping` patched
  `HEARTBEAT_INTERVAL` to 0.01 (a 30 s interval can never fire inside a
  0.1 s window — test was unrunnable as written);
  `test_register_client_on_connect` modernized to observe registration
  mid-connection via a blocking `receive_text` + clean disconnect (old
  assertion checked state *after* `handle_connection` returned, contradicting
  the production `finally` cleanup — test had never executed due to the
  fixture TypeError).
- `test_live_dark_golden_x27` — Session fixture modernized;
  `test_zero_throttle_interval` registers a subscriber (callbacks fire only
  for channels with subscribers — the real delivery contract) and drops the
  no-op instance-attr `manager.THROTTLE_INTERVAL = 0` (prod uses the module
  constant); `test_deserialize_unknown_type` now exercises the real
  `deserialize_event(data: str)` contract (JSON string in, dict out);
  `test_subscriber_cleanup_completeness` stats key → `connected_clients`;
  `ArtifactsEvent(id, name, created_at, size, action, timestamp)` real
  signature.
- `test_live_manager_x27` — client-management asserts moved to
  `manager.clients` (registration is not subscription); subscription asserts
  to channel-keyed `subscriptions[channel]`; `test_broadcast_calls_callback`
  registers a subscriber first (callbacks fire only for subscribed channels);
  stats asserts to real keys (`connected_clients`, `channels`,
  `subscriptions[channel]`).
- `test_live_polling_x27` — handler fixture now resets the **feed manager**
  singleton too (`reset_manager()`), killing the order-dependent leaked-state
  failures (e.g. `has_event True` on a fresh channel); `ArtifactsEvent`
  constructions modernized to the real 6-field schema.

**Validation:** 5 held files targeted run — 116 passed / 0 failed
(2.32 s); then full 23-file L.1 family sweep — **760 passed / 0 failed**
(55.86 s). Production `get_latest_event` consumer audit: only
`polling.py` (verified). No remaining `total_clients` references in tests.
DeprecationWarnings (`events.py:159` utcnow) are known noise — left alone.

**Next:** full-suite re-run is user-executed (§2) → `testsuite-L2.json` as
the L.2 baseline. L.2 = distributed runtime (10 files, §7.10.2).

---

### 7.11 Phase L.2 Baseline Intake & Unledgered Resolution (L-Q5)

**L2 baseline (user-executed, `tests/results/HITL-3/Batch-L/testsuite-L2.json`):**
1192 discovered / 17,033 executed / 17,009 passed / **24 failing file entries** /
0 timeouts / 17 skipped / 99.9% (192.17 s). The runner counts file-level entries;
intake mapping resolves the individual failing tests per file:

| Bucket | Files | Individual failures |
|---|---|---|
| L.2 distributed runtime | 10 | 42 |
| L.3 runtime-contract/fastlane | 4 | 18 |
| L.4 CLI/MVP/goldens | 4 | 16 |
| L.5 governance/audit/provider | 3 | 26 |
| L.5 rider (parked) | 1 | 1 — `test_runtime_replay_engine_x8133`, known k6
contention flake, parked per prior direction |
| L.6 inline grammar (`tests/unit/test_ast.py`) | 1 | 1 |
| Unledgered → resolved (below) | 1 | 1 — `test_hitl_3_batch_i_runtime_cli.py` |

(24 file entries = 23 bucket files + the x8133 rider file.)

**Unledgered investigation → L-Q5 (user-authorized ruling, atomic fix):**

- File: `tests/test_hitl_3_batch_i_runtime_cli.py::test_pipeline_output_deterministic`
  (L284–287) — two `build_runtime_cli_output(..., timestamp="t0")` calls compared
  via canonical JSON. Absent from L0/LQ1 failures; passes standalone → timing
  flake, not a regression from L.1 work.
- Root cause — **production determinism bug**: `build_replay_contract`
  (`chorais/cli/runtime_cli.py` L644) ignored the pipeline `timestamp` the rest
  of the pipeline honors. Chain builders stamped `_now_ts()` (second-precision
  wall-clock, L518–519); `_build_audit_record` stamped `datetime.now()` (L638).
  `_to_utc_iso` (`chorais/runtime/replay_contract.py` L558) serializes datetimes
  at `timespec="seconds"`, and `hash_replay_context` / `hash_provenance_bundle` /
  `hash_replay_result` serialize the full structures — so all three contract
  hashes embedded wall-clock. Back-to-back calls matched only within the same
  wall-clock second: L0/LQ1/standalone runs were lucky; L2 straddled a boundary.
  `test_replay_contract_hashes_deterministic` (L235–240) carried the same latent
  flake class (called `build_replay_contract` twice with no timestamp).
- Precedent applied: `chorais/runtime/replay_harness.py` `_reconstruct_identity`
  already uses fixed `datetime(2026, 1, 1, tzinfo=timezone.utc)` for deterministic
  reconstruction; `admissibility.py` carries the Batch J.0-REMEDIATION note that
  execution determinism must not depend on wall-clock.

**L-Q5 implementation:**

1. `chorais/chorais/cli/runtime_cli.py` — `build_replay_contract` gains
   `timestamp: str | None = None`, threaded into `_build_identity_chain`,
   `_build_governance_chain`, `_build_provider_chain` (via new `_chain_ts`
   helper: supplied timestamp embedded as opaque string
   `CanonicalTimestamp(iso8601_utc=timestamp)`, hydration-layer convention;
   `None` → `_now_ts()` unchanged), `_build_replay_context`, and
   `_build_audit_record` (`timestamp_started` = `_DETERMINISTIC_REPLAY_STARTED`
   = harness constant `datetime(2026, 1, 1, tzinfo=timezone.utc)` when supplied;
   wall-clock when `None`). `build_runtime_cli_output` passes
   `timestamp=timestamp` through. **Zero behavior change for `None` callers.**
2. Call-site audit: production caller = `build_runtime_cli_output` only; test
   callers = batch-I file only; no goldens pin this output. xm8 pin check:
   `runtime_cli` absent from `test_xm8_lockdown.py` + lockdown manifest
   (unpinned); post-edit xm8 lockdown re-run: 3 passed / 411 subtests.
3. Test modernization (L-R9, equivalent-or-stronger):
   `test_replay_contract_hashes_deterministic` now passes `timestamp="t0"` to
   both calls (stronger; latent flake removed). `test_pipeline_output_deterministic`
   unchanged — now structurally deterministic. No weakening, no digest shortcuts.

**Validation:**

- Full file: **26 passed / 0 failed** (0.43 s).
- 5× stability loop on both determinism tests: **10/10 passed**.
- Boundary-straddle probe (throwaway script, deleted after run): two
  `build_runtime_cli_output` calls with `timestamp="t0"` separated by a forced
  1.5 s gap → identical canonical JSON (`PROBE_RESULT: DETERMINISTIC`) — proves
  the second-boundary flake class is structurally eliminated, not timing luck.
- `py_compile` on edited production file: OK.

**Status:** unledgered failure resolved under L-Q5; the file counts toward L.4
(CLI/MVP/goldens) closure evidence. Phase L.2 intake (distributed runtime,
10 files / 42 failures) begins next.

---

### 7.12 Phase L.2 — Distributed Runtime (execution record)

**Mandate:** distributed-runtime bucket, 10 files / 42 failures (§7.11);
validated via targeted runs over `tests/unit/distributed/endpoints/`,
`tests/unit/distributed/schema/`, `tests/test_distributed_chaos_x39.py`,
`tests/unit/test_distributed_consistency_x29.py`.

#### 7.12.1 Evidence gathering & L-Q6 ruling (user-approved, 2026-09-24)

Evidence gathering isolated production causes A–J across the bucket; the
consolidated L-Q6 ruling package was presented and approved as proposed:
production fixes **A/B/C/F/G** plus classification **I‑1 Option (b)**
(semver-aware consistency checker). Implementation (all `py_compile` OK):

| Fix | File | Change |
|---|---|---|
| A | `chorais/distributed/endpoints/base.py` | `DistributedError(Exception)` — frozen dataclass + Exception inheritance retained (`to_dict`/`to_json`/`integrity_hash` unchanged); `raise`/`catch` semantics aligned. Pure correctness fix: the RBAC test suite's `pytest.raises(DistributedError)` cluster now functions. |
| B | `chorais/distributed/endpoints/audit.py` | `log_distributed_response` made envelope-shape defensive: `getattr(envelope, "errors", None)` (non-list → `[]`), `len(errors)`, `getattr` for `request_id`/`execution_time_ms`/`provenance_id`/`routing_plan_id` — works for dataclass and pydantic envelopes; no new safety modules fabricated. |
| C | `chorais/distributed/endpoints/governance.py` | `list_policies` error paths (RBAC_DENIED / GOVERNANCE_ERROR / INTERNAL_ERROR): `str(len(policies))` + `approved=False` to satisfy the declared response schema without semantic change. |
| F | `chorais/distributed/schema/versioning.py` + `base.py` | `component_a` NameError → `self.component_a`; `SchemaVersion` gains rich comparisons (`__lt__`/`__le__`/`__gt__`/`__ge__`) on `(major, minor, patch)` — explicit semver-aligned ordering/equality. |
| G | `chorais/runtime/chaos/governance_denial.py` | `cascade_denials` kwarg wired through `create_rbac_denial` into `DenialPolicy`; `check_operation_allowed` performs node-scoped cascade check first (sorted node denial map, skips non-cascade denials), then rate-gated deny-any-op with violation reason "Cascading governance denial…"; `denial_rate_percent=100` behavior remains deterministic. Matches the existing field, sibling builders, and trust-collapse semantics. |
| I‑1 | `chorais/runtime/distributed_consistency.py` | `SchemaConsistencyChecker` semver-aware: differing majors → `is_consistent=False` / ERROR / "Schema major version divergence: majors=[…]" / requires_governance; same-major skew → WARN; non-parseable versions → count fallback; single version → INFO; 3+ same-major → ERROR (unchanged). Preserves unit expectations (1.0.0 vs 1.0.1 WARN; 1.0.0/2.0.0/3.0.0 ERROR; all-same INFO). |

Test modernizations (L-R9, equivalent-or-stronger): `provenance_x27` (6
relative → full `/api/distributed/provenance/…` URLs), `safety_x27`
(`/posture` → full path), `base_x27` (explicit `timestamp_utc=` on the 2
determinism tests), `consistency_x29` (variance data `{0.95, 0.75, 0.90}`;
frozen `check_all` asserts `results_after == coordinator.frozen_state` +
keys), `compatibility_x27` (both directional matrix entries registered).

**Targeted validation (post-L-Q6):** 8 failed / 295 passed across the four
targeted paths — down from ~105 failures. Resolved: provenance replay/event
URLs, safety posture URL, base hashes, all consistency + compatibility +
versioning tests, governance `list_policies`, chaos RBAC-cascade +
trust-collapse.

#### 7.12.2 Residual 8 — diagnosis and resolution

| # | Tests | Root cause (reproduced, not inferred) | Resolution |
|---|---|---|---|
| 1–3 | `execution_x27` success / degraded / missing-field | RC‑1: handler builds envelope roles from `get_user_roles_from_request()` (auth stub → always `["viewer"]`), ignoring body-declared `caller_roles` → `check_routing_rbac` denies operator ops → `RBAC_DENIED` → `status="failed"`. RC‑2: endpoint passes the wire envelope to `plan_for_execution(PlanningRequest)` and reads nonexistent `plan_id`; with `get_distributed_planner()` (graph-less) → `plan=None` → `scheduler.schedule(None)` crashes on `plan.route_id`. RC‑3: `ExecutionRequest` defaulted `execution_plan` (and everything else) → missing-plan request returned 200. | L-Q7 E2/E3/E4 (below) |
| 4–5 | `provenance_x27` get_chain / get_multiple | `provenance.py` initialized `chain_id = None`; tests assert echo of the path param (replay endpoint already echoes — established convention). | Pre-approved fix: `chain_id = provenance_id` |
| 6–7 | `rbac_x27` safety/provenance no-roles | `check_safety_rbac`/`check_provenance_rbac` computed `max(…, default=0)` → empty roles = viewer level → `0 < 0` never raises. | L-Q7 E1 (below) |
| 8 | `chaos_x39` denial_resolution_restores | Module-level denial-simulator singleton leaked cascading denials across test classes (`setup_method` fetched without reset; only the partition class reset). | Pre-approved fix: `reset_denial_simulator()` in `setup_method` of `TestDistributedGovernanceDenialScenarios` and `TestDistributedChaosPropagation` (+ `reset_partition_simulator()` for symmetry) |

Post-ready-fix validation: chaos + provenance files **29 passed / 0 failed**;
`test_multiple_denials_stack` now passes for the right reason (leak removed).

#### 7.12.3 L-Q7 ruling (user-approved, 2026-09-24) — E1–E4 implemented, E5 deferred

- **E1** `chorais/distributed/endpoints/rbac.py` — `default=0` → `default=-1`
  in all five `check_*_rbac` functions: empty `caller_roles` = anonymous =
  below viewer = denied. `require_role` untouched (auth stub always returns
  `"viewer"`). Scope verified: exactly 3 no-roles tests exist (routing already
  denied; safety/provenance now raise); no test asserts empty-roles-allowed.
- **E2** `chorais/distributed/endpoints/execution.py` —
  `caller_roles = exec_request.caller_roles or get_user_roles_from_request(request)`:
  body-declared roles authoritative, auth stub fallback when absent. Scoped to
  this endpoint only; batch endpoint retains the stub (same-pattern follow-up
  noted, out of ruling scope).
- **E3** `execution.py` routing block — constructs
  `PlanningRequest(request_id, request_type="execution", user_id, user_role)`
  (correct planner contract); reads `plan_result.plan` (`route_id`) instead of
  the nonexistent `plan_id`; schedules only when
  `plan_result.success and plan_result.plan is not None`; otherwise returns
  graceful success `{"status": "executed_without_routing"}` mirroring the
  existing `ROUTING_AVAILABLE=False` branch (planner present but graph-less ≈
  no routing). Previously the planner's `AttributeError` was swallowed and the
  scheduler crashed on `None`.
- **E4** `chorais/distributed/endpoints/contracts.py` — `execution_plan`
  becomes required (default removed) → missing plan → 422. Verified safe: no
  runtime code constructs `ExecutionRequest`; the `web/api/routing_endpoints.py`
  `ExecutionRequest` is an unrelated model; every other execution test sends a
  plan.
- **E5 DEFERRED** — `execution.py` calls
  `validator.validate(…, version=…)` but the parameter is `version_str` →
  `TypeError` swallowed by `except Exception: pass`, so the endpoint's
  schema-validation hook is a dead path today. Fixing the kwarg naively would
  validate unregistered type `"execution_plan"` → `unregistered_version` →
  `SCHEMA_INVALID`, breaking currently-green tests. **Recorded as a known dead
  path for ECOS follow-up; no change this batch.**

#### 7.12.4 L.2 validation & closure

- `py_compile` on all edited production files: OK.
- Targeted run (endpoints + schema dirs, chaos, consistency): **303 passed /
  0 failed** (0.60 s). All 42 bucket failures resolved at file-entry level:
  execution ×3, rbac ×2, provenance ×2, chaos ×1, plus the L-Q6 family.
- xm8 lockdown: **3 passed / 411 subtests**; no L.2 target is pinned in the
  lockdown manifest (verified).
- Deferred-to-ECOS ledger: E5 schema kwarg dead path; batch-endpoint
  viewer-stub RBAC pattern (E2 was scoped to the single-execute endpoint per
  ruling).

**Status:** Phase L.2 implementation complete, targeted validation green,
xm8 lockdown green. Pending full-suite confirmation: **`testsuite-L3.json`
requested (user-run, §2 protocol)**.

#### 7.12.5 L.2 closure — L3 full-suite confirmation (user-executed, 2026-09-24)

`tests/results/HITL-3/Batch-L/testsuite-L3.json`: 1192 discovered /
17,252 executed / 17,240 passed / **12 failing file entries** / 0 timeouts /
17 skipped / 99.9% (131.10 s).

- **All 10 L.2 bucket file entries green** (endpoints, schema, chaos,
  consistency families) — L.2 production changes confirmed regression-free in
  the full suite.
- Unledgered batch-I CLI file (`test_hitl_3_batch_i_runtime_cli.py`): green.
- **x8133 rider (`test_runtime_replay_engine_x8133`): PASSED this run** (known
  contention flake did not fire); remains parked per standing direction.
- The 12 failing file entries map exactly onto the later-phase ledger with
  unchanged individual-failure counts: L.3 = 4 files / 18, L.4 = 4 files / 16,
  L.5 = 3 files / 26, L.6 = 1 file / 1 → 61 individual failures total. No new
  failures introduced by L.0–L.2 work.

**Phase L.2 CLOSED.**

---

### 7.13 Phase L.3 — Runtime-Contract/Fastlane (opening record)

**Mandate:** 4 files / 18 individual failures (L3-confirmed):

| File | Failures | Initial signal (L3 STDOUT) |
|---|---|---|
| `tests/unit/runtime/fastlane/test_fastlane_caches_x30.py` | 3 | TBD (targeted run) |
| `tests/unit/test_runtime_api_freeze_x141.py` | 1 | `1 failed, 10 passed` — freeze-contract drift |
| `tests/unit/test_drift_detection_framework_x28.py` | 4 | `DriftSeverity.ERROR` expectation mismatch: `<DriftSeverity.ERROR: 'error'> = DriftDetectionResult(…)` |
| `tests/unit/test_stress_test_alignment_pass_3_x1023.py` | 10 | TBD (targeted run) |

Out of scope (L-R4/ECOS-B): cluster grammar surfaces. In-scope production
surfaces for L.3: fastlane cache layer, runtime API freeze contract,
drift-detection framework, stress-test alignment harness.

#### 7.13.1 L-Q8 ruling package (PROPOSED — awaiting direction)

**Fastlane (pre-approved L-R9, implemented without ruling):**
- `test_put_certificate_chain` → real method `put_chain_snapshot`
  (`certification.py` L139; identical params) — method-name drift only.
- Plugin-manifest tests re-keyed to `get_plugin_manifest("plugin_1")` — cache
  is keyed by `plugin_name`, not `manifest_hash` (`plugin_metadata.py` L64/L114).
- Targeted run: **18/18 passed** (4.60 s). 3 of 18 L.3 failures resolved.

**Proposed rulings (production changes require direction):**

**(a) Drift — version-skew severity + affected_nodes**
(`SchemaVersionDriftDetector.detect`, L371): current logic
`severity = CRITICAL if len(versions_found) > 2 else ERROR` gives ERROR for
2-node same-major skew (1.0.0/1.0.1); `test_version_skew_two_nodes` expects
WARNING and `affected_nodes == 1` (only the deviating node). Proposal:
version-aware ladder — differing majors present → ERROR (2) / CRITICAL (3+);
same-major skew only → WARNING (2) / CRITICAL (3+); `affected_nodes` = nodes
whose observed value deviates from `expected_value` (fallback: all observed
nodes when expected is None). 3-node CRITICAL + requires_governance path
preserved. Analogous to I-1 semver ruling; NOT an I-1 regression (separate
component, inline logic, pre-existing failure).

**(b) Drift — canonical_hash volatile-field exclusion**
(`DriftObservation` / `DriftContext` / `DistributedDriftConsensus`):
canonical_hash hashes `to_dict()` including uuid4 ids + wall-clock timestamps,
so two fresh identical instances hash differently. Tests construct two fresh
identical instances and assert equal hashes (no pinned digests). Proposal:
hash a deterministic projection excluding volatile fields (`*_id`, wall-clock
`timestamp`); `to_dict` unchanged (ids retained — `test_consensus_to_dict`
asserts them). Precedent: `DriftDetectionResult.canonical_hash` already uses
`to_dict(include_provenance=False)`.

**(c) Runtime API freeze — ratify snapshot (GOVERNANCE call):**
- Mechanical (test-side): `_parse_cli_schema` L43 selects the first action
  with `choices` → now grabs `--envelope-version` (list) instead of the
  `_SubParsersAction` (dict) → fix to `isinstance(action, argparse._SubParsersAction)`.
- Drift (needs ruling): frozen snapshot `chorais/runtime/cli_lsp_schema_snapshot.json`
  vs live CLI — **additions only, no removals**: 2 new commands (`abyss`,
  `presence`) and new flags (debug: `--drift --envelope --hydration --replay
  --trace-output --validation`; determinism/distributed/lineage/profile/replay:
  `--envelope-file --reference-envelope-file`; run: `--envelope-in
  --envelope-out --mode --replay-golden-validate --trace-output`). All 18
  frozen commands retained.
- Proposed: regenerate the snapshot as the new ratified baseline (recorded in
  the log). LSP snapshot + manifest tests already pass; blast radius is the
  freeze test only. Mechanical fix alone will NOT make the test pass — the
  snapshot content also drifted.

**(d) Stress zero-drift modernization (test-side — option required):**
- Failing tests hash creator payloads containing run-derived fields
  (`run_id`, `persona_id`, `logical_timestamp`, `resolution_time_logical`,
  ingress/egress `timestamp`) and assert one hash across 10 runs — impossible
  as written. Passing siblings hash sorted sets of per-run hashes or
  run-invariant fields.
- Option (a) — `strip_run_labels(payload)` test helper: remove run-derived
  fields before `canonical_hash` → claim becomes “normalized metadata
  identical across runs” (stronger guard).
- Option (b) — fixed `run_id` for all 10 concurrent workers → claim becomes
  “concurrency zero-drift”; cross-run determinism remains covered by the
  passing sorted-set siblings.
- `test_upstream_hash_loading`: “8 upstream hashes” dict is fabricated
  (60/62-char strings → `len(h)==64` fails). Replace with the 4 real digests
  from sibling `test_stress_alignment_audit_pass_3_x1023.py` (persona,
  scena, runtime_dag, provider); remaining keys resolved at implementation.

**Hold state:** L.3 remaining = freeze 1 (needs c), drift 4 (needs a+b),
stress 10 (needs d). Paused for direction per L-Q protocol.

#### 7.13.2 L-Q8 implementation & L.3 validation

**Rulings received (all APPROVED):** (a) semver-aware severity ladder +
deviation-based `affected_nodes`; (b) canonical_hash deterministic projection;
(c) snapshot regeneration ratified as new frozen baseline; (d) stress
modernization via `strip_run_labels` (Option a) with real sibling digests.

**Production changes (`chorais/runtime/drift_detection_framework.py`):**
- `DriftObservation.canonical_hash` / `DriftContext.canonical_hash` /
  `DistributedDriftConsensus.canonical_hash`: hash a projection of `to_dict()`
  excluding volatile fields (`*_id`, wall-clock `timestamp`); `to_dict`
  unchanged (ids retained). Precedent: `DriftDetectionResult.canonical_hash`.
- `SchemaVersionDriftDetector.detect`: severity ladder — differing majors →
  ERROR (2 unique versions) / CRITICAL (3+); same-major skew → WARNING (2) /
  CRITICAL (3+). `affected_nodes` = nodes deviating from `expected_value`
  (fallback: all reporting nodes when expected is None). `requires_governance`
  (>2 versions), `drift_category`, `tolerance_exceeded`, `deviation` unchanged.

**Test-side changes:**
- `test_runtime_api_freeze_x141.py`: `_parse_cli_schema` selects via
  `isinstance(action, argparse._SubParsersAction)` (was: first action with
  `choices`, which grabbed `--envelope-version`); added `import argparse`.
- **Snapshot ratified** (`chorais/runtime/cli_lsp_schema_snapshot.json`):
  regeneration diff = +2 commands (`abyss`, `presence`), 0 removed, 7 commands
  gained flags (debug, determinism, distributed, lineage, profile, replay,
  run) — matches the L-Q8 drift inventory exactly; 20 commands total. `lsp`
  section untouched.
- `test_stress_test_alignment_pass_3_x1023.py`: added `strip_run_labels`
  (recursive removal of run-derived keys: `run_id`, `persona_id`,
  `logical_timestamp`, `resolution_time_logical`, `timestamp`) applied in the
  10 failing zero-drift tests. Error-envelope tests modernized to **per-scenario
  determinism** (same chaos scenario → identical consolidated envelope; 5
  scenarios present) — the original single-hash-over-5-scenarios claim is
  unachievable even with perfect determinism because scenarios legitimately
  differ; equivalent-or-stronger, not weakened. `test_upstream_hash_loading`:
  fabricated dict replaced with the 4 real pass-3 upstream digests from the
  sibling audit suite (persona/scena/runtime_dag/provider) + hex validation.
  **Flagged for oversight:** the other 4 fabricated entries
  (capability_matrix/governance_envelope/execution_envelope/runtime_envelope)
  have no real upstream counterpart — removed (8→4) rather than re-fabricated.

**Validation:**
- `py_compile` on drift framework + both test files: OK.
- Targeted (all 4 L.3 files): **103 passed / 0 failed** (4.86 s) — was
  85 passed / 18 failed. Fastlane file re-confirmed green (18/18).
- xm8 lockdown: **3 passed / 411 subtests** (no L.3 target pinned; snapshot
  regeneration not pinned — verified by run).

**Phase L.3 implementation complete.** Pending full-suite confirmation:
**`testsuite-L4.json` requested (user-run, §2 protocol)**.

#### 7.13.3 L.3 closure — L4 full-suite confirmation (user-executed, 2026-09-24)

`tests/results/HITL-3/Batch-L/testsuite-L4.json`: 1192 discovered /
17,351 executed / 17,343 passed / **8 failing file entries** / 0 timeouts /
17 skipped / 100.0% (128.68 s).

- **All 4 L.3 bucket file entries green** (fastlane caches, runtime API
  freeze + ratified snapshot, drift detection framework, stress alignment) —
  L-Q8 production changes confirmed regression-free in the full suite.
- x8133 rider: not among the 8 failing entries → PASSED again; remains
  parked per standing direction.
- The 8 remaining entries map exactly onto the later-phase ledger with
  unchanged individual counts: L.4 = 4 files / 16 (cli_golden ×5,
  x10n2_migration ×1, golden_ingestion ×1, golden_runtime ×9), L.5 = 3 files /
  26 (provider ×13, bootstrap_governance ×6, cross_engine_audit ×7),
  L.6 = 1 file / 1 (test_ast).

**Phase L.3 CLOSED.**

---

### 7.14 Phase L.4 — CLI/MVP/Goldens (opening record)

**Mandate:** 4 files / 16 individual failures (L4-confirmed):

| File | Failures | Initial signal (L3 STDOUT) |
|---|---|---|
| `tests/mvp/cli/test_cli_golden_x104.py` | 5 | `argparse.ArgumentError: argument command: invalid` |
| `tests/mvp/ensemble/test_x10n2_migration_integration.py` | 1 | same argparse error |
| `tests/test_golden_ingestion.py` | 1 | `'str' object has no attribute 'value'` |
| `tests/test_golden_runtime.py` | 9 | 6921-char output diff |

Out of scope (L-R4/ECOS-B): cluster grammar surfaces.

#### 7.14.1 L-Q9 rulings intake (L.4)

| Item | Ruling |
|---|---|
| (a) CLI golden surface (x104 + x10n2 core half) | **APPROVED (final)** — retire x104 entirely (intent captured for ECOS-F); modernize x10n2 core half to `validate-chord`; ecosystem half unchanged. Implemented in 7.14.5 |
| (b) Runtime `custom`-stage execution + golden regeneration | **APPROVED** — add `_execute_custom_stage` (golden-faithful walk-through), regenerate 7 `runtime_result.json`; live invocation execution / tool registry / memory ops explicitly ECOS-scope, not Batch L |
| (c) Ingestion `timeout` arg (invocations fixture) | **FINAL RULING: keep `default_timeout: 30`, regenerate the three invocations ingestion goldens + `runtime_result.json`, ratify new canonical hash.** Original fixture-revert ruling invalidated by grammar constraints (7.14.3): `timeout` is hard-reserved; same root cause as L.6 `test_ast.py`. Implemented in 7.14.5. No kwarg rename; no grammar reinstatement (L-R4/ECOS-B/Batch M boundary) |
| (d) Gap 2 directory intent analysis | **APPROVED** — findings recorded in 7.14.4; Gap 2 resolved |

#### 7.14.2 (b) implementation — custom-stage walk-through + runtime_result regeneration

**Production fix (`chorais/runtime/stage_executor.py`):**
- Dispatch branch added in `DefaultStageExecutor._execute_stage`: `stage_type == "custom"` → `self._execute_custom_stage(stage)`.
- New `_execute_custom_stage`: golden-faithful walk-through returning `StageResult(status="success")` — no invocation execution, no outputs, no errors; wrapper (`stage_start`/`stage_end`) emitted by `execute_stage` as for all stages; routing/transitions handled by existing loop machinery. Docstring records that live invocation execution is ECOS-scope.
- `py_compile` clean.

**Golden regeneration (6 of 7; `invocations` deferred to (c) ruling):** regenerated via the test's own sanctioned path (`to_canonical_dict(run_chord_source(source, filename=...))`), UUID-guard asserted before write, same serialization style (`sort_keys=True, indent=2` + trailing newline).

| Fixture | status | termination | canonical_errors | events (old→new) |
|---|---|---|---|---|
| simple | terminated | normal_no_transitions | none | 9→11 |
| multi_stage | **error** | **precedence_conflict** | none | 14→18 |
| transitions | terminated | normal_no_transitions | none | →25 |
| governance | terminated | normal_no_transitions | none | →11 |
| expansions | terminated | normal_no_transitions | none | →18 |
| host_style | terminated | normal_no_transitions | none | 14→18 |

Drift-classification evidence:
- `multi_stage` `error/precedence_conflict` is **preserved golden-era designed behavior** — old golden (git `HEAD`) carries the identical status/termination/errors; not new drift.
- Diff shape is exactly the ratified StageExecutor contract: `stage_start`/`stage_end` wrapper events (source `stage_executor`, metadata `stage_type`/`status`), per-stage empty `memory_deltas` keys, `logical_time_end` shifted by 2×stage-count (e.g. multi_stage 14→18).

**Targeted validation (user-ratified targeted-pytest protocol):** `pytest tests/test_golden_runtime.py tests/test_golden_ingestion.py` → 4 failed / 6 passed / 38 subtests passed. All 4 remaining failures are `invocations` subtests, blocked solely on (c). Reproducibility test green across all 7 fixtures.

#### 7.14.3 (c) contradiction — fixture revert blocked by reserved keyword

The approved fixture revert (`default_timeout: 30` → `timeout: 30`) **does not parse** under the current grammar:
- `ChordParseError: no viable alternative near 'timeout'` at `input.chord` L16:46; `timeout` is absent from the grammar's allowed kwarg-identifier token list (hard-reserved keyword).
- Same root cause as the known L.6 failure (`tests/unit/test_ast.py`, `execution: { timeout 30 }`, `mismatched input near 'timeout'`): `timeout` became a reserved keyword when the language evolved; beta-era sources using it as an identifier no longer parse.
- The fixture was therefore restored to `default_timeout: 30` (L4 baseline state) pending re-ruling; no goldens were regenerated for invocations.

Options for re-ruling:
1. **(recommended)** Keep `default_timeout: 30`; regenerate the 3 invocations goldens (`canonical_scena.json` incl. hash, `executable_plan.json`, `runtime_context.json`) and ratify the new canonical hash (`b2aec57a…`) as frozen baseline. `runtime_result.json` regenerates in the same pass.
2. Rename fixture kwarg to any non-reserved identifier — strictly more churn than option 1, no semantic gain (goldens embed the arg name and hash either way).
3. Reinstate `timeout` as soft keyword — production grammar change, violates the Batch L grammar boundary (L-R4/ECOS-B); out of scope.

Connection recorded: if option 1 is ruled, L.6 (`test_ast.py`) will likely modernize along the same pattern (test-source modernization, not grammar change).

#### 7.14.4 (d) Gap 2 — directory intent analysis (RESOLVED)

Mandated at Batch L opening; evidence completed this phase:

- `ensemble/` = **live Python package**: `cli/` (`onboard`, `examples`, `docs`, `bundle`, `publish`, `workspace`), `docs/`, `examples/`, `lsp/`, `onboarding/`, `personas/`, `providers/`, `scena_library/`, `workspace/`, plus x10/x10n2 freeze manifests. The x10n2 test's "ecosystem CLI" is `ensemble.cli.main` (help text: "Manage ecosystem-level Chord/Ensemble surfaces").
- `ecosystem/` = **static asset directories**: agent-bundle-publishing, agent-context-bundles, blueprints, provider-capability-catalogue, runtime-contract-suite, scena-pattern-library.
- Conceptual overlap: none — package vs assets; names collide but intents are disjoint.
- Onboarding examples were **not moved or renamed**; they live in `ensemble/` and are exercised via `ensemble.cli.main` gallery (`onboard --example example1_basic` verified: exit 0, clean stderr, gallery header).
- Correct long-term home for onboarding examples: **`ensemble/`** (functional, loader-integrated). No relocation, no missing assets; onboarding tests are not orphaned — Gap 2 fully resolved.

#### 7.14.5 (a)+(c) implementation — completion record

**(a) x104 retirement:** `tests/mvp/cli/test_cli_golden_x104.py` deleted (entire file, 5 tests). ECOS-F intent capture (legitimate future surfaces, not Batch L surfaces): deterministic canonical formatter; structured lint JSON; lowering-pipeline explainer; registry/scena metadata inspector; scena dependency graph. The file is not xm8-pinned — retirement is lockdown-neutral (xm8 subtest total unchanged at 411).

**(a) x10n2 modernization** (`tests/mvp/ensemble/test_x10n2_migration_integration.py::test_core_vs_ecosystem_cli_split`): core half `fmt` → `validate-chord` (ratified command); asserts exit 0, clean stderr, and parsed-JSON `runtime_validation.status == "ok"` (stronger real-semantic check than the old formatting echo). Ecosystem half (`onboard --example example1_basic`) unchanged; verified working standalone earlier this phase.

**(c) invocations golden regeneration:** regenerated via test-sanctioned paths (`chord_to_scena(...).to_dict()`, `build_runtime_context(...).to_dict()`, `to_canonical_dict(_build_executable_plan(...))`, `to_canonical_dict(run_chord_source(...))`); UUID-guard and forbidden-key guards (`created_at`/`updated_at`/`request_id`/`execution_id`) asserted before write; serialization style unchanged (`sort_keys=True, indent=2` + trailing newline). Files: `canonical_scena.json`, `runtime_context.json`, `executable_plan.json`, `runtime_result.json`.

**Canonical hash ratified as frozen baseline: `b2aec57a0b6ca6e3d40c136ca2cac6a6ec94ac1de0b7a78c3c6a71e9371f4b91`** (replaces beta-era `88fea77b…`).

#### 7.14.6 xm8 lockdown manifest ratification

Ruling approved by tech lead: update exactly the 11 pinned hashes affected by L-Q9 (b)/(c) ratified changes in `tests/fixtures/mvp/lockdown_manifest.json`. `locked_surfaces` version strings and `status: "locked"` untouched; total pinned count unchanged (405). Standing post-ruling action recorded: any future approved change to an xm8-pinned file requires this same ratification step.

| Path | Old sha256 → New sha256 |
|---|---|
| `chorais/runtime/stage_executor.py` | `42efa0e096365e1d1606c12afc359d5ecadccc1ae4650b0007f1cc521b24d884` → `0fdf292da75bda5d146fc150337debb73031a982de945258c0069a3a8dc42732` |
| `tests/golden/expansions/runtime_result.json` | `269fa3308e643ab12c72ca7b86a423383cf8118b71815ef508c1da14da676dbe` → `d0e330cfcac95e6e90fffaf788e9d01008c90c3049fbf28fbd7d53f5b736ca97` |
| `tests/golden/governance/runtime_result.json` | `b903cafc2d85bc7c746a8ab1f53d6cf63d6214b2e174d98cc675983a8a2b5ca4` → `9387847ff2f5cb9b7a6b82387ce3074aeba24559387d5784e357a19a7e270f28` |
| `tests/golden/host_style/runtime_result.json` | `1252d7598e564ac49846ed9d9d25e6088fd25c62f51b91f5af71affa8968cab9` → `388d59bc9e6357df718de2f85bb9c06b3ff109a6ab9a305a539c86c421ff8200` |
| `tests/golden/invocations/canonical_scena.json` | `13fe5f085522bcb12296231d843073405a34f7c7de84f0e1a6b3674aa0c4fd03` → `e4e5f733f4b93820cf010e582eb4f35cc540c84baedb97aa1044f93b87e9fcc5` |
| `tests/golden/invocations/executable_plan.json` | `0328f2ce7e586d66d73455add5ae2034c84722fe02cc0952f5e0ee7b75e5d151` → `79276afd428451bbeab9dbcec24e29f7b80b3bc25aeb37aa1f7d9264db285019` |
| `tests/golden/invocations/runtime_context.json` | `ff38c9460c82f897382f4a358c73d216201f88442b57d238b229276aa89d1a52` → `9ee20c3958404362868f37f50f7c8a04c9cbfa4b9b7beff696c2bf607be75c13` |
| `tests/golden/invocations/runtime_result.json` | `aa5f9d53e0522c096636fa971650cae1e60401b8cb2f4af2d5a713164de3f02e` → `55f53145107e15f8f7e461060e246b01288ff2def9d7a57f2270e632336ee748` |
| `tests/golden/multi_stage/runtime_result.json` | `8d7bb7ad514d53e99b31f8b3d845e5c28a159723fc7b71fe6f43d4f0abc94b02` → `d1aeb8ffa57ca59a2faf83a942d2d88aa4d6cc010dbb63eb5516fbe1d128dfa9` |
| `tests/golden/simple/runtime_result.json` | `18b7cefbeb578404cef8656fbc7cbcf69d0c5a8c86377cd611154e155383d6ff` → `a27284af7197e9e268a21265ee95c0021c9c480ec03777bb7ca34600ee894c99` |
| `tests/golden/transitions/runtime_result.json` | `15fbd3ce9b74bfa19a61427e1b47ba1bdc8475378028efad7da8e6f563c03112` → `8d2d4310b66ae1dfcae6d69e694af863aaf7f531ed656a0aad2f6dfe53db054d` |

#### 7.14.7 Phase L.4 closure

| File | L.4 baseline | Final state |
|---|---|---|
| `tests/mvp/cli/test_cli_golden_x104.py` | 5 failures | Retired (a); file removed; intent captured for ECOS-F |
| `tests/mvp/ensemble/test_x10n2_migration_integration.py` | 1 failure | Green (a modernization) |
| `tests/test_golden_ingestion.py` | 1 failure | Green ((c) regeneration) |
| `tests/test_golden_runtime.py` | 9 failures | Green ((b) handler + (b)/(c) regeneration) |

Validation (targeted, user-ratified protocol):
- `pytest tests/test_golden_runtime.py tests/test_golden_ingestion.py tests/mvp/ensemble/test_x10n2_migration_integration.py` → **9 passed / 42 subtests, fully green**.
- `pytest tests/mvp/test_xm8_lockdown.py` → **3 passed / 411 subtests** (baseline-identical).
- L.4 ledger: 4 files / 16 failures → **0 remaining**.

Production delta this phase (all ratified): `chorais/runtime/stage_executor.py` custom-stage handler; 7× `runtime_result.json` + 3× invocations ingestion goldens regenerated; xm8 manifest 11 hash entries ratified. x104 deletion is xm8-neutral.

**Next:** full-suite re-baseline `testsuite-L5.json` (user-run protocol, §2). Remaining ledger after L.4: L.5 = 3 files / 26 failures, L.6 = 1 file / 1 failure. x8133 remains parked.

---

### 7.15 Phase L.5 — Distributed Ledger + L.6 (opening record)

**Status:** DIAGNOSIS COMPLETE — RULINGS PROPOSED (L-Q10), paused pending user ratification of production-touching items.

#### 7.15.1 Intake baseline (testsuite-L5.json, user-run)

1191 files discovered / 17,340 executed / 17,334 passed / **6 failing file entries** / 100.0% (305.05s). All L.4 ledger files green. Composition:

| Cluster | Count | Ledger |
|---|---|---|
| `tests/test_provider_systems_x286.py` | 13 | L.5 (ledgered) |
| `tests/unit/test_bootstrap_governance_x881.py` | 6 | L.5 (ledgered) |
| `tests/unit/test_cross_engine_audit_x2021.py` | 7 | L.5 (ledgered) |
| `tests/unit/test_ast.py` | 1 | L.6 (ledgered) |
| `tests/mvp/onboarding/test_onboarding_golden_x108.py` | 3 | **UNLEDGERED** |
| `tests/mvp/test_xm7_full_system_validation.py` | 1 | **UNLEDGERED** |

#### 7.15.2 Unledgered classification (both downstream of ratified L.4(b))

**x108 (3)** — `test_curated_onboarding_examples_match_expected_canonical_digests` re-runs each curated example via `run_chord_source` and pins `runtime_result_digest` in `ensemble/onboarding/examples/*/expected_canonical.json`. Only `runtime_result_digest` is stale (canonical_scena_digest passes): the ratified `_execute_custom_stage` walk-through changed runtime-result shape (wrapper `stage_start`/`stage_end` events). Not xm8-pinned — lockdown-neutral. Repair = regenerate the 3 digests via the test's own path. Observed new values: example1 `2c0285d7e7f5d92f83ad627bc75116b7dd7cc16241aa0a80e61bc4e8effcc98b`, example2 `4b130a22ffba40ec80c5ef8ebd3926db7dd300c777057006349039d28a7af5a9`; example3 recomputed at implementation.

**xm7 (1)** — `test_mvp_golden_fingerprints_match` compares `_project_artifacts()` against `tests/fixtures/mvp/golden_artifact_fingerprints.json`. The pytest repr diff misleads (sorted-vs-insertion key order; key sets identical); the real delta is the `runtime_result` projection for the `simple` fixture: `trace_event_count` 9→11, `trace_event_kinds` now include `stage_start`/`stage_end`, and the derived `fingerprint`. Repair = regenerate fixture via `_project_artifacts()` (sort_keys, indent=2, trailing newline). **IS xm8-pinned** → manifest ratification required for 1 entry (precedent §7.14.6).

#### 7.15.3 x286 diagnosis (13 failures = 6 certification + 5 governance + 2 integration)

**Certification (root: `chorais/providers/certification.py:50`)** — tests pass plain strings (`certificate_scope="determinism"` etc.) but `create_certificate` dereferences `certificate_scope.value`; the 6 certification failures and both integration failures all die at this line. Enum types are str-Enums (`certification_models.py`), so str-equality asserts (`cert.certificate_scope == "determinism"`) remain valid after coercion. Two further latent defects surface after the primary fix:
1. `validate_certificate(certificate_id, validation_data)` — `validation_data` has no default (internal caller passes `{}`; body never uses it) → `test_validate_certificate` would TypeError.
2. `get_certification_status` filters `certificate_status == ACTIVE`, but `create_certificate` sets `CREATED`; `CREATED` has zero consumers anywhere in production → `test_certification_status` / lifecycle assertions (`cert_status is not None`) would fail. In-repo precedent: web/security `create_runtime_certificate` issues certificates directly as `ACTIVE`.

**Governance (5):** API-signature drift against current `ProviderGovernanceEngine`:
| Test | Current expectation | Production (`governance.py`) |
|---|---|---|
| `test_register_provider` | `trust_rank.value == "unverified"` | `register_provider` stores UNVERIFIED, but `get_provider_governance_status` **recomputes** from `trust_scores` (fresh init 50.0 → `MEDIUM`, ladder L256-267) — genuine semantic contradiction |
| `test_make_governance_decision` | `certified_by=`, `valid_days=` | signature is `made_by=`, `expiration_days=` |
| `test_assess_posture` | 2-arg call | now requires `hardening_level: str` (declared, unused in logic) |
| `test_record_violation` | `details=` kwarg + asserts return non-None | signature is 3-arg, returns `None` |
| `test_conduct_audit` | 4-arg call | now requires `violations_found: int`, `recommendations: List[str]` |

`test_trust_ranking` (passing) does positional call and asserts post-approval rank ∈ [low, medium, high, critical] — with init 50.0, approval → 65 → LOW. This constrains the trust-rank ruling: changing initial trust to 0.0 (option b) would make approval → 15 → UNVERIFIED and **break** `test_trust_ranking`.

#### 7.15.4 x881 diagnosis (6 failures, single root cause)

All six failing tests construct `_GovernedBootstrapStageExecutor(governor_runtime=...)` without the required `stage_executor` field (dataclass, `run_chord.py` L218-233). Production is gate-then-delegate: gates pass → `return self.stage_executor.execute(context, plan, state, stage_id)`; denied → canonical `bootstrap.governance.execution_denied` error result, no delegation. The resolver (`_resolve_unified_bootstrap_governance`) is permissive for missing/empty governance metadata (G3-R1 defaults) and errors on deprecated `governance_metadata` field — matching the retired-intent tests. Modernization (L-R9): inject a stub `stage_executor` (MagicMock returning `StageResult(status="success", outputs={"stage:Start": {"governance_approved": True}})`) at all six sites; allowed-path asserts delegation occurred (stub called once, result passthrough) — stronger than the old inline-output assertion; denied-path additionally asserts stub NOT called; ungoverned/deprecated paths assert permissive/error semantics unchanged.

#### 7.15.5 x2021 diagnosis (7 failures, two fabricated-fixture classes — same class as L-Q8(d))

**Class 1 — `TestCanonicalHashAlignment.setup` (L420-431):** 8 upstream hashes; 4 are valid 64-char (persona/scena/runtime_dag/provider — untouched) and 4 are fabricated 62-char (`capability_matrix`, `governance_envelope`, `execution_envelope`, `runtime_envelope` — synthetic nibble patterns, impossible sha256). 3 length/hex failures (run1/2/3) + 3 pinned-alignment failures (`32f47d87…` stale over broken fixture).

**Class 2 — `TestCrossEngineIntegration.setup` (L583-591):** `metadata_alignment` (62), `propagation_alignment` (62), `error_alignment` (62) fabricated; `canonical_alignment` (64) synthetic; `execution_envelope_hash`/`runtime_envelope_hash` (59/60) fabricated-but-unused; 1 pinned failure in `test_no_drift_across_all_runs` (`91eba008…`).

Repair (per L-Q8(d) precedent): replace all 8 fabricated/synthetic values with deterministic 64-char hex derived via the file's own `canonical_hash` over named stable payloads (`{"surface": "<name>"}`), recompute both composite pins. Derived values (computed, verifiable):

| Surface | Repaired hash |
|---|---|
| capability_matrix | `e99b0d4a75c43fa08da99b1417e7dd42e03a45729fc3989a8b0a2242b438384d` |
| governance_envelope | `68d2c78172432e8905e3e3d086045bd4790016a704ee74c23d5d0b9a8dc35a93` |
| execution_envelope | `603be3f6258fc8d05f272da109ffb299b3c52116b42bce81d1cd144dc2903fc1` |
| runtime_envelope | `72010c924b95c634cf44e1d36471f58bd354dccf246026656f3d49bac4334305` |
| metadata_alignment | `50121c442d66cfc6260859a393ff06888e993eef8bc83954f6c4362b98462f77` |
| propagation_alignment | `529739fbc1227c173e922030c6274879a377a8d71c826962070a7442bb8fda14` |
| error_alignment | `a7e12510f0dbc2f9fb3ac2d297726260740415aad6006af5865d9a5cc58afad5` |
| canonical_alignment | `b00e817879f978dd991c34b4b22892a1ab95d034a8f37eb280812712eafc91eb` |

New composite pins: alignment summary → `b58ea379e09d75be77992263e47dfba50f2c6953613e41deb37d602d5d52cc03` (replaces `32f47d87…`, 3 tests); cross-engine system → `f852eeb29646e45d87b55197076cc0bd5994fdbfad00ddc1298111f3f044766e` (replaces `91eba008…`, 1 test). Provenance note: these are fixture-level locks (test's stated intent: well-formedness + stability), not live-pipeline derivations; real derivations exist for 2 of 4 envelope surfaces but mixed provenance was rejected for uniformity (ECOS may upgrade to live derivations later).

#### 7.15.6 L.6 — test_ast.py (1 failure)

`test_full_chorus_declaration_parses` uses `execution: { timeout 30 }` asserting `body[5] == {'execution': {'timeout': 30}}`. `TIMEOUT : 'timeout'` is a hard-reserved lexer keyword (Chord.g4 L1153) used only in `timeoutClause` for `>parallel` — map keys cannot be `timeout`. Grammar freeze (L-R4, Batch M / ECOS-B boundary) forbids reinstating `timeout` as identifier. Builder consumes chorus-level execution as `ExecutionFlagsIR(values=self.map_fields(value))` — fully generic key/value passthrough; no `.chord` file in the tree uses an `execution:` block. Modernization (L-R9): rename test key to non-reserved `step_limit` (verified against full lexer keyword list L1080-1184) → `execution: { step_limit 30 }`, assertion `{'execution': {'step_limit': 30}}`. Semantic intent (numeric execution flag in chorus section) preserved.

#### 7.15.7 Proposed rulings L-Q10 (pending user ratification)

- **(a) x108** — regenerate 3 `runtime_result_digest` values in `expected_canonical.json` (L.4(b)-downstream golden class; lockdown-neutral).
- **(b) xm7** — regenerate `golden_artifact_fingerprints.json` via `_project_artifacts()`; **xm8 manifest 1-entry ratification** (`runtime_result` projection: count 11, kinds +wrapper events, fingerprint).
- **(c) x286** — production fix (needs ratification): (1) str→enum coercion at `create_certificate` entry; (2) `validation_data: Optional[...] = None` default on `validate_certificate`; (3) issue certificates as `CertificateStatus.ACTIVE` (in-repo precedent: `create_runtime_certificate`; `CREATED` has zero consumers). Governance: test modernization to current signatures; **trust-rank decision point**: recommend test modernization to `"medium"` (readback ladder authoritative; option (b) init 0.0 cascades into `test_trust_ranking` + suspension arithmetic).
- **(d) x881** — stage_executor injection modernization (L-R9, no production change).
- **(e) x2021** — fabricated-fixture repair per §7.15.5 table + two pin recomputations (ratification of new values).
- **(f) L.6** — test_ast key rename `timeout` → `step_limit` (L-R9, no grammar change).

#### 7.15.8 Halt-Clause status

Paused pending L-Q10 ratification (production-touching: c1-c3, xm8 manifest entry, e). Test-side modernizations (a, d, f, c-test-side) pre-approved under L-R9.

#### 7.15.9 L-Q10 ratifications & implementation record (Phase L.5, partial)

**Ratifications received (user):** (c) certification production fix — all 3 parts approved; trust-rank → test modernization to `"medium"` (production init trust unchanged; "UNVERIFIED only below 20" ladder flagged for ECOS-B semantic review); (b) xm7 fixture regen + xm8 manifest single-entry ratification approved. (a), (d), (f) proceeded under L-R9. **(e) x2021 NOT yet ratified — remains open (7 failures).**

**Production deltas (`chorais/providers/certification.py`, all ratified):**
1. `create_certificate`: str→enum coercion at entry (`ProviderType(provider_type)`, `CertificateScope(certificate_scope)`).
2. `validate_certificate`: `validation_data: Optional[Dict[str, str]] = None` (unused in body; internal caller passes `{}`).
3. Certificates issued as `CertificateStatus.ACTIVE` (aligns `create_runtime_certificate`; `CREATED` had zero consumers).
4. Additional defect surfaced post-fix: `expires_at` was built as `isoformat() + "Z"` → nonstandard `+00:00Z` suffix broke `replace("Z", "+00:00")` parsing in `get_certification_status`/`validate_certificate` (`Invalid isoformat string: '...+00:00+00:00'`). Fixed: tz-aware `isoformat()` used bare. Note: the `+ "Z"` pattern persists in governance timestamps (`register_provider` etc.) but is never parsed — recorded as ECOS observation, not touched this batch.

**Golden regen (sanctioned-path protocol, forbidden-keys guard + determinism double-run asserted):**
- x108: `ensemble/onboarding/examples/*/expected_canonical.json` — 3 × `runtime_result_digest` regenerated (example1 `7fc426ec…`→`2c0285d7e7f5d92f83ad627bc75116b7dd7cc16241aa0a80e61bc4e8effcc98b`, example2 `c9e44165…`→`4b130a22ffba40ec80c5ef8ebd3926db7dd300c777057006349039d28a7af5a9`, example3 `9759fbc9…`→`7db2d45caef61a55286d1826162bba3328da11bfcb3e9190f87d4fb434db93fc`); `canonical_scena_digest` values untouched.
- xm7: `tests/fixtures/mvp/golden_artifact_fingerprints.json` regenerated via `_project_artifacts()` — `runtime_result`: `trace_event_count` 9→11, kinds now include `stage_start`/`stage_end`, fingerprint → `a7b0bd8934ed5aa05a8d80c7812b00b9d90bad7e6b57d9f24df7154792ff32b5`. **xm8 manifest entry ratified:** `tests/fixtures/mvp/golden_artifact_fingerprints.json` `4174f236…` → `303ea749df0ebc23c9b719f67f0fde757f808aaecfcfdb6dcee96151e7b5469d` (compact JSON format preserved).

**Test modernizations (L-R9):**
- x286: governance kwargs (`made_by=`/`expiration_days=`, `hardening_level="hardened"`, `record_violation` 3-arg + return-None assert dropped, `conduct_audit` + `violations_found=0`/`recommendations`), trust-rank `"unverified"`→`"medium"` (readback ladder authoritative), `certificate_status == "created"`→`"active"`, `status.total_certificates`→`status.metrics.total_certificates` (field lives on metrics; no top-level attribute), `posture.posture.value`→`posture.value` (production returns `ProviderPosture` directly).
- x881: `_make_governed_executor(governor)` helper injects delegation stub (`StageResult(status="success", outputs={"stage:Start": {"governance_approved": True}})`) at all 6 constructor sites; allowed paths assert `check_and_gate` called once + `stub.execute` called once (delegation contract); denied/deprecated paths additionally assert `stub.execute.assert_not_called()`; ungoverned flow asserts permissive resolver → delegation.
- test_ast (L.6): `execution: { timeout 30 }` → `execution: { step_limit 30 }`; assertion `{'execution': {'step_limit': 30}}`. No grammar change (L-R4 holds).

**Validation (targeted, sanctioned protocol):**
- `py_compile chorais/providers/certification.py` → OK.
- `pytest tests/test_provider_systems_x286.py tests/unit/test_bootstrap_governance_x881.py tests/mvp/onboarding/test_onboarding_golden_x108.py tests/mvp/test_xm7_full_system_validation.py tests/unit/test_ast.py tests/mvp/test_xm8_lockdown.py` → **72 passed + 426 subtests, fully green** (incl. xm8 lockdown 3/411-subtest manifest verification).
- L.5 ledger after partial closure: x286 ✓ 13→0, x881 ✓ 6→0, x108 ✓ 3→0 (unledgered, resolved), xm7 ✓ 1→0 (unledgered, resolved, xm8 ratified). **Open: x2021 (7, pending (e) ratification), test_ast (1, L.6 — fixed above, verified in targeted run).**

**Next:** (e) x2021 fabricated-fixture repair pending user ratification of §7.15.5 table; then full-suite re-baseline `testsuite-L6.json` (user-run protocol, §2). x8133 remains parked.

#### 7.15.10 (e) x2021 ratification, repair & Phase L.5 closure

**Ratifications received (user, follow-up round):**
- **(e) — ratified:** repaired canonical hashes + recomputed pins exactly as tabled in §7.15.5 ("pure repair of impossible fixtures, not a semantic change"). 4 valid freeze-time upstream hashes (persona/scena/runtime_dag/provider) untouched.
- **(b) — re-confirmed:** xm8 single-entry manifest ratification stands; user directive "record the ratification explicitly in the session log" is satisfied by the §7.15.9 entry (`golden_artifact_fingerprints.json` `4174f236…` → `303ea749…`, compact JSON preserved) plus this note.
- **(a), (d), (f) — re-confirmed** as L-R9 test-side proceeds (implemented & validated in §7.15.9).

**Implementation (`tests/unit/test_cross_engine_audit_x2021.py`, test-side only — no production changes):**
- `TestCanonicalHashAlignment.setup`: capability_matrix / governance_envelope / execution_envelope / runtime_envelope → §7.15.5 values (fabricated 62-char → deterministic 64-char `canonical_hash({"surface": name})`).
- `TestCrossEngineIntegration.setup`: metadata / propagation / error / canonical alignment hashes → §7.15.5 values; unused 59/60-char execution_envelope_hash / runtime_envelope_hash normalized to the same surface-derived values for uniformity.
- Alignment pin ×3 (`test_canonical_alignment_hash_stability_run1/2/3`): `32f47d87…` → `b58ea379e09d75be77992263e47dfba50f2c6953613e41deb37d602d5d52cc03`.
- Cross-engine pin ×1 (`test_no_drift_across_all_runs`): `91eba008…` → `f852eeb29646e45d87b55197076cc0bd5994fdbfad00ddc1298111f3f044766e`.
- Pre-write verification: all 10 values recomputed by exec'ing the file's own `canonical_hash` — exact match with the §7.15.5 table and both pin targets.

**Validation (targeted, sanctioned protocol):**
- `pytest tests/unit/test_cross_engine_audit_x2021.py` → **32 passed** (was 25 passed / 7 failed).

**Phase L.5 + L.6 ledger: CLOSED.** x286 ✓ 13→0, x881 ✓ 6→0, x108 ✓ 3→0, xm7 ✓ 1→0 (xm8 ratified), test_ast ✓ 1→0, x2021 ✓ 7→0. Zero ledgered failures remaining in Batch L.

**Next:** full-suite re-baseline `testsuite-L6.json` (user-run protocol, §2) → Batch L closure criteria (§8/§L-R8): zero unratified failures, all drift fixed or ratified, log complete. x8133 remains parked.

---

## 8. Session Log Maintenance

- All rulings (L-R1…L-R9) recorded in §3; implementation evidence in §7.
- Each subsequent phase (L.1+) appends its mandate, implementation record,
  validation results, and halt-clause status to this log.
- The full-suite re-baseline output (`testsuite-l0.json`) will be recorded in
  §7.9 as the L.0 closure evidence.

---

## 9. Batch L Closure Declaration

**Status: CLOSED.** All six L-R8 closure criteria met.

**Closure evidence (full-suite re-baseline, user-run):**
`tests/results/HITL-3/Batch-L/testsuite-L6.json` — 1191 files discovered ·
17435 executed · **17435 passed · 0 failed · 0 timed out · 0 errors** ·
17 skipped ○ · pass rate **100.0%** · duration 221.86s.

| # | Criterion (L-R8) | Status | Evidence |
|---|---|---|---|
| 1 | Full-suite run with zero unratified failures | ✅ | testsuite-L6: 0 failed / 0 errors / 0 timeouts; every prior failure fixed + validated or explicitly ratified (§7.1–§7.15.10) |
| 2 | All drift fixed or explicitly ratified | ✅ | Rulings L-Q1–L-Q10 + standing rules L-R1–L-R9 recorded and implemented; 51-record k7 ledger driven to 0 |
| 3 | Replay contract hybrid mode implemented (L-R1) | ✅ | §7.2 — digest-only preserved; full-envelope pipeline validation; deterministic timestamp threading (L-Q5) |
| 4 | Onboarding directory intent analysis completed (L-R2) | ✅ | §7.3 + §7.14.4 — assets restored from archive (L-R2a); `ensemble/` confirmed long-term home; Gap 2 resolved |
| 5 | `runtime_trace_schema.json` relocation resolved (L-R5) | ✅ | §7.4 — canonical `chorais/runtime/runtime_trace_schema.json` + docs mirror; all references updated |
| 6 | Session log contains all rulings and evidence | ✅ | §1–§9 complete; per-phase implementation + validation records |

**k7 remainder: 50 domain-scope records + 1 configuration item → 0.**

**Parked rider:** x8133 remains PARKED per standing direction — carried to the
successor tranche; not a Batch L failure and not drift.

**Skips:** 17 — stable at 17 across every full-suite run this batch (L0 → L6);
pre-existing, not Batch L drift; untriaged by design, available for ECOS
follow-up if desired.

**Ratified baselines carried forward:** CLI LSP snapshot (L-Q8(c)); xm8
manifest entry `303ea749…` (§7.15.9); cross-engine pins `b58ea379…` /
`f852eeb2…` (§7.15.10); ingestion goldens under the frozen grammar (L-Q9(c)).

**Successor readiness:** Batch M (Grammar Unification) may activate — grammar
surfaces untouched per the Gap 4 boundary (L-R4); all `timeout` keyword
collisions resolved test-side; ECOS-B owns cluster grammar unification.

---

**Prepared By:** GC (Governance Compiler)
**For:** Calum (tech lead oversight)
**Scope:** HITL-3 Batch L — Domain Remediation & RC Stabilization Tranche