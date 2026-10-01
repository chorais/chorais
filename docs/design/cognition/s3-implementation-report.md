# S3 Implementation Report — Delegation Seam & Facade Ingress

| | |
|---|---|
| **Authority** | Calum (Tech Lead) |
| **Executor** | Zed (GC) |
| **Batch / Tranche** | HITL-3 / Batch M — M.4.4 Implementation Mode |
| **Stage** | S3 — Chorais ↔ Cognition Delegation Seam (persona-gated) |
| **Status** | COMPLETE — validation green — **PAUSED awaiting review** |
| **Date** | 2026-09-29 |
| **Authorisation** | M.4.4 execution plan (S1, S2 accepted by tech-lead review; DR-S3 ruled 2026-09-29 and recorded in session log §16.21–16.22; S3 authorised under M-S7-lifted surfaces) |

---

## 1. Scope Executed

S3 executed exactly as authorised: the persona-gated delegation seam (D-1) in
`chorais/chorais/runtime/persona_executor.py` and the cognition-side facade
ingress (`execute_delegation`) in `cognition/engine/runtime.py`, wired through
the S1 contract family and the S2 NATOS delegation kinds. Two production
files mutated, both ruled surfaces. Zero new production files (M-S10; the
S1-approved creation `cognition/delegation/contracts.py` was consumed, not
extended).

Success criteria check (directive):

| Criterion | Status |
|---|---|
| DR-S3 flow: X.9 gate → DelegationProfile consult → authorised? | ✅ gate order preserved (test-pinned: refusal precedes delegation even when the profile authorises) |
| No ⇒ existing in-process provider path | ✅ default-green preservation test-pinned (backend invoked, no `delegated` flag, `persona.provider.invoke.ok` log) |
| Yes ⇒ DelegationRequest → cognition runtime → DelegationResponse | ✅ full `execute` delegation path green |
| Sub-ruling 1 — target identity = `actor_reference` | ✅ predicate matches the exact contract actor reference |
| Sub-ruling 2 — `max_depth` counts bridge crossings; 0 prohibits | ✅ predicate + tests |
| Sub-ruling 3 — `require_explicit` semantics | ✅ predicate + explicit-carrier tests |
| Sub-ruling 4 — exact string match | ✅ no namespace/prefix/hierarchy logic |
| Default (empty) profile ⇒ today's in-process path | ✅ binding clarification test-pinned |
| R5 activation — runtime-hub resolution, not replaced | ✅ bridge passes the hub; resolver's existing hub path resolves (integration-tested with engine `PersonaModel` and chord `PersonaIR` adapters) |
| Round-trip persona + cluster execution | ✅ golden: cluster fan-out through the seam; first-success arbitration shape unchanged |
| X.9 refusal path preserved (`PersonaProviderError`) | ✅ dark + integration |
| Echo validation (identity round-trip) | ✅ `echoes()` enforced at dematerialisation; drift fails loudly |
| NATOS materialisation/dematerialisation | ✅ request/response envelopes round-trip through the SDK hydrator (V1 shape fidelity) |
| All tested areas (unit, integration, golden, dark) | ✅ 76/76 scoped |
| Validation green | ✅ 76/76 scoped; cognition 3538/3538; golden census 333/333; XM8 3/3 + 409 subtests; full regression 17702/17702 (§4) |
| Rollback path documented | ✅ §6 |
| No behavioural runtime change when delegation is off | ✅ §7 |

---

## 2. Ruling Carriage

- **DR-S3 — Option (i), profile-authorised delegation.** The seam lives
  inside `_invoke_provider` immediately after the X.9 refusal block: gate →
  profile consult → branch. The X.9 gate was NOT hoisted out (direct-call
  tests in the x9/fastlane suites pin its position and behaviour); the
  delegation attempt is a new branch that returns `None` to fall through to
  the byte-identical in-process body.
- **Sub-rulings 1–4** implemented exactly as ruled; the composed
  authorisation predicate (documented here as the derived semantics):
  `max_depth ≥ 1` AND `actor_reference ∉ forbidden_targets` AND
  (`allowed_targets` empty OR exact match) AND (`require_explicit == False`
  OR explicit execution request present). Forbidden wins always. Default
  profile ⇒ in-process (binding clarification).
