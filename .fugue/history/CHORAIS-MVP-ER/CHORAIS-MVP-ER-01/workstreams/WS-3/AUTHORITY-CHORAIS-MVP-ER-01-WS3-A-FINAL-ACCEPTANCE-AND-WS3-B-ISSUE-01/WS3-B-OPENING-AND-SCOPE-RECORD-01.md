# WS3-B-OPENING-AND-SCOPE-RECORD-01

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01 — **FORMALLY ISSUED** by AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-FINAL-ACCEPTANCE-AND-WS3-B-ISSUE-01 §8 (effective upon formal recording, 2026-12-14)
**Gate:** WS3-B0 mandatory opening verification (disposition §9; commission §4)
**Programme:** Chorais MVP Execution Realisation · **Tranche:** CHORAIS-MVP-ER-01 · **Executor:** Zed
**Verification point:** HEAD `573c32f6`, working tree clean except the known stray RC-FCP-1 file (deliberately uncommitted) and this recording session's evidence files. **Date:** 2026-12-14.

## Determination

**PASS WITH CONDITIONS.**

All ten B0 items verified; no excluded surface is implicated; no standing pause prohibits the commissioned scope. Conditions C-1..C-3 (§12) are recorded ambiguities that WS3-B implementation MUST resolve; none requires an Authority decision before behavioural implementation begins, because each has an authorised resolution path inside the issued commission (§5.3, B-2, NB-01..NB-10).

## B0-1: WS3-A baseline — VERIFIED

- HEAD `573c32f6` sits directly on the accepted fixture-gate commit `637856de`; the accepted WS3-A implementation (`38ad5f82`) and fixture corpus are intact; no production file modified since.
- WS3-A conformance population fresh at this verification point: `tests/unit/test_ws3a_binding_realisation.py` + `tests/unit/test_ws3a_system_probe_sp_a.py` — **31 passed**; `tests/unit/test_ws3a_fixture_corpus_fa.py` — **14 passed** (8 subtests).
- The five-root contract, loud-failure semantics, reserved-key protection and binding provenance are all active in `chorais/runtime/stage_executor.py` (resolver `_resolve_binding`/`_resolve_bindings`; `binding_root_permissions` enforcement; `runtime.policy.binding_reference_prohibited` diagnostics).

## B0-2: Stage identity — VERIFIED, AMBIGUITY RECORDED (Condition C-1)

Inspected facts:

- Chord lowering produces plan identifiers as `stage_{node_id}`: `chord/bootstrap/assembly_lowering.py:138` (`stage_id = f"stage_{node_id}"`), `:215` (`CanonicalStage(id=f"stage_{node_id}")`), `:375` (`node_stage_map` `stage_id`), plus fixed `stage_Start`/`stage_End` (`:431`/`:456`).
- Runtime results are stored under the plan `stage_id` key (`chorais/runtime/stage_executor.py:179` `state.accumulated_outputs[stage_id] = …`) with a `stage:<name>` fallback lookup (`chorais/runtime/runtime_loop.py:1206–1208`).
- The WS3-A author-facing `stages.` root exposes these plan identifiers (RC-WS3A-1 finding).

**Recorded ambiguity (to resolve in implementation, per commission §5.3 and disposition §6.1):** three identity layers exist — (a) the Chord-authored stage/node identity, (b) the lowered plan identifier `stage_{node_id}`, (c) runtime storage keys (`stage_id` plain and `stage:<name>` fallback). WS3-B SHALL implement the mapping (a)→(b)→(c) explicitly with no silent fallback to arbitrary plan IDs; a reference to an authored stage name that cannot be mapped SHALL fail loudly (NB-02-class diagnostic), not silently resolve via the `stage:` fallback.

## B0-3: Join evidence — VERIFIED SUFFICIENT (Condition C-2)

Inspected facts (no modification performed):

