# S2 Implementation Report — NATOS Delegation Kinds (V1-Only)

| | |
|---|---|
| **Authority** | Calum (Tech Lead) |
| **Executor** | Zed (GC) |
| **Batch / Tranche** | HITL-3 / Batch M — M.4.4 Implementation Mode |
| **Stage** | S2 — NATOS Delegation Kinds |
| **Status** | COMPLETE — validation green — **PAUSED awaiting review** |
| **Date** | 2026-09-29 |
| **Authorisation** | M.4.4 execution plan (sequential; S1 accepted by tech-lead review 2026-09-29; S2 authorised under M-S7-lifted surfaces) |

---

## 1. Scope Executed

S2 executed exactly as authorised: extension of NATOS **V1** with the
delegation kind family, in the single authorised mutation surface
`chorais/natos/natos_envelope.py`. No other stage was touched. No V2
mutation, no V3, no second delegation representation.

Success criteria check (directive):

| Criterion | Status |
|---|---|
| Delegation kind + types registered in V1 taxonomy | ✅ `NatosEnvelopeKind.DELEGATION`; `NatosEnvelopeType.DELEGATION_REQUEST` / `DELEGATION_RESPONSE` in a `# Delegation` group adjacent to `# Call` |
| V2 untouched (Ruling 1) | ✅ pinned by 4 integration tests (V2 enum == exactly its 9 pre-existing values; no delegation text; no V1 import) |
| NATOS kind conformance (schema validation) | ✅ unit + dark: construction, unknown-kind/type rejection, envelope schema |
| Versioning round-trip | ✅ golden: `set_version`/`get_version`/`validate_version_consistency`; versioned-abyss round trip; SDK hydrator round trips |
| All tested areas (unit, integration, golden, dark) | ✅ 71/71 scoped |
| Validation green | ✅ 71/71 scoped + full-suite rerun 2: 17626/17626 (three-run evidence chain, §4.2) |
| Rollback path documented | ✅ §6 |
| No behavioural runtime changes | ✅ none — see §7 |

---

## 2. Ruling Carriage

All rulings governing S2 are implemented and, where assertable, test-pinned:

- **R1 — NATOS taxonomy (tech lead, 2026-09-29).** Stage 2 extends **V1**
  (`chorais/natos/natos_envelope.py`), the richer ownership surface that
  participates in SDK hydration. **V2 untouched; no V3; no second delegation
  representation.** The tech lead's R1 clarification — that V2 in design and
  test structures exists primarily as a *versioning detection and
  verification capability* for future amendments, not as a substantive
  uplift to V1 — is recorded and is exactly why the delegation kinds were
  not placed in V2. Four integration tests pin V2's untouched state.
- **Q-M4-1 Option C.** NATOS is the inter-authority lingua franca at
  boundary granularity; boundary = NATOS, internal execution = native. This
  position is carried in the governance-lineage comment adjacent to the new
  type members, which records the payload identity decision: the NATOS
  payload for a delegation envelope *is* the D-3 boundary contract's
  canonical representation (`cognition.delegation` `to_dict()` output), not
  a mirror of it. NATOS begins at delegation materialisation and ends at
  cognition boundary handling (ADR-0092); cognition internals remain
  NATOS-free.
- **M-S8 — no renames.** Every pre-existing kind and type member is
  byte-identical; only two new type members and one new kind member were
  added. The test suite pins the pre-S2 counts (`PRE_S2_KINDS` 8→9,
  `PRE_S2_TYPES` 37→39) and adjacency to the `# Call` group.
- **M-S10 / R12 — mutation > extension > creation.** Zero new production
  files. Single-file production mutation.
- **Import-direction guard, rule 4.** `chorais/natos/**` contains zero
  `cognition` and zero `chord` imports — asserted; and whole-`chorais`
  crossing set remains ⊆ the frozen `CHORAIS_COGNITION_BASELINE` — asserted.
  S2 introduces **zero new crossings**.
- **Golden/dark clarification (tech lead, 2026-09-29):** golden = happy
  paths; dark = failure modes, bad inputs, errors. Implemented as such and
  actively tested both ways.

---

## 3. Mutation Inventory

### Production (1 file)

| # | File | Mutation | Nature |
|---|---|---|---|
| 1 | `chorais/natos/natos_envelope.py` | **Extended** (R1-authorised surface) | `NatosEnvelopeKind.DELEGATION = "delegation"` (placed after `CALL`); `NatosEnvelopeType.DELEGATION_REQUEST = "delegation.request"` and `DELEGATION_RESPONSE = "delegation.response"` in a new `# Delegation` group immediately after the `# Call` group, carrying the governance-lineage comment (Q-M4-1 Option C; R1; ADR-0092). Purely additive — all pre-existing members byte-identical. |

### Test (4 files, new)

