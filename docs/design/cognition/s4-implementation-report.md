# S4 Implementation Report — Determinism Identity Lifecycle (D-8)

| | |
|---|---|
| **Authority** | Calum (Tech Lead) |
| **Executor** | Zed (GC) |
| **Batch / Tranche** | HITL-3 / Batch M — M.4.4 Implementation Mode |
| **Stage** | S4 — Determinism Identity Lifecycle (sequencing: S1 → S2 → S3 → S6 → **S4**) |
| **Status** | COMPLETE — validation green — **PAUSED awaiting review** |
| **Date** | 2026-09-30 |
| **Authorisation** | M.4.4 execution plan (S1–S3, S6 accepted; advancement ruling "S3 closed — proceed to S6" then S6 acceptance ruling authorising S4, session log §16.25.1); D-8 FULLY RATIFIED (DR-1, 2026-09-29); delegation-counter scope **per scena execution**; cluster deferral ruling §16.25.2; M-S7 lifted for authorised S4 surfaces only |

---

## 1. Scope Executed

S4 executed exactly as authorised: the ratified D-8 concrete identity lifecycle
(readiness §9) implemented by **extension of `chorais/natos/execution_identity.py`**
(authorisation-package mutation surface) plus the seam wiring prepared at S3 and
the facade echo. Zero new production files (M-S10); the delegation contract
family is byte-untouched (frozen, S1) — the counter and identity ride the
approved permissive `runtime_metadata`/`replay_metadata` mappings.

The lifecycle as implemented:

```
Delegation authorised? (DR-S3: X.9 gate → DelegationProfile consult)
        ↓
Chorais assigns the delegation counter
(metadata top level — per scena execution, DR-1)
        ↓
Chorais computes the delegation identity over the §9.1 stable-field list
        ↓
Request carries counter + identity in runtime_metadata
        ↓
Request envelope id = "delegation-request-<identity>"   (§9.3, stable)
        ↓
Cognition echoes counter + identity verbatim into response replay_metadata
        ↓
Response envelope id = "delegation-response-<echoed identity>"
        ↓
Chorais validates the echo at dematerialisation (§9.4, loud on drift)
```

Success criteria check (readiness §9 + M.4.4 directive):

| Criterion | Status |
|---|---|
| §9.1 — identity over exactly the seven stable-field inputs (`DELEGATION_IDENTITY_INPUTS` pinned by test); runtime_metadata NOT an input (no circularity) | ✅ input-register test + every-input-discriminates test + recompute-from-request-fields test |
| §9.2 — wall-clock lifecycle values normalised out of the hash representation only; operational payloads untouched (x8133 `_stable_meta` precedent; M-S9) | ✅ datetime + lifecycle-dataclass normalisation tests; caller-payload non-mutation test |
| §9.3 — Chorais-assigned per-execution monotonic ordinal, analog to `tool_invocation_counter`, per scena execution (DR-1), assigned at delegation time, in response `replay_metadata` | ✅ monotonic-within-context / reset-per-fresh-context / ordering-through-real-bridge tests; per-ATTEMPT semantics verified against the ratified analog (`stage_executor.py:1076` increments before the try) — §5.4 |
| §9.4 — consumers: response `replay_metadata`; bounded-asset referencing under the scena seal (X.8.1.N) | ✅ echo validation at dematerialisation; D-7 recorded-artefact lookup-by-identity test (X.8.1.N sealing itself is future consumer work — §5.6) |
| §9.5 — fresh-hub guard (two fresh hubs + identical logical inputs ⇒ identical identity) + replay non-re-delegation assertion (D-7) | ✅ golden fresh-hub guard (extends the Q-M2.1-4 pattern); integration D-7 suite: recorded artefact validates and is consumed with the bridge booby-trapped shut, locatable by recomputed identity; guard non-vacuity dark-tested |
| §9.6 — identity computation failure ⇒ delegation fails loudly; no silent fallback, no default identity (M-S9) | ✅ typed loud failures (TypeError for type violations, ValueError for semantic ones — S1 secondary defaults); §9.6 materialisation gate; corrupt-counter tests at unit and through-execute level |
| D-8/DR-1 — counter scope per scena execution | ✅ fresh contexts restart at 1 (DR-1); one shared context advances 1, 2 across sequential persona executions |
| DR-S3 default-green — delegation engages only when authorised; default path untouched | ✅ default-path and unauthorised-profile tests assert the counter is never assigned |
| Cluster deferral (§16.25.2) — no new cluster-specific work | ✅ inherited S3 cluster regression tests stay green; counter placement proven leak-safe against the cluster metadata reader (keyed access only); no cluster scenarios added |
| M-S8 — no renames, no EE-1.0 changes | ✅ no symbol renamed; EE-1.0 untouched |
| M-S9 — preserve, canonicalise, or fail | ✅ identity values hashed, never normalised into payloads; normalisation is hash-representation-only |
| S1 import-direction guard — no new cognition→chorais/chord crossings | ✅ facade edits import nothing new; guard suite green in the full regression |
| Validation mandate — unit + integration + golden + dark at minimum | ✅ 67/67 scoped (§4.1) |
| Validation green (regression chain) | ✅ XM8 3/3 post-re-pin; golden census 348/348; cognition 3538/3538; full regression 17796/17796 (§4.2) |
| Rollback path documented | ✅ §6 |

