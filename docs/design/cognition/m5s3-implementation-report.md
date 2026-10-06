# M.5.3 Implementation Report — Provider Execution Wiring

| Field | Value |
| --- | --- |
| Authority | fig (figurativelycthulhu, tech lead) |
| Executor | Zed (GC) |
| Date | 2026-10-01 |
| Tranche | HITL-3 / Batch M — M.5 (Cognition Activation), stage M.5.3 |
| Status | COMPLETE — PAUSED FOR TRANCH REVIEW |
| Mode | Implementation under the M.5 authorisation package, the M.5.3 directive with acceptance criteria AC-1..AC-12, and the in-session ratified decisions D-M5.3-1..5; wiring only — no provider-runtime redesign |

> **Path convention.** All paths are repository-relative; line references verified against the
> working tree on 2026-10-01. Authorisation basis: M.5 Authorisation Package (DP-1..DP-7,
> mandatory guards CR-08 / R-2 / EBA-P / no-new-architecture); stage directive: M.5.2
> acceptance with AC-1..AC-12 and the "wiring, not invention" binding; in-session rulings
> D-M5.3-1 (Option 1 RATIFIED, Decision 1), D-M5.3-4 (Decision 2), D-M5.3-5 (Decision 3);
> discovery basis: `m5-candidate-structure.md`, `m5-discovery-report.md`, `m5-ebap-conformance-assessment.md`.

---

## 1. Scope Executed

M.5.3 executed exactly as authorised: **provider execution wiring — the task was wiring,
not invention**. The authorised delegated execution path now consumes the existing
host-owned provider runtime, giving one behaviour with no infrastructure-conditional
execution (D-M5.3-1, Option 1 RATIFIED):

> Provider-ready request → existing host execution path (`invoke_provider`) → real provider
> response → EBA-P return path → Chorais

| Acceptance criterion | Status | Evidence |
|---|---|---|
| AC-1 Real provider execution | ✅ | Persona → request assembly → host execution path → provider runtime → provider response → EBA-P return → Chorais, asserted end-to-end (`test_full_chain_returns_real_provider_mediated_response`). The deterministic harness backend emits a distinguishable transformation (`PROVIDER_EXECUTED::…`) — not fabricated, not scaffolded, not a prompt echo, not placeholder output. AC-9 stdlib breadth: analyst / creative / strategist executed end-to-end through the stdlib resolver (`test_stdlib_personas_execute_end_to_end`, ×3) |
| AC-2 Single execution authority | ✅ | Transport delegates to `invoke_provider` (`persona_executor.py:858`); `invoke_provider_backend` (in-process adapter authority) booby-trap-proven untouched on the delegated path (`test_in_process_adapter_authority_untouched_by_delegation`); no duplicate/shadow execution path in the mutation inventory (§3) |
| AC-3 Single transport authority | ✅ | All provider transport operations are Host-owned: the transport is a plain callable (runtime-hub injection precedent, R5) that delegates to `invoke_provider`; no engine-managed transport, no secondary transport layer, no provider-specific transport inside Cognition (`cognition/engine/runtime.py` imports nothing new) |
| AC-4 Request construction / execution separation | ✅ | Cognition: artefact assembly (`_assemble_provider_request_artefact`) + response interpretation (`_interpret_provider_response`). Host: execution authority, routing, retry, fallback, transport (`invoke_provider` internals untouched; retry/fallback policies resolve host-side and default to zero/empty). Asserted in `test_transport_builds_canonical_provider_request` |
| AC-5 CR-08 resolution | ✅ | Transport-side governance gate refuses artefacts without an authored governance contract, BEFORE execution (`persona_executor.py:807–819`); executor-level dark test proves the ungoverned-default path never executes (`test_ungoverned_context_refuses_delegated_provider_execution`); governance carriage into the provider request asserted (AC-5 carriage: `governance_contract` in `provider_request["metadata"]`) |
| AC-6 D-8 preservation | ✅ | Identity deterministic, echoed, never re-derived across ingress → bridge crossing → provider execution → return path: `test_full_chain…` asserts the host-assigned counter/identity pair inside the provider call metadata equals the request envelope pair; response echoes verbatim |
| AC-7 D-7 preservation | ✅ | Replay metadata survives the path (`replay_metadata` echo asserted on the response envelope); `raw_output["delegation_response"]` recording unchanged (`_delegation_provider_response`); no replay ownership transfer (S4 integration suite green, harness-only amendments) |
| AC-8 Query lineage preservation | ✅ | Canonical lineage query → user_intent → builder query → rendered query asserted end-to-end: `QUERY in backend.calls[0]["prompt"]` (golden) + S6 integration suite re-pinned at the provider egress (`_user_section(provider_prompt) == QUERY`, incl. verbatim-padding test) |
| AC-9 Provider-ready persona execution | ✅ | Three representative stdlib personas (analyst, creative, strategist) — materialisation (stdlib resolver), projection, request assembly, provider execution, response return — each asserted |
| AC-10 No ownership drift | ✅ | Host continues to own authority (identity, governance, routing, retry, fallback, transport); Boundary translation unchanged (ingress/dematerialisation); Engine owns capability (assembly + interpretation). Explicit re-confirmation in §2; S1 import-direction guard green |
| AC-11 No new architecture | ✅ | Two production files mutated, zero new modules, zero new contracts, zero new authority surfaces; every reused authority surface identified in §3. ROE-P untouched (future design note, not an M.5 dependency) |
| AC-12 Validation | ✅ | Unit + integration + golden + dark delivered (§5). Provider absence, provider failure, malformed response, governance rejection (CR-08 + X.9 allowlist), identity/replay preservation and echo/routing drift scenarios all tested and green |

