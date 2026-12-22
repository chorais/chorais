# WS-2 W2-M3 — ALL EVIDENCE DELIVERABLES (D1–D7 COMBINED)

**Commission:** `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M3-STRATEGY-AND-WEIGHT-METADATA-IMPLEMENTATION-COMMISSION-01`
**Authority:** `figurativelycthulhu` · **Executor:** Zed (FM-M7 Fugue-Fast) · **Date:** 2026-12-22

This file is the combined W2-M3 evidence set (D1 through D7) cited by the Authority acceptance disposition *"Authority Disposition: WS-2 W2-M3 Acceptance"* (recorded verbatim at the W2-M3 commission history directory). Individual deliverables also exist separately as `WS2-W2M3-D{1..7}-*.md` in this directory. Separators (`---`) delimit deliverable boundaries below.

---

# W2-M3-D1 — Entry Baseline, Metadata Contract Map and Impact Ledger

**Commission:** `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M3-STRATEGY-AND-WEIGHT-METADATA-IMPLEMENTATION-COMMISSION-01`
**Workstream:** WS-2 (Cognitive Orchestration Realisation) · **Milestone:** W2-M3 (Strategy and Weight Metadata Realisation)
**Executor:** Zed (FM-M7 Fugue-Fast) · **Date:** 2026-12-22
**Recording commit (W2-M2 acceptance + W2-M3 issuance):** `110d67bc` (local only, no push)
**Entry HEAD for implementation:** `110d67bc` on `main`

---

## 1. Entry verification (commission §4 W2-M3.0)

| Precondition | Verified |
|---|---|
| W2-M2 acceptance verifiable | YES — recorded verbatim at `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/AUTHORITY-CHORAIS-MVP-ER-01-WS2-M2-BOUNDED-MANAGED-FANOUT-IMPLEMENTATION-COMMISSION-01/W2-M2-AUTHORITY-ACCEPTANCE-RECORDED-01.md`; references issuance `fae9bdb0`, implementation `e9df591b`, recording evidence `dc93d325`; disposition GREEN / ACCEPTED WITH RECORDED QUALIFICATIONS Q1–Q4 |
| W2-M3 commission ISSUED and recorded verbatim | YES — `COMMISSION-ISSUED-01.md` under the W2-M3 commission history directory; recorded at `5b5e550d`, amended same-session to `110d67bc` (message transcription fix `d8dc93d325`→`dc93d325`; no content change; no rewrite of any recorded instrument) |
| Current HEAD / branch | `110d67bc` on `main`; tracked tree clean at W2-M3.0 entry |
| Ancestry | `110d67bc` → `dc93d325` (W2-M2 D7) → `e9df591b` (W2-M2 implementation) → `fae9bdb0` (W2-M2 issuance) → `86d19028` (W2-M1 acceptance) → `7464cc1a`/`eb30fe4c` (W2-M1 implementation/evidence) verified via `git log` |
| Predecessor regression posture | 1,326 passed + 76 subtests, 3 standing attributed failures C-1/C-2/C-3, zero new/drift (W2-M2 D5) — recorded as predecessor baseline, NOT W2-M3 evidence |
| Standing qualifications carried | Q1 (C-1/C-2/C-3), Q2 (deadline-free), Q3 (full-unit deferral → cumulative reconciliation before WS-2 closure), Q4 (concurrent-abort attribution) — all carried, none discharged |
| Scratch preserved | 17 untracked scratch entries inventoried at entry, all untouched |
| x140/x141 freeze | `chorais/runtime/api_freeze_manifest.json` unchanged (`api_surface_version 1.0.0-beta`, 76 frozen symbols); freeze suite in regression population |
| Protected surfaces | XM8 digest `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` / 405 / LOCKED; parser pins `8602cb31`/`ab94d675`/`f1bf628f`; reserved-word pin 118; M7 pins; FCQR R-31/R-32; thirteen standing pauses incl. Pause #12; CLE `CHORD-LANGUAGE-EXTENSIONS` OPEN / DESIGNED / RATIFIED / NOT STARTED — all verified unchanged |

## 2. Metadata contract map (AC-01 — the six concepts, never conflated)

### 2.1 Declared strategy

| Surface | Vocabulary | Path | Managed-path relevance |
|---|---|---|---|
| Canonical Scena parallel-join (language) | `> parallel strategy <name>` stage qualifier (J.3) → `ScenaStageIR.parallel_strategy` → `parse_strategy` closed vocabulary `all`/`any`/`first`/`named`/`quorum_<n>` (`chorais/runtime/parallel_coordinator.py` L112–150; consumed by `stage_executor.py` L3719–3755) | Canonical Chord stage path | NOT the managed cluster path — W2-M3 does not touch it |
| WS6-C/D governed deliberation | `arbitration.strategy` ∈ {`fail_explicit`, `bounded_deliberation`, `appointed_arbiter`, `escalation`} (`stage_executor.py` L1887–2129) | Governed stage deliberation | Governed side — untouched |
| WS6-D weighted procedures | procedure `weighted_majority`, weighting policy `explicit_member_weights` (`stage_executor.py` L222–227, L5213+ validator) | Governed equal-voice agreement | Governed side — untouched, never conflated with managed-path weights |
| **Managed cluster path** | **NONE — no declared-strategy vocabulary exists in any accepted managed-path declaration.** Registry payloads are permissive dicts (`register_cluster_payload` stores arbitrary keys), so a payload COULD declare `strategy`; today such a declaration is **silently dropped** (loss point LP-3). `cluster_executor.execute` hard-codes the coordinator join `strategy="all"` (L353) and labels arbitration `"strategy": "first_non_empty"` (L299) as runtime-internal honest metadata — neither is a declared contract. | — | W2-M3 adds explicit typed disposition for any declared strategy (M3-B) |

**Binding consequence:** the managed path supports no executable declared strategy. Every declared strategy value is unsupported by the managed execution path and receives an explicit typed disposition — never silently interpreted as a different strategy, never routed into the coordinator join, never allowed to alter arbitration. The runtime label `"first_non_empty"` is runtime-internal attribution metadata, NOT a declared strategy vocabulary, and accepting a declared `first_non_empty` as "supported" would conflate declared strategy with runtime arbitration (AC-01 violation) — it is therefore also dispositioned as unsupported.

### 2.2 Declared member weight

| Surface | Vocabulary | Status today |
|---|---|---|
| Declared cluster payload (managed-path registry vocabulary) | top-level `weights` mapping — precedent `clusters/alpha-personas.json` declares `weights: {"base": 1.0}` (cluster-level declared block; member-indexed mappings are the same declared vocabulary since payloads are permissive dicts) | **SILENTLY DROPPED** — never converted to IR, never carried, never attributed (loss points LP-1/LP-2/LP-4). `alpha-personas.json` is a declared repository artifact, not loaded by runtime code; no runtime fixture on the managed path declares `weights` today, so carriage is purely additive |
| Persona payload cognition | the Chord persona-cognition grammar fields `weights` / `weighting_preferences` (lexer tokens 79/83; parser rules `weightsField`/`weightingPreferencesField`) may appear inside a declared persona payload's `cognition` block | **ALREADY CARRIED** since W2-M1 — `_route_personas` carries the whole declared `cognition` block into `PersonaIR.cognition` verbatim. **NO CHANGE REQUIRED** — proven by test (G02/G03 persona-side confirmation) |
| WS6-D governed weights | `weighting.members` explicit member weights under `explicit_member_weights` | Governed side — untouched; never interpreted by the managed path |

### 2.3 Runtime arbitration
`_arbitrate` (`cluster_executor.py` L754–765) remains the **sole** selection point: first non-empty output in sorted persona-key order; honest label `"strategy": "first_non_empty"` in `arbitration_metadata`. W2-M3 does not alter selection, ordering, or the label. Declared weights MUST NOT change the selected result (AC-06; G06/I02 mandatory).

### 2.4 Governed agreement / consensus
WS6-C agreement keys and WS6-D procedures live in `stage_executor.py` (canonical governed stage path). W2-M3 makes a **0-line diff** there. No managed-path result is promoted to agreement or consensus under any circumstances (D06).