- **Explicit-request carrier (single, loud, testable):** a truthy
  `"delegation"` entry in the runtime context's `execution_flags` state
  container. This is the expansion-derived flags surface already populated
  from authored chord fields (`execution_flags` map → context), so authored
  artifacts can carry the request without new plumbing.
- **R4 — DelegationProfile is the policy owner.** The seam extracts the
  authored `governance_metadata['delegation']` rules map (ValueIR → Python
  via the existing module converter) and derives the profile through the
  **authoritative** `GovernanceProfile(delegation_rules=…).delegation`
  coercion — no second policy system, no second coercion. No authored
  policy ⇒ `None` ⇒ in-process.
- **R5 — registry resolution.** `_invoke_cognition_delegation` passes
  `runtime_hub=self._registry_hub`; `resolve_reference`'s existing
  runtime-hub path resolves the actor (activated, not replaced).
- **D-2 — actor reference, not embedded definitions.** The request carries
  `actor_reference` only; cognition resolves through the registry.
- **D-3 — contract placement + caveat.** Chorais imports
  `cognition.delegation` (the boundary contract family) and
  `cognition.engine.runtime` (the ruled receive point) — both documented
  boundary imports; see §5.1 for the guard-baseline consequence.
- **D-4 — values-in-context.** Memory VALUES travel in `request.context`
  (`memory_values`); `memory_references` carries only entries with an
  explicit stable identity (`id`/`ref`). Stores remain Chorais-owned;
  the response returns `memory_outputs=()` (M.5 #14).
- **D-5 — read-only governance envelope.** `governance_metadata` mirrors the
  exact derivation the X.9 gate consumes
  (`_build_x9_persona_provider_metadata`) — one governance derivation, two
  consumers; the facade maps it into the engine's `GovernanceContext` and
  may narrow/annotate but not widen.
- **D-7 — replay does not re-delegate.** Not exercised in S3; the response
  carries `replay_metadata={}` (minimal) pending D-8 in S4.
- **D-8 — S4 boundary respected.** Stable runtime metadata only (no
  wall-clock); envelope `id`/`created_at` remain uuid/now in S3 (recorded,
  §5.5); delegation counter and identity lifecycle land in S4 as ratified.
- **R3 — provider dispatch authority.** The delegated path invokes NO
  provider adapter and creates no parallel provider authority (§5.4).
- **M-S9 — preserve, canonicalise, or fail.** Query stored verbatim;
  malformed authored rules raise (never silently fall through); contract
  violations raise `TypeError`/`ValueError`; bridge failures surface as
  `PersonaExecutionError` with the underlying cause preserved.
- **M-S8 — no renames.** No existing symbol renamed in either production
  file; `_invoke_provider`'s existing 4-positional-argument call shape is
  preserved (new `persona_ir` is keyword-with-default) so every existing
  direct-call test site is untouched.
- **F2 — no third ExecutionContext.** The facade translates the
  DelegationRequest into the engine-native `ExecutionContext` one-way at the
  boundary.

---

## 3. Mutation Inventory

### Production (2 files, extended)

| # | File | Mutation | Nature |
|---|---|---|---|
| 1 | `chorais/chorais/runtime/persona_executor.py` | **Extended** (D-1 seam site) | `execute` passes `persona_ir` to `_invoke_provider`; `_invoke_provider` gains keyword-only `persona_ir=None` and the delegation branch immediately after the X.9 refusal block; eight seam methods (`_execute_via_delegation`, `_delegation_policy`, `_delegation_explicit`, `_delegation_authorised`, `_build_delegation_request`, `_materialise_delegation_request`, `_invoke_cognition_delegation`, `_dematerialise_delegation_response`, `_delegation_provider_response`); module-level `_delegation_jsonable` (frozen-contract → JSON-safe rendering); imports (`hashlib`, `Path`, `uuid4`, `Mapping`, NATOS envelope family). In-process body byte-identical. |
| 2 | `cognition/engine/runtime.py` | **Extended** (ruled receive point) | `execute_delegation(envelope, *, repo_root, runtime_hub=None)` — boundary handler: envelope-kind/type validation, `DelegationRequest.from_dict`, R5 hub-activated `resolve_reference`, engine-native `ExecutionContext` translation (`_delegation_execution_context`), `execute_persona_only`, `DelegationResponse` assembly, NATOS response envelope dict (`_delegation_response_envelope`, mirrors `NatosEnvelope.to_dict()` shape without importing chorais). Tab-indented to file convention. |

### Test (4 files new, 1 amended)

| # | File | Area |
|---|---|---|
| 3 | `tests/unit/test_hitl_3_batch_m_s3_delegation_unit.py` | Policy extraction (R4 coercion, loud malformed-value failures), DR-S3 predicate (all sub-rulings), request construction (identity derivation, verbatim query, D-4/D-5/D-8 field mapping), envelope materialisation/dematerialisation, facade envelope validation + context translation, delegated response assembly (40 tests) |
| 4 | `tests/golden/test_hitl_3_batch_m_s3_delegation_golden.py` | Happy paths: full-execute delegation (identity echo, query round-trip, no provider backend invoked, deterministic repeat), default-path preservation, cluster fan-out through the seam (pure delegated + mixed delegated/in-process with first-success arbitration intact) (8 tests) |
| 5 | `tests/dark/test_hitl_3_batch_m_s3_delegation_dark.py` | X.9 gate precedence over delegation, every unauthorised profile shape falls through to the in-process path, malformed authored rules fail loudly (M-S9), bridge failure surfacing (`PersonaExecutionError` + preserved cause), facade dark paths (empty/non-string query, bad memory references, non-mapping context) (21 tests) |
| 6 | `tests/integration/test_hitl_3_batch_m_s3_delegation_integration.py` | R5 hub activation (engine-model adapter, chord-IR materialisation adapter, unregistered actor), real-bridge envelope capture + SDK hydrator fidelity both directions, JSON-path hydration, X.9 refusal through full execute, cluster arbitration shape unchanged, default-path determinism unchanged (7 tests) |
| 7 | `tests/integration/test_hitl_3_batch_m_s1_contracts_integration.py` | **Amended** — `CHORAIS_COGNITION_BASELINE` gains the ruled S3 crossing (`chorais/runtime/persona_executor.py`), with the ruling chain cited in-line (§5.1) |

### Governance artefacts (this stage)

| # | Artefact | Note |
|---|---|---|
| 8 | `tests/fixtures/mvp/lockdown_manifest.json` | XM8 re-pin for the S3 surface + **recovery** (§5.2) — 403 pinned / 403 matching, rebaseline reconstructed |
| 9 | `conversation_history/HITL-3/Batch-M/xm8-manifest-recovery-s3.py` | Recovery script (audit trail for §5.2) |

### Results artefacts (this stage)

- `tests/results/HITL-3/Batch-M/s3-validation.json` (scoped, final code state)
- `tests/results/HITL-3/Batch-M/s3-cognition-regression.json` (3538 green)
- `tests/results/HITL-3/Batch-M/s3-xm8-repin.json` (post-re-pin pass)
- `tests/results/HITL-3/Batch-M/s3-golden-census.json` (333 green)
- `tests/results/HITL-3/Batch-M/testsuite-M4.json` (tranche aggregation — final code state, 17702 green)

---

## 4. Validation Report

### 4.1 Scoped S3 validation — GREEN

`FASTLANE_SLA_SEC=8 chord_test_runner --pattern "test_hitl_3_batch_m_s3_*.py"`:
**76/76 passed** (unit 40, golden 8, dark 21, integration 7), 0 failed,
0 timeout. Re-run at the final code state after the §5 payload-guard
hardening.

### 4.2 Regression chain — GREEN

| Run | Scope | Result |
|---|---|---|
| Cognition regression | `tests/cognition` (130 files) | **3538/3538 passed** |
| Golden census (DR-2) | `tests/golden` (61 files) | **333/333 passed** — no golden drift (delegation default-off confirmed non-invasive) |
| XM8 lockdown (DR-2 re-pin) | `tests/mvp/test_xm8_lockdown.py` | **3 passed + 409 subtests** — after re-pin; see §5.2 for the recovery incident |
| Full regression (run 1) | whole `tests` tree, 4 workers | **17702/17702 passed**, 0 failed, 0 timeout, 17 standing skips |
| Full regression (final state) | whole `tests` tree, 4 workers | **17702/17702 passed**, 0 failed, 0 timeout, 17 standing skips |

Full regression delta vs the S2-recorded evidence (17626): **+76 = exactly
the new S3 tests**. x499 passed within the run (stochastic latent concern —
no action). Import-direction guard (S1 integration) green with the amended
baseline (§5.1). Both mutated production files are diagnostics-clean.

---

## 5. Recorded Observations

### 5.1 S1 import-direction guard baseline amendment — DECISION REQUESTED

The S1 guard froze `CHORAIS_COGNITION_BASELINE` = the two CLI files. The S3
seam necessarily adds `chorais/runtime/persona_executor.py` to the
chorais→cognition crossing set (it imports `cognition.engine.runtime` — the
ruled ADR-0092 receive point — and `cognition.delegation` — the D-3 boundary
contract family). The guard's own rule 4 semantics permit growth "with an
explicit ruling"; the M.4.4 implementation directive (readiness §6 Stage 3,
D-1) is that explicit authorisation. The baseline was therefore amended
in-place with the ruling chain cited, and the S1 guard suite passes.