---

## 2. Ruling Carriage

- **DP-1 (execution mechanism, binding).** The delegated path consumes the existing runtime
  execution environment. `invoke_provider` remains the single provider execution authority;
  the delegated path did NOT create a second execution pipeline, provider authority,
  provider protocol, routing authority, retry authority, or provider shadow path. Cognition
  remains responsible for capability construction, provider request construction, and
  response interpretation; the host remains responsible for provider execution authority,
  retries, routing, transport, fallback.
- **D-M5.3-1 (Option 1, RATIFIED — Decision 1).** `PersonaExecutor` always passes the
  provider transport on the authorised delegated path (`persona_executor.py:504–514`). One
  behaviour; no infrastructure-conditional execution. The ~30 delegated-path tests amended
  per the ratified decision; the **Evidence Re-Baselining Appendix** (§7) identifies all
  amended S3/S4/S6 evidence and the retired architectural assumptions.
- **D-M5.3-2 (recorded).** The transport consumes `invoke_provider` (DP-1/AC-2 authority);
  the cognition-side conversion is artefact → typed `ProviderRequest` at the host seam
  (`invoke_provider._build_provider_request` performs the typed conversion; the transport
  supplies the request dict).
- **D-M5.3-3 (recorded).** The transport is a plain callable `artefact_dict → response_dict`
  injected across the bridge; the response dict mirrors the canonical `ProviderResponse`
  fields (`provider_name`, `model_name`, `output_text`, `raw_output`, `metadata`) with
  deepcopy isolation asserted.
- **D-M5.3-4 (RATIFIED — Decision 2).** Cognition outputs are
  `{"output": output_text, "provider": {"provider_name", "model_name", "metadata"}}`;
  raw_output carriage deferred — no contract expansion (`DelegationResponse` untouched;
  raw_output intentionally not carried into outputs). `governance_outcomes={}` and
  `traces=()` on the provider path (M.5.4 scope per DP-2); no wall-clock fields added by
  cognition.
- **D-M5.3-5 (RATIFIED — Decision 3).** The transport performs identity/replay echo-drift
  checking BEFORE execution: the artefact's `metadata.replay_metadata` must echo the
  host-assigned counter/identity, else loud `ValueError` before any provider call
  (`persona_executor.py:821–835`); provider non-invocation asserted in the drift dark test.
- **DP-2 (arbiter deferral).** No arbiter activation; no arbitration in the provider path.
- **DP-3 (memory).** `memory_outputs` remains a reserved contract surface (`()`); no memory
  write-path, persistence, or activation work.
- **DP-4 (ingress lineage).** M.5.3 executes exclusively through the delegated execution
  path; no ingress-convergence work; LC-M4-S6-INGRESS untouched. The canonical delegated
  lineage (query → user_intent → builder query → rendered query) is preserved and
  re-evidenced at the provider egress (AC-8).
- **DP-5 (transport scope).** Real provider execution delivered as part of tranche
  completion; transport ownership remains Host authority; no new execution authority, no
  governance bypass. Objective met: real model-mediated responses, not transport redesign.
- **DP-6 (stub consolidation).** Not an M.5.3 activity; no retirements performed.
- **DP-7 (grammar policy).** Provider routing remains contract-owned and host-owned: the
  transport validates routing drift against the host-authorised provider and forwards the
  request to the host authority; persona grammar unchanged; no ProviderIR/ProvenanceIR
  work; personas remain cognition specifications, routing remains execution metadata.
- **CR-08 (tranche-critical guard).** Resolved for the delegated path: governance metadata
  annotation is present and operational end-to-end (artefact governance contract →
  transport gate → provider request carriage → context X.9 provider gate). The
  ungoverned-default path does NOT become the operational execution path — it refuses
  loudly at the transport gate (§1 AC-5).
- **R-2 determinism reaffirmation.** D-8 identity guarantees intact after provider wiring:
  deterministic infrastructure (identity, envelopes, counters, artefact assembly) and
  probabilistic model output remain explicitly separated; envelope determinism for fixed
  inputs asserted (`test_response_envelope_deterministic_for_fixed_inputs` — id, trace_hash
  and payload stable; `created_at` wall-clock excluded from the comparison, consistent with
  the D-8 wall-clock exclusion boundary).
- **EBA-P / ADR-0093.** Host owns authority (execution, routing, retry, fallback,
  transport, identity, governance); Boundary owns translation (envelope ingress +
  dematerialisation validation, unchanged); Engine owns capability (artefact assembly,
  interpretation). No responsibility crossed layers; the S1 cognition→chorais import set
  did not grow — the transport is injected across the boundary, never imported.