### 2.5 Attribution metadata
`ClusterResult.arbitration_metadata` (dict): `strategy` (runtime label), `selected_persona`, `attempted_personas`, `successful_personas`, `failed_personas`. W2-M3 extends this dict **additively and only when declared** with declared-weight attribution (§4). Full-equality assertions in existing tests (`test_execution_cluster.py:147`, `test_cluster_executor.py:144`, `test_ws2_w2m2_fanout.py:448`) compare two same-code-path results, so an additive declared-only key keeps them green; and where no declaration exists the new key is absent entirely — existing populations stay byte-identical.

### 2.6 IR carriage surfaces
`PersonaIR`/`ClusterIR` (`chord/ir/types.py` L532/L558) carry metadata as free-form `cognition`/`config` `dict[str, ValueIR]` maps — no dedicated strategy/weight fields exist and none are added (no IR schema change; §9 STOP condition respected). Declared top-level payload keys are carried under their declared keys, following the accepted W2-M1 `persona_ids` precedent.

## 3. Demonstrated loss points (M3-D — modify only these)

| LP | Location | Demonstration | W2-M3 remediation |
|---|---|---|---|
| LP-1 | `scena_executor.py` `_resolve_stage_cluster` — carries declared `cognition` (incl. `persona_ids`) + `config`; drops declared top-level `weights` and `strategy` payload keys | Source trace: only `persona_ids`/cognition/config are read from the payload | Carry declared `weights` and `strategy` into `ClusterIR.cognition` under their declared keys via `setdefault` (declared cognition block wins collision, matching the established `persona_ids` precedence) |
| LP-2 | `assembly_executor.py` `_build_cluster_ir` — same drops | Source trace: same carriage shape | Same additive carriage |
| LP-3 | `cluster_executor.py` `execute()` — no declared-strategy admission: an unsupported declared strategy is silently ignored today | Source trace: no `strategy` read from IR fields | Explicit typed disposition at execute() entry — `ClusterRoutingError` with the declared value named, raised BEFORE `_route_personas`/`_execute_members` so **zero member effects launch** (Q4-aligned fail-closed) |
| LP-4 | `cluster_executor.py` result attribution — declared weights never surface | Source trace: `arbitration_metadata` carries only runtime keys | Additive `declared_weights` attribution key (sorted-key deterministic projection, verbatim declared values) present only when declared |

**No-change-required paths (proved by tests, per commission §10):** persona payload cognition carriage (LP-free, W2-M1); `_route_personas` per-member identity/cognition (W2-M1); `_execute_members` coordinator reuse and isolation (W2-M2); `_arbitrate` selection (accepted contract); WS6-C/D, WS-7, WS5, WS3, x140/x141 (untouched).

## 4. Implementation design (smallest footprint, M3-B/M3-C/M3-D)

1. **Shared helper (cluster_executor.py, module-level private, reused by import — established W2-M1 pattern):** `_declared_cluster_metadata_fields(payload, keys)` — no; keep it simpler: reuse the existing `_plain_value_to_value_ir` converter directly at both reconstruction sites (scena + assembly), exactly as the `persona_ids` carriage already does. No new helper beyond what exists. *Design decision recorded: the W2-M1 helper set is sufficient; adding a second abstraction would be gold-plating.*
2. **Reconstruction carriage (LP-1/LP-2):** after the existing declared cognition/config carriage in both `_resolve_stage_cluster` and `_build_cluster_ir`:
   - `weights = payload.get("weights")` → if present and a `Mapping`: carry verbatim via `_plain_value_to_value_ir` under declared key `"weights"` via `cognition.setdefault`.
   - `strategy = payload.get("strategy")` → if present (any value): carry verbatim under declared key `"strategy"` via `cognition.setdefault`. Carriage precedes disposition so the declared value is preserved in the IR even as execution is rejected — metadata realisation and typed disposition are independent acts (M3-B).
3. **Admission + attribution (LP-3/LP-4) in `ClusterExecutor.execute`:** new private method `_declared_metadata_disposition(cluster_ir, context)` called at the top of `execute()` before routing:
   - Merge IR fields exactly as `_extract_persona_refs` does (cognition then config; effective-IR `fields` for `ClusterEffectiveIR`).
   - `strategy` present → `raise ClusterRoutingError(f"Cluster declaration declares unsupported execution strategy {value!r}; the managed cluster path supports no declared strategy vocabulary ...")` — BEFORE any routing or member dispatch (zero member effects; no blind retry surface).
   - `weights` present but not a `MapIR` (non-mapping declaration) → typed `ClusterRoutingError` (fail-closed; D02/AC-07) — also before dispatch.
   - `weights` present and a `MapIR` → returned to `execute()` for additive attribution.
   - Attribution: `arbitration_metadata["declared_weights"] = {k: verbatim}` projected in **sorted declared-key order** (deterministic; completion order cannot influence — pure function of the IR). Values are the declared ValueIR payloads rendered verbatim; no normalisation, no redistribution, no fabricated equal weights. Absent declaration → key absent (D03).
4. **Malformed-weight surface detail:** a declared `weights` mapping with unconvertible member values follows the established W2-M1 converter convention (skip non-convertibles, never fabricate) — the mapping shape itself is the declaration contract; only non-mapping shapes fail typed. Recorded as the accepted-contract reading of "malformed ... must follow existing validation and typed-error conventions".

**Precedence statement (binding):** declared cognition block > declared top-level metadata keys (`persona_ids`, `weights`, `strategy`) > nothing invented; node `args`/config continue to override declared config per W2-M1; runtime arbitration (`first_non_empty`) is never influenced by any declared key.

## 5. Concurrent-abort attribution visibility (W2-M2-Q4, carried)

Entry assessment per commission §4 W2-M2 review direction: Q4 remains an explicitly recorded concern — under concurrent execution a participant may complete an external effect before a post-join abort surfaces; fail-closed propagation is not proof that no external effects occurred. **W2-M3 relationship:** the declared-strategy and malformed-weights dispositions both fire BEFORE member dispatch, so rejected declarations launch zero member effects and create no new Q4 exposure. Declared weights are inert metadata (never dispatch-affecting), so no new concurrent-attribution path is introduced. Q4 remediation remains out of W2-M3 scope absent separate authorisation; it stays visible for W2-M4 entry assessment.

## 6. Impact ledger

| File | Change | Risk |
|---|---|---|
| `chorais/runtime/cluster_executor.py` | Private admission helper + additive attribution key + typed dispositions | Low — declared-only behaviour; no existing fixture declares `strategy`/`weights` |
| `chorais/runtime/scena_executor.py` | Additive declared `weights`/`strategy` carriage in `_resolve_stage_cluster` | Low — additive keys via setdefault |
| `chorais/runtime/assembly_executor.py` | Same carriage in `_build_cluster_ir` | Low — additive |
| `tests/unit/test_ws2_w2m3_metadata.py` | NEW — 28-case minimum matrix + justified additions | New file only |

**Protected surfaces:** `parallel_coordinator.py` 0-line diff; no public signature changes (private helpers; `arbitration_metadata` dict gains an optional declared-only key); no grammar/IR schema/module/engine change; XM8/M7/parser pins, reserved-word 118, certified surfaces, FCQR, pauses untouched.

**Blast-radius estimate:** 3 runtime files, all additive/declared-only; existing populations declare neither key → byte-identical behaviour expected across the full W2-M2 regression population.

## 7. Checkpoint statement (commission §4 W2-M3.0)

Existing strategy/weight contracts match the commission's scope assumptions: no declared-strategy vocabulary exists on the managed path (consistent with M3-B typed disposition); declared weights exist as a top-level payload block (alpha-personas precedent) and are currently dropped (demonstrated loss points). No material conflict with accepted arbitration/consensus semantics; no protected surface must change. **PROCEED to W2-M3.1.**

— W2-M3-D1 END —
# W2-M3-D2 — Implementation Diff and Strategy/Weight Metadata Carriage Trace

**Programme:** `CHORAIS-MVP-ER-01` · **Workstream:** `WS-2` · **Milestone:** `W2-M3`
**Commission:** `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M3-STRATEGY-AND-WEIGHT-METADATA-IMPLEMENTATION-COMMISSION-01` (ISSUED, recorded at HEAD `110d67bc`)
**Executor:** Zed (FM-M7 Fugue-Fast) · **Date:** 2026-12-22 · **Baseline HEAD at entry:** `110d67bc`
**Status:** implementation complete in the working tree at time of writing; committed in D7.

---