---

## 2. Ruling Carriage

- **D-8 / DR-1 (FULLY RATIFIED).** The readiness §9 lifecycle is implemented
  as ratified: §9.1 inputs, §9.2 hash-representation exclusion, §9.3 counter
  (per scena execution), §9.4 consumers, §9.5 guards, §9.6 loud failure.
- **S1 secondary defaults (approved 2026-09-30).** `TypeError` for type
  violations, `ValueError` for structurally-valid-but-semantically-invalid
  values throughout `compute_delegation_identity` and the counter path.
- **M-S9.** Normalisation affects the hash representation only — the caller's
  context values, execution parameters and payloads are never mutated
  (test-pinned). Loud failure on corrupt counter state and on materialisation
  without identity — no silent fallback identity.
- **DR-S3 (default-green binding clarification).** The counter is incremented
  only after profile authorisation; every unauthorised/blocked path never
  touches it (test-pinned).
- **R10 / S3 report §5.5 closure.** The S3-recorded observation that request
  envelope ids were deliberately uuid-pending-S4 is now closed: the request
  envelope id is `delegation-request-<identity>` (stable, replay-derivable).
- **Cluster deferral (§16.25.2, binding).** No cluster-specific
  implementation or test scenarios were added. The inherited S3 cluster
  fan-out regression tests stay green (regression, not cluster work). The
  counter's placement was verified leak-safe against the cluster executor's
  metadata reader (keyed access only) — surfaced in §5.3, logged deferred.
- **D-7 (replay does not re-delegate).** Implemented as the §9.5 assertion:
  the recorded cognitive result is consumed through the authoritative
  dematerialisation validation with the bridge shut; identity-stable lookup
  proven (design §10).
- **Latent-concern discipline.** Nothing here re-opens S3/S6 concerns; the
  two stale S3 pins were amended per the S6 smoke-amend precedent (§5.1/§5.2,
  ratification requested).

---

## 3. Mutation Inventory

### Production (3 files, all extended — zero created)

| # | File | Mutation | Nature |
|---|---|---|---|
| 1 | `chorais/natos/execution_identity.py` | **Extended** (authorisation-package S4 surface) | Delegation-identity section: `_LIFECYCLE_HASH_SENTINEL`, `_normalise_lifecycle_stamps` + `_stable_value` (x8133 `_stable_meta` mirror), `DELEGATION_IDENTITY_INPUTS` (§9.1 register), `compute_stable_values_hash`, `compute_delegation_identity` (sorted components + canonical JSON + sha256, mirroring `ExecutionIdentity.create`; §9.6 typed loud failures). Stays stdlib-only. |
| 2 | `chorais/runtime/persona_executor.py` | **Extended** (S3 seam surface) | `_next_delegation_counter` (per-scena-execution ordinal; metadata top level; §9.6 loud on corrupt state); `_build_delegation_request` hoists `context_values`/`execution_parameters` locals, assigns counter, computes identity, carries both in `runtime_metadata`; `_materialise_delegation_request` gains the §9.6 identity gate and the stable `delegation-request-<identity>` id (closes S3 §5.5); `_dematerialise_delegation_response` gains the §9.4 replay-echo validation (after the existing `echoes()` check); `uuid4` import removed (no unique ids remain on this path). |
| 3 | `cognition/engine/runtime.py` | **Extended** (S3 facade surface; TAB indentation preserved) | `execute_delegation` builds `replay_metadata` by echoing the request's `delegation_counter`/`delegation_identity` verbatim (no re-derivation — S1 crossing freeze); `_delegation_response_envelope` derives the response id from the echoed identity, keeping the operational uuid4 fallback for identity-less (non-seam) responses. |

### Test (4 new, 2 amended)