- **§16.25.2.** Cluster surfaces untouched; no cluster-specific delegation semantics,
  identity, counters, or bridge adjustments. Cluster-fan-out regression evidence (S3
  cluster round-trips) remains required regression evidence only.
- **No new architecture (M-S10/R12).** Activation tranche discipline held: zero new
  frameworks, runtime authorities, parallel provider runtimes, routing systems, governance
  systems, or replay systems.

---

## 3. Mutation Inventory

| # | File | Change | Evidence |
|---|---|---|---|
| M1 | `cognition/engine/runtime.py` | `execute_delegation` gains `provider_transport: Any = None` (:183–245): transport-less stub branch byte-identical (Mode B); provider branch assembles the M.5.2 artefact, hands it to the host transport, interprets the response, echoes D-8 replay metadata, emits the response envelope with `outputs` per D-M5.3-4, `traces=()`, `governance_outcomes={}`. Added `_interpret_provider_response` (:272–309, loud shape validation). Extracted `_assemble_provider_request_artefact` (:405–…) from `assemble_provider_request`'s post-prelude body — ONE assembly implementation shared by the M.5.2 seam and the M.5.3 provider path; public assembly behaviour unchanged | `TestModeBStubPath` (stub marker); M.5.2 suite green unchanged (27/27); scoped §5 |
| M2 | `chorais/runtime/persona_executor.py` | Imports: `deepcopy` (:5) + `invoke_provider` (:23). `_execute_via_delegation` builds and passes the host transport on the authorised delegated path (:504–514). `_invoke_cognition_delegation` forwards `provider_transport` (:734–752). Added `_build_delegation_provider_transport` (:755–787, plain-callable injection) and `_delegated_provider_execution` (:788–880: CR-08 gate → routing-drift gate → replay-echo-drift gate → signal validation → provider request construction with delegation carriage → `invoke_provider` → canonical response mirror with deepcopy isolation). `_delegation_provider_response` docstring updated (stale "absent provider execution" wording removed; output convention unchanged) | `TestProviderTransportUnit` (5), `TestGoldenProviderBackedDelegation` (7), scoped §5 |
| M3 | `tests/test_hitl_3_batch_m_m5s3_provider_execution.py` | NEW — 23 tests: unit (transport contract ×2, CR-08 gate, routing drift, echo drift, interpretation ×5), golden (AC-1 full chain, provider_info recording, adapter-authority booby-trap, envelope determinism, AC-9 stdlib trio ×3 parametrised), integration (Mode B stub marker), dark (provider absence, backend failure, malformed response, CR-08 ungoverned, X.9 allowlist mismatch) | §5 |
| M4 | Test amendments (8 files, 30 tests) | Per D-M5.3-1 (Decision 1, RATIFIED): harness parity (`ProviderContext()` + runtime providers registry + new-protocol deterministic backend on every delegated-path harness) and assertion re-baselining — S3 golden ×6, S3 integration ×4, S3 dark ×1, S4 golden ×7, S4 integration ×7, S4 dark ×1, M.5.2 ×1, S6 integration ×3 | §7 Evidence Re-Baselining Appendix |
| M5 | `tests/fixtures/mvp/lockdown_manifest.json` | XM8 amend-and-ratify re-pin: `files["chorais/runtime/persona_executor.py"]` → `67857e45…962a`, plus `m5s3_re_pinned` history entry + `m5s3_note` (established S4/S7 amendment-and-ratify precedent; presented for ratification at pause) | `tests/mvp/test_xm8_lockdown.py` green post-amendment |
| M6 | `tests/results/HITL-3/Batch-M/testsuite-m5s3.json` | Runner artefact (two runs recorded; per-file classification in §5.2) | §5.2 |

Not modified (assertion of scope discipline): `provider_runtime.py` internals, `invoke_provider`,
`ProviderExecutionRuntime`, `retry_fallback_runtime`, provider backends, provider clients,
`cognition/renderer/text_renderer.py`, prompt builder, renderer, grammar, delegation
contracts (`DelegationRequest`/`DelegationResponse` untouched), registry surfaces, memory/
behaviour/weights/consensus/arbiter engines, CLI registration/Mode B wiring, ADRs, stdlib
sources.

**Reused authority surfaces (AC-11 evidence):** `invoke_provider` (provider execution,
routing selection, X.9 provider gate, retry/fallback resolution, token accounting,
provider_info recording), `ProviderExecutionRuntime.invoke_request` (backend resolution,
policies, identity normalisation), `invoke_provider_backend` + `ProviderBackend` protocol
(typed backend contract), `compute_delegation_identity` / D-8 carriage (unchanged),
NATOSS envelope materialisation/dematerialisation (unchanged), X.9 session-log gates
(unchanged, now both fire on the wired path), M.5.2 assembly surface (shared, not
duplicated).

---

## 4. Delegated Provider Transport Contract (canonical seam semantics)

The seam is the injected callable; its semantics are now canonical (presented for
ratification at pause where marked):