- `chorais/runtime/parallel_coordinator.py:298` `JoinResult` carries `status`, `strategy`, `quorum_n`, `merged_outputs`, `records: tuple[ParticipantRecord, …]`, `winner`, `errors`, `join_evidence`, `decision_kind`, `timeout_partial`.
- `:273` `ParticipantRecord` carries `key`, `authored_order`, `status`, `completion_order`, `outcome`, `post_join` (straggler exclusion flag), `drain_expired` — per-participant, per-status attribution in authored order.
- `:308`–`_build_evidence`/`:794`/`:1012–1034` produce `join_evidence` (strategy, quorum_n, participant_count, decision kind/stage_status, timeout_mode, deterministic_asserted); `_aggregated_keys` (`:842+`) deterministically enumerates exactly which participants aggregate under each strategy (FIRST/ANY → winner only; NAMED/QUORUM → decided-terminal successes; ALL → all pre-decision terminal).
- Late/straggler handling: `_drain_stragglers` records post-join outcomes as attributable but **never aggregates them** (`post_join: True`, statuses stay undecided) — direct support for C8B-06/NB-05.
- Propagation into stage evidence: `chorais/runtime/stage_executor.py:46` `WS4_JOIN_EVIDENCE_KEY = "__ws4_join_evidence__"`; `:845` stored into stage locals; `:184–186` popped into `stage_end_metadata["join_evidence"]`.

**Assessment:** the existing `join_evidence` + `ParticipantRecord` population is **sufficient to derive eligibility** (winner, eligible selected population, per-participant status including failed/refused/abandoned/late) without scanning accumulated runtime outputs and without coordinator changes — satisfying commission B-2 and §5.1.

**Condition C-2:** `join_evidence` is carried through `stage_end_metadata`, not through the author-facing binding environment; WS3-B must wire the eligibility derivation from this evidence into the `joins.` root inside `stage_executor.py` (permitted pinned surface), consuming the evidence as produced by the coordinator — never re-deriving selection.

## B0-4: Governance — VERIFIED

- `MVP-GOV1-01` enforcement locus intact: `_effective_governance_metadata` (`stage_executor.py:1016`, definition `:1718`); `binding_root_permissions` consumption (`:2049+`) refusing prohibited roots with `runtime.policy.binding_reference_prohibited` **before** dependent execution; GC1–GC8 respected; GOV1-01..10 green in the accepted WS3-A suite.
- WS3-B SHALL extend binding-source eligibility (joins./stages. results) through this same locus; no competing governance authority is authorised (commission §11; disposition §6.2).

## B0-5: Fixture corpus — VERIFIED

`scripts/chord-sanity-all` executed fresh: **0 failed files, 0 errors, all files passed** (114-fixture corpus incl. the 8 WS3-A fixtures). The canonical invocation remains `scripts/chord-sanity-all`; the disposition-level alternative literal `scripts/chord_sanity tests` does not exist in this repository (disclosed since the fixture-completion report; canonical is `scripts/chord-sanity tests`).

## B0-6: Interim XM8 — RECONCILED

`tests/mvp/test_xm8_lockdown.py` executed fresh: **12 failed / 3 passed / 391 subtests passed** — exactly the twelve authorised drift rows (Rows 1–12) individually reconciled in the interim ledger `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS3-TRANSITION-01.md`; manifest digest `c29c6aeb…` (membership 397) unchanged; **zero unexplained drift**. Known SUBFAILED paths (`validation_error.chord/.json` legacy subfails) remain separately attributed per the six-entry stop record. No manifest modification performed or authorised.

## B0-7: Permitted surfaces — CLASSIFIED

