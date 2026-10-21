# WU-8 — Contract Completion — Implementation Record

| Field | Value |
|---|---|
| Programme | ECOS-ecosystem-expansion |
| Tranche | ECOS-A — Stage & Action Semantics Unification |
| DECOR anchor | DECOR-ECOS.1 |
| Work unit | WU-8 — Contract Completion (commissioned by authority directive D2, 2026-10-16) |
| Scope basis | WU8-PLANNING-CHECKPOINT.md I-1/I-2/I-3/I-6 · ADR-0078 C1/C3 · WU-4 spec §4.3 |
| Status | COMPLETE — checkpoint to authority (Retirement Disposition Checkpoint next; WU-9 reserved) |
| Test record | `tests/results/ECOS/ECOS-A/WU-8-full-testrun.json` |

---

## 1. Scope Executed

Exactly the D2-commissioned four items. Nothing else.

| Item | Delivered | Where |
|---|---|---|
| **I-1** — X4 merger defect remediation | Input-fragment mutation/aliasing eliminated; merged-values drop fixed; duplicated report block removed; last-wins re-key documented and pinned by regression test | `chord/lowering/scena_merge.py` |
| **I-2** — C3 merge-evidence preservation into L2 | `CanonicalProvenance` (origins, merge_report, conflicts, inheritance_traces) attached to `CanonicalScena` at the L1→L2 bridge — outside the canonical semantic form | `chorais/scena/canonical.py` · `chord/bootstrap/chord_to_scena.py` · `chord/lowering/scena_provenance.py` |
| **I-3** — fabricated-default hashed projection records (C1 executed-side) | `CanonicalProjectionRecord {field, reason, digest_of_l1_form}` for `concurrency_determinism` (SC-1…7) and `replay_metadata` (RPL-1…8) — the L1 fields that die at the ScenaAST hop | same surfaces as I-2 |
| **I-6** — S3 bridge-half verification | Evidence-only (§5 below): Axis 1 fully carried L1→L3; Axis 2 and `binding_mode` are the precise residue — recorded, no code action | this record |

**Non-scope honoured** (D2 explicit exclusions): no orchestration-family work, no retirement execution, no XM8 reconciliation/refreeze, no envelope-evidence surfacing, no T2 propagation, no distributed-substrate contact, no v2-family implementation (`chord/pipeline_v2/*`, `chorais/runtime/*_v2.py` untouched), no G4-raising fields touched (`block_presence`, `implicit_entry`), no grammar/ADR/manifest/sentinel changes, no new entry points, no compatibility layers.

## 2. Files Modified

| File | Change | XM8 pin status |
|---|---|---|
| `chord/lowering/scena_merge.py` | I-1 remediation (§3) | not pinned |
| `chorais/scena/canonical.py` | Additive: frozen `CanonicalProvenance` + `CanonicalProjectionRecord`; optional `provenance` field on `CanonicalScena`; `to_dict()`/hash surface untouched | pinned — **already drifted pre-WU-8** (no new drift) |
| `chord/bootstrap/chord_to_scena.py` | Boundary attach: `replace(canonical, provenance=build_canonical_provenance(scena_ir))` after `canonicalise()` — single attach point covering both bridge entries | pinned — **already drifted pre-WU-8** (no new drift) |
| `chord/lowering/scena_provenance.py` | **NEW** — AO-2 lowering-side evidence builder | not pinned |
| `tests/unit/test_wu8_contract_completion_x8c1.py` | **NEW** — 20 tests (§6) | not pinned |
| `tests/fastlane/cli_diagnostics/test_cli_diagnostics_fastlane.py` | Scena dump digest updated + rationale comment | not pinned |
| `tests/fixtures/mvp/golden_artifact_fingerprints.json` | `canonical_scena.fingerprint` only | pinned — **already drifted pre-WU-8** (no new drift) |
| `ensemble/onboarding/examples/example{1,2,3}_basic,…/expected_canonical.json` | `canonical_scena_digest` only; `runtime_result_digest` verified **unchanged** | not pinned |

x140/x141 export gates verified untouched and green: the new module is in the `chord` package (outside the `chorais/runtime` API-freeze scope of `api_freeze_manifest.json`).

## 3. Obligations Landed (Concepts)

### I-1 — merger defect (pre-fix evidence, reproduced live before remediation)