```
host transport(artefact_dict) -> response_dict          # plain callable (D-M5.3-3, R5 injection precedent)

gates (loud, BEFORE execution — D-M5.3-5):
  1. artefact is a Mapping with mapping metadata          # TypeError
  2. CR-08 governance carriage:                           # ValueError (tranche-critical)
       metadata.governance.governance_contract.
       governance_schema_version non-empty
  3. routing drift: artefact.provider_name == requested    # ValueError (DP-7 host-owned routing)
  4. replay echo drift: artefact.metadata.replay_metadata  # ValueError (D-8)
       echoes request delegation_counter/delegation_identity
  5. signal.text is a str                                  # TypeError

execution (host authority — DP-1):
  invoke_provider(context, provider_name, {
      prompt:    artefact.signal.text,
      model:     artefact.model_name or delegated model_name,
      provider_config: {temperature, max_tokens}          # from artefact parameters; request wins (D-M5.2-2)
      metadata:  delegation carriage {delegation_execution_id, delegation_stage_id,
                 actor_reference, actor_type, delegation_counter, delegation_identity,
                 query, governance_contract}              # AC-5/AC-6/AC-8 evidence; NO provider_allowlist
                 }                                        # override — context X.9 gate stays authoritative
  )
  -> response_dict mirrors canonical ProviderResponse fields (deepcopy-isolated)
```

Cognition-side interpretation (`_interpret_provider_response`): loud validation (Mapping;
non-empty str `provider_name`; str `output_text`; `model_name` str|None) → response-contract
outputs `{"output", "provider"{provider_name, model_name, metadata}}` (D-M5.3-4; raw_output
carriage deferred, no contract expansion).

Canonical properties:

| # | Property | Rationale |
|---|---|---|
| **D-M5.3-6 (recorded)** | Both X.9 gates fire on the wired delegated path (persona gate at `_invoke_provider`, provider gate inside `invoke_provider`); both read the same `context.metadata["governanceMetadata"]`, so persona-gate-pass ⇒ provider-gate-pass — one governance derivation, two consumers, unchanged | Single governance derivation (D-5); no new governance system (AC-11) |
| **D-M5.3-7 (recorded)** | The transport performs NO retry/fallback of its own: policies resolve inside the host runtime (`request.metadata` carries none; defaults zero/empty) | Retry/fallback remain host authority (AC-4); the delegated path adds no second retry authority |
| **D-M5.3-8 (recorded)** | `actor_type` carriage uses the contract value (`"persona"`); identity-less transport calls are impossible on this path (the host always materialises counter+identity before injection) | D-8 §9.6 loud materialisation gate; echo-drift gate presumes identity carriage |
| (recorded) | Mode B (`cognition cognition run`) is NOT wired to a transport: `execute_delegation` defaults `provider_transport=None` and no CLI caller passes one — Mode B retains the prompt-producing stub path byte-identically. Mode B provider routing was recorded as O-1 in the M.5.2 report; it remains unwired and is now pinned by `TestModeBStubPath` | S7 acceptance: "Mode A preserved, Mode B functional"; Mode B execution wiring is a future ruling, not an M.5.3 objective (the directive wired the delegated workflow path) |

---

## 5. Validation Report

### 5.1 Scoped validation — GREEN

Direct pytest over the full Batch-M surface (S1–S8 unit+golden+integration+dark, M.5.1,
M.5.2, the new M.5.3 suite, and the three Batch-M contract suites):

> **597 passed, 0 failed** (32.7s; warnings are the pre-existing `utcnow` deprecations)

Sequence discipline: stub-path smoke FIRST (S1 guard + S7/S8 golden+integration + M.5.2 =
73 passed, stub branch byte-identical before any test amendment); then the pre-amendment
failure census (26 failures + 1, all in the enumerated amendment set); then amendments;
then full scoped green. The M.5.2 assembly suite passed unchanged throughout (27 tests)
— the M1 refactor preserved assembly behaviour exactly.

### 5.2 Full-suite regression — GREEN per-file classification

Runner configuration per the ratified M.4 terminal configuration
(`FASTLANE_SLA_SEC=8 ./scripts/chord-test-all --max-workers 4 --only-failures`):

> Run 1: **17,984 passed, 2 failed, 2 timed out, 17 standing skips** (612.3s)
> Run 2: **17,944 passed, 1 failed, 7 timed out, 17 standing skips** (654.2s)

Every non-green item was re-run standalone and classified. **No failure is attributable to
the M.5.3 mutations except the expected XM8 manifest drift (M5), which was re-pinned and
verified:**