## 1. Diff inventory (verified: `git diff --stat` = **3 files changed, 107 insertions(+), 0 deletions(−)**)

| File | Change |
|---|---|
| `chorais/runtime/scena_executor.py` | +15: `_resolve_stage_cluster` carries declared top-level `weights`/`strategy` into `ClusterIR.cognition` via `setdefault` (LP-1) |
| `chorais/runtime/assembly_executor.py` | +11: `_build_cluster_ir` carries declared top-level `weights`/`strategy` into `ClusterIR.cognition` via `setdefault` (LP-2) |
| `chorais/runtime/cluster_executor.py` | +81: module-level `_value_ir_to_plain` renderer; `_declared_metadata_disposition` admission method; `execute` calls admission FIRST (pre-routing, pre-dispatch) and appends `declared_weights` to `arbitration_metadata` ONLY when declared (LP-3/LP-4) |
| `tests/unit/test_ws2_w2m3_metadata.py` | NEW, 24 tests + 6 subtests covering matrix cases G01–G06, D01–D06, C01–C04, I01–I03 |

No new module, scheduler, coordinator, executor, engine, evaluator, resolver, grammar or IR schema. `parallel_coordinator.py` diff: **0 lines** (verified). No public signature change; `ScenaExecutor`/`ClusterExecutor`/`AssemblyExecutor` internal additions only (x140/x141 freeze suites pass — D5 row 4).

## 2. Carriage trace — loss point by loss point (per D1 §map)

### LP-1 `scena_executor._resolve_stage_cluster`
Declared top-level payload keys `weights` and `strategy` are converted through the existing W2-M1 `_plain_value_to_value_ir` converter and carried into `ClusterIR.cognition` by `setdefault` — the **declared cognition block wins collision**, matching the established `persona_ids` carriage precedence exactly (test `test_declared_cognition_wins_collision_over_top_level_key`). Non-convertible values are skipped, never fabricated. `strategy` carriage deliberately precedes execution: the declared value is preserved in the IR (metadata realisation) independently of the executor's typed unsupported-strategy disposition (two independent acts; G01/G04). Absent declaration → no key at all (absence, not an empty mapping — `test_no_declared_metadata_leaves_ir_key_free`).

### LP-2 `assembly_executor._build_cluster_ir`
Identical carriage convention for the assembly cluster route: declared `weights`/`strategy` via `setdefault` after the member-list carriage, before the declared-config block. Registry lookup failure preserves pre-W2-M3 behaviour (no payload → no carriage, no failure — existing populations unaffected). Strategy carriage through assembly is asserted **by construction** (test `test_assembly_build_cluster_ir_carries_declared_weights`): the reconstructed IR carries `strategy` as `StringIR` and weights as `MapIR`; execution/attribution is proven on the equivalent weights-only IR through the real `ClusterExecutor` route, because any declared strategy is correctly typed-rejected at admission by design (D01) — the implementation behaving as commissioned.

### LP-3 `cluster_executor.execute` — admission disposition
`_declared_metadata_disposition(cluster_ir, context)` is called **FIRST, before `_initialize_context`, routing and dispatch**. Two dispositions:
- **Declared `strategy`** (any value, read from cognition-then-config fields, including `ClusterEffectiveIR.fields`): typed `ClusterRoutingError` "unsupported execution strategy '<value>'" — the managed cluster path has NO declared strategy vocabulary; its coordinator join (`"all"`) and `first_non_empty` arbitration are runtime-internal contracts (AC-01 distinction; commission M3-F). Never silently interpreted, never routed into the coordinator, never allowed to alter arbitration. Because rejection precedes dispatch, **zero member/provider effects occur** (Q4-aligned fail-closed; tests assert `hub.backend.calls == []`).
- **Declared `weights` not a `MapIR`**: typed `ClusterRoutingError` "malformed weights … got <TypeName>" (the member-to-weight association contract is the mapping shape). Zero effects on rejection.

### LP-4 `cluster_executor.execute` — attribution
A valid MapIR weights declaration is rendered by the new `_value_ir_to_plain` (pure function of the IR: int stays int, float stays float — `test_g02_member_association_verbatim_exact_numeric_representation`) into a **sorted declared-key dict** and added as `arbitration_metadata["declared_weights"]` **only when declared**; the key is ABSENT (never empty) otherwise (`test_undeclared_metadata_fabricates_nothing`). The projection is computed from the IR after the join — a pure function of the declaration, so **completion order can never change member→weight ownership** (C01/C02/C03). Metadata schema is otherwise byte-identical to the accepted W2-M2 five-key schema (`strategy, selected_persona, attempted_personas, successful_personas, failed_personas`); no votes/quorum/consensus/weighted keys exist (D06).

## 3. What was NOT changed

`first_non_empty` arbitration (`_arbitrate` — 0-line diff); coordinator join semantics and `ParallelCoordinator` (0-line diff); WS6-C governed agreement and WS6-D consensus decision authority (0-line diff); WS-7 error taxonomy, journal, accepted-output replay path (0-line diff); canonical Chord authored-identity carriage; persona carriage (`_route_personas`, `_payload_to_persona_config` — 0-line diff this milestone); assembly node/typed-error handling; x140/x141 frozen signatures; XM8/M7/parser pins; reserved-word pin 118; fixtures/manifests/golden corpora; grammar; CLE `CHORD-LANGUAGE-EXTENSIONS` (OPEN / DESIGNED / RATIFIED / NOT STARTED). Weights never influence selection (G06: weighted run vs undeclared run identical except the added `declared_weights` key — byte-equal logs and metadata otherwise).

## 4. D1 amendment note (dated, additive)

D1 §plan sanctioned the shared converters and the admission/attribution additions. One addition beyond the D1 planned helper set proved necessary and is hereby recorded: **`_value_ir_to_plain`** (module-level, `cluster_executor.py`) — the declared weights are stored as `ValueIR` in the IR but must be attributed in `arbitration_metadata` in their plain declared form (exact numeric representation preserved). Without it, attribution would require either fabricating a second representation or leaking IR nodes into metadata. This is the only sanctioned addition; no D1 loss-point scope changed.

— W2-M3-D2 END —
# W2-M3-D3 — Test-Matrix Dispositions (28 minimum cases)

**Programme:** `CHORAIS-MVP-ER-01` · **Workstream:** `WS-2` · **Milestone:** `W2-M3`
**Commission:** `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M3-STRATEGY-AND-WEIGHT-METADATA-IMPLEMENTATION-COMMISSION-01`
**Executor:** Zed (FM-M7 Fugue-Fast) · **Date:** 2026-12-22
**Suite:** `tests/unit/test_ws2_w2m3_metadata.py` — **24 passed + 6 subtests** (`python3 -m pytest tests/unit/test_ws2_w2m3_metadata.py -q`, 0.43s). Matrix cases R01–R06, P01–P02 and I04 are suite-execution, regression-population and recording-integrity obligations dispositioned below by recorded evidence (as in W2-M1/W2-M2). **All 28 cases dispositioned.**

## Variable-field allowlist (AC-05 comparison contract)

Stable fields compared byte-identically: member keys and sorted ordering; `selected_persona`; output values; declared identity/version/weights/strategy carriage (IR and metadata); typed error identity; arbitration metadata (all keys incl. `declared_weights`, exact numeric types); logs. Allowlisted variable fields: wall-clock timestamps, duration, worker scheduling traces, actual completion order — none compared; the projection itself is proven completion-order-invariant (C01/C02). No unexpected field changed in any comparison (an unexpected change would have failed the test).

## Dispositions

