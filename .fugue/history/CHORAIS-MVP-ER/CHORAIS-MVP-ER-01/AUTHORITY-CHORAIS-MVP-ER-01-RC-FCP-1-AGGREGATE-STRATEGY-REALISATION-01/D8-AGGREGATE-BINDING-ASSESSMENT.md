# D8: Aggregate Execution-Object and Binding Assessment

Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01 (§8, §9 AB-01..AB-12; Addendum AG-A §7 AG-SP-21..AG-SP-28)
Gate addressed: AG-G6 (Binding Transparency)
Evidence basis: static implementation inspection + empirical probe `smoke_rcfcp1e.py` (output reproduced in §5; script deleted after capture)
Boundary: NO new binding syntax, namespace or precedence is authorised; this record establishes what IS, not what SHOULD be.

## 1. Executive answer to §8.1

For `stage J > aggregate strategy quorum_2 { tool Hello_you(value: "{{name}}") }`:

**`{{name}}` does not resolve to anything, and it does not fail.** The reference is lexically absorbed, materialises to the literal string `"${name}"`, and that literal is delivered verbatim to the tool as the invocation argument. No compile-time error is raised and no runtime interpolation exists for Chord-authored invocation arguments. Participant outputs are unreachable from the aggregate-stage body by any current authoring surface.

The previously anticipated `UnknownReferenceResolutionError` (loud failure at EffectiveIR build) does **not** fire on this path: per the accepted WS-1 "2a" disposition (`chord/conformance/dispositions.py`, `_VL + "InterpolatedStringIR"`), unresolved `InterpolatedStringIR` references **serialise to the authored `${dotted.path}` form** at materialisation, preserving the ratified X.10 query pathway. The probe confirms this empirically.

## 2. Execution-object inventory (§8.2)

| Object | Created by | When available | Accessible to aggregate body? | Chord-referenceable? |
|---|---|---|---|---|
| `RuntimeState` (`state`) | runtime_loop per run | always | internally (executor owns) | No authoring surface |
| `state.accumulated_outputs` | stage_executor L151–152; **participant flush locus** writes participant outputs under `stage:<id>` keys BEFORE the aggregate body executes | at join completion | Yes, internally | **No** — no Chord syntax reaches these keys |
| `state.stage_locals` | reset per stage (L98/L114); tool path stores `tool:<tool_id>` args (L442) | during stage | internally | No |
| Join decision (`decision{kind, winner, stage_status, cause, metadata}`) | `parallel_coordinator.join()` | at join | Carried inside `join_evidence` via `WS4_JOIN_EVIDENCE_KEY` → popped into the `stage_end` event metadata (stage_executor L157–159). **Not** a stage-local value the body can read | No |
| Join evidence (participants, completion/merge order, drain) | `_build_evidence` (parallel_coordinator) | at join | Event metadata only (above) | No |
| Invocation argument bindings (`config["input_bindings"]`) | **Nobody in the Chord compiler** — `grep input_bindings chord/**/*.py` = zero producers | n/a | Binding layer exists but is empty for Chord-authored compositions | No |
| `config["invocations"][i]["arguments"]` | EBC-1B carriage from Chord invocation args | materialisation | Yes — this is the only authoring surface into tool arguments | Yes, but see §3 |
| Interpolation compile-time universe | `EffectiveIRBuilder.resolve_value`/`_resolve_reference` (effective_builder.py ~L1585–1675) | EffectiveIR build | Resolves against `{inputs.<key>, <node_ids>.<output>, <uses-alias>.<field>}` only | Yes, for surfaces that flow through EffectiveIR value resolution |

Aggregate-stage-specific facts:

- The aggregate body executes through the **custom/tool stage pathway** (`aggregate_mode: true` config; stage kind `custom` with `invocations`), not through a dedicated aggregate executor. The join decision is complete before body execution (guaranteed by the flush locus + join sequence).
- `parse_strategy`/deciders operate in `parallel_coordinator`; the aggregate body executor never receives the join decision object as a value — only the `stage_end` metadata carries it.
- Post-partial/quorum joins: `state.accumulated_outputs["stage:<id>"]` contains only **completed** participant payloads (late/failed participants excluded at the flush locus); the set available at body execution is the selected/eligible population, not the authored population.

## 3. Binding-resolution chain for `{{name}}` (§8.3) — traced end-to-end

1. **Lexical absorption** — `{{name}}` in an invocation argument is parsed into `InterpolatedStringIR` with a single `InterpolationIR(reference=path=["name"])`.
2. **Materialisation** — per accepted WS-1 2a, an unresolved `InterpolatedStringIR` serialises to the authored `${dotted.path}` string form. `"name"` is not `inputs.*`, a node id, or a uses alias, so it serialises unresolved: `"${name}"`.
3. **Carriage** — the string lands in `stage.config["invocations"][0]["arguments"]["value"] == "${name}"` (probe output §5).
4. **Runtime** — `_execute_tool_stage` (stage_executor.py L394–442): authored arguments are used as-is; the only resolution vehicle is `config["input_bindings"]`, which the Chord compiler never populates. Precedence (recorded, L435–437): resolved bindings override authored arguments; with an empty binding layer the authored literal wins unchanged.
5. **Tool receives the literal text `"${name}"`.** No error is raised anywhere in the chain.

Precedence finding (§8.3): the only runtime precedence rule in force is **bindings-over-authored**. No other precedence exists for Chord tool arguments. The `${var:/node:/pipe:}` resolution in `scena_executor._resolve_pipe_argument_value` (L1349+) belongs to the scena pipe pathway and does not apply to Chord invocation arguments.

## 4. Ambiguity and limitation findings (§8.4, AB-01..AB-12, AG-SP-21..28)