| Item | Runs | Standalone result | Classification |
|---|---|---|---|
| `tests/mvp/test_xm8_lockdown.py` — manifest hash drift on `chorais/runtime/persona_executor.py` | Run 1 FAILED (only this + env) | After M5 re-pin: green (2 tests + 402 subtests) | Expected amend-and-ratify drift from M2 (S4/S7 precedent); re-pinned with `m5s3_re_pinned` provenance |
| `tests/verification/test_providers_dark.py::test_dark_ollama_missing_model_config` | Both runs FAILED | Reproduced standalone: the dark test expects the offline `[ollama:missing_config]` path but the user's Ollama is now live on `localhost:11434` (404 → `[ollama:http_error]`) | **Environmental, pre-existing test-robustness gap** — the M.5.2 baseline passed only because no local Ollama was running. Recorded §8 O-2 for the tech lead; NOT mutated (outside M.5.3 authority) |
| `tests/full_pipeline/test_deterministic_replay_x499.py` | Run 1 FAILED; Run 2 passed | Green standalone (identical config) | The documented x499 load-flake (S5 precedent); not code-related |
| `tests/full_pipeline/test_full_pipeline_regression_suite_x4914.py`, `tests/mvp/test_xm8_lockdown.py`, `tests/golden/governance/test_x8134…`, `test_x8135…` ×2, `test_x8136…`, `tests/unit/test_query_propagation_x10.py`, `tests/unit/test_registry_contract_matrix_runner_integration_x78.py` | TIMEOUTs at the runner's 30s per-file boundary | All 7 green standalone (54 tests + 179 subtests, 58.8s combined) | Load-margin artefacts: these files sit near the 30s boundary; the machine now carries the live Ollama workload, pushing them over. Not mutation-related (all passed in Run 1 except xm8/x4914) |

**Test-count accounting:** M.5.2 terminal 17,982 passed + 17 standing skips → M.5.3 adds
exactly **23 new tests** (the new suite; one S3 test renamed in place, zero removed, zero
weakened). The runner's executed-count deltas across the two runs are explained entirely by
the timeout exclusion of the boundary files listed above (per-file standalone runs are the
authoritative census). All 30 amended tests are enumerated in §7; every amendment is
strictly stronger than the superseded assertion.

### 5.3 Classes delivered

Unit + integration + golden + dark (minimum per the authorisation package), plus
determinism and authority-evidence tests: all classes present in §3/M3 and green in §5.1.
Provider absence, provider failure, governance rejection, and identity/replay preservation
scenarios: all tested (AC-12).

---

## 6. Rollback Verification

No destructive git operations (standing rule). The stage is two production-file
modifications, one new test file, test amendments across 8 files, one manifest amendment,
and one runner artefact; rollback is a reverse-apply of exactly M1–M6:

1. **`cognition/engine/runtime.py` (M1).** Reverse-apply: remove the `provider_transport`
   parameter and provider branch from `execute_delegation` (restore the inline
   `result = self.execute_persona_only(...)` sequence and the single
   `DelegationResponse(...)` construction); delete `_interpret_provider_response`; inline
   `_assemble_provider_request_artefact` back into `assemble_provider_request` (restore the
   docstring context).
2. **`chorais/runtime/persona_executor.py` (M2).** Reverse-apply: remove the
   `deepcopy`/`invoke_provider` imports; remove the transport construction + kwarg passage
   in `_execute_via_delegation` (restore the two-line `_invoke_cognition_delegation(envelope)`
   call); restore `_invoke_cognition_delegation`'s pre-M.5.3 signature and docstring; delete
   `_build_delegation_provider_transport` and `_delegated_provider_execution`; restore the
   `_delegation_provider_response` docstring's prior wording.
3. **`tests/test_hitl_3_batch_m_m5s3_provider_execution.py` (M3).** Pure addition — delete
   the file.
4. **Test amendments (M4).** Reverse-apply per file: restore the pre-amendment harness
   blocks (hub without `.providers`/`runtime_backend`, contexts without `provider_context`),
   the original S3/S4/S6 assertions and test name, and the M.5.2 harness. The
   `_RuntimeProviderBackend`/`_ProvidersRegistryStub` classes are per-file pure additions —
   delete them. (The dirty tree carries the standing pre-existing uncommitted tranche work,
   so `git checkout HEAD --` is NOT a valid rollback path for these files — reverse-apply is
   authoritative per the ratified S5 git-HEAD-drift caveat.)
5. **`tests/fixtures/mvp/lockdown_manifest.json` (M5).** Reverse-apply: restore the
   `files` pin hash `62704827…5479` and remove the `m5s3_re_pinned`/`m5s3_note` entries.
6. **Runner artefacts (M6).** Delete `tests/results/HITL-3/Batch-M/testsuite-m5s3.json`.

Post-rollback verification path: re-run §5.1's scoped set (expect 574 passed, i.e. minus
the 23 M.5.3 tests) and confirm git shows only the pre-existing workspace state.

---

## 7. Evidence Re-Baselining Appendix

**Mandated by D-M5.3-1 (Decision 1, RATIFIED):** identification of all amended S3/S4/S6
evidence and the architectural assumptions retired by the provider-execution wiring.

### 7.1 Amended evidence (30 tests across 8 files)