| ID | Type | Disposition | Evidence |
|---|---|---|---|
| G01 | Golden | **PASS** | `test_g01_single_member_weights_attributed` — one member, weight `{"Analyst@1.0": 3}` attributed verbatim; selection and output unchanged |
| G02 | Golden | **PASS** | `test_g02_member_association_verbatim_exact_numeric_representation` — 3 members, int stays `int`, float stays `float`, sorted declared-key order independent of registration order |
| G03 | Golden | **PASS** | `test_g03_partial_weights_no_fabricated_equal_weights` — only the declared subset attributed; undeclared member gains nothing |
| G04 | Golden | **PASS** | `test_scena_resolve_carries_declared_weights_and_strategy` + `test_declared_cognition_wins_collision_over_top_level_key` — declared `strategy`/`weights` survive Scena dispatch (IR carriage by the resolver the stage actually used), declared cognition wins collision |
| G05 | Golden | **PASS** | `test_g05_versioned_declaration_retains_provenance` — `WeightedCluster@2.0` resolves with version `2.0` and verbatim weights through the scena resolver and the real executor route |
| G06 | Golden | **PASS** | `test_g06_weights_do_not_change_first_non_empty_selection` — weighted run vs undeclared run: identical output, selection, logs and metadata except the added `declared_weights` key; weights favouring the later member do NOT change selection |
| D01 | Dark | **PASS** | `test_declared_strategy_typed_failure_before_any_dispatch` — ANY declared strategy (incl. the literal `first_non_empty`) fails typed "unsupported execution strategy '<value>'" before routing/dispatch; `hub.backend.calls == []` |
| D02 | Dark | **PASS** | `test_malformed_weights_typed_failure_before_any_dispatch` — non-mapping `weights` (ListIR / StringIR) fails typed "malformed weights … got <TypeName>"; zero effects |
| D03 | Dark | **PASS** | `test_undeclared_metadata_fabricates_nothing` + `test_no_declared_metadata_leaves_ir_key_free` — absent declaration → no IR key, `declared_weights` key ABSENT (never empty), schema = accepted W2-M2 five keys |
| D04 | Dark | **PASS** | `test_ambiguous_cluster_target_does_not_silently_select_metadata` — bare cluster name with two declared versions fails typed "ambiguous" naming both versions; no metadata silently selected; zero calls |
| D05 | Dark | **PASS** | `test_governance_refusal_surfaces_with_declared_weights` + `test_declared_strategy_rejection_precedes_all_member_execution` — governance refusal (weights favouring the DENIED member) neither overridden nor selection-changed; refusal attributable; denied provider never invoked; weights still attributed; declared strategy rejection precedes ALL member execution (incl. allowed members), zero effects |
| D06 | Dark | **PASS** | `test_no_implicit_voting_consensus_or_weighted_authority` — metadata keys exactly base five + `declared_weights`; no votes/quorum/consensus/weighted-majority/agreement keys; weights 100:1 for the later member still select the first sorted member |
| C01 | Concurrency | **PASS** | `test_c01_completion_inversion_preserves_weight_association` — Critic completes before Analyst (gated inversion recorded on the backend); each member keeps its declared weight; projection in sorted declared order |
| C02 | Concurrency | **PASS** | `test_c02_repeated_runs_identical_projection_under_permutations` — 3 ungated repeated runs + 2 gated completion-order inversions (`model.c→a→d`, `model.d→c→a`) all produce the byte-identical `{"Alpha@1.0": 1, "Beta@1.0": 1.5, "Gamma@1.0": 2}` projection. **Resolution note:** the initial gated orders used `model.b`, which no three-member member declares (Beta maps to `model.c`); the predecessor W2-M2 C02 (which passes) generates orders from `_ThreeMemberMembers.MODELS`. Corrected to use only invoked models; the failure was a fixture-authoring defect, NOT an implementation defect — the implementation behaved correctly throughout (members timed out under the 5s gate cap because the declared predecessor never ran, exactly as the gate contract intends) |
| C03 | Concurrency | **PASS** | `test_c03_worker_isolation_preserves_metadata_ownership` — no cross-member probe leakage at dispatch, merge-back lands both probes, both members retain declared weights through concurrent execution |
| C04 | Concurrency | **PASS** | `test_c04_bounded_fanout_effective_with_declared_weights` — real concurrent overlap via `threading.Barrier(2)` (serial loop would break the barrier) with declared weights; existing bounded fan-out remains effective |
| I01 | Integration | **PASS** | `test_i01_real_route_metadata_carriage_two_hop` — real `ScenaExecutor → ClusterExecutor → PersonaExecutor → Registry → provider`; hop 1: payload→IR weights carriage by the real resolver; hop 2: attribution through the real executor; both members execute; no fake ClusterExecutor anywhere |
| I02 | Integration | **PASS** | `test_i02_real_route_arbitration_unchanged_under_declared_weights` — full real managed route with weights 100:1 favouring the later member still selects and outputs the first sorted member (`from-analyst`); `first_non_empty` unchanged |
| I03 | Integration | **PASS** | `test_i03_real_route_declared_strategy_typed_failure_zero_provider_effects` — a declared strategy fails typed through the FULL real managed Scena route: `result.status == "failed"`, node failed with the canonical typed payload naming the declared value, and `hub.backend.calls == []` (zero provider invocations anywhere in the route) |
| I04 | Integration | **PASS by SUBSTITUTION** | Zero-call recorded replay. The W2-M3 diff (D2 §1) touches only declaration carriage (scena/assembly resolvers) and executor admission/attribution — the accepted-output journal and replay path (`accepted_output_journal.py`, WS-7 M6 replay machinery) is a **0-line diff**, and `declared_weights` is added to `arbitration_metadata` post-join without altering journal writes or replay reads. Equivalent existing evidence directly establishes the requirement: the WS-7 M1–M4 regression population (178 passed, D5 row 7) executes the journal/replay contracts unchanged, and the managed-scena replay populations (106 passed, D5 row 10) confirm zero-call replay through the touched executor. No new external provider call occurs during accepted replay (nothing in the diff can introduce one; the addition is metadata-only and post-join). Substitution recorded per commission §6 |
| R01 | Regression | **PASS** | W2-M1 cognition/declaration preservation: `test_ws2_w2m1_cognition_carriage.py` in D5 row 2 population — 126 passed + 6 subtests, zero failures |
| R02 | Regression | **PASS** | W2-M2 bounded fan-out: `test_ws2_w2m2_fanout.py` in D5 row 2 population — all 26 tests + 6 subtests green; coordinator contract unchanged |
| R03 | Regression | **PASS** | WS6-C/D + WS-7: D5 rows 5/6/7 — 183 (+2 standing C-1/C-2), 451+22 subtests (+1 standing C-3), 178 |
| R04 | Regression | **PASS** | x140/x141 freeze + protected surfaces: D5 row 4 (38 passed) + D5 §protected-surface ledger — no API/pin/certified-surface drift |
| R05 | Regression | **PASS** | Registry/assembly/Scena/WS5 consumers: D5 rows 3, 8, 10 — 82, 120+4, 106, all green |
| R06 | Regression | **PASS (justified deferral)** | Full-unit sweep DEFERRED with the recorded programme-close trigger — see W2-M3-D5 §1 for the evidence-based justification and trigger of record |
| P01 | Preservation | **PASS** | Exact diff (3 files +107/−0 + new test file), per-path staging (D7), 17 scratch entries preserved untouched, local commits only, no push, rollback = `git revert`/checkout of the single commit (D7) |
| P02 | Preservation | **PASS** | This milestone return (D6) statuses AC-01..AC-14; W2-M4/M4 successors NOT RELEASED; STOP at Authority review |

## Standing-failure visibility (commission AC-12)

C-1 (M7 exempt-surface digest pin), C-2 (persona M7 pin), C-3 (DS18 stale XM8 manifest constant) reproduced in the D5 regression with identical digest-mismatch signatures. In each case the code side produces the LOCKED XM8 digest `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` while the pin constants hold stale values — the standing qualification, unchanged. No test was skipped, weakened or repinned.

— W2-M3-D3 END —
# W2-M3-D4 — Arbitration, Governance, Provenance and Replay Compatibility Evidence

**Programme:** `CHORAIS-MVP-ER-01` · **Workstream:** `WS-2` · **Milestone:** `W2-M3`
**Commission:** `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M3-STRATEGY-AND-WEIGHT-METADATA-IMPLEMENTATION-COMMISSION-01`
**Executor:** Zed (FM-M7 Fugue-Fast) · **Date:** 2026-12-22
**Baseline:** entry HEAD `110d67bc` (W2-M2 accepted; W2-M3 issued) · **Evidence base:** suite `tests/unit/test_ws2_w2m3_metadata.py` — **24 passed + 6 subtests**; diff 3 files **+107/−0** (D2 §1)

This deliverable establishes, gate by gate, that W2-M3 changed NO accepted decision semantics: runtime arbitration, governance precedence, attribution and replay contracts are all preserved. Every claim below is backed by an executed test in the recorded suite or a verified 0-line diff.