| ID | Scenario | Established behaviour | Status |
|---|---|---|---|
| AB-01 | One participant produces `name` | Cannot be referenced from aggregate body; participant outputs keyed `stage:<id>` in `accumulated_outputs` have no authoring surface | **GAP (recorded)** |
| AB-02 | Two participants produce different `name` values | No collision possible via authoring — no reference surface exists. Internal `accumulated_outputs` keys are stage-qualified (`stage:<id>`), so no silent overwrite at the state layer | No authoring collision surface; state layer is keyed |
| AB-03 | QUORUM selects 2 of 3 | Only selected/eligible (completed) participant payloads are flushed before body execution | Attributed |
| AB-04 | ANY winner | Winner output is in `accumulated_outputs` before body execution | Attributed (unreachable from body) |
| AB-05 | FIRST completes on failure | Join fails the stage on a failure-decided FIRST; body is blocked by the precomputed error StageResult (validated in smoke parts 1–2) | Attributed |
| AB-06 | ALL success | Full participant set flushed | Attributed |
| AB-07 | Partial timeout | Only eligible (pre-deadline) results available for aggregation; late results excluded | Attributed |
| AB-08 | Late participant completes | Cannot mutate completed bindings — flush precedes body execution and is not re-entered (drain-bounded) | Attributed |
| AB-09 | Missing `name` reference | **Silent literal carriage** — no compile error, no runtime error; the tool receives `"${name}"` text. Contrast: EffectiveIR X.10 query-path resolution raises `UnknownReferenceResolutionError` loudly; the invocation-argument materialisation path does not (accepted WS-1 2a behaviour) | **GAP (recorded) — silent unresolved-reference carriage** |
| AB-10 | Participant-qualified reference | No supported syntax exists (no participant namespace in the interpolation universe) | **GAP (recorded)** |
| AB-11 | Aggregate body tool invocation | Binding evaluation occurs in `_execute_tool_stage` at body execution, after join completion | Attributed |
| AB-12 | Replay | Binding source is the static authored argument string; deterministic across replay (no dynamic resolution exists to vary) | Attributed |
| AG-SP-25 | Unqualified `{{name}}` | See AB-01/AB-09 | GAP (recorded) |
| AG-SP-26 | Participant-qualified reference | See AB-10 | GAP (recorded) |
| AG-SP-27 | Missing binding | See AB-09 | GAP (recorded) |
| AG-SP-28 | Late participant result | See AB-08 | Attributed |

Gate AG-BIND / AG-SP-C status: **the report is complete.** Per the commission, a binding gap does not block aggregate-strategy authoring provided it is explicitly recorded and no unsupported capability is claimed — that condition is met: **no claim of aggregate-stage interpolation realisation is made anywhere in this package.**

## 5. Empirical probe evidence (`smoke_rcfcp1e.py`, run 2026-12-14)

```
=== chord_to_scena of aggregate body with {{name}} tool arg ===
materialisation SUCCEEDED
stage_J config={'aggregate_mode': True, 'invocations': ({'arguments': {'value': '${name}'}, 'kind': 'tool', 'source_order': 0, 'target': 'Hello_you'},), 'kind': 'custom', 'parallel_strategy': 'quorum_2', 'source_order': 2, 'stage_id': 'j__2', 'transitions': ({'kind': 'goto', 'predicate': None, 'source_order': 0, 'target_stage': 'End'},)}

=== same body but reference to a declared assembly input ===
materialisation SUCCEEDED
stage_J config={'aggregate_mode': True, 'invocations': ({'arguments': {'value': '${inputs.greeting}'}, 'kind': 'tool', 'source_order': 0, 'target': 'Hello_you'},), 'kind': 'custom', 'parallel_strategy': 'quorum_2', 'source_order': 2, 'stage_id': 'j__2', 'transitions': ({'kind': 'goto', 'predicate': None, 'target_stage': 'End'},)}

=== participant result key availability: what lands in accumulated_outputs ===
(comment-only section; static facts in §2 cover this locus)
```

Note the second case: even `{{inputs.greeting}}` — a *declared assembly input* — serialises to the literal `"${inputs.greeting}"` and is delivered unresolved, because the binding layer is the only runtime resolution vehicle and Chord populates no bindings. The compile-time `${inputs.*}` universe governs EffectiveIR value resolution contexts, not the EBC-1B invocation-argument carriage.

## 6. Correctness concerns for Authority (no fix attempted — outside authority)

1. **C-8a (silent unresolved reference in tool arguments).** `{{name}}` and even `{{inputs.greeting}}` materialise and execute as literal `${...}` text with no diagnostic at any layer. This is the accepted WS-1 2a serialisation behaviour carried into a new (aggregate) locus; it is NOT introduced by RC-FCP-1, but the aggregate body inherits it. Recommended future disposition: a materialisation-time or tool-time loudness rule for unresolved interpolation in invocation arguments (requires separate Authority decision; touches WS-1 accepted behaviour).
2. **C-8b (participant results unreachable).** Participant outputs exist in `state.accumulated_outputs` under `stage:<id>` keys before the aggregate body runs, but no Chord authoring surface can reach them. Any future "aggregate body can consume participant results" capability requires a new binding namespace/precedence rule — explicitly ST-10 territory under this commission.

## 7. Preservation statement

No binding, interpolation, or precedence code was modified for this assessment. Probe script deleted after evidence capture. Files cited: `chorais/runtime/stage_executor.py` (L394–442, L1057–1114, L1669–1674), `chord/ir/effective_builder.py` (~L1585–1675), `chord/conformance/dispositions.py` (InterpolatedStringIR row), `chorais/runtime/hydration.py` (`value_to_python`, no-resolution contract), `chord/bootstrap/assembly_lowering.py` (assembly-path interpolation, out of scope here).