**Ratification requested:** confirm `chorais/runtime/persona_executor.py` as
a sanctioned standing chorais→cognition crossing (the delegation seam), or
re-scope the guard. No other crossing file changed; the
cognition→chorais/chord directions are untouched by S3.

### 5.2 XM8 lockdown manifest recovery incident — DISCLOSED, RATIFICATION REQUESTED

While re-pinning the S3 surface, the manifest was accidentally overwritten
from git HEAD, destroying the **uncommitted** M.1/M.2.1/x8133 rebaseline
state (the re-pin generations had never been committed). Recovery was
executed from evidence, not invention:

- Last-known-good audit (`xm8-hash-audit-post-repin-x8133.txt`): 403 pinned /
  403 matching, versions grammar/ebnf/ir = `HITL-3-BATCH-M`.
- The three ruled re-pin scripts in `conversation_history/HITL-3/Batch-M/`
  provided the rebaseline record text verbatim (M.1 closure note, M.2.1
  ruling, x8133 Closure Determination).
- `xm8-manifest-recovery-s3.py` rebuilt the manifest to the current accepted
  tree: **403 pinned / 403 matching**, the two ruled prunes
  (`chord/ir/inheritance.py`, the `__pycache__` pyc) applied, epochs advanced
  per the M.1/M.2.1 rulings, and a `recovery` record added that maps every
  re-pinned file (HEAD pin → live hash). Historical intermediate hash values
  are **not reproducible and were not fabricated**; the record says so.