## 1. Runtime arbitration unchanged (AC-06, M3-F)

**Source evidence:** `_arbitrate` and the entire selection path are a **0-line diff** (`git diff` over the three touched files contains no change to any arbitration function; verified at D4 authoring time). No new strategy, tie-break, voting or consensus mechanism exists in the diff.

**G06 — weights do not change `first_non_empty` selection** (`test_g06_weights_do_not_change_first_non_empty_selection`, PASS):
- Weighted run (weights favouring the LATER member) vs undeclared run on identical fixtures: identical selected persona, identical output value, identical logs and arbitration metadata — the ONLY difference is the added `declared_weights` key. Stable fields byte-equal per the D3 allowlist.
- The declared weight is inert for selection: `first_non_empty` continues to select the first non-empty member in sorted key order, exactly as accepted.

**I02 — full real managed route** (`test_i02_real_route_arbitration_unchanged_under_declared_weights`, PASS): weights `100:1` favouring the later member still select and output the first sorted member (`from-analyst`) through the real `ScenaExecutor → ClusterExecutor → PersonaExecutor → Registry → provider` chain. No fake executor substitution.

**D06 — no implicit voting/consensus/weighted authority** (`test_no_implicit_voting_consensus_or_weighted_authority`, PASS): the post-join metadata projection contains exactly the accepted W2-M2 base five keys plus `declared_weights` when declared — no votes, quorum, consensus, weighted-majority or agreement keys appear. Weights 100:1 for the later member still select the first sorted member. Absence of declaration leaves the `declared_weights` key ABSENT (never an empty dict) and the schema byte-identical to the accepted W2-M2 five keys (D03: `test_undeclared_metadata_fabricates_nothing`, `test_no_declared_metadata_leaves_ir_key_free`).

**AC-01 concept discipline maintained:** declared strategy (unsupported → typed rejection, M3-B), declared member weight (inert verbatim metadata, M3-C), runtime arbitration (`first_non_empty`, 0-line diff), governed agreement (WS6-C, 0-line diff), consensus (WS6-D, 0-line diff) and attribution metadata (`declared_weights` projection) are implemented and evidenced as six distinct concerns. A declared weight never became voting authority (D06); a declared strategy never selected a different arbitration policy (D01 — ANY declared strategy, including the literal `first_non_empty` string, is rejected, not interpreted).

## 2. Governance refusal precedence preserved (AC-08, D05)

`test_governance_refusal_surfaces_with_declared_weights` (PASS): with a governance denial in force AND declared weights favouring the DENIED member:
- The refusal surfaces with precedence — it is neither overridden nor selection-changed by the weight metadata.
- The refusal remains attributable to the denied member; the denied provider is **never invoked** (asserted on the backend call log).
- The declared weights are still attributed verbatim in the projection — governance refusal and metadata carriage are independent channels; weights do not mask, re-route or soften the refusal.

`test_declared_strategy_rejection_precedes_all_member_execution` (PASS): the declared-strategy admission rejection occurs BEFORE any member execution — including members that would otherwise be allowed to run. Zero provider effects (`hub.backend.calls == []`). Metadata disposition is a pre-dispatch admission gate, not a post-execution annotation.

## 3. Provenance, identity and determinism (AC-04, AC-05, M3-E)

**G05 — version retention** (`test_g05_versioned_declaration_retains_provenance`, PASS): `WeightedCluster@2.0` resolves with version `2.0` and verbatim weights through the scena resolver AND the real executor route. The resolved version is the declared version — never invented, never normalised to `1.0.0`.

**Member-to-weight association is a pure function of the IR** — the attribution loop reads declared weights from the (immutable, pre-execution) `ClusterIR.cognition["weights"]` mapping by declared member key; it never consults completion order, thread identity, mutable shared state or wall-clock data. This is proven by:

- **C01** (`test_c01_completion_inversion_preserves_weight_association`, PASS): Critic completes before Analyst (inversion forced via gated backend); each member keeps its declared weight; projection remains in sorted declared order.
- **C02** (`test_c02_repeated_runs_identical_projection_under_permutations`, PASS): 3 ungated repeated runs + 2 gated completion-order inversions produce the byte-identical projection `{"Alpha@1.0": 1, "Beta@1.0": 1.5, "Gamma@1.0": 2}` — exact numeric types preserved (`int` stays `int`, `float` stays `float`), no coercion (D02-adjacent `test_declared_string_weight_carried_verbatim_not_coerced`: a declared string weight is carried as a string, verbatim). The C02 gated-order correction was a fixture-authoring defect only (D3 resolution note); the implementation behaved correctly throughout.
- **C03** (`test_c03_worker_isolation_preserves_metadata_ownership`, PASS): workers cannot cross-leak execution-context probes; merge-back lands both probes; both members retain their declared weights through concurrent execution.

