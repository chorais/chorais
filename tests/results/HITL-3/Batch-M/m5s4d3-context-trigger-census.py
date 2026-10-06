"""M.5.4.D-3 — Context Derivation & Trigger Activation Review (census script).

Read-only readiness census for the D-3 analysis tranche. Produces:

- m5s4d3-declared-trigger-census.json     per-persona declared behaviour modes,
                                          triggers, actions and signals, plus the
                                          adapter-derived behaviour_config
- m5s4d3-trigger-dependency-matrix.json   trigger-type dependency classification
                                          (required input, present producer,
                                          satisfiability class, operator direction)
- m5s4d3-context-inventory.json           ExecutionContext surface inventory
                                          (source, timing, consumer, authority)
- m5s4d3-context-trigger-census.txt       script source + console transcript

MANDATE GUARDS (D-3):
- Analysis only. No trigger activation, no behaviour-engine mutation, no
  trigger-execution code, no grammar changes, no provider execution, no
  delegation, no network, no OLLAMA usage. OLLAMA_ENDPOINT / OLLAMA_MODEL are
  never read.
- The script resolves the accepted standard-library persona corpus through the
  registry (read-only) and runs the EXISTING engine surfaces
  (BehaviourEngine.evaluate_pre_execution_behaviour,
  WeightCompositionEngine.compose_persona_weights_with_trace) as observation —
  it never mutates models, code, or accepted corpora.
- This script writes evidence artefacts only (the four files above).
"""

from __future__ import annotations

import json
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO = Path(__file__).resolve().parents[4]  # .../dev/chorais
RESULTS = Path(__file__).resolve().parent
CENSUS_JSON = RESULTS / "m5s4d3-declared-trigger-census.json"
MATRIX_JSON = RESULTS / "m5s4d3-trigger-dependency-matrix.json"
INVENTORY_JSON = RESULTS / "m5s4d3-context-inventory.json"
EVIDENCE = RESULTS / "m5s4d3-context-trigger-census.txt"

sys.path.insert(0, str(REPO))

# Accepted in-scope corpus (M.5.4.A inventory, unchanged through D-2).
PERSONAS: tuple[str, ...] = (
    "adversarial_critic",
    "analyst",
    "chaos_monkey",
    "creative",
    "critic",
    "devils_advocate",
    "engineer",
    "ethicist",
    "historian",
    "librarian",
    "linguist",
    "optimiser",
    "red_team_operator",
    "researcher",
    "safety_officer",
    "strategist",
)


def _emit(message: str, fh: Any) -> None:
    print(message)
    fh.write(message + "\n")


def _engine_context() -> Any:
    """Delegated-style ExecutionContext (the M.5.3+ delegated derivation values)."""
    from cognition.engine.contracts import ExecutionContext, GovernanceContext

    return ExecutionContext(
        execution_id="exec-m5s4d3-census",
        request_id="req-m5s4d3-census",
        input_payload={"query": "Explain delegated cognition.", "memory_references": []},
        user_intent="Explain delegated cognition.",
        risk_level="low",
        cluster_type=None,
        governance=GovernanceContext(profile_id="default", policy_version="1.0.0", rights={}),
        determinism_seed="seed-m5s4d3-census",
        routing_metadata={},
    )


