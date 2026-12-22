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