| # | File | Area |
|---|---|---|
| 4 | `tests/unit/test_hitl_3_batch_m_s4_determinism_identity_unit.py` | Identity determinism + §9.1 input register + every-input discriminates + insertion-order independence; §9.2 wall-clock/lifecycle normalisation + caller non-mutation; counter lifecycle (monotonic, reset, default-green, unauthorised-green, placement); seam carriage + recompute-from-request-fields (no hidden inputs) + governance/query non-leak; stable envelope ids + §9.6 materialisation gate; typed failure semantics (10 tests) + counter corruption; replay-echo validation incl. the pre-S4 no-pair compatibility path (37 tests) |
| 5 | `tests/golden/test_hitl_3_batch_m_s4_determinism_identity_golden.py` | §9.5 fresh-hub guard through the real bridge (identities + request/response envelope ids equal; non-vacuity via execution_id drift); §9.3 counter ordering through the real bridge (shared context 1→2; fresh context 1→1); §9.4 facade echo verbatim + response id from echoed identity; delegated-output determinism across fresh hubs; default-green untouched (8 tests) |
| 6 | `tests/dark/test_hitl_3_batch_m_s4_determinism_identity_dark.py` | §9.4 replay-echo enforcement through full execute (counter drift / identity drift / empty echo / dropped counter → loud); §9.6 loud failures through execute (corrupt + bool counter); materialisation without identity through the seam; counter integrity under adversity (X.9-blocked never consumes; missing execution identity consumes nothing; failed crossing consumes its ordinal per the ratified analog — §5.4); typed function-level failures; §9.5 guard non-vacuity (14 tests) |
| 7 | `tests/integration/test_hitl_3_batch_m_s4_determinism_identity_integration.py` | End-to-end carriage over the real bridge: replay_metadata echo, provider_metadata non-leak, JSON persistence round-trip; §9.5 fresh-hub guard integrated; D-7: recorded artefact validates/consumes without re-delegation (bridge booby-trapped) + identity-stable lookup + `raw_output['delegation_response']` recording property; counter scoping across sequential personas on one shared context (8 tests) |
| 8 | `tests/unit/test_hitl_3_batch_m_s3_delegation_unit.py` | **Amended** (S6 smoke-amend precedent; ratification requested — §5.1): `test_full_field_mapping` runtime_metadata assertion extended from the exact-equality pin `{"provider","model"}` to keyed assertions plus `delegation_counter == 1` and a 64-hex identity check; `_response` helper gains request-aware replay echo (mirrors the real facade) so `test_valid_response_dematerialises` passes the new §9.4 validation |
| 9 | `tests/integration/test_hitl_3_batch_m_s3_delegation_integration.py` | **Amended** (same precedent — §5.2): `test_envelopes_round_trip_through_json` request now carries the D-8 pair (computed via `compute_delegation_identity`) so it passes the §9.6 materialisation gate; asserts the identity-derived request envelope id and the facade replay echo |

### Governance artefacts (this stage)

| # | Artefact | Note |
|---|---|---|
| 10 | `tests/fixtures/mvp/lockdown_manifest.json` | XM8 re-pin for `chorais/runtime/persona_executor.py` (`ee56a8e4…` → `62704827…`) with the `rebaseline.s4_re_pinned` record + `s4_note` — manifest updated in place (never overwritten from git HEAD; S3 incident precedent honoured) |
| 11 | `docs/design/cognition/s4-implementation-report.md` | This report |
| 12 | `conversation_history/HITL-3/Batch-M/session-log.md` | §16.25.3 S4 execution record |

### Results artefacts (this stage)

- `tests/results/HITL-3/Batch-M/s4-validation.json` (scoped, final code state)
- `tests/results/HITL-3/Batch-M/s4-xm8-repin.json` (3 green — post-re-pin)
- `tests/results/HITL-3/Batch-M/s4-golden-census.json` (348 green)
- `tests/results/HITL-3/Batch-M/s4-cognition-regression.json` (3538 green)
- `tests/results/HITL-3/Batch-M/testsuite-M4.json` (tranche aggregation — final code state, 17796 green)

---

## 4. Validation Report

### 4.1 Scoped S4 validation — GREEN

`FASTLANE_SLA_SEC=8 chord_test_runner --pattern "test_hitl_3_batch_m_s4_*.py"`:
**67/67 passed** (unit 37, dark 14, golden 8, integration 8), 0 failed,
0 timeout, 0 errors. Run at the final code state (golden = happy paths,
dark = failure modes and bad inputs — actively both).

### 4.2 Regression chain — GREEN