```
input frag1 values after merge: {'a': 1, 'b': 2}      # mutation — merged values leaked into the input fragment
merged is frag1 block: True                            # aliasing — merged scena shares the input's block object
merged metadata when last fragment has no block: None  # drop — merged values silently lost
```

Remediation (root-cause, no shape change):

1. The four merged blocks (`MetadataIR`, `ProviderConfigIR`, `MemoryConfigIR`, `SafetyConfigIR`) are now **fresh objects built from the merged dicts and assigned unconditionally** — input fragments are never aliased or mutated, and merged values survive even when the last fragment carries no block.
2. The duplicated `merge_report`/`conflicts`/`inheritance_traces` assignment block (`:211–224` old) is assigned **once**.
3. The duplicate-stage-name **last-wins re-key** is documented at the merge site: the winning fragment's `StageIR` wholesale replaces the earlier one (fresh deep copy); the override is traced via `override_map`/`inheritance_traces` and `origins` point at the winning fragment.

No `merge_report` shape change; stages/`run`/evidence semantics unchanged.

### I-2 — canonical provenance carriage (C3)

- `CanonicalProvenance` (frozen): `origins`, `merge_report`, `conflicts`, `inheritance_traces` — deep-copied out of the merged L1 `ScenaIR` at the bridge; contents frozen (`MappingProxyType` mappings, tuple sequences).
- Attached at `canonical_scena_from_file_ir` **after** `canonicalise()` via `dataclasses.replace` — the single authoritative chain entry shared by `chord_to_scena` and execution-side context builders (WU-6 S7(b)).
- Attached for **all** scenas (`builder.py:476` runs every scena through `ScenaMerger`), so non-merged scenas carry truthful single-fragment provenance.
- `dataclasses.replace` preserves the field (frozen dataclass) — no silent evidence loss through downstream `replace` calls.

### I-3 — hashed projection records (C1, executed side)

- Record shape per ratified package §8: `{field, reason, digest_of_l1_form}`.
- `reason = "not_representable_in_L2_canonical_form"` for both projected fields.
- Digest = sha256 over canonical JSON (`sort_keys=True`, compact separators — the same convention as `CanonicalScena.structure_hash`) of the recursive JSON-able projection of the L1 form (`ConcurrencyDeterminismIR` dataclass fields incl. the deterministic `provenance` tag; `replay_metadata` ValueIR dict).
- Projected fields: `concurrency_determinism` (SC-1…7), `replay_metadata` (RPL-1…8) — exactly the two L1 contract fields with no L2 representation.
- **Deliberately not projected**: `block_presence` / `implicit_entry` (G4/C5-excluded from any record), `extends` (resolved at L1; parent chain already carried via `merge_report.parent_chain`).

### Design boundary (governance-controlled surface unchanged)

Provenance is **evidence carriage, not canonical form**: excluded from `CanonicalScena.to_dict()`, `serialise()`, `structure_hash()`, and `compute_hash()`. The canonical hash and all canonical goldens are unchanged. Diagnostic dumps built on `dataclasses.asdict`/`__dict__` walking **do** include provenance — recorded below as Expected Pin Drift with structural proof (§7).

## 4. I-6 — S3 Bridge-Half Verification (evidence-only)

Contract surface: WU-2 §2.1 / ADR-0094 §2 two-axis stage descriptor — semantic category `{provider, memory, persona, cluster, tool, custom}` (Axis 1, intent) × execution shape `{prompt, tool_call, decision, composite, terminal, error}` (Axis 2, mechanics). Obligation (WU-4 spec §3 S3 row): "§2.1 Axis 1+2 carried on L3 + §2.3 bridge obligation", scena half in WU-5 (§4.2.6), runtime half in WU-6 (§4.4).

**Axis 1 — CARRIED, L1→L3, lossless, single field, single lowering authority:**

| Layer | Carrier | Citation |
|---|---|---|
| L1 | `StageIR.stage_type: str = "custom"` (vocabulary persona\|cluster\|custom\|memory\|tool); explicit `stage Name : X` anchor only, **never inferred from invocation kinds** | `chord/ir/types.py:794` · `chord/ir/builder.py:1067–1074` (J.3 4A/4B/4C) |
| L2 | `StageAST.type` → `ExpandedStage.type` → `CanonicalStage.type` (strip-normalisation only) | `chorais/scena/ast.py:292–295,326` · `stage_normalisation.py:97–127` |
| L3 | `ExecutableStage.stage_kind = stage.type`; consumed by `_execute_stage` dispatch and trace metadata | `chorais/runtime/executable_plan.py:225–233` · `runtime_classes.py:403–417` · `stage_executor.py:90,158–179` |