| File | Tests | Amendment class |
|---|---|---|
| `tests/golden/test_hitl_3_batch_m_s3_delegation_golden.py` | `test_authorised_persona_executes_through_bridge`, `test_delegated_result_round_trips_query_and_identity`, `test_delegated_path_invokes_no_provider_backend` → **renamed** `test_delegated_path_invokes_provider_backend_once`, `test_delegation_output_is_deterministic_for_fixed_inputs`, `test_cluster_fans_out_through_delegation_seam`, `test_mixed_cluster_delegates_only_authorised_persona` | Harness (all 6) + assertion re-baselining (3: query/identity round-trip now evidenced via provider carriage; no-backend premise inverted to invokes-once; cluster output = provider-mediated winner) |
| `tests/integration/test_hitl_3_batch_m_s3_delegation_integration.py` | `test_hub_registered_engine_model_resolves_and_delegates`, `test_hub_registered_chord_persona_ir_materialises`, `test_real_bridge_envelopes_hydrate_faithfully`, `test_cluster_arbitration_shape_unchanged` | Harness (all 4) + output-assertion re-baselining (2: stub payload JSON → provider-mediated output; the chord-materialised `persona_id` lower-case observation is superseded on the provider path) |
| `tests/dark/test_hitl_3_batch_m_s3_delegation_dark.py` | `test_require_explicit_with_flag_delegates` | Harness + premise inversion (`call_count == 0` → runtime backend invoked once; in-process adapter asserted untouched) |
| `tests/golden/test_hitl_3_batch_m_s4_determinism_identity_golden.py` | All 7 `_EnvelopeCapture`/`_delegating_executor` tests | Harness only — D-8 envelope shapes are identical on both paths, so every identity/counter/echo/determinism assertion holds verbatim |
| `tests/integration/test_hitl_3_batch_m_s4_determinism_identity_integration.py` | All 7 `_EnvelopeCapture` real-bridge tests | Harness only (same reason) |
| `tests/dark/test_hitl_3_batch_m_s4_determinism_identity_dark.py` | `test_failed_crossing_consumes_its_ordinal_and_retry_advances` | Harness only (retry leg exercises the real bridge; per-attempt ordinal semantics unchanged — D-M5.3-4/S4 per-attempt counter ruling intact) |
| `tests/test_hitl_3_batch_m_m5s2_request_assembly.py` | `test_real_delegated_envelope_feeds_assembly_with_identity_echo` | Harness only + docstring premise note (the request-envelope and assembly assertions are unchanged) |
| `tests/integration/test_hitl_3_batch_m_s6_renderer_query_integration.py` | `test_delegation_query_projects_to_renderer_user_section`, `test_lineage_is_verbatim_never_stripped`, `test_lineage_holds_for_every_prompt_the_engine_builds` | Harness + evidence-surface relocation: lineage is now proven at the provider egress (the rendered prompt the backend received) instead of the stub result payload; DR-S6-2 intent unchanged |

**No weakening:** every amended assertion is strictly stronger (provider invocation asserted,
D-8 carriage into provider execution asserted, CR-08 carriage asserted, lineage asserted at
the egress). Surviving surfaces verified untouched: all Mode B (S5/S7/S8 — transport never
passed → stub byte-identical), direct-facade callers, canned-drift-envelope dark tests,
in-process/default-green tests, malformed-rules dark tests, X.9-refusal tests.

### 7.2 Retired architectural assumptions