| Run | Scope | Result |
|---|---|---|
| Batch-M S1/S2/S3/S6 suites (pre-check) | all 12 batch-M suite files | **210 passed** (S1/S2/S6) — then S3 unit+integration re-run at final state: **115/115** including the 67 S4 tests |
| XM8 lockdown | `tests/mvp/test_xm8_lockdown.py` | **3 passed + subtests — post-re-pin green** (`persona_executor.py` re-pinned `ee56a8e4…` → `62704827…`; `execution_identity.py` and cognition surfaces verified NOT manifest-pinned before mutating) |
| Golden census (DR-2) | `tests/golden` (63 files) | **348/348 passed** — 340 + exactly the 8 new S4 golden tests; no drift |
| Cognition regression | `tests/cognition` (130 files) | **3538/3538 passed** — unchanged |
| Full regression | whole `tests` tree, 4 workers | **17796/17796 passed**, 0 failed, 0 errors, 17 standing skips |

Full regression delta vs the S3-recorded evidence (17729): **+67 = exactly
the new S4 tests**. x499 passed within the run (stochastic latent concern —
no action, per the standing disposition). No new worker-saturation or
fastlane-SLA behaviour was observed (the S2 observations remain recorded,
non-blocking).

---

## 5. Recorded Observations

### 5.1 S3 unit stale-pin amendments — RATIFICATION REQUESTED

Two S3 unit pins predate the ratified S4 counter carriage:

1. `test_full_field_mapping` pinned `request.runtime_metadata == {"provider":
   "openai", "model": "gpt-4"}` (exact equality). Amended to keyed provider/
   model assertions plus `delegation_counter == 1` and a 64-hex identity
   check, with the ruling chain cited in-line (D-8 §9.3 / DR-1; S3 report
   §5.5 recorded the envelope-id half of the same deferral).
2. `test_valid_response_dematerialises` built its response with empty
   `replay_metadata` — the pre-S4 facade shape. The real facade now echoes
   the pair (§9.4), so the harness `_response` helper was made request-aware
   to mirror the real facade echo.

Both amendments are additive/no-assertion-weakened in the S6 sense; the S3
tests assert strictly more after amendment. **Ratification requested.**

### 5.2 S3 integration stale-pin amendment — RATIFICATION REQUESTED

`test_envelopes_round_trip_through_json` constructed a minimal
`DelegationRequest` without the D-8 pair and materialised it — now rejected
by the §9.6 materialisation gate (by design: no silent fallback identity).
Amended: the request carries a computed counter/identity pair; the test now
additionally asserts the identity-derived request envelope id and the facade
replay echo. **Ratification requested.**

### 5.3 Counter placement — sourcing decision (recorded for ratification)

The readiness §9.3 does not fix a storage location. The working-design
candidate (`metadata["runtime"]`) was **disproven during implementation**:
`_initialize_context` (`persona_executor.py:205-209`) wholesale-replaces
`metadata["runtime"]` on every persona execution — it is a
per-persona-execution snapshot, not a per-scena-execution container, so a
counter placed there could never advance past 1 (repro'd empirically before
choosing). Implemented placement: **metadata TOP level** (`metadata
["delegation_counter"]`), which persists across all persona executions
sharing one execution context — exactly the DR-1 scope.

Leak-safety re-verified for the top-level placement: X.9 metadata builder
reads only `metadata["governanceMetadata"]`; `_normalize_request` never
embeds context metadata; `scena_runtime.py` never reads context metadata;
the cluster executor uses keyed metadata access only
(`persona_irs`, `cluster`, `runtime`); `response.metadata` is the controlled
delegation wrapper. The counter therefore cannot leak into governance
metadata, in-process provider payloads, scena canonicalisation inputs, or
arbitration metadata — and the full-regression golden census (348, no drift)
empirically confirms no scena-hash influence on any default-path surface.
Cluster-side counter behaviour is **deferred per §16.25.2** (inherited
cluster tests stay green; no cluster scenarios added).

### 5.4 Counter consumed per issued attempt — semantics note

The dark test initially asserted that a failed bridge crossing "consumes
nothing"; implementation evidence disproved this reading of §9.3. The
ratified analog — `tool_invocation_counter` — is per-ATTEMPT:
`stage_executor.py:1076` and `tool_invoker.py:226` increment the counter
**before** the invocation try. Implemented identically: the counter is
assigned when the delegation request is built (assigned at delegation time,
§9.3), before the outcome is known. Consequence: a failed crossing consumes
its ordinal and the retry advances — every ISSUED delegation request carries
a distinct (execution, counter) identity, which is the replay-correct
property (a failed request envelope and its retry never share an identity or
envelope id). Test rewritten to pin the ratified-analog semantics. Recorded
for ratification alongside the rest of §9 (already covered by the D-8
ratification; this records the concrete interpretation).