**Bridge obligation — CONSUMED:** `ExecutablePlanBuilder` consumes `CanonicalScena` only (`executable_plan.py:172`). The two former S7 bypass surfaces were converged by WU-6: `scena_persona_builder` carries the L2 artefact through the shared chain (pinned by `test_scena_persona_builder_canonical_x6s7.py`); `scena_executor` scena-subjects route through `_build_contract_execution_envelope`. The remaining `_normalize_scena` raw-dict surface is the **S7(a) transport surface** — ruled Transport/Binding Surface (not contract authority) by the post-WU-6 authority checkpoint (Option 3), and an E6/G6 retirement candidate.

**Residue recorded (no WU-8 action, per commission):**

- **R-I6-1 — Axis 2 is declared+consumed at L3 but not carried as a distinct axis.** `ExecutableStageType` Literal `{prompt, tool, decision, composite, terminal, error}` (`runtime_classes.py:100–107`) is the dispatch vocabulary of `_execute_stage`, but the same single `stage_type` field carries the authored Axis-1 anchor; the chain never derives execution shape from mechanics. Shape values enter only via authored anchors (e.g. `: prompt`). Naming drift: ADR-0094 names the shape value `tool_call`, L3 declares `tool`.
- **R-I6-2 — `binding_mode` is not a first-class field anywhere in production non-v2 code** (grep: zero matches). `sequential_only` travels inside stage config → `ExecutableStage.payload` (`ast.py:320–321`; consumed at `stage_executor.py:277` with default True) — binding mechanics as config material, consistent in spirit with "values, not kinds" but unnamed. `provider-direct` / `memory-only` exist **only** inside `scena_executor.py` (`:125–136`, `:2335–2341`) — the D1-ruled S7(a) transport surface.
- **R-I6-3 — latent dispatch-vocabulary conflation.** `_execute_stage` accepts `{prompt, tool, decision, composite, terminal, error, custom}`; Axis-1 category values `{persona, cluster, memory, provider}` authored as stage anchors would surface `runtime.stage.unsupported_stage_type` (`stage_executor.py:172–179`). Latent only — golden scenarios use tool/custom stages; all behavioural suites green.

Disposition recommendation: record R-I6-1…3 as the precise S3 residue rows. Natural ownership: R-I6-2's transport-adjacent half → retirement stream (E6/G6, per-item, alongside S7(a)); R-I6-1/R-I6-3 → contract-consumption stream (a distinct Axis-2 carrier would be a WU-9-adjacent design question; no ADR-0078 condition requires it). Nothing here blocks the Retirement Disposition Checkpoint.

## 5. Tests Added

`tests/unit/test_wu8_contract_completion_x8c1.py` — 20 tests, all green:

- **I-1 (8):** metadata/providers input-mutation + aliasing; parametrised four-block isolation; merged-values survival when last fragment block is `None`; duplicate-stage last-wins + trace pinning; exact `merge_report` shape; single-fragment no-mutation.
- **I-2 (6):** provenance attached on plain + merged scenas (parent_chain, override_map, origins, traces); conflict carriage; frozen semantics (`TypeError` on mapping mutation, `FrozenInstanceError` on field assignment); exclusion from `to_dict()`/`serialise()` + hash-identical provenance-stripped copy; deserialise round-trip yields no provenance.
- **I-3 (6):** contract shape `{field, reason, digest}` present for exactly the two projected fields; determinism across builds; digest equals independent literal expectations (incl. ValueIR `provenance`-tag projection and empty-form `{}`); sensitivity to L1 changes; default-form coverage.

## 6. Tests Updated

All updates are drift-detector realignments to commissioned evidence carriage, each with structural proof that **only** the diagnostic fingerprint moved:

1. `tests/fastlane/cli_diagnostics/test_cli_diagnostics_fastlane.py` — scena dump digest `761d0865…` → `3b1782e0…` (CLI `inspect scena` asdict dump now includes provenance). The `inspect ir` and `inspect effective-ir` digests (`4d87a0c3…`, `97b47cb2…`) pass **unchanged** — chord-side IR dumps are content-identical to pre-WU-8.
2. `tests/fixtures/mvp/golden_artifact_fingerprints.json` — `canonical_scena.fingerprint` `f8a4cf09…` → `2120313f…`. Field-by-field verification: **all seven other sections identical** (effective_ir, executable_plan, runtime_context, runtime_result, x8/x9). `hash` field unchanged.
3. `ensemble/onboarding/examples/example{1,2,3}/expected_canonical.json` — canonical digests updated (`e72d72df…`→`4fee66d4…`, `78e8e54b…`→`1edfff90…`, `fa4a9de3…`→`a0298f9f…`); **all three `runtime_result_digest` values verified byte-identical** to the pins before update.

No test was updated to preserve dormant-path behaviour; no compatibility/legacy-forwarding tests were added.

## 7. Behaviour Preservation Evidence

| Surface | Evidence | Result |
|---|---|---|
| Executed path (runtime) | 3/3 onboarding `runtime_result_digest` byte-identical to pre-WU-8 pins | ✔ unchanged |
| Chord-side IR dumps | fastlane `inspect ir` + `inspect effective-ir` digests unchanged | ✔ unchanged |
| Canonical semantic form | `to_dict()`/`serialise()`/`structure_hash()` untouched; x5004 canonical goldens, `test_golden_ingestion`, `test_golden_runtime` all green | ✔ byte-identical |
| xm7 unified pipeline | 7/8 fingerprint sections identical; the single moved value is the canonical **diagnostic** fingerprint (provenance carriage) | ✔ surgically scoped |
| Merge behaviour baselines | `test_scena_h3_merge`, `test_h3_inheritance`, `test_hitl_3_batch_c_deterministic_merge`, `test_inheritance_resolution_x5204`, `test_scena_emitter` — 128 passed | ✔ |
| Scena subtree | `tests/scena` — 1189 passed | ✔ |
| Golden/bridge suites | golden_ingestion/golden_runtime/golden_errors/parser diagnostics/chorus-validation contract/xm7/fastlane — 212 passed (post realignment) | ✔ |
| Chord subtree | `tests/chord` — 20 passed | ✔ |
| Defect elimination | input-fragment mutation/aliasing/drop — structurally impossible post-fix (fresh block objects, unconditional assignment); pinned by x8c1 | ✔ |

## 8. Determinism Preservation Evidence

- Canonical hash/serialisation surface untouched — provenance cannot enter `compute_hash` (x5004 green).
- Provenance digests deterministic across builds (x8c1 `test_i3_projection_digest_is_deterministic`); digest convention identical to `structure_hash` (sort_keys, compact separators).
- Deterministic merge suite green (`test_hitl_3_batch_c_deterministic_merge`).
- Full-suite record: **18,756 executed · 18,752 passed · 2 failed · 2 timeouts · 0 errors · 254s** (`--only-failures`). The 2 failures are the known-red baseline (xm8 lockdown E3; CLI Mode B S7 pin E1). The 2 timeouts are the known environment-sensitive m5s4a materialisation pair (same pair present in the WU-3D baseline; classified non-material by WU-3E Area 3 discipline; flake pattern confirmed — the first WU-8 run executed 18,928 tests with 0 timeouts, and timed-out files abort their own suites, accounting for the executed-count variance between runs). No x4914 timeout this run.

## 9. XM8 / E3 Position

- Post-WU-8 lockdown ledger: **55 failed — byte-identical to the pre-WU-8 baseline**. Zero new drifted pins: `scena_merge.py`/`scena_provenance.py`/onboarding fixtures/fastlane test are unpinned; `canonical.py`, `chord_to_scena.py`, and `golden_artifact_fingerprints.json` were already drifted before WU-8.
- No refreeze, no hash updates, no manifest changes. XM8 reconciliation remains a **programme-close concern** (E3, authority reaffirmed AD-11/AD-22).
- Diagnostic-dump drift recorded as **Expected Pin Drift** (AD-10 precedent) with the structural proof in §6–§7.

## 10. Stop-Condition Record