| # | File | Area |
|---|---|---|
| 2 | `tests/unit/test_hitl_3_batch_m_s2_natos_unit.py` | Kind/type membership, M-S8 pre-S2 count pins (8→9 kinds, 37→39 types), adjacency to Call, prefix↔kind consistency, envelope construction, fragments version-consistency (15 tests) |
| 3 | `tests/golden/test_hitl_3_batch_m_s2_natos_golden.py` | Happy paths: payload = S1 contract `to_dict()` verbatim, JSON-layer sorted keys, canonical-hash determinism, versioning round-trip, SDK hydrator round trips (13 tests) |
| 4 | `tests/dark/test_hitl_3_batch_m_s2_natos_dark.py` | Failure modes: unknown kind/type `ValueError`, hydration parse-boundary → `None`, version-consistency violations, empty-payload equivalence (23 tests) |
| 5 | `tests/integration/test_hitl_3_batch_m_s2_natos_integration.py` | Package re-export identity, `create_typed_envelope_v1/v2` accept delegation types, `_get_envelope_kind` member return, VersionEnforcer fresh-instance + read-only singleton, full create→serialize→hydrate chain, crossing discipline (`chorais/natos/**` zero cognition/chord imports; whole-chorais ⊆ frozen baseline), R1 V2-untouched pin (20 tests) |

### Results artefacts (this stage)

- `tests/results/HITL-3/Batch-M/s2-validation.json`
- `tests/results/HITL-3/Batch-M/s2-full-regression.json` (run 1, contains the recorded contention failure, §5.1)
- `tests/results/HITL-3/Batch-M/s2-full-regression-rerun1.json` (8-worker saturation experiment, §5.2 — recorded, not adopted)
- `tests/results/HITL-3/Batch-M/s2-full-regression-rerun2.json` (**recorded regression evidence** — green, §4.2)

---

## 4. Validation Report

### 4.1 Scoped S2 validation — GREEN

`python3 chord/tools/chord_test_runner.py --test-dir tests --pattern "test_hitl_3_batch_m_s2_*.py" --json --output tests/results/HITL-3/Batch-M/s2-validation.json`

| Area | File | Tests | Result |
|---|---|---:|---|
| Unit | `tests/unit/test_hitl_3_batch_m_s2_natos_unit.py` | 15 | ✅ 15/15 |
| Golden | `tests/golden/test_hitl_3_batch_m_s2_natos_golden.py` | 13 | ✅ 13/13 |
| Dark | `tests/dark/test_hitl_3_batch_m_s2_natos_dark.py` | 23 | ✅ 23/23 |
| Integration | `tests/integration/test_hitl_3_batch_m_s2_natos_integration.py` | 20 | ✅ 20/20 |
| **Total** | 4 files | **71** | **✅ 71/71 (100%)** |

Coverage by mandated area: NATOS kind conformance — schema validation and
construction (unit), failure modes (dark); versioning round-trip (golden);
integration across package re-exports, SDK typed-envelope factories,
hydrator chain, crossing discipline and the R1 V2 pin (integration).

### 4.2 Full-suite regression — GREEN (three-run evidence chain)

| Run | Configuration | Result | Artefact |
|---|---|---|---|
| Run 1 | 4 workers, default SLA | 17625/17626 — 1 failure (`tests/verification/test_fastlane_cli.py`; §5.1 — **not an S2 regression**) | `s2-full-regression.json` |
| Rerun 1 | 8 workers, `FASTLANE_SLA_SEC=8`, `--only-failures` (tech-lead-directed config) | 17595/17600 + 4 file-level timeouts — CPU-saturation artefact (§5.2 — **recorded, not adopted**) | `s2-full-regression-rerun1.json` |
| Rerun 2 | 4 workers, `FASTLANE_SLA_SEC=8`, `--only-failures` | **17626/17626 passed — status pass** | `s2-full-regression-rerun2.json` |

Rerun 2 is the recorded regression evidence for S2: 1201 files, 17626
executed, 0 failed, 0 timed out, 17 skipped (the suite's standing
environment-conditional skips), 382.16s wall.

**x499 note:** `tests/full_pipeline/test_deterministic_replay_x499.py`
(x8133 family, latent-concern status per the S1 review) passed in every run
in which it executed — run 1, rerun 1 (not among its failure entries) and
rerun 2.

### 4.3 Crossing / guard checks (integration-asserted)

- `chorais/natos/**`: zero `cognition` imports, zero `chord` imports ✅
- Whole-`chorais` → cognition crossings: current set ⊆ frozen
  `CHORAIS_COGNITION_BASELINE` ✅
- New crossings introduced by S2: **zero** ✅
- R1 pin: V2 `NatosEnvelopeType` enum == exactly its 9 pre-existing values;
  no `"delegation"` text anywhere in V2; V2 does not import V1 ✅

---

## 5. Recorded Observations

### 5.1 Run 1 — fastlane CLI SLA contention failure (not an S2 regression)

The single run-1 failure was `tests/verification/test_fastlane_cli.py`: the
fastlane CLI SLA test (default 2.0s bound) measured a nested
`cognition.cli --provider local` invocation at **5.38s under 4-worker
parallel load**; the same invocation completes in ~1.2s isolated, where the
test passes. Evidence of zero S2 contact: the failing test exercises
`cognition/cli/**`, which contains **zero `chorais` imports** — it cannot
have been affected by a NATOS enum extension. Executor classification:
worker-load contention against the default SLA bound, in the same family as
the x499 load-sensitivity signature. Not a diagnosis trigger; rerun under
the tech-lead-directed SLA setting resolved it (rerun 2 green).