### 5.5 XM8 re-pin — one surface

`chorais/runtime/persona_executor.py` is the only manifest-pinned S4 mutation
surface. Re-pin recorded in `rebaseline.s4_re_pinned` (from/to + note);
manifest updated in place from live state — the S3 recovery lesson
(never overwrite from git HEAD) was honoured; post-re-pin lockdown 3/3 green.
`chorais/natos/execution_identity.py` and all cognition surfaces are not
manifest-pinned (verified by grep before mutating).

### 5.6 M.5 boundary unchanged; D-7/X.8.1.N consumer note

No engine deficiency was touched: fabricated execution, absent provider
execution, inert consensus/arbitration, adapter hardcoding, hydration loss,
authored-semantic activation all remain M.5 (Ruling 11). One forward note:
§9.4's second consumer — bounded-asset referencing under the scena seal
(X.8.1.N) — is future consumer work; S4 delivers the identity and the
recorded artefact (lookup-by-identity proven), not the seal-side binding.

---

## 6. Rollback Verification

Rollback is a reverse-apply of the documented mutations; no persisted-format
change exists (identity is computed, not stored canonically — the
authorisation-package rollback note holds).

| Step | Action |
|---|---|
| 1 | Revert `chorais/natos/execution_identity.py` — remove the delegation-identity section (sentinel, input register, `_normalise_lifecycle_stamps`/`_stable_value`, `compute_stable_values_hash`, `compute_delegation_identity`); the pre-existing `ExecutionIdentity`/hash helpers are untouched |
| 2 | Revert `chorais/runtime/persona_executor.py` — restore the uuid envelope id, remove the identity gate, the replay-echo validation, `_next_delegation_counter`, the counter/identity carriage, and the `compute_delegation_identity` import; re-add the `uuid4` import |
| 3 | Revert `cognition/engine/runtime.py` — restore `replay_metadata={}` and the uuid response envelope id |
| 4 | Revert the two S3 test amendments (§5.1/§5.2) to their pinned pre-S4 shapes |
| 5 | Restore `tests/fixtures/mvp/lockdown_manifest.json` — set the `persona_executor.py` pin back to `ee56a8e4…` and drop the `s4_re_pinned`/`s4_note` records |
| 6 | Delete the four S4 test files and the four `s4-*.json` result artefacts; re-run the full tree to regenerate `testsuite-M4.json` at the pre-S4 count (17,729) |
| 7 | Re-run: S3 suites, XM8 lockdown, golden census — expect green at the pre-S4 state (S3's uuid envelope ids and empty replay_metadata are again correct) |

No runtime state exists to roll back: the counter lives in the execution
context's metadata (transient per scena execution); no persisted artefact
format changed; delegation default-off is unaffected.

---

## 7. Behavioural Statement

For delegated executions (DelegationProfile-authorised only — DR-S3), every
request now carries the Chorais-assigned per-scena-execution delegation
counter and a computed delegation identity in `runtime_metadata`; request
envelope ids are `delegation-request-<identity>` (stable and
replay-derivable, closing the S3 §5.5 observation); the cognition facade
echoes the pair verbatim into `replay_metadata` and derives the response
envelope id from the echoed identity; the seam validates the echo loudly at
dematerialisation. Replay consumers can locate and validate recorded
delegation artefacts by recomputed identity without crossing the bridge
(D-7). For unauthorised or default-path executions the behaviour is
byte-identical to S3/S6 state: no counter is assigned, no identity is
computed, and the in-process provider path is untouched (default-green,
test-pinned). Identity inputs contain no wall-clock influence (§9.2, x8133
precedent) and all failures on the identity path are typed and loud (§9.6,
M-S9).

---

## 8. Status

**S4 COMPLETE. Validation green across the full chain (scoped 67/67; XM8
post-re-pin 3/3; golden census 348/348; cognition 3538/3538; full regression
17796/17796, delta = exactly the 67 S4 tests). PAUSED — S7 not started,
not self-authorised. Awaiting tech-lead review: ratification of §5.1/§5.2
(S3 stale-pin amendments), §5.3 (counter placement sourcing decision), and
§5.4 (per-attempt counter semantics record), then advancement to S7 per the
approved sequencing (S1→S2→S3→S6→S4→**S7**→S5→S8).**

---

**Prepared By:** Zed (GC)
**For:** Calum (figurativelycthulhu, tech lead)