| # | Retired assumption (prior evidence basis) | Superseding evidence |
|---|---|---|
| A1 | "The delegated path invokes no provider backend" (S3 golden `test_delegated_path_invokes_no_provider_backend`; S3 dark flag test; implicit in S4 identity tests' stub outputs) | D-M5.3-1 Option 1 (RATIFIED): authorised delegated execution has ONE behaviour — it invokes the host provider path. Absent-provider-execution was the recorded M.4/M.5-prior boundary, retired by M.5 tranche objective |
| A2 | "Harness execution contexts need no provider-context infrastructure" (S3/S4/S6 harness contexts omitted `provider_context`; delegated execution never reached `invoke_provider`'s first check) | The wired path consumes the host provider runtime, which requires the production infrastructure. Harnesses now carry `ProviderContext()` + a runtime providers registry — production parity in test scaffolding, NOT a production change (Decision 1 explicitly rejected infrastructure-conditional execution in the product code) |
| A3 | "The delegated result exposes the engine's internal prompt dict (`selected_output.prompt`) at Chorais" (S6 integration lineage extraction) | With provider mediation, the response is the model-mediated output; the builder-prompt carriage remains pinned at the M.5.2 assembly seam (unchanged golden tests) and the egress lineage (DR-S6-2 terminal projection) is now proven against the prompt the provider actually received |
| A4 | "The delegated response outputs are the stub `selected_persona_id`/`selected_output` payload" (S3 golden/S3 integration assertions) | The provider-backed response shape is the D-M5.3-4 contract (`output` + `provider` block). The stub payload shape is retained for Mode B and is now explicitly pinned by `TestModeBStubPath` |

---

## 8. Recorded Observations (record-only; no mutation performed)

| # | Observation | Evidence | Disposition |
|---|---|---|---|
| O-1 | Mode B is NOT wired to a transport: `execute_delegation(provider_transport=None)` default keeps the prompt-producing stub path byte-identical; no CLI caller passes a transport; `TestModeBStubPath` pins this. Mode B provider routing remains the O-1 question from the M.5.2 report (future governance-ingress design) | §4 recorded row; S7 acceptance constraints | Future ruling; not an M.5.3 defect |
| O-2 | `tests/verification/test_providers_dark.py::test_dark_ollama_missing_model_config` is environment-dependent: it assumes no local Ollama. With the user's Ollama live on `localhost:11434`, the missing-model scenario returns `[ollama:http_error] 404` instead of `[ollama:missing_config]` | §5.2 classification; standalone reproduction | RESOLVED post-pause — O-2 ruling applied: test amended to be scenario-agnostic (`OLLAMA_MODEL` neutralized hermetically via `monkeypatch.delenv`, closing the `OllamaClient` env-fallback leak; assertion now requires a loud `[ollama:...]` failure marker from the documented set `missing_config` / `http_error` / `curl_error` / `network_error` / `timeout`). Dark suite 7 passed under scenario (a). Provider clients untouched. See §11.1 |
| O-3 | The runner's 30s per-file timeout sits marginally above several large files (xm8_lockdown ~30s standalone); under parallel load with the live Ollama workload they time out spuriously. All 7 flagged files pass standalone | §5.2; run 1 vs run 2 variance | Runner-margin observation; future runner-tuning question, not mutation-related |
| O-4 | The X.9 persona gate admits ungoverned contexts (default-green); the CR-08 transport gate is therefore the enforcement point that prevents ungoverned delegated provider execution — gate ordering is: X.9 persona gate (allowlist) → CR-08 carriage gate → X.9 provider gate | Scratch verification + `test_ungoverned_context_refuses_delegated_provider_execution` + `test_governance_allowlist_mismatch_blocks_before_provider` | Recorded; CR-08 disposition confirmed operational |
| O-5 | `invoke_provider._ensure_response_identity` normalises response provider/model to the request's names, so the cognition-side interpretation always observes routing-consistent identity | `execution_runtime.py:239–252` | Pre-existing host guarantee, favourable to AC-6; recorded |
| O-6 | Stdlib personas materialise the manifest version form (`"1.0"`) as recorded in the M.5.2 report (O-3); the AC-9 trio resolves through the unscoped stdlib fallback (`resolve_reference` hub-miss → stdlib) with no hub registration | AC-9 tests; `resolve.py:289–317` | Pre-existing materialisation convention; recorded |

---

## 9. Ratified Decisions Applied

Applied as binding during this stage (ratified in-session per the M.5.3 directive thread):

| # | Decision | Implementation |
|---|---|---|
| **D-M5.3-1** | Option 1 RATIFIED (Decision 1): one behaviour — authorised delegated execution always invokes the provider path; no infrastructure-conditional execution; test amendments proceed; Evidence Re-Baselining Appendix required | `persona_executor.py:504–514` (always passes transport); §7 |
| **D-M5.3-2** | Transport consumes `invoke_provider`; `_build_provider_request` performs artefact→typed-ProviderRequest conversion | `persona_executor.py:858`; §4 |
| **D-M5.3-3** | Transport = plain callable `artefact → response dict` (R5 injection precedent); response mirrors canonical ProviderResponse fields | `persona_executor.py:755–787, :860–866` |
| **D-M5.3-4** | RATIFIED (Decision 2): outputs `{"output", "provider"{provider_name, model_name, metadata}}`; raw_output carriage deferred; no contract expansion; `governance_outcomes={}`, `traces=()`; no cognition wall-clock fields | `cognition/engine/runtime.py:245–259, :272–309` |
| **D-M5.3-5** | RATIFIED (Decision 3): identity/replay echo-drift check BEFORE execution; loud failure | `persona_executor.py:821–835`; `test_replay_echo_drift_fails_loudly_before_execution` |

New decision points arising from implementation (presented for ratification at pause, not
self-granted): the XM8 manifest re-pin (M5) under the amendment-and-ratify precedent, and
the recorded canonical properties D-M5.3-6/7/8 (§4).

---

## 10. Pause Statement

M.5.3 is complete and validated (unit / integration / golden / dark / determinism at
minimum, per the authorisation package; AC-1..AC-12 all evidenced in §1) and documented.
Per the M.5 authorisation:

> No stage may self-authorise the next. Pause upon completion for review.

**Paused.** Awaiting tranche review of this report (including the Evidence Re-Baselining
Appendix §7), the validation artefacts
(`tests/results/HITL-3/Batch-M/testsuite-m5s3.json`), the XM8 re-pin (§3/M5), and the
standing environmental observation (§8/O-2).

**Standing instruction honoured — real-LLM demonstration window:** the validation suite
proves real provider-mediated execution against the deterministic harness backend (S8
precedent: mock backends suffice for the M.5.3 suite). Before any live LLM call through the
new path (e.g. an Ollama demonstration of AC-1 against a real model), execution pauses for
the tech lead to confirm the Ollama endpoint is reachable — per the standing instruction,
`OLLAMA_ENDPOINT`/`OLLAMA_MODEL` are configured and `localhost` is not to be used. This
window is offered at the pause, not self-authorised.

**M.5.4 (Consensus and Governance Activation) is NOT self-authorised.**

---

## 11. Post-Pause Directives — O-2 Ruling Applied; AC-1 Real-Provider Demonstration

Executed subsequent to the §10 pause, under explicit tech-lead authorisation (the O-2
dark-test ruling, and "The ollama endpoint is available so run AC-1 demonstration now").
No production surface was mutated in this activity.

### 11.1 O-2 disposition — RULING APPLIED

The ruling established that the dark test must be scenario-agnostic: the loud-failure
contract holds whether (a) Ollama is not running or (b) Ollama is running and the requested
model is unavailable — a bad model cannot be loaded, so only the error class differs and
Ollama presence/absence is irrelevant to the test's soundness.

- `tests/verification/test_providers_dark.py::test_dark_ollama_missing_model_config`
  amended: `OLLAMA_MODEL` neutralized hermetically (`monkeypatch.delenv`) — the
  `OllamaClient` env fallback (`model=""` → `OLLAMA_MODEL`) can no longer leak a live model
  into the scenario — and the assertion now requires a loud `[ollama:...]` failure marker
  from the documented set (`missing_config` / `http_error` / `curl_error` / `network_error`
  / `timeout`) instead of one environment-specific class.
- Verified under scenario (a) (tech lead confirmed local Ollama stopped): **dark suite
  7 passed in 0.04s**. No provider client mutated — the O-2 fix is test-side only.

### 11.2 AC-1 demonstration — PASS (24/24 checks)

Per the standing instruction, `localhost` was never used
(`OLLAMA_ENDPOINT=http://192.168.68.86:11434/api/generate`, `OLLAMA_MODEL=gemma4:12b`; the
demonstration script hard-fails on a localhost endpoint). Evidence artefact (script source
+ full output):
`tests/results/HITL-3/Batch-M/m5s3-ac1-ollama-demonstration.txt`.

Structure: the delegated chain was executed **twice** with a fresh executor and fresh
runtime context per execution (delegation counter resets → identical D-8 identity inputs),
each crossing the real bridge into the real provider backend. Run 1 = AC-1 evidence;
run 2 = D-8 determinism comparison.

- **AC-1 (real provider-mediated response):** non-fabricated model output from
  `gemma4:12b` answering the query, visibly shaped by the analyst persona
  (`**Confidence:** 0.95`, `**Dissent:** None detected.`); not a prompt echo, stub marker,
  or placeholder; `bridge output == backend model output`; exactly **one real backend call
  per execution**.
- **D-8 determinism across fresh executions (4 checks):** delegation identity
  `6aae97bf…ac4c657` (64-hex), request envelope id `delegation-request-{identity}`, request
  `trace_hash`, and request payload **identical across both executions** — direct evidence
  that identical inputs produce identical bridge identities and request artefacts
  regardless of execution time. Response `trace_hash` varies with the probabilistic model
  output while the replay echo (`{delegation_counter: 1, delegation_identity}`) is
  identical — deterministic infrastructure and probabilistic output explicitly separated
  (R-2).
- **Carriage captured at the real backend:** the provider request carries the full
  delegation carriage (`actor_reference`, `actor_type`, `delegation_counter=1`,
  `delegation_execution_id`, `delegation_identity`, `delegation_stage_id`,
  `governance_contract` with `chorais-governance:1.0.0`) plus routing metadata
  (`provider`, `model`, `stream`) and the 7,392-char rendered prompt containing the query
  lineage.
- **Return path:** `PersonaResult` with `requested_provider=ollama`,
  `requested_model=gemma4:12b`, delegated metadata echoing `actor_reference=analyst@1.0.0`
  and `delegated=True`; response envelope `delegation-response-{identity}` of type
  `delegation.response`; X.9 persona and provider gates both fired (4 session-log lines);
  latency ≈ 1.2 s, `done_reason: stop`, `eval_count 59`.

### 11.3 Thinking-model observation (record-only; no mutation)

`gemma4:12b` is thinking-capable. Through the repo `OllamaClient`, the thinking channel
consumed the entire visible-response budget (`response=""` at `num_predict` 512 and 2048;
the client accumulates only the `response` field of the stream). The demonstration backend
therefore posts directly to `/api/generate` with `stream: false, think: false`, which
returns the visible response with `done_reason: stop` (`thinking_chars: 0`).
`cognition/provider/ollama.py` was **not** touched — outside M.5.3 mutation authority;
recorded for a future ruling on thinking-model response carriage.

### 11.4 Provider-config lineage finding (record-only)

Passing `provider_config.max_tokens: 2048` in `input_data` did **not** change the D-8
identity: delegated normalisation (`_normalize_request`) derives `provider_config` from
the **persona** (expansion), not from `input_data` — input-level provider config is
silently ignored on the delegated path. Because `execution_parameters` ARE hashed, the
identity reflects the persona-derived config, not caller-supplied overrides. Recorded as
a governance-relevant lineage observation; no mutation performed.

### 11.5 Status

Both post-pause directives complete. M.5.3 remains **PAUSED** under M-S7.
**M.5.4 is NOT self-authorised.**