### 5.2 Rerun 1 — 8-worker configuration saturates this machine (recorded, not adopted)

The tech-lead-directed 8-worker configuration was executed faithfully
(`FASTLANE_SLA_SEC=8 --max-workers 8 --only-failures`). Result: **worse** —
4 file-level 30s timeouts on files that normally complete in 0.37–5.92s at
4 workers (`tests/full_pipeline/test_full_pipeline_regression_suite_x4914.py`,
`tests/golden/governance/test_x710_matrix_conformance_golden.py`,
`tests/test_golden_ingestion.py`,
`tests/test_hitl_3_batch_b_registry_inspect.py`) plus 2 failures in
`tests/integration/test_web_standalone_x27.py` (which passed at 4 workers in
run 1). Total wall time 367.5s vs 426.2s at 4 workers — the marginal
speedup came at the cost of timeouts, indicating CPU saturation rather than
multiplexing benefit on this machine. The S2 recorded evidence is therefore
the 4-worker rerun 2 (§4.2). The 8-worker data point is recorded for the
tech lead's runner-configuration decisioning; nothing was adopted or
rejected on the executor's authority.

### 5.3 Test-authoring fixes during golden authoring (test defects, not contract defects)

Three golden fixtures were corrected during authoring to conform to the
S1-accepted contract facts (contract behaviour was correct in all three
cases; no contract mutation resulted):

1. `DelegationResponse.memory_outputs` is `tuple[Mapping, ...]` — the
   fixture payload was corrected to a tuple of mappings (a bare dict raises
   `TypeError` per the S1-accepted contract).
2. Versioned-abyss consistency requires assigning the versioned reference
   back as the live `abyss_ref` before `validate_version_consistency()`
   passes — the fixture now does so.
3. Deterministic key ordering is guaranteed at the **JSON layer**
   (`to_json` serialises with `sort_keys=True`); `to_dict()` preserves its
   fixed insertion order by design — the sortedness assertion was moved to
   the parsed JSON output.

### 5.4 Latent observations (NOT pinned in tests; recorded for tech lead)

All three are pre-existing, uniform across kinds, and untouched by S2:

1. **SDK `_get_envelope_kind` permissive fallthrough:** unmapped type
   prefixes (`registry.`, `memory.`, `call.`, `abyss.`, `delegation.` — and
   any other non-`runtime.`/`language.` prefix) fall through to
   `NatosEnvelopeKind.OUTPUT`. Uniform behaviour for all such prefixes;
   delegation is not singled out. Recorded because a stricter kind mapping
   may be desirable in a future governance pass; not actioned.
2. **V1 kind registration carries no payload-content schema — for any
   kind.** Envelope-level schema validation exists (kind/type/fragment
   consistency); payload-content conformance is test-level (the golden
   suite pins the delegation payload as the D-3 contract's `to_dict()`
   verbatim). Uniform pre-existing property of the V1 envelope system.
3. **`EnvelopeHydrator` hydration ignores `envelope_version`.** Uniform
   across kinds; version enforcement lives in `VersionEnforcer` /
   `validate_version_consistency()` paths, which the golden suite does
   exercise.

Per the standing implementation rule, these are raised to the tech lead
rather than self-fixed; none blocks S2 closure.

---

## 6. Rollback Verification

All S2 mutations are **additive**; none modifies or deletes existing
behavioural code, members, or formats.

Rollback sequence (verified against the mutation inventory):

1. Remove the three added enum members (`NatosEnvelopeKind.DELEGATION`,
   `NatosEnvelopeType.DELEGATION_REQUEST`,
   `NatosEnvelopeType.DELEGATION_RESPONSE`) and the `# Delegation` comment
   group from `chorais/natos/natos_envelope.py` — restores the pre-S2
   taxonomy exactly (no schema deletions; all pre-existing members were
   byte-identical before and after).
2. Delete the four S2 test files (§3, items 2–5).
3. Delete the four S2 results artefacts.

No persisted formats, no golden fixtures, no snapshot artefacts, and no
behavioural surfaces were touched — rollback is complete at step 3 with no
residual state.

---

## 7. Behavioural Statement

**No behavioural runtime changes exist at S2 completion.** The bridge is
not yet expected to run. S2 is taxonomy only: the delegation kind family
exists in the V1 NATOS envelope system and is validated for conformance,
versioning round-trip, and V1/V2 separation; **no production caller
materialises the new kinds yet** — materialisation arrives with S3
(delegation materialisation), and de-materialisation with the cognition
boundary handler. No seam, CLI, replay, provider, or governance surface was
modified.

---

## 8. Pause Status

Per the M.4.4 execution plan: **executor PAUSED after S2.** This report,
the mutation inventory, validation results (including the three-run
regression evidence chain), recorded observations, and rollback
verification are submitted for tech-lead review. **S3 has not been
started** and will not be self-authorised.

---

**Prepared By:** Zed (GC)