| Condition | Status |
|---|---|
| SC1 semantic fidelity breach | Not triggered — no stage/invocation/transition/dependency/provider/routing semantics altered; provenance is additive evidence |
| SC2 behavioural divergence | Not triggered — executed-path digests byte-identical; canonical form byte-identical; diagnostic-dump drift handled as Expected Pin Drift with structural proof |
| SC3 hidden dual pipeline | Not triggered — no new entry point, no conditional/feature-flag/fallback execution path |
| SC4 compatibility architecture | Not triggered — no wrapper/bridge/forwarder/shim; concepts landed inside authoritative implementations |
| SC5 distributed impact | Not triggered — sutarti/mesh/distributed surfaces untouched |
| SC6 test regression | Not triggered — only known-red failures; no golden reinterpretation |
| SC7 contract-authority conflict | Not triggered — ADR-0078/ADR-0094/WU-2 assumptions held |
| SC8 blast-radius expansion | Not triggered — scope held to the D2 four items; all modified files within the approved zones |

## 11. Outstanding Retirement Candidates

Recorded only — none retired, none touched (D2/AD-25 discipline):

- S7(a) executor transport-spec surface incl. `_normalize_scena`, `_ALLOWED_NODE_TYPES`, `_canonical_node_kind` (`provider-direct`/`memory-only` derivations) — E6/G6, per-item (D1-ruled Transport/Binding Surface).
- `_build_execution_graph` shim (`scena_executor.py:493–501`, zero test hits) — E6/G6.
- v2 family per D1 (RuntimeLoopV2, pipeline_v2 remnants, v2 exports, fallback surfaces) — retirement discharges v2-side C1/C2 obligations; no immediate execution directed.

## 12. Risks

1. **Diagnostic-dump visibility of provenance** — asdict/`__dict__`-based dumps (CLI `inspect scena`, xm7 fingerprints, onboarding digests) now include the evidence block. Intended and useful (evidence visibility), but any future consumer comparing diagnostic dumps across versions must expect provenance in the payload. Recorded via three realigned drift detectors (one pinned file, already drifted).
2. **Round-trip boundary** — `deserialise(serialise(c))` yields `provenance=None` (deliberate: provenance is boundary-attached evidence, not canonical form). Consumers requiring merge evidence must use bridge-produced canonicals. Documented in x8c1 and the type docstrings.
3. **Latent stage-dispatch vocabulary conflation** (I-6 R-I6-3) — unexercised by current scenarios; if authors begin typing stages `: persona`/`: memory`/`: cluster` explicitly, the executed dispatch will fail-closed with `runtime.stage.unsupported_stage_type`. Recorded, not remediated (would be an authority-scoped contract-consumption change, not a defect fix).

## 13. Follow-On Work

1. **Retirement Disposition Checkpoint (E6/G6)** — next per the authority forward path; the §11 candidates plus the R-I6-2 transport-adjacent half are disposition-ready inputs.
2. **WU-9 Orchestration Family** — reserved (I-4: O1/O4/O5/S4/A6, O5 CDC core); not commissioned here.
3. **S3 residue rows R-I6-1…3** — route per authority preference (retirement stream vs contract-consumption stream); no ADR-0078 condition depends on them.
4. **E3** — unchanged; drift ledger stable at 55; programme-close owner.
5. **E-series** — untouched, no absorption (AD-14/AD-25 discipline maintained).

## 14. Obligation Assessment

| Obligation | Status |
|---|---|
| I-1 X4 merger defect remediated | ✔ — mutation/aliasing/drop eliminated at root cause; duplicate block removed; last-wins documented + pinned |
| I-2 C3 merge-evidence preserved into L2 | ✔ — `CanonicalProvenance` on `CanonicalScena`, boundary-attached, single chain entry, replace-safe |
| I-3 C1 executed-side hashed projection records | ✔ — `{field, reason, digest_of_l1_form}` for the two no-L2-representation fields; G4/C5 exclusions respected |
| I-6 S3 bridge-half verified | ✔ — Axis 1 carried L1→L3; residue precisely recorded (§4) |
| Canonical form / goldens unchanged | ✔ — byte-identical (x5004, golden_ingestion, golden_runtime) |
| Executed behaviour unchanged | ✔ — runtime digests byte-identical (onboarding ×3) |
| Standing gates | ✔ — suite green except known-red/known-flaky; x140/x141 green; SC1–SC8 clear; no new entry points; E-series/v2/distributed untouched |
| ADR-0078 clause-3 posture | Strengthened — executed-side C1/C3 now evidenced; v2-side obligations dischargeable by retirement (D1) |

**Status: COMPLETE** — checkpoint to authority for the Retirement Disposition Checkpoint; WU-9 remains reserved.