def main() -> int:
    import chorais.execution.x9_enforcement_runtime as _x9

    x9_dir = tempfile.mkdtemp(prefix="m5s4d3-x9-")
    original_x9_path = _x9._X9_SESSION_LOG_PATH
    _x9._X9_SESSION_LOG_PATH = Path(x9_dir) / "x9-m5s4d3.md"

    started = datetime.now(timezone.utc).isoformat(timespec="seconds")
    verdict = "FAIL"
    try:
        with open(__file__, "r", encoding="utf-8") as src, open(EVIDENCE, "w", encoding="utf-8") as fh:
            fh.write("=== M.5.4.D-3 context & trigger readiness census — console transcript ===\n")
            fh.write(f"started: {started}\n\n")
            _emit("M.5.4.D-3 CONTEXT DERIVATION & TRIGGER ACTIVATION REVIEW — census", fh)
            _emit(f"repo:     {REPO}", fh)
            _emit(f"corpus:   {len(PERSONAS)} accepted stdlib personas", fh)
            _emit("mode:     READ-ONLY (resolve + observe existing engine surfaces)", fh)
            _emit("", fh)

            # ------------------------------------------------------------
            # Census A — declared surfaces per persona
            # ------------------------------------------------------------
            from cognition.behaviour.engine import BehaviourEngine  # noqa: E402
            from cognition.engine.runtime import CognitionEngineRuntime  # noqa: E402
            from cognition.registry.resolve import resolve_reference  # noqa: E402

            _emit("=== CENSUS A — DECLARED BEHAVIOUR / TRIGGER / SIGNAL SURFACES ===", fh)
            resolved = {
                persona: resolve_reference(
                    kind="persona", reference=f"{persona}@1.0.0", repo_root=REPO, runtime_hub=None
                )
                for persona in PERSONAS
            }
            _emit(f"resolved: {len(resolved)}/16 personas via registry resolver", fh)

            census_rows: list[dict[str, Any]] = []
            total_triggers = 0
            for persona in PERSONAS:
                model = resolved[persona]
                modes_block = model.cognition.get("behaviour_modes") or {}
                signals_block = model.cognition.get("signals") or {}
                behaviour_config = model.behaviour_config or {}
                modes_out: dict[str, Any] = {}
                for mode_name in sorted(modes_block):
                    mode_cfg = modes_block[mode_name] or {}
                    triggers = mode_cfg.get("triggers") or []
                    actions = mode_cfg.get("actions") or []
                    modes_out[mode_name] = {
                        "triggers": [dict(t) for t in triggers if isinstance(t, dict)],
                        "actions": [dict(a) for a in actions if isinstance(a, dict)],
                        "output_requirements": mode_cfg.get("output_requirements"),
                    }
                    total_triggers += len(modes_out[mode_name]["triggers"])
                census_rows.append(
                    {
                        "persona": persona,
                        "declared_modes": sorted(modes_block),
                        "modes": modes_out,
                        "signals": {
                            "emits": list(signals_block.get("emits") or []),
                            "listens_to": list(signals_block.get("listens_to") or []),
                        },
                        "adapter_behaviour_config": {
                            "active_modes": list(behaviour_config.get("active_modes") or []),
                            "carries_triggers_key": "triggers" in behaviour_config,
                        },
                    }
                )
                _emit(
                    f"  {persona}: modes={sorted(modes_block)} "
                    f"triggers={sum(len(m['triggers']) for m in modes_out.values())} "
                    f"signals.emits={census_rows[-1]['signals']['emits']} "
                    f"adapter.carries_triggers_key="
                    f"{census_rows[-1]['adapter_behaviour_config']['carries_triggers_key']}",
                    fh,
                )

            CENSUS_JSON.write_text(
                json.dumps(
                    {
                        "tranche": "M.5.4.D-3",
                        "generated": started,
                        "corpus": list(PERSONAS),
                        "total_declared_triggers": total_triggers,
                        "personas": census_rows,
                    },
                    indent=2,
                    sort_keys=True,
                )
                + "\n",
                encoding="utf-8",
            )
            _emit("", fh)
            _emit(f"declared trigger instances (total): {total_triggers}", fh)
            _emit(f"wrote {CENSUS_JSON.name}", fh)

            # ------------------------------------------------------------
            # Census B — engine-side observation under delegated-style context
            # ------------------------------------------------------------
            _emit("", fh)
            _emit("=== CENSUS B — ENGINE OBSERVATION (delegated-style context) ===", fh)
            context = _engine_context()
            behaviour = BehaviourEngine()
            runtime = CognitionEngineRuntime()

            inert_rows: list[dict[str, Any]] = []
            for persona in PERSONAS:
                model = resolved[persona]
                state = behaviour.evaluate_pre_execution_behaviour(model, context)
                _weights, trace = runtime.weights.compose_persona_weights_with_trace(model, context)
                inert_rows.append(
                    {
                        "persona": persona,
                        "active_modes": state["active_modes"],
                        "triggered_modes": state["triggered_modes"],
                        "dynamic_rules_executed": bool(trace.get("executed")),
                        "intent_echo": state["intent"] == context.user_intent,
                        "risk_echo": state["risk_level"] == context.risk_level,
                    }
                )
                _emit(
                    f"  {persona}: active={state['active_modes']} "
                    f"triggered={state['triggered_modes']} "
                    f"rules_fired={inert_rows[-1]['dynamic_rules_executed']}",
                    fh,
                )

            all_inert = all(
                row["triggered_modes"] == [] and not row["dynamic_rules_executed"]
                for row in inert_rows
            )
            all_mode_keyed_absent = all(
                not row_cfg["adapter_behaviour_config"]["carries_triggers_key"]
                for row_cfg in census_rows
            )
            _emit("", fh)
            _emit(f"triggered_modes empty under delegated context: {sum(1 for r in inert_rows if not r['triggered_modes'])}/16", fh)
            _emit(f"dynamic rules fired under delegated context: 0/16 (D-2 corpus-path finding re-affirmed)", fh)
            _emit(f"adapter behaviour_config carries NO triggers key: {sum(1 for c in census_rows if not c['adapter_behaviour_config']['carries_triggers_key'])}/16", fh)

            # Engine liveness proof: the BehaviourEngine DOES evaluate its
            # designed rule shape ({mode: {user_intent|risk_level}}) when a
            # model carries it — inertness is an adapter-shape + context-value
            # issue, not a dead engine.
            from cognition.engine.contracts import PersonaModel  # noqa: E402

            synthetic = PersonaModel(
                persona_id="synthetic-modekeyed",
                version="1.0.0",
                cognition={},
                config={},
                weights=None,
                behaviour_config={
                    "active_modes": ["alert"],
                    "triggers": {"alert": {"risk_level": "low"}},
                },
            )
            synthetic_state = behaviour.evaluate_pre_execution_behaviour(synthetic, context)
            engine_liveness = synthetic_state["triggered_modes"] == ["alert"]
            _emit(
                f"engine liveness (synthetic mode-keyed rule fires): {engine_liveness} "
                f"-> triggered={synthetic_state['triggered_modes']}",
                fh,
            )

            MATRIX_JSON.write_text(
                json.dumps(
                    {
                        "tranche": "M.5.4.D-3",
                        "generated": started,
                        "delegated_style_observation": inert_rows,
                        "engine_liveness_proof": {
                            "synthetic_mode_keyed_rule_fires": engine_liveness,
                            "note": (
                                "BehaviourEngine evaluates its designed "
                                "{mode: {user_intent|risk_level}} equality shape; "
                                "declared personas carry typed {type, threshold} "
                                "lists which the adapter does not project into "
                                "behaviour_config (0/16 carry a triggers key)."
                            ),
                        },
                    },
                    indent=2,
                    sort_keys=True,
                )
                + "\n",
                encoding="utf-8",
            )
            _emit(f"wrote {MATRIX_JSON.name}", fh)

            # ------------------------------------------------------------
            # Census C — trigger-type dependency classification
            # ------------------------------------------------------------
            _emit("", fh)
            _emit("=== CENSUS C — TRIGGER-TYPE DEPENDENCY CLASSIFICATION ===", fh)

            # Classification derived from declared corpus + engine facts.
            # operator: comparison direction implied by the declared TYPE
            # semantics (high_* -> >=, low_* -> <=, multi_option -> count >=,
            # presence -> any). Recorded per D-3 semantics proposal; the
            # low_* direction is an OPEN CONFLICT with the G-2 numeric
            # reading (threshold >= value) — raised for ruling, not applied.
            type_classification: dict[str, dict[str, Any]] = {
                "high_risk": {
                    "class": "numeric-threshold-context",
                    "required_input": "numeric risk score >= threshold",
                    "present_source": None,
                    "present_source_note": (
                        "ExecutionContext.risk_level is a categorical string "
                        "('low' default); no numeric risk score exists engine-side"
                    ),
                    "satisfiability": "satisfiable-with-derivation",
                    "declared_operator_direction": ">=",
                    "instances": ["analyst:0.7", "researcher:0.6", "safety_officer:0.5", "strategist:0.6"],
                },
                "low_risk": {
                    "class": "numeric-threshold-context",
                    "required_input": "numeric risk score <= threshold",
                    "present_source": None,
                    "present_source_note": "as high_risk — no numeric risk source",
                    "satisfiability": "satisfiable-with-derivation",
                    "declared_operator_direction": "<=",
                    "instances": ["creative:0.3"],
                },
                "user_intent": {
                    "class": "categorical-context",
                    "required_input": "classified intent == declared value",
                    "present_source": None,
                    "present_source_note": (
                        "user_intent is the verbatim query; no deterministic "
                        "intent classifier exists (query_normalizer is "
                        "canonicalisation-only)"
                    ),
                    "satisfiability": "satisfiable-with-derivation",
                    "declared_operator_direction": "==",
                    "instances": ["creative:'creative'"],
                },
                "low_confidence": {
                    "class": "numeric-threshold-result",
                    "required_input": "numeric confidence <= threshold (post-execution)",
                    "present_source": "PersonaExecutionResult.confidence (post-execution state)",
                    "present_source_note": (
                        "post-execution trigger evaluation semantics do not "
                        "exist; evaluate_post_execution_behaviour recomputes "
                        "pre-state only"
                    ),
                    "satisfiability": "satisfiable-with-derivation",
                    "declared_operator_direction": "<=",
                    "instances": ["critic:0.4"],
                },
                "multi_option": {
                    "class": "numeric-count-analysis",
                    "required_input": "option count >= threshold",
                    "present_source": None,
                    "present_source_note": "no option-count analyser exists",
                    "satisfiability": "unsatisfiable-without-new-surface",
                    "declared_operator_direction": ">=",
                    "instances": ["optimiser:2"],
                },
                "low_feasibility": {
                    "class": "numeric-quality-analysis",
                    "required_input": "feasibility score <= threshold",
                    "present_source": None,
                    "present_source_note": "no feasibility analyser exists",
                    "satisfiability": "unsatisfiable-without-new-surface",
                    "declared_operator_direction": "<=",
                    "instances": ["engineer:0.5"],
                },
                "low_context": {
                    "class": "numeric-quality-analysis",
                    "required_input": "context sufficiency score <= threshold",
                    "present_source": None,
                    "present_source_note": "no context-sufficiency analyser exists",
                    "satisfiability": "unsatisfiable-without-new-surface",
                    "declared_operator_direction": "<=",
                    "instances": ["historian:0.5"],
                },
                "low_structure": {
                    "class": "numeric-quality-analysis",
                    "required_input": "structure score <= threshold",
                    "present_source": None,
                    "present_source_note": "no structure analyser exists",
                    "satisfiability": "unsatisfiable-without-new-surface",
                    "declared_operator_direction": "<=",
                    "instances": ["librarian:0.5"],
                },
                "low_clarity": {
                    "class": "numeric-quality-analysis",
                    "required_input": "clarity score <= threshold",
                    "present_source": None,
                    "present_source_note": "no clarity analyser exists",
                    "satisfiability": "unsatisfiable-without-new-surface",
                    "declared_operator_direction": "<=",
                    "instances": ["linguist:0.5"],
                },
                "contradiction_detected": {
                    "class": "presence-event",
                    "required_input": "named signal/event present at evaluation time",
                    "present_source": None,
                    "present_source_note": (
                        "SignalBus/SignalDispatcher are unimplemented skeletons; "
                        "researcher + critic declare emits of this exact name"
                    ),
                    "satisfiability": "unsatisfiable-without-new-surface",
                    "declared_operator_direction": "any",
                    "instances": ["researcher", "critic", "historian", "linguist"],
                },
                "ethical_violation_detected": {
                    "class": "presence-event",
                    "required_input": "named signal/event present at evaluation time",
                    "present_source": None,
                    "present_source_note": (
                        "unimplemented signal layer; ethicist declares emits of "
                        "this exact name"
                    ),
                    "satisfiability": "unsatisfiable-without-new-surface",
                    "declared_operator_direction": "any",
                    "instances": ["ethicist"],
                },
                "unsafe_argument_detected": {
                    "class": "presence-event",
                    "required_input": "named signal/event present at evaluation time",
                    "present_source": None,
                    "present_source_note": (
                        "unimplemented signal layer; safety_officer declares "
                        "emits of this exact name"
                    ),
                    "satisfiability": "unsatisfiable-without-new-surface",
                    "declared_operator_direction": "any",
                    "instances": ["safety_officer"],
                },
                "argument_received": {
                    "class": "presence-event",
                    "required_input": "named signal/event present at evaluation time",
                    "present_source": None,
                    "present_source_note": (
                        "no producer; adversarial personas declare this trigger "
                        "but no persona declares a matching emits entry"
                    ),
                    "satisfiability": "unsatisfiable-without-new-surface",
                    "declared_operator_direction": "any",
                    "instances": [
                        "adversarial_critic",
                        "chaos_monkey",
                        "devils_advocate",
                        "red_team_operator",
                    ],
                },
                "missing_constraints": {
                    "class": "presence-event",
                    "required_input": "named signal/event present at evaluation time",
                    "present_source": None,
                    "present_source_note": (
                        "engineer declares emits 'constraint_gap_detected' — "
                        "vocabulary mismatch with the trigger name"
                    ),
                    "satisfiability": "unsatisfiable-without-new-surface",
                    "declared_operator_direction": "any",
                    "instances": ["engineer"],
                },
                "missing_metadata": {
                    "class": "presence-event",
                    "required_input": "named signal/event present at evaluation time",
                    "present_source": None,
                    "present_source_note": (
                        "librarian declares emits 'metadata_missing' — vocabulary "
                        "mismatch with the trigger name"
                    ),
                    "satisfiability": "unsatisfiable-without-new-surface",
                    "declared_operator_direction": "any",
                    "instances": ["librarian"],
                },
                "resource_constraint": {
                    "class": "presence-event",
                    "required_input": "named signal/event present at evaluation time",
                    "present_source": None,
                    "present_source_note": "no producer; no matching emits entry",
                    "satisfiability": "unsatisfiable-without-new-surface",
                    "declared_operator_direction": "any",
                    "instances": ["optimiser"],
                },
            }

            declared_types: set[str] = set()
            for row in census_rows:
                for mode in row["modes"].values():
                    for trig in mode["triggers"]:
                        declared_types.add(str(trig.get("type")))
            classified_types = set(type_classification)
            unclassified = sorted(declared_types - classified_types)
            unused = sorted(classified_types - declared_types)
            _emit(f"declared distinct trigger types: {len(declared_types)}", fh)
            _emit(f"classified trigger types: {len(classified_types)}", fh)
            _emit(f"unclassified declared types: {unclassified or 'NONE'}", fh)
            _emit(f"classified-but-undeclared types: {unused or 'NONE'}", fh)
            for t in sorted(declared_types):
                info = type_classification.get(t, {})
                _emit(
                    f"  {t}: class={info.get('class')} "
                    f"satisfiability={info.get('satisfiability')} "
                    f"instances={len(info.get('instances', []))}",
                    fh,
                )

            # Exact-name alignment between declared emits and declared triggers.
            emits_by_persona = {row["persona"]: set(row["signals"]["emits"]) for row in census_rows}
            alignment_rows = []
            exact_matches = 0
            for row in census_rows:
                for mode in row["modes"].values():
                    for trig in mode["triggers"]:
                        t = str(trig.get("type"))
                        own = t in emits_by_persona[row["persona"]]
                        others = sorted(p for p, emits in emits_by_persona.items() if t in emits and p != row["persona"])
                        if own:
                            exact_matches += 1
                        alignment_rows.append(
                            {"persona": row["persona"], "trigger_type": t, "own_emits_match": own, "other_emitters": others}
                        )
            _emit("", fh)
            _emit(
                f"trigger instances whose type exactly matches own declared emits: "
                f"{exact_matches}/{len(alignment_rows)}",
                fh,
            )

            INVENTORY_SIGNALS = {
                "tranche": "M.5.4.D-3",
                "generated": started,
                "trigger_type_classification": type_classification,
                "declared_distinct_types": sorted(declared_types),
                "unclassified_declared_types": unclassified,
                "emits_alignment": alignment_rows,
                "exact_own_emits_matches": exact_matches,
            }
            # Dependency matrix file doubles as the classification artefact.
            matrix_payload = json.loads(MATRIX_JSON.read_text(encoding="utf-8"))
            matrix_payload["trigger_type_classification"] = type_classification
            matrix_payload["declared_distinct_types"] = sorted(declared_types)
            matrix_payload["unclassified_declared_types"] = unclassified
            matrix_payload["emits_alignment"] = alignment_rows
            matrix_payload["exact_own_emits_matches"] = exact_matches
            MATRIX_JSON.write_text(json.dumps(matrix_payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
            _emit(f"updated {MATRIX_JSON.name} with classification", fh)

            # ------------------------------------------------------------
            # Census D — context inventory (static, code-referenced)
            # ------------------------------------------------------------
            _emit("", fh)
            _emit("=== CENSUS D — CONTEXT INVENTORY (ExecutionContext surfaces) ===", fh)
            context_inventory = {
                "tranche": "M.5.4.D-3",
                "generated": started,
                "contract": "cognition/engine/contracts.py:76-91 ExecutionContext (engine-native)",
                "surfaces": [
                    {
                        "field": "user_intent",
                        "delegated_source": "request.query verbatim (cognition/engine/runtime.py:529)",
                        "corpus_value": "verbatim query text",
                        "consumers": [
                            "weights engine intent bias (truthy +0.1, cognition/weights/engine.py:185)",
                            "dynamic_rules equality branches (KNOWN_CONTEXT_KEYS)",
                            "behaviour engine equality rules + echo (behaviour/engine.py:68,78)",
                            "prompt builder query lineage echo (prompt_builder/persona.py:98,105)",
                            "cluster prompt builder (prompt_builder/cluster.py:52)",
                        ],
                        "authority": "Host delegates verbatim; engine consumes as-is (no derivation today)",
                        "derivation_gap": "declared categorical vocabularies (strict/creative/exploratory/strategic) unreachable",
                    },
                    {
                        "field": "risk_level",
                        "delegated_source": "governance_metadata['risk_level'] else 'low' (runtime.py:506-508)",
                        "corpus_value": "always 'low' (host never supplies the key)",
                        "consumers": [
                            "weights engine risk bias (truthy +0.1, engine.py:191)",
                            "dynamic_rules equality branches",
                            "behaviour engine equality rules + echo",
                            "prompt builder echo (persona.py:106)",
                            "consensus metadata echo (consensus/engine.py:100)",
                        ],
                        "authority": "governance ingress field exists but is unpopulated by the host; engine defaults",
                        "derivation_gap": "no numeric risk score; no derivation of categorical risk",
                    },
                    {
                        "field": "cluster_type",
                        "delegated_source": "hard-coded None (runtime.py:531)",
                        "corpus_value": "always None on persona delegation",
                        "consumers": [
                            "weights engine cluster bias (skipped when falsy)",
                            "dynamic_rules equality branches",
                            "prompt builder echo",
                        ],
                        "authority": "Host-owned (delegation scope); no persona-delegation value",
                        "derivation_gap": "declared cluster-name branches unreachable",
                    },
                    {
                        "field": "input_payload",
                        "delegated_source": "{query, memory_references} (runtime.py:525-528)",
                        "corpus_value": "query + memory refs",
                        "consumers": ["io validator (cluster path)", "prompt builder query lineage"],
                        "authority": "Host-owned",
                        "derivation_gap": None,
                    },
                    {
                        "field": "governance",
                        "delegated_source": "GovernanceContext from governance_contract (runtime.py:532-536)",
                        "corpus_value": "profile/policy/rights from x9 envelope",
                        "consumers": ["governance surfaces", "prompt governance carriage"],
                        "authority": "Host-owned (authority ingress)",
                        "derivation_gap": None,
                    },
                    {
                        "field": "determinism_seed",
                        "delegated_source": "runtime_metadata else execution_id (runtime.py:518-520)",
                        "corpus_value": "execution_id-derived",
                        "consumers": ["determinism/replay"],
                        "authority": "Host-owned",
                        "derivation_gap": None,
                    },
                    {
                        "field": "routing_metadata",
                        "delegated_source": "provider/model from runtime_metadata (runtime.py:510-516)",
                        "corpus_value": "provider+model on provider runs",
                        "consumers": ["routing; EXCLUDED from prompt body (A-2 Area C classification)"],
                        "authority": "Host-owned (infrastructure)",
                        "derivation_gap": None,
                    },
                    {
                        "field": "metadata",
                        "delegated_source": "request.context = {execution_id, trace_id, memory_values} (runtime.py:539; persona_executor.py:622-628)",
                        "corpus_value": "identity inputs + memory values",
                        "consumers": [
                            "D-8 delegation identity hash (host-side compute_delegation_identity)",
                            "memory_values: NO cognition consumer found (inventory finding)",
                        ],
                        "authority": "Host-owned",
                        "derivation_gap": "memory_values carried but unconsumed by cognition",
                    },
                    {
                        "field": "execution_id / request_id",
                        "delegated_source": "host assignment",
                        "corpus_value": "present",
                        "consumers": ["trace, memory scopes, infrastructure"],
                        "authority": "Host-owned (infrastructure; excluded from prompts)",
                        "derivation_gap": None,
                    },
                ],
                "derived_analysis_surfaces": [
                    {
                        "surface": "IntentRiskBinder",
                        "status": "UNIMPLEMENTED skeleton (cognition/engine/__init__.py:291-293)",
                        "designed": "bind user_intent + compute risk_level (persona-cognition-engine.md §2)",
                    },
                    {
                        "surface": "BehaviourModeTriggerEngine",
                        "status": "UNIMPLEMENTED skeleton (cognition/engine/__init__.py:308-315)",
                        "designed": "evaluate behaviour_modes.*.triggers + actions (persona-cognition-engine.md §4)",
                    },
                    {
                        "surface": "SignalBus",
                        "status": "UNIMPLEMENTED skeleton (cognition/engine/__init__.py:407-414)",
                        "designed": "emit persona signals (persona-cognition-engine.md Stage 2 step 9)",
                    },
                    {
                        "surface": "SignalDispatcher (cognition/signals/)",
                        "status": "skeleton; stores _last_signal only, no subscription",
                        "designed": "signal carriage",
                    },
                    {
                        "surface": "query_normalizer",
                        "status": "canonicalisation only — no classification",
                        "designed": "canonical query representation",
                    },
                    {
                        "surface": "hooks (before_reasoning/after_reasoning names)",
                        "status": "declarative carriage; no executable hook implementations",
                        "designed": "named analysis hooks (e.g. initialise_contradiction_map)",
                    },
                    {
                        "surface": "memory scope",
                        "status": "declared fields allocated to None; no injected values",
                        "designed": "contradiction_map etc. as runtime state",
                    },
                ],
            }
            INVENTORY_JSON.write_text(json.dumps(context_inventory, indent=2, sort_keys=True) + "\n", encoding="utf-8")
            _emit(f"context surfaces inventoried: {len(context_inventory['surfaces'])}", fh)
            _emit(f"derived/analysis surfaces recorded: {len(context_inventory['derived_analysis_surfaces'])}", fh)
            _emit(f"wrote {INVENTORY_JSON.name}", fh)

            # ------------------------------------------------------------
            # Verdict
            # ------------------------------------------------------------
            _emit("", fh)
            _emit("=== VERDICT ===", fh)
            checks = {
                "16/16 personas resolved": len(resolved) == 16,
                "16/16 personas declare exactly one behaviour mode": all(
                    len(row["declared_modes"]) == 1 for row in census_rows
                ),
                "25 declared trigger instances": total_triggers == 25,
                "16 distinct declared trigger types": len(declared_types) == 16,
                "all declared types classified": not unclassified,
                "no classified-but-undeclared types": not unused,
                "0/16 adapter behaviour_config carries triggers key": all_mode_keyed_absent,
                "16/16 triggered_modes empty under delegated context": all(
                    not r["triggered_modes"] for r in inert_rows
                ),
                "0/16 dynamic rules fired under delegated context": all(
                    not r["dynamic_rules_executed"] for r in inert_rows
                ),
                "engine liveness proven (synthetic mode-keyed rule fires)": engine_liveness,
                "16/16 behaviour echo matches context": all(
                    r["intent_echo"] and r["risk_echo"] for r in inert_rows
                ),
            }
            for name, ok in checks.items():
                _emit(f"  [{'PASS' if ok else 'FAIL'}] {name}", fh)
            verdict = "PASS" if all(checks.values()) else "FAIL"
            _emit("", fh)
            _emit(f"census verdict: {verdict}", fh)

            finished = datetime.now(timezone.utc).isoformat(timespec="seconds")
            fh.write(f"\nfinished: {finished}\nverdict: {verdict}\n")
        with open(EVIDENCE, "a", encoding="utf-8") as fh:
            fh.write("\n=== SCRIPT SOURCE ===\n")
            with open(__file__, "r", encoding="utf-8") as src:
                fh.write(src.read())
        return 0 if verdict == "PASS" else 1
    finally:
        _x9._X9_SESSION_LOG_PATH = original_x9_path


if __name__ == "__main__":
    sys.exit(main())