| Surface | Class | WS3-B role |
|---|---|---|
| `chorais/runtime/stage_executor.py` | **Pinned** (interim ledger row; extend before modification) | `joins.` root binding production/resolution; eligibility wiring from `join_evidence`; stage-identity mapping in the resolver; NB diagnostics |
| `chorais/runtime/runtime_classes.py` | **Pinned** (ledger row) | only if result-binding structures need additive fields |
| `chorais/runtime/runtime_loop.py` | **Pinned** (ledger row 1 `0b4dacd9…`) | only if result carriage needs extension |
| `chord/bootstrap/assembly_lowering.py` | Unpinned | binding-producer wiring for join-result bindings if lowering-side carriage is required |
| `chorais/runtime/parallel_coordinator.py` | **EXCLUDED** (manifest-excluded per WS-4 closure §7.2; commission §13) | **no modification** — coordinator semantics, join strategies and `_drain_stragglers` behaviour are read/consumed only |
| `chorais/scena/*`, `chord/parser/*`, `chord/ir/*`, `ChordParser.py`, grammar/EBNF | **EXCLUDED** (manifest-frozen) | no grammar/parser/AST/EffectiveIR change |
| `distributions/chorais-probe/**` | **EXCLUDED** (System Probe pause) | no probe modification |
| tests/unit/**, tests/fixtures/runtime/**, .chord fixtures | Unpinned (additive) | C8B/NB/SP-B conformance tests, fixtures, manifests |
| XM8 manifest | **EXCLUDED** | no re-freeze; ledger rows only |

## B0-8: Standing pauses — VERIFIED IN FORCE

All thirteen ECOS-F standing pauses remain carried unlifted (source: WS3-A opening record §174 verification; programme-inputs B8 lineage). None prohibits WS3-B as scoped: no grammar/parser change, no coordinator modification, no System Probe change, no manifest modification, no remote push, no new memory architecture, no WS-5 opening. The remote-push prohibition stands.

## B0-9: System Probe — VERIFIED UNCHANGED

`distributions/chorais-probe/src/chorais_probe/operations.py` — `OPERATIONS = ("system_name", "greet", "read_fixture", "delayed_echo")` (the four existing operations); the probe distribution is untouched since `a3ca5fc0` (WS-4-era preservation point). SP-B1..SP-B5 will use the existing `delayed_echo` (delays 0.6/0.2/0.4s) and `greet` operations; no extension authorised (SP-X2 remains separately commissioned only).

## B0-10: Regression populations — VALID

- WS3-A population: fresh this session — 31 conformance + 14 fixture tests passing.
- WS-4/aggregate families: fresh this session — `test_ws4_wait_semantics_w2`, `test_aggregate_strategy`, `test_ws4_probe_conformance`, `test_ws4_stage_executor_parallel`, `test_lst_level_s_timeout`, `test_ws4_timeout_modes_t3`, `test_ws4_parallel_coordinator` — **204 passed** (2 subtests).
- Full unit suite: accepted baseline **10,307 passed / 12 skipped / 0 failed** (2026-12-14, fixture-gate verification at `637856de`); re-run required at each WS3-B acceptance gate per commission §12.

## Conditions recorded

- **C-1 (stage identity):** the three-layer identity ambiguity (authored name → `stage_{node_id}` plan id → runtime `stage:`-class keys) SHALL be resolved by an explicit mapping in the resolver with loud failure on unmappable authored names (commission §5.3; gate WS3-B5; NB-02).
- **C-2 (eligibility derivation):** `joins.` eligibility SHALL be derived from `join_evidence`/`ParticipantRecord` as carried in `stage_end_metadata`, inside the permitted `stage_executor.py` surface; coordinator-derived selection is authoritative and SHALL NOT be re-derived or overridden (commission B-2, §5.1).
- **C-3 (provenance):** join-result binding provenance SHALL correlate join identity, strategy, participant identity and selection status with the existing WS3-A binding-provenance conventions, using existing execution-evidence vocabulary (commission §5.5–§5.6); any frozen trace-vocabulary change requires separate authority (stop condition).

## Next action

WS3-B behavioural implementation may commence within the issued commission scope, beginning with interim-ledger row creation for the first pinned-surface modification, under conditions C-1..C-3 and the commission's §14 stop conditions. WS3-C, WS3-D and WS-5 remain unopened.

End of opening record.