Post-recovery verification: XM8 lockdown 3 passed + 409 subtests (the exact
pre-incident counts). **Ratification requested** for the recovered manifest
state; the recovery script is retained in the tranche folder as the audit
trail.

### 5.3 Delegated-path engine reality (recorded M.5 boundary — not repaired)

The bridge transports cognition **as it exists**. Through the delegated path
one can observe: prompt-level outputs (`selected_output` is the persona
prompt payload — fabricated execution, M.5 #7/#8); `trace_event_ids` empty in
`execute_persona_only` (trace drain); `adjudication_outcomes={}` and
`memory_outputs=()` (inert arbitration / memory persistence, M.5); frozen
`MappingProxyType` values inside engine prompt structures (which the bridge's
`_delegation_jsonable` renders faithfully as nested JSON rather than leaking
`repr` strings — the pre-fix leak was observed and corrected in the bridge
renderer; the engine-internal freezing itself is engine-internal and
untouched). None of these were repaired — M.4 wires; M.5 repairs.

### 5.4 Provider execution on the delegated path

No provider adapter is invoked on the delegated path (test-pinned:
`backend.call_count == 0`). R3 provider-dispatch authority remains untouched;
wiring provider execution into the delegated cognition flow (R2/CEIT
disposition) is M.5 successor work.

### 5.5 Envelope identity is not yet D-8-stable

Request/response envelope `id` uses `uuid4()` and `created_at` uses
wall-clock; `trace_hash` is the canonical payload hash. Deliberate: D-8's
stable identity lifecycle is ratified for S4. Delegation is default-off, so
no determinism surface changes (golden census green; default-path
determinism test-pinned).

### 5.6 Facade lifecycle

A fresh `CognitionEngineRuntime` is constructed per delegation call
(stateless-by-construction; avoids cross-execution ephemeral-memory bleed).
Per-call construction cost is an accepted S3 bring-up trade-off; pooling is
an implementation-mode performance note, not a design change.

### 5.7 Sourcing decisions pinned at the seam (documented for review)

- `repo_root` = `Path(__file__).resolve().parents[2]` (house precedent:
  `_resolve_repo_root` in `registry_contract_matrix_runner.py`).
- `execution_id` = `context.execution_id` else `context.request_id`, else
  loud `ValueError`. `stage_id` = `cluster_id` → `assembly_id` →
  `persona_id` → `"persona"`.
- Explicit-request carrier: `execution_flags["delegation"]` truthy.
- Delegated output text convention: `outputs["output"]` string when present,
  else canonical JSON of the outputs mapping (pinned in tests).
- Authored delegation rules key: `governance_metadata["delegation"]`
  (rules-map shape identical to `GovernanceProfile.delegation_rules`).

---

## 6. Rollback Verification

Rollback is a reverse-apply of the documented mutations; no data migration
exists.

| Step | Action |
|---|---|
| 1 | Revert `chorais/chorais/runtime/persona_executor.py` to its pre-S3 state (pre-S3 XM8 pin `21319373…` identifies the exact pre-S3 bytes; restore by removing the delegation branch, the eight seam methods, `_delegation_jsonable`, and the added imports — the in-process body was not modified) |
| 2 | Revert `cognition/engine/runtime.py` (remove `execute_delegation`, `_delegation_execution_context`, `_delegation_response_envelope`, restore the contracts import set and stdlib import block) |
| 3 | Revert the S1 guard baseline amendment (`tests/integration/test_hitl_3_batch_m_s1_contracts_integration.py`) |
| 4 | Restore `tests/fixtures/mvp/lockdown_manifest.json` to the pre-S3 rebaseline state via `xm8-manifest-recovery-s3.py`'s inverse (re-pin restored files, drop the S3 recovery record) |
| 5 | Delete the four S3 test files and the five `s3-*.json` result artefacts |
| 6 | Re-run: S1 guard suite, XM8 lockdown, golden census — expect green at the pre-S3 state |

Default-green guarantees behavioural rollback is trivial: with no authored
delegation rules the post-S3 execution path is byte-equivalent in behaviour
to pre-S3 (test-pinned), so a partial or full revert cannot strand delegated
state.

---

## 7. Behavioural Statement

With **no authored delegation rules** (the default for every existing
persona), execution is unchanged: same X.9 gate, same adapter lookup, same
`invoke_provider_backend` call, same logs (`persona.provider.invoke.ok`), same
result shape. Pinned by `TestDefaultPathPreserved` and the default-path
determinism test; confirmed by the full regression (17,702 green) and the
golden census (333 green, no drift).

Delegation engages **only** when a persona carries an authored
`governance_metadata["delegation"]` rules map whose derived
`DelegationProfile` authorises the crossing (DR-S3), and only after the X.9
gate allows the provider invocation. Delegated executions return the
cognition engine's persona-only result wrapped in the S1 response contract,
identity-echoed, visibly flagged (`provider_metadata["delegated"]`,
`persona.provider.delegated.ok` log line). Cluster fan-out, first-success
arbitration, and runtime loop states are untouched (integration-pinned).

---

## 8. Pause Status

**S3 COMPLETE. PAUSED.** No further stages begun (S6 not started). Awaiting
tech-lead review of:

1. S3 stage acceptance.
2. §5.1 — S1 guard baseline amendment (sanctioned delegation crossing).
3. §5.2 — XM8 manifest recovery ratification.
4. §5.3/§5.4 — confirmation that the recorded M.5 boundary (prompt-level
   outputs, absent provider execution, inert traces/arbitration/memory on the
   delegated path) stands for M.4.