# D10: Binding Conformance Matrix (AB-01..AB-12)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01
Executor: Zed. Status: COMPLETE. Date: 2026-12-14.

Findings source: D8 (Aggregate Execution-Object and Binding Assessment). This
matrix maps each AB scenario to either executed evidence or a **recorded gap**.
Per commission §9, gaps are recorded, never fabricated into passing examples.
Gate AG-BIND satisfied: no claim of aggregate-stage interpolation realisation is
made anywhere in this package.

## Pin tests (`TestAggregateBindingPins` in `tests/unit/test_aggregate_strategy.py`)

Two pins are enshrined as regression tests. Both document **existing**
behaviour; neither asserts new capability.

- **AB-09 pin** — `test_ab09_unresolved_reference_carried_literally`: an
  authored `${name}` reference that resolves against nothing is carried
  **literally** (serialised back as the authored `${dotted.path}` string) with
  **no diagnostic**. This documents the inherited WS-1 finding 2a (silent
  unresolved-reference carriage). It is acceptable to enshrine because it
  records a real, existing resolution pathway and its silence is an already
  recorded WS-1 concern — it does not manufacture realisation.
- **AB-02 pin** — `test_ab02_participant_outputs_stage_keyed_distinct`: two
  participants producing the same value name do not collide; outputs land in
  `accumulated_outputs` keyed `stage:<stage_id>`, preserving distinctness.

## Matrix

| ID | Scenario | Disposition | Evidence |
|---|---|---|---|
| AB-01 | One participant produces `name` — binding source identified | **GAP RECORDED** (C-8b) | D8 §5: participant results land in `accumulated_outputs` under `stage:<id>` keys; **no authoring surface can reach them** — interpolation resolves only against explicit invocation arguments and stage-local/config values. Stage-keyed distinctness itself is proven by AB-02 pin. |
| AB-02 | Two participants produce different `name` values | **EXECUTED — documented** | `test_ab02_participant_outputs_stage_keyed_distinct` (pin). No collision; stage-keyed. |
| AB-03 | QUORUM selects two of three — available result population | **GAP RECORDED** (C-8b) | Join decision and `merge_order` evidence exist (D9 AG-05); the selected result *population* is visible to the runtime evidence layer only, not to the aggregate-stage body. |
| AB-04 | ANY selects one — winner result accessibility | **GAP RECORDED** (C-8b) | Winner is identifiable in join evidence; winner output not addressable from aggregate body. |
| AB-05 | FIRST completes on failure — failure result handling | **GAP RECORDED** (C-8b) | Join decision carries stage_status; failure result object not addressable from body. |
| AB-06 | ALL completes successfully — complete result set | **GAP RECORDED** (C-8b) | Complete result set present in `accumulated_outputs`; unreachable by authoring surface. |
| AB-07 | Partial timeout — only eligible results available | **GAP RECORDED** (C-8b) | Partial merge evidence exists (AG-11); eligibility boundary not observable from body bindings. |
| AB-08 | Late participant completes — cannot mutate completed bindings | **PARTIALLY DISPOSITIONED** | Late-participant exclusion is proven at the join/evidence layer (D7 §bounded-drain; AG-19-family scope evidence). Whether a late write could reach body bindings is moot in practice because body bindings cannot see participant outputs at all (C-8b). No new semantics introduced. |
| AB-09 | Missing `name` reference — explicit failure or recorded gap | **EXECUTED — pin (documents WS-1 2a)** | `test_ab09_unresolved_reference_carried_literally`. Resolution: silent literal carriage, no diagnostic. Recorded as inherited concern C-8a, not introduced by this commission. |
| AB-10 | Participant-qualified reference | **GAP RECORDED** (C-8b) | No supported syntax exists for participant-qualified references. Not invented (§14 forbids new interpolation syntax). |
| AB-11 | Aggregate body tool invocation — binding evaluated at correct stage | **BOUNDARY RECORDED** | Aggregate bodies carrying tool rows fail with `runtime.stage.invocations_unexecuted`; bodies are goto-only in this corpus (see D11 fixture design and D16 residual concern). Binding evaluation inside aggregate bodies is therefore untestable end-to-end today. |
| AB-12 | Replay — binding source and selected result attributable | **PARTIALLY DISPOSITIONED** | Replay determinism of the join and merge ordering is proven (AG-16, AG-SP-12). Attribution of *binding sources* is limited to the stage-keyed output ledger (AB-02); unqualified interpolation attribution is inapplicable given C-8b. |

## §8.2/§8.3 conclusions carried forward from D8

- **Execution object**: aggregate-stage body executes against the stage
  execution context established by `_execute_tool_stage`-family machinery for
  post-join `: tool` stages; the aggregate stage body itself (goto-only in the
  accepted corpus) runs after a valid join decision with a precomputed StageResult.
- **Resolution precedence**: interpolation resolves against explicit invocation
  arguments first, then stage-local/config values; unresolved references
  serialise to authored literals (AB-09 pin). No precedence rule was invented;
  the existing precedence was traced and recorded.
- **No new namespace, no new precedence**: per §14, none introduced; both would
  have triggered ST-10.

## Result

**AB-02, AB-09 executed as documentation pins. AB-01, AB-03..AB-07, AB-10
recorded as explicit gaps (concerns C-8a/C-8b). AB-08, AB-11, AB-12 partially
dispositioned with the limiting boundary named.** Gate AG-BIND satisfied: the
binding report is complete and no interpolation realisation is claimed.