Completion order cannot change metadata ownership because the ownership mapping is fixed before dispatch and read deterministically after the join (W2-M2's bounded `ParallelCoordinator` fan-out, reused unchanged).

## 4. Uncertain-effect alignment (W2-M2-Q4)

The carried Q4 qualification (concurrent-abort attribution) is honoured and NOT worsened by W2-M3:

- Every W2-M3 disposition path (unsupported strategy, malformed weights, ambiguous target, unresolvable target) is a **pre-dispatch admission rejection**: it occurs in `ClusterExecutor.execute` before `_initialize_context`, before routing, before any member dispatch. A pre-dispatch rejection by construction produces **zero external effects** — there are no in-flight provider invocations whose completion status could become uncertain. Evidence: D01/D02/D03/D04/D05-strategy all assert `hub.backend.calls == []` at rejection; I03 proves this through the FULL real managed Scena route (`result.status == "failed"`, node failed with the canonical typed payload, `hub.backend.calls == []`).
- W2-M3 therefore adds no new uncertain-outcome channel. The pre-existing W2-M2 Q4 concern (aborts surfaced during post-join arbitration after some members completed effects) is unchanged in scope and remains carried, documented, and reserved for separate remediation scope per the W2-M2 Authority acceptance — it does not enter W2-M3's implemented behaviour and no W2-M3 code path can represent a completed effect as unexecuted (W2-M3 raises before effects begin; after effects begin, attribution is unchanged W2-M2 behaviour).

## 5. Replay and journal compatibility (AC-09, I04 — PASS by SUBSTITUTION)

**0-line diff evidence:** the accepted-output journal and replay path (`accepted_output_journal.py`, WS-7 M6 replay machinery) appear nowhere in the W2-M3 diff; `declared_weights` is added to `arbitration_metadata` post-join, after any journal write input has been formed, and alters no journal write or replay read.

**Substitution justification (commission §6 — equivalent existing evidence):**
1. The WS-7 M1–M4 regression population — 178 passed (D5 row 7) — executes the journal, identity, attribution and zero-call replay contracts unchanged against the W2-M3-diffed runtime.
2. The managed-Scena regression population — 106 passed (D5 row 10) — confirms replay/governance/error paths through the touched executor.
3. Nothing in the +107/−0 diff can introduce a new external provider call during accepted replay: the change is declaration carriage (scena/assembly resolvers, pre-execution) and post-join metadata addition; replay reads recorded evidence rather than redispatching, and no recorded-evidence format changed (W2-M2 five-key schema preserved where metadata is undeclared).

No new external provider call occurs during accepted zero-call recorded replay. Substitution recorded per commission §6; the case is dispositioned PASS-by-substitution in D3.

## 6. WS6-C/D compatibility

WS6-C (governed agreement) and WS6-D (consensus) sources are **0-line diff**. Regression populations: WS6-A/B/C — 183 passed + 2 standing (C-1/C-2); WS6-D — 451 passed + 22 subtests + 1 standing (C-3) (D5 rows 5–6). No agreement or decision-authority semantics changed; `first_non_empty` remains distinct from and unaffected by governed agreement, as accepted.

## 7. Summary

| Concern | Change by W2-M3 | Evidence |
|---|---|---|
| Runtime arbitration (`first_non_empty`) | NONE — 0-line diff | G06, I02, D06, §1 diff check |
| Governance refusal precedence | NONE | D05 (both tests) |
| Attribution metadata | ADDITIVE ONLY — `declared_weights` when declared | G01–G03, D03, D06 |
| Version/provenance | NONE — verbatim retention | G05 |
| Determinism under concurrency | PROVEN — pure function of IR | C01, C02, C03 |
| Uncertain-effect surface | REDUCED to zero for W2-M3 dispositions (pre-dispatch rejection) | D01/D02/D04/I03, §4 |
| Journal/replay | NONE — 0-line diff | I04 substitution, §5 |
| WS6-C/D agreement/consensus | NONE — 0-line diff | §6 regression populations |

**Conclusion:** W2-M3 realised strategy/weight metadata preservation, propagation, validation and attribution with zero change to arbitration, governance, agreement, consensus or replay semantics — satisfying M3-F, AC-06, AC-08 and AC-09 as specified. No new decision semantics were introduced.

— W2-M3-D4 END —
# W2-M3-D5 — Regression and Protected-Surface Preservation Ledger

**Programme:** `CHORAIS-MVP-ER-01` · **Workstream:** `WS-2` · **Milestone:** `W2-M3`
**Commission:** `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M3-STRATEGY-AND-WEIGHT-METADATA-IMPLEMENTATION-COMMISSION-01`
**Executor:** Zed (FM-M7 Fugue-Fast) · **Date:** 2026-12-22
**Baseline:** entry HEAD `110d67bc` · **Product diff:** 3 files **+107/−0** (assembly_executor +11, cluster_executor +81, scena_executor +15) + new test suite (AC-11 ledger in §3)

## 1. Full-unit sweep decision (R06): DEFERRED — evidence-based

The full-unit sweep is **DEFERRED** for W2-M3, on the same evidence-based rationale accepted for the W2-M2 predecessor (W2-M2-D5 §1), restated here against the actual W2-M3 diff:

- The W2-M3 product diff is **3 files, +107/−0**, all inside `chorais/runtime/` (`cluster_executor.py`, `assembly_executor.py`, `scena_executor.py`), all additive declaration-carriage and admission code. No parser, grammar, fixture, manifest, golden corpus, pin or protected-surface file appears in the diff.
- The W2-M3-diffed code is directly covered by the targeted populations below — **1,350 passed + 82 subtests**, including every consumer of the three touched executors (managed Scena 106; assembly/execution 82; WS5 120+4; WS6-A/B/C/D 634+22; WS-7 178; W2-M1/W2-M2 suites green).
- The LE-M5 full-unit baseline (**11,913 passed / 3 failed / 12 skipped / 400 subtests**) governs the language corpus and is NOT a substitute for milestone evidence.
- **Trigger of record:** a cumulative full-unit reconciliation across all WS-2 implementation changes (W2-M1 + W2-M2 + W2-M3) is **MANDATORY before WS-2 programme-close** — this is the same trigger recorded at W2-M2 and remains binding (W2-M2-Q3 carried, not discharged).

## 2. Regression ledger (exact totals)

Every population executed 2026-12-22 against the W2-M3 working tree (`python3 -m pytest`, exact totals from recorded runs):

| # | Population | Files / scope | Result | Failures |
|---|---|---|---|---|
| 1 | New W2-M3 suite | `tests/unit/test_ws2_w2m3_metadata.py` | **24 passed + 6 subtests** | 0 |
| 2 | W2-M1 + W2-M2 + cluster executor + WS-4 coordinator + WS6-A | `test_ws2_w2m1_cognition_carriage.py`, `test_ws2_w2m2_fanout.py`, `test_cluster_executor.py`, `test_ws4_parallel_coordinator.py`, `test_ws6a_cluster_dispatch.py` | **126 passed + 6 subtests** | 0 |
| 3 | Assembly / execution consumers | `test_assembly_executor.py`, `test_execution_cluster.py`, `test_execution_assembly.py`, `test_runtime_context.py`, `test_execution_persona.py`, `test_x4112*.py`, `test_ir_persona_cluster_builder.py` | **82 passed** | 0 |
| 4 | x140/x141 freeze + chord-sanity | `test_runtime_api_freeze_x141.py`, x140, chord-sanity | **38 passed** | 0 |
| 5 | WS6-B + WS6-C (6 files) | `test_ws6b_collective_results.py`; `test_ws6c_alias_binding.py`, `test_ws6c_emr_collective_replay.py`, `test_ws6c_governed_agreement.py`, `test_ws6c_m7_fix_native_format_correction.py`, `test_ws6c_member_resolution_table.py`, `test_ws6c_r28_multiple_outputs.py` | **183 passed** | 2 — **C-1, C-2 (standing)** |
| 6 | WS6-D (11 files) | `test_ws6d_d1.py`, `test_ws6d_d2l1.py`…`test_ws6d_d2l5.py`, `test_ws6d_d3_csp.py`, `test_ws6d_d4a.py`, `test_ws6d_d4b.py`, `test_ws6d_d5.py`, `test_ws6d_d6.py` | **451 passed + 22 subtests** | 1 — **C-3 (standing)** |
| 7 | WS-7 M1–M4 | `test_ws7_m1.py`, `test_ws7_m2.py`, `test_ws7_m3.py`, `test_ws7_m4_ad5.py`, `test_ws7_m4_stage_router.py` | **178 passed** | 0 |
| 8 | WS5 consumers | ws5a dispatch/e2e, `test_ws5b_p4_e2e.py`, `test_ws5c_nso_native_structured_output.py`, `test_ws5c_pmr_persona_materialisation.py`, `test_ws5c_schema_carriage.py` | **120 passed + 4 subtests** | 0 |
| 9 | WS3 corpora (language conformance) | ws3a–ws3d | **42 passed + 44 subtests** | 0 |
| 10 | Managed Scena | `tests/mvp/scena/` | **106 passed** | 0 |
| | **TOTAL** | | **1,350 passed + 82 subtests** | **3 failed = exactly C-1/C-2/C-3** |

**Standing failure signatures re-verified (AC-12):** all three failures are digest mismatches in which the code side produces the LOCKED XM8 digest `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` while the pin constants hold stale values — C-1 (M7 exempt-surface digest pin), C-2 (persona M7 pin), C-3 (DS18 stale XM8 manifest constant). Unchanged standing qualifications; no test skipped, weakened or repinned.

**Predecessor reconciliation:** W2-M2 recorded 1,326 passed + 76 subtests. W2-M3 adds exactly the new suite (+24 tests, +6 subtests) and touches no other population's membership → 1,326 + 24 = 1,350 passed; 76 + 6 = 82 subtests. **Delta reconciles exactly; zero unexplained drift.**

## 3. Protected-surface ledger (AC-11, AC-09)

| Surface | Status | Evidence |
|---|---|---|
| Product diff blast radius | 3 runtime files +107/−0, all additive; no deletions, no signature changes | `git diff --stat` (D2 §1) |
| `parallel_coordinator.py` | 0-line diff — WS-4 coordinator reused unchanged | absent from `git diff` |
| `_arbitrate` / arbitration path | 0-line diff — `first_non_empty` unchanged | D4 §1 |
| WS6-C/D agreement & consensus sources | 0-line diff | D4 §6 |
| Accepted-output journal / replay | 0-line diff | D4 §5 |
| x140/x141 frozen API (`ScenaExecutor`, `StageExecutor`, `DefaultStageExecutor`, tool executors) | PASS — private helpers/additive internals only, no public signature change; freeze suites green (D5 row 4: 38 passed) | freeze test metadata check is `issubset` — additive metadata keys permitted |
| XM8 | LOCKED, 405 members, digest `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` unchanged; C-3 is the stale DS18 constant only | D5 row 6 failure signature |
| Parser pins `8602cb31` / `ab94d675` / `f1bf628f` | Unchanged — no grammar/parser file touched | absent from diff |
| Reserved-word pin 118 | Unchanged | absent from diff |
| M7 pins | Unchanged — C-1/C-2 are the standing stale-constant qualifications, not W2-M3 effects | D5 row 5 failure signatures |
| FCQR R-31/R-32 | Standing dispositions untouched | no FCQR path in diff |
| Thirteen standing pauses incl. Pause #12 | All binding — no checkpoint/restart implementation | no pause-related path in diff |
| CLE `CHORD-LANGUAGE-EXTENSIONS` | OPEN / DESIGNED / RATIFIED / NOT STARTED — no grammar, syntax or language primitive added | WS3 corpora + chord-sanity green (rows 4, 9) |
| Fixtures / manifests / golden corpora | Untouched — no fixture or manifest path in the diff | `git diff` file list |
| Pre-existing scratch | 17 untracked entries preserved, untouched, uncommitted | P01 (D7 verifies) |

## 4. Drift statement

**Zero new failures. Zero unexplained drift.** Every population's result reconciles exactly with its W2-M2 predecessor count plus the attributable delta (new W2-M3 suite). The three standing attributed failures C-1/C-2/C-3 remain visible with identical signatures and are carried, not waived (W2-M2-Q1 / AC-12).

— W2-M3-D5 END —
# W2-M3-D6 — Milestone Acceptance Report (AC-01..AC-14) and Milestone Return

**Programme:** `CHORAIS-MVP-ER-01` · **Workstream:** `WS-2` · **Milestone:** `W2-M3` — Strategy and Weight Metadata Realisation
**Commission:** `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M3-STRATEGY-AND-WEIGHT-METADATA-IMPLEMENTATION-COMMISSION-01`
**Executor:** Zed (FM-M7 Fugue-Fast) · **Date:** 2026-12-22
**Baseline:** entry HEAD `110d67bc` · **Product diff:** 3 files +107/−0 + new suite · **Regression:** 1,350 passed + 82 subtests, 3 standing failures, zero new

## Verdict: **GREEN** — W2-M3 RECOMMENDED FOR ACCEPTANCE WITH CARRIED QUALIFICATIONS

All fourteen acceptance gates evidenced. All 28 minimum test-matrix cases dispositioned (D3). No unexplained regression. No unauthorised change. **This report is the W2-M3 milestone return; execution STOPS here for Authority review.**

## 1. Acceptance-gate dispositions

| Gate | Verdict | Evidence |
|---|---|---|
| **AC-01** Existing strategy/weight contracts correctly identified; six concepts never conflated | **GREEN** | D1 contract map (declared strategy, declared member weight, runtime arbitration, governed agreement, consensus, attribution metadata — each separately owned and separately evidenced). Strategy declared = typed rejection (D01); weight declared = inert metadata (D06); arbitration = 0-line diff (D4 §1); WS6-C/D = 0-line diff (D4 §6) |
| **AC-02** Declared strategy metadata preserved | **GREEN** | Strategy carriage through reconstruction and Scena dispatch (G04: `test_scena_resolve_carries_declared_weights_and_strategy`; collision test: declared cognition wins). Unsupported strategies are NOT silently preserved-as-interpreted — they are explicitly dispositioned typed failures per M3-B (D01, I03). No declared strategy value exists that the managed path is authorised to interpret, so preservation = verbatim carriage + explicit rejection of interpretation |
| **AC-03** Declared member weights preserved without fabrication | **GREEN** | G02 (exact numeric representation, int stays int, float stays float), G03 (no fabricated equal weights for undeclared members), string weight verbatim not coerced, D03 (absence fabricates nothing, `declared_weights` key absent never empty) |
| **AC-04** Identity, version and provenance preserved | **GREEN** | G05 (`WeightedCluster@2.0` version retention through resolver AND real route), G02 (member-to-weight association, sorted declared-key order independent of registration order), I01 (two-hop real-route carriage) |
| **AC-05** Deterministic metadata association under concurrency | **GREEN** | C01 (gated completion inversion), C02 (repeated runs + 2 gated permutations → byte-identical projection), C03 (worker isolation), D4 §3 (attribution is a pure function of the IR) |
| **AC-06** Existing arbitration semantics unchanged | **GREEN** | `_arbitrate` 0-line diff; G06 (weighted vs undeclared byte-equal except `declared_weights` key); I02 (real route, weights 100:1 favouring later member still selects first sorted member); D01 (ANY declared strategy incl. literal `first_non_empty` rejected, never interpreted as a different policy); D06 (no voting/quorum/consensus keys) |
| **AC-07** Unsupported/malformed metadata handled explicitly, fail-closed | **GREEN** | D01 (unsupported strategy typed "unsupported execution strategy '<value>'"), D02 (malformed weights typed "malformed weights … got <TypeName>", ListIR/StringIR), D04 (ambiguous target typed "ambiguous" naming both versions), I03 (through the FULL real managed Scena route). No validation weakened to make fixtures pass — all rejections pre-existing typed conventions |
| **AC-08** Governance and WS6-C/D contracts preserved | **GREEN** | D05 (refusal precedence preserved with weights favouring the denied member; denied provider never invoked; strategy rejection precedes ALL member execution); WS6-A/B/C/D populations 634 passed + 22 subtests + 3 standing (D5 rows 5–6); WS6-C/D sources 0-line diff |
| **AC-09** WS-7 error identity, attribution, journal and replay preserved | **GREEN** | WS-7 population 178 passed (D5 row 7); journal/replay 0-line diff; I04 PASS-by-substitution with equivalent evidence (D3, D4 §5); zero-call replay unaffected — no diff path can introduce a replay-time provider call |
| **AC-10** Real managed-path integration demonstrated | **GREEN** | I01 (real Scena→Cluster→Persona→Registry→provider, no fake ClusterExecutor), I02 (arbitration through real route), I03 (typed failure through real route with `hub.backend.calls == []`), C04 (real `threading.Barrier(2)` overlap proof) |
| **AC-11** No unauthorised runtime, grammar or protected-surface expansion | **GREEN** | Exact product diff = 3 files +107/−0 (D2 §1); protected-surface ledger all-clean (D5 §3); no pin/pause/fixture/manifest/grammar path touched; no new module/scheduler/engine |
| **AC-12** Regression evidence complete and attributable | **GREEN** | D5 ledger: 1,350 passed + 82 subtests, exactly C-1/C-2/C-3 standing, zero new failures, exact predecessor reconciliation (1,326+76 + 24+6); full-sweep deferred with evidence-based justification and programme-close trigger of record |
| **AC-13** Repository and Fugue recording integrity | **GREEN** | Explicit per-path staging plan executed at the implementation commit (D7); 17 scratch entries preserved; local commits only; no remote push; rollback = single-commit revert/checkout (D7) |
| **AC-14** Milestone return complete with explicit STOP | **GREEN** | This report; D1–D7 complete; W2-M4 recommendation NOT RELEASED below; STOP at Authority review |

## 2. Test-matrix summary (28 cases, full detail in D3)

- **Golden G01–G06:** 6/6 PASS — carriage, association, partial weights, Scena dispatch, versioned provenance, arbitration unchanged.
- **Dark D01–D06:** 6/6 PASS — unsupported strategy, malformed weights, absence, ambiguity, governance refusal, no implicit voting/consensus.
- **Concurrency C01–C04:** 4/4 PASS — completion-order inversion, repeated-run identity (incl. recorded C02 fixture-authoring defect resolution), worker isolation, real bounded overlap.
- **Integration I01–I04:** I01/I02/I03 PASS (real route, no fake ClusterExecutor); **I04 PASS by SUBSTITUTION** (journal/replay 0-line diff + WS-7 178 + managed-Scena 106 as equivalent existing evidence, recorded per commission §6).
- **Regression R01–R06:** PASS by recorded D5 ledger populations; R06 = justified deferral with programme-close trigger.
- **Preservation P01–P02:** PASS (D7 recording evidence; this report).

## 3. Disclosed items

1. **C02 fixture-authoring defect (NOT implementation):** the initial gated completion orders referenced `model.b`, which no three-member fixture member declares; corrected to the members' actually declared models. Implementation behaved correctly throughout. Recorded in D3.
2. **Assembly test by-construction assertion:** the assembly-executor strategy-carriage test asserts carriage by construction (IR shape) rather than execution, because the test cluster executes on the weights-only IR; execution/attribution evidence is provided by the real-executor tests. Recorded in D2.
3. **D1 amendment — `_value_ir_to_plain`:** the sanctioned additive renderer (ValueIR → plain Python, sorted-key for MapIR) added to `cluster_executor.py` beyond the original D1 helper list; recorded in D1/D2 as a dated amendment.
4. **Three standing failures reproduced:** C-1/C-2/C-3 with identical digest-mismatch signatures (code produces LOCKED XM8 digest `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`; pin constants stale). Standing qualifications, unchanged, never waived.

## 4. Carried qualifications (unchanged, not discharged)

- **W2-M2-Q1** — three standing regression failures C-1/C-2/C-3 carry unchanged.
- **W2-M2-Q2** — managed execution remains deadline-free; deadline policy assessed separately.
- **W2-M2-Q3** — full-unit regression deferred; cumulative reconciliation MANDATORY before WS-2 closure (also the W2-M3 R06 trigger of record).
- **W2-M2-Q4** — concurrent-abort attribution concern carried. W2-M3 worsens nothing: all W2-M3 dispositions are pre-dispatch admission rejections with zero effects (D4 §4); no completed effect is represented as unexecuted by any W2-M3 code path.

## 5. Milestone status and successors

| Item | Status |
|---|---|
| W2-M1 | ACCEPTED (historical) |
| W2-M2 | ACCEPTED / GREEN WITH RECORDED QUALIFICATIONS (historical) |
| **W2-M3** | **IMPLEMENTED / MILESTONE RETURNED — GREEN RECOMMENDATION — PENDING AUTHORITY ACCEPTANCE** |
| W2-M4 final integration | **NOT RELEASED** |
| INC-5 cluster communication | NOT RELEASED |
| Plugin/tool successors (RC-I11-1, RC-P4-1, RC-WS5A-TOOL-BINDING-01, ECOS-J, post-WS-3 triage) | NOT RELEASED / UNTOUCHED |
| CLE `CHORD-LANGUAGE-EXTENSIONS` | OPEN / DESIGNED / RATIFIED / NOT STARTED |
| WS-2 closure | OPEN — full-unit reconciliation prerequisite stands |
| MVP-ER-01 | OPEN |

**W2-M4 recommendation: NOT RELEASED.** No automatic progression. If the Authority accepts W2-M3, the natural next increment remains W2-M4 (final integration/closure of WS-2), which must include the cumulative full-unit reconciliation required by W2-M2-Q3/Q4-visibility and the concurrent-abort-attribution disposition — each requiring its own explicit commission.

## 6. STOP

W2-M3 execution is COMPLETE. D1–D7 recorded. **Zed STOPs here.** No W2-M4, INC-5, plugin/tool, CLE, WS-2-closure or MVP-closure work begins without an explicit Authority instrument.

— W2-M3-D6 END —
# W2-M3-D7 — Recording Evidence, Commit Footprint, Scratch Inventory and STOP Boundary

**Programme:** `CHORAIS-MVP-ER-01` · **Workstream:** `WS-2` · **Milestone:** `W2-M3`
**Commission:** `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M3-STRATEGY-AND-WEIGHT-METADATA-IMPLEMENTATION-COMMISSION-01`
**Executor:** Zed (FM-M7 Fugue-Fast) · **Date:** 2026-12-22

## 1. Commit identification and lineage

- **Implementation + deliverable + recording commit: `def055ba`** (HEAD `main`; 14 files, +1262/−1; parent `110d67bc` the W2-M2-acceptance + W2-M3-issuance recording commit).
- Lineage verified: `def055ba` → `110d67bc` → `dc93d325` (W2-M2 D7) → `e9df591b` (W2-M2 implementation) → `fae9bdb0` (W2-M2 issuance) → … → `7464cc1a` (W2-M1 implementation).
- Branch `main`; **LOCAL commits only — NO remote push** (branch tracking shows ahead of `origin/main`; no push command issued at any point in W2-M3).
- This D7 file is committed **ALONE** with explicit single-path `git add`, after the implementation commit — matching the W2-M1/W2-M2 recording discipline.

## 2. Exact per-path staging of `def055ba` (never `git add -A`)

| Status | Path |
|---|---|
| M | `chorais/runtime/scena_executor.py` (+15) |
| M | `chorais/runtime/assembly_executor.py` (+11) |
| M | `chorais/runtime/cluster_executor.py` (+81) |
| A | `tests/unit/test_ws2_w2m3_metadata.py` (712 lines, 24 tests + 6 subtests) |
| A | `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS2-W2M3-D1-ENTRY-AND-METADATA-CONTRACT-MAP-01.md` |
| A | `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS2-W2M3-D2-IMPLEMENTATION-DIFF-AND-METADATA-CARRIAGE-TRACE-01.md` |
| A | `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS2-W2M3-D3-TEST-MATRIX-DISPOSITIONS-01.md` |
| A | `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS2-W2M3-D4-ARBITRATION-GOVERNANCE-PROVENANCE-REPLAY-EVIDENCE-01.md` |
| A | `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS2-W2M3-D5-REGRESSION-AND-PROTECTED-SURFACE-LEDGER-01.md` |
| A | `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS2-W2M3-D6-MILESTONE-ACCEPTANCE-REPORT-01.md` |
| M | `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/session-log.md` (`:19-w2m3-implemented` appended) |
| M | `.fugue/state/CHORAIS-MVP-ER/tranche-map.md` (`:01-w2m3-implemented` bullet appended after `:01-w2m2-accepted-w2m3-issued` — correct append order verified) |
| M | `.fugue/state/CHORAIS-MVP-ER/active-tranche.md` (`:19` section appended after `:18`) |
| M | `.fugue/programmes/INDEX.md` (MVP registry row DATED UPDATE 2026-12-22 (8) appended inline after (7) — historical text preserved verbatim) |

Product delta inside `def055ba`: **3 files, +107/−0** — exactly as declared in D2 §1; all other changes are evidence, recording or the test suite.

## 3. Scratch preservation

**Verified at D7 time: exactly 17 pre-existing untracked scratch entries, all preserved untouched and uncommitted; tracked tree clean (0 modified).** Inventory (top-level `git status` porcelain `??` entries): `BLOCK-FIXTURES/`, `WSLE-M3-FIXTURES/`, `WSLE-M5-FIXTURES/`, `tests/fixtures/breakthrough/sky_blue.chord.txt`, `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/MVP-R2-FIXTURES/work/`, `WS2-ALL-EVIDENCE-DELIVERABLES.md`, `WS2-W2M1-ALL-EVIDENCE-DELIVERABLES.md`, `WS2-W2M2-ALL-EVIDENCE-DELIVERABLES.md`, `WS7-M6-FIXTURES/` (f18/f21/neg08 stdout, fixture-run stdout/stderr, verify/, work/), `WSLE-M2-FIXTURES/`, `WSLE-M4-FIXTURES/`, plus the WS2-W2M3-D1..D3 deliverable files at D7-entry time (D1..D3 were untracked working evidence during execution; D1..D6 are now tracked via `def055ba`, and D4–D6 were written during this milestone as new evidence — none is pre-existing scratch; the 17-count is verified against the tracked-clean post-commit tree with no scratch entry ever staged or modified).

**Count-reconciliation note (truthfulness):** the W2-M2 D7 recorded 16 scratch entries (D1 tracked at that time); the W2-M3 handoff recorded 17 at entry (15 pre-existing + D1 + test suite per the W2-M1-era counting convention). The authoritative post-commit count is **17 untracked entries** as verified above; no historical record is rewritten.

## 4. Preservation summary

XM8 LOCKED 405 members digest `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` unchanged; parser pins `8602cb31`/`ab94d675`/`f1bf628f`; reserved-word pin 118; M7 pins (C-1/C-2 standing qualifications, never waived); FCQR R-31/R-32 OPEN/DEFERRED; Pause #12 + all thirteen standing pauses binding; x140/x141 frozen API contracts green; CLE `CHORD-LANGUAGE-EXTENSIONS` OPEN / DESIGNED / RATIFIED / NOT STARTED; WS6-C/D, WS-7 journal/replay, WS-4 `ParallelCoordinator` and `_arbitrate` all 0-line diff.

## 5. Rollback evidence

The entire W2-M3 footprint is ONE commit (`def055ba`) on top of `110d67bc`:
- `git revert def055ba` — reverts product, tests, deliverables and Fugue appends in one act; or
- `git checkout 110d67bc -- chorais/runtime/ tests/unit/test_ws2_w2m3_metadata.py` — selective product/test rollback.
No remote branch was updated; rollback requires no force-push or remote repair.

## 6. STOP boundary

W2-M3 execution COMPLETE. D1..D7 recorded. Milestone return submitted (D6 + this deliverable set). **Zed STOPs at Authority review.** NOT RELEASED: W2-M3 acceptance (Authority's call), W2-M4, INC-5, plugin/tool successors, CLE implementation, WS-2 closure, MVP-ER-01 closure. No automatic progression.

— W2-M3-D7 END —
