"""HITL-3 / Batch M — M.5.4.D-2 Dynamic Rules Ownership Resolution tests.

Implements the acceptance/rollback-gate coverage for engine-side consumption
of ``cognition.weights.dynamic_rules`` (DP-C5-P1, G-1 ruling Option A:
Engine-Composed):

- AC-D2-1  dynamic_rules are evaluated by the engine
- AC-D2-2  effective weights reflect valid rule results
- RG-1     determinism (same inputs -> same effective weights, declaration
           order and call repetition independent)
- RG-3     rule isolation (personas without rules / with empty rule groups /
           with non-matching branches compose identically to the pre-D-2
           baseline)
- RG-4     explainability (which rule executed, which context values matched,
           what weight modification occurred)
- RG-5     lossless migration (real Chord personas still resolve with rules
           carried verbatim; no grammar change)
- RG-6     no provider dependency (pure in-process composition)
- RG-7     no tier coupling (composition independent of tier/routing state)

Materialisation gating is pinned at all three layers (engine trace, builder,
renderer, orchestrator prompt path): prompts change only for personas whose
rules actually fired.

No provider execution occurs in this module (RG-6 / AC-D2-7).
"""

from __future__ import annotations

import json
from pathlib import Path
from types import SimpleNamespace

import pytest

from cognition.engine.contracts import (
    ClusterModel,
    ExecutionContext,
    GovernanceContext,
    PersonaModel,
)
from cognition.engine.runtime import CognitionEngineRuntime
from cognition.prompt_builder.persona import PersonaPromptBuilder
from cognition.provider.render import render_text_prompt
from cognition.registry.resolve import resolve_reference
from cognition.weights.dynamic_rules import evaluate_dynamic_rules
from cognition.weights.engine import WeightCompositionEngine

REPO_ROOT = Path(__file__).resolve().parents[1]

EXPECTED_PERSONAS = (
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

EMPTY_RULE_PERSONAS = (
    "adversarial_critic",
    "chaos_monkey",
    "devils_advocate",
    "red_team_operator",
)


# ---------------------------------------------------------------------------
# Fixtures / helpers
# ---------------------------------------------------------------------------


def _context(
    user_intent: str = "strict",
    risk_level: str = "high",
    cluster_type: str | None = "analyst",
    routing_metadata: dict | None = None,
) -> ExecutionContext:
    return ExecutionContext(
        execution_id="exec-m5s4d2-test",
        request_id="req-m5s4d2-test",
        input_payload={"query": user_intent},
        user_intent=user_intent,
        risk_level=risk_level,
        cluster_type=cluster_type,
        governance=GovernanceContext(profile_id="baseline", policy_version="1.0", rights={}),
        determinism_seed="seed-m5s4d2",
        routing_metadata=routing_metadata or {},
    )


def _model(
    rules: dict | None = None,
    base: dict | None = None,
    persona_id: str = "test_persona",
    cognition_weights: dict | None = None,
) -> PersonaModel:
    """Build a PersonaModel with an optional declared weights block.

    ``cognition_weights`` overrides the whole cognition.weights mapping (used
    for malformed-shape cases); otherwise it is assembled from ``base`` and
    ``rules``.
    """
    if cognition_weights is not None:
        weights_block = cognition_weights
        # the flat engine-consumable map mirrors the declared base block
        flat_base = base if base is not None else cognition_weights.get("base")
    else:
        weights_block = {}
        flat_base = base
        if base is not None:
            weights_block["base"] = base
        if rules is not None:
            weights_block["dynamic_rules"] = rules
    cognition: dict = {}
    if weights_block:
        cognition["weights"] = weights_block
    return PersonaModel(
        persona_id=persona_id,
        version="1.0.0",
        cognition=cognition,
        config={},
        weights=dict(flat_base) if flat_base else None,
    )


def _expected_base_bias(
    base: dict[str, float],
    user_intent: str = "strict",
    risk_level: str = "high",
    cluster_type: str | None = "analyst",
) -> dict[str, float]:
    """The pre-D-2 composition result: base weights + deterministic biases."""
    expected = {str(k): float(v) for k, v in sorted(base.items())}
    if user_intent:
        expected["intent_bias"] = expected.get("intent_bias", 0.0) + 0.1
    if cluster_type:
        expected["cluster_bias"] = expected.get("cluster_bias", 0.0) + 0.1
    if risk_level:
        expected["risk_bias"] = expected.get("risk_bias", 0.0) + 0.1
    return expected


@pytest.fixture(scope="module")
def runtime() -> CognitionEngineRuntime:
    return CognitionEngineRuntime()


@pytest.fixture(scope="module")
def resolved_personas() -> dict[str, PersonaModel]:
    return {
        name: resolve_reference(
            kind="persona", reference=f"{name}@1.0.0", repo_root=REPO_ROOT, runtime_hub=None
        )
        for name in EXPECTED_PERSONAS
    }


# ---------------------------------------------------------------------------
# AC-D2-1 / AC-D2-2 — rules are evaluated; effective weights reflect results
# ---------------------------------------------------------------------------


class TestRuleEvaluation:
    def test_rule_fires_and_modifies_existing_weight(self):
        engine = WeightCompositionEngine()
        model = _model(
            rules={"user_intent": {"strict": {"logical_structure": 0.2}}},
            base={"logical_structure": 1.0},
        )
        effective, trace = engine.compose_persona_weights_with_trace(model, _context())
        # base 1.0 + rule 0.2 (intent_bias is a separate composed key)
        assert effective["logical_structure"] == pytest.approx(1.2)
        assert effective["intent_bias"] == pytest.approx(0.1)
        # AC-D2-1: the rule was evaluated by the engine
        assert trace["declared"] is True
        assert trace["executed"] == [
            {
                "context_key": "user_intent",
                "match_value": "strict",
                "context_value": "strict",
                "modifications": {"logical_structure": 0.2},
            }
        ]
        # AC-D2-2: effective weights reflect the valid rule result
        assert effective == engine.compose_persona_weights(model, _context())

    def test_rule_creates_new_weight_key(self):
        engine = WeightCompositionEngine()
        model = _model(
            rules={"user_intent": {"creative": {"tolerance_for_ambiguity": 0.3}}},
            base={"logical_structure": 1.0},
        )
        effective, trace = engine.compose_persona_weights_with_trace(
            model, _context(user_intent="creative")
        )
        assert effective["tolerance_for_ambiguity"] == pytest.approx(0.3)
        assert trace["executed"][0]["modifications"] == {"tolerance_for_ambiguity": 0.3}

    def test_negative_delta_applies_exactly(self):
        engine = WeightCompositionEngine()
        model = _model(
            rules={"user_intent": {"strict": {"novelty": -0.3, "logical_structure": -0.2}}},
            base={"logical_structure": 1.0, "novelty": 0.5},
        )
        effective, _ = engine.compose_persona_weights_with_trace(model, _context())
        assert effective["novelty"] == pytest.approx(0.2)
        assert effective["logical_structure"] == pytest.approx(0.8)

    def test_negative_delta_creates_negative_key(self):
        engine = WeightCompositionEngine()
        model = _model(
            rules={"risk_level": {"high": {"risk_appetite": -0.4}}},
            base={"logical_structure": 1.0},
        )
        effective, _ = engine.compose_persona_weights_with_trace(model, _context())
        assert effective["risk_appetite"] == pytest.approx(-0.4)

    def test_multiple_branches_accumulate_in_fixed_order(self):
        engine = WeightCompositionEngine()
        model = _model(
            rules={
                "risk_level": {"high": {"logical_structure": 0.3, "consistency_checking": 0.3}},
                "user_intent": {"strict": {"logical_structure": 0.2}},
                "cluster_type": {"analyst": {"logical_structure": 0.3}},
            },
            base={"logical_structure": 1.0, "consistency_checking": 0.9},
        )
        effective, trace = engine.compose_persona_weights_with_trace(model, _context())
        # 1.0 + 0.1 bias + 0.2 + 0.3 + 0.3
        assert effective["logical_structure"] == pytest.approx(1.8)
        assert effective["consistency_checking"] == pytest.approx(1.2)
        # Fixed engine order: user_intent -> cluster_type -> risk_level
        assert [entry["context_key"] for entry in trace["executed"]] == [
            "user_intent",
            "cluster_type",
            "risk_level",
        ]

    def test_all_declared_in_scope_personas_fire_under_categorical_context(
        self, resolved_personas
    ):
        """Real corpus personas: rules execute and weights move (AC-D2-1/2)."""
        engine = WeightCompositionEngine()
        for name, model in resolved_personas.items():
            if name in EMPTY_RULE_PERSONAS:
                continue
            effective, trace = engine.compose_persona_weights_with_trace(
                model, _context(user_intent="strict", risk_level="high", cluster_type="analyst")
            )
            assert trace["declared"] is True, name
            assert trace["executed"], f"expected fired rules for {name}"
            base = dict(model.weights or {})
            for key in base:
                # rules extend/adjust the weight space; they never remove keys
                assert key in effective, (name, key)

    def test_compose_and_trace_variant_agree(self, resolved_personas):
        engine = WeightCompositionEngine()
        for name, model in resolved_personas.items():
            context = _context(user_intent="creative", risk_level="low", cluster_type=None)
            assert engine.compose_persona_weights(model, context) == (
                engine.compose_persona_weights_with_trace(model, context)[0]
            ), name


# ---------------------------------------------------------------------------
# RG-1 — determinism
# ---------------------------------------------------------------------------


class TestDeterminism:
    def test_declaration_order_independence(self):
        engine = WeightCompositionEngine()
        base = {"logical_structure": 1.0, "consistency_checking": 0.9}
        order_a = {
            "user_intent": {"strict": {"logical_structure": 0.2}},
            "cluster_type": {"analyst": {"logical_structure": 0.3}},
            "risk_level": {"high": {"consistency_checking": 0.3}},
        }
        order_b = {
            "risk_level": {"high": {"consistency_checking": 0.3}},
            "cluster_type": {"analyst": {"logical_structure": 0.3}},
            "user_intent": {"strict": {"logical_structure": 0.2}},
        }
        model_a = _model(rules=order_a, base=base, persona_id="a")
        model_b = _model(rules=order_b, base=base, persona_id="b")
        context = _context()
        wa, ta = engine.compose_persona_weights_with_trace(model_a, context)
        wb, tb = engine.compose_persona_weights_with_trace(model_b, context)
        assert wa == wb
        assert ta == tb

    def test_branch_key_order_independence(self):
        engine = WeightCompositionEngine()
        base = {"a": 1.0}
        rules_a = {"user_intent": {"strict": {"a": 0.2, "b": 0.1, "c": -0.3}}}
        rules_b = {"user_intent": {"strict": {"c": -0.3, "b": 0.1, "a": 0.2}}}
        context = _context()
        wa, ta = engine.compose_persona_weights_with_trace(
            _model(rules=rules_a, base=base, persona_id="a"), context
        )
        wb, tb = engine.compose_persona_weights_with_trace(
            _model(rules=rules_b, base=base, persona_id="b"), context
        )
        assert wa == wb
        assert ta == tb

    def test_repeated_calls_byte_identical(self, resolved_personas):
        engine = WeightCompositionEngine()
        for name, model in resolved_personas.items():
            context = _context(user_intent="strict", risk_level="high")
            first = engine.compose_persona_weights_with_trace(model, context)
            second = engine.compose_persona_weights_with_trace(model, context)
            assert first == second, name

    def test_real_persona_prompt_deterministic_under_firing_context(
        self, runtime, resolved_personas
    ):
        model = resolved_personas["analyst"]
        stage_a = runtime.orchestrator.prepare_persona_prompt(model, _context())
        stage_b = runtime.orchestrator.prepare_persona_prompt(model, _context())
        assert render_text_prompt(stage_a.prompt) == render_text_prompt(stage_b.prompt)


# ---------------------------------------------------------------------------
# RG-3 — rule isolation
# ---------------------------------------------------------------------------


class TestRuleIsolation:
    def test_persona_without_rules_composes_to_pre_d2_baseline(self):
        engine = WeightCompositionEngine()
        base = {"logical_structure": 1.0, "consistency_checking": 0.9}
        model = _model(rules=None, base=base)
        effective, trace = engine.compose_persona_weights_with_trace(model, _context())
        assert effective == _expected_base_bias(base)
        assert trace["declared"] is False
        assert trace["executed"] == []

    def test_persona_without_weights_block_composes_to_biases_only(self):
        engine = WeightCompositionEngine()
        model = _model()
        effective, trace = engine.compose_persona_weights_with_trace(model, _context())
        assert effective == _expected_base_bias({})
        assert trace["declared"] is False

    def test_empty_rule_groups_do_not_modify_weights(self, resolved_personas):
        """The four adversarial personas declare empty rule groups (RG-3)."""
        engine = WeightCompositionEngine()
        for name in EMPTY_RULE_PERSONAS:
            model = resolved_personas[name]
            assert model.cognition["weights"]["dynamic_rules"], name
            for group in model.cognition["weights"]["dynamic_rules"].values():
                assert group == {}, name
            effective, trace = engine.compose_persona_weights_with_trace(
                model, _context(user_intent="strict", risk_level="high", cluster_type="analyst")
            )
            assert effective == _expected_base_bias(dict(model.weights or {})), name
            assert trace["executed"] == [], name

    def test_non_matching_branch_does_not_modify_weights(self):
        engine = WeightCompositionEngine()
        base = {"logical_structure": 1.0}
        model = _model(rules={"user_intent": {"creative": {"novelty": 0.3}}}, base=base)
        effective, trace = engine.compose_persona_weights_with_trace(model, _context())
        assert effective == _expected_base_bias(base)
        assert trace["executed"] == []
        assert trace["skipped"] == [
            {
                "context_key": "user_intent",
                "reason": "no-matching-branch",
                "context_value": "strict",
            }
        ]

    def test_all_personas_isolated_under_delegated_style_context(self, resolved_personas):
        """Delegated context (query-text intent, low risk, no cluster) fires
        no declared rule for any corpus persona — composition equals the
        pre-D-2 baseline for all 16 (RG-3 corpus-level)."""
        engine = WeightCompositionEngine()
        for name, model in resolved_personas.items():
            context = _context(
                user_intent="Explain delegated cognition.",
                risk_level="low",
                cluster_type=None,
            )
            effective, trace = engine.compose_persona_weights_with_trace(model, context)
            assert effective == _expected_base_bias(
                dict(model.weights or {}),
                user_intent="Explain delegated cognition.",
                risk_level="low",
                cluster_type=None,
            ), name
            assert trace["executed"] == [], name

    def test_routing_metadata_does_not_affect_composition(self, resolved_personas):
        """RG-7: no tier coupling — tier/routing state is not consulted."""
        engine = WeightCompositionEngine()
        model = resolved_personas["analyst"]
        plain = engine.compose_persona_weights_with_trace(model, _context())
        tiered = engine.compose_persona_weights_with_trace(
            model,
            _context(routing_metadata={"materialisation_tier": "balanced", "tier": "full"}),
        )
        assert plain == tiered


# ---------------------------------------------------------------------------
# Fail-closed posture
# ---------------------------------------------------------------------------


class TestFailClosed:
    def test_unknown_context_key_does_not_execute(self):
        engine = WeightCompositionEngine()
        base = {"logical_structure": 1.0}
        model = _model(rules={"intent_category": {"strict": {"logical_structure": 0.2}}}, base=base)
        effective, trace = engine.compose_persona_weights_with_trace(model, _context())
        assert effective == _expected_base_bias(base)
        assert trace["skipped"] == [
            {"context_key": "intent_category", "reason": "context-key-not-engine-known"}
        ]
        assert trace["executed"] == []

    def test_non_numeric_delta_skips_unit_but_keeps_sibling(self):
        engine = WeightCompositionEngine()
        base = {"a": 1.0}
        model = _model(
            rules={"user_intent": {"strict": {"a": "high", "b": 0.2, "c": True}}},
            base=base,
        )
        effective, trace = engine.compose_persona_weights_with_trace(model, _context())
        assert effective["b"] == pytest.approx(0.2)
        assert effective["a"] == pytest.approx(1.0)  # skipped rule left base value intact
        skipped = [s for s in trace["skipped"] if s["reason"] == "non-numeric-delta"]
        assert {s["weight_key"] for s in skipped} == {"a", "c"}
        assert trace["executed"][0]["modifications"] == {"b": 0.2}

    def test_bool_delta_is_not_numeric(self):
        modifications, trace = evaluate_dynamic_rules(
            {"user_intent": {"strict": {"a": True}}}, _context()
        )
        assert modifications == {}
        assert trace["skipped"][0]["reason"] == "non-numeric-delta"

    def test_non_mapping_rules_execute_nothing(self):
        engine = WeightCompositionEngine()
        base = {"a": 1.0}
        for malformed in (["user_intent"], "strict", 7, True):
            model = _model(cognition_weights={"base": base, "dynamic_rules": malformed})
            effective, trace = engine.compose_persona_weights_with_trace(model, _context())
            assert effective == _expected_base_bias(base)
            assert trace["executed"] == []
            assert trace["skipped"] == [{"reason": "dynamic-rules-not-mapping"}]

    def test_malformed_group_does_not_execute(self):
        engine = WeightCompositionEngine()
        base = {"a": 1.0}
        model = _model(cognition_weights={"base": base, "dynamic_rules": {"user_intent": ["strict"]}})
        effective, trace = engine.compose_persona_weights_with_trace(model, _context())
        assert effective == _expected_base_bias(base)
        assert trace["skipped"] == [{"context_key": "user_intent", "reason": "malformed-rule-group"}]

    def test_malformed_branch_does_not_execute(self):
        engine = WeightCompositionEngine()
        base = {"a": 1.0}
        model = _model(
            cognition_weights={"base": base, "dynamic_rules": {"user_intent": {"strict": 0.2}}}
        )
        effective, trace = engine.compose_persona_weights_with_trace(model, _context())
        assert effective == _expected_base_bias(base)
        assert trace["skipped"] == [
            {"context_key": "user_intent", "reason": "malformed-rule-branch", "context_value": "strict"}
        ]

    def test_absent_context_value_does_not_execute(self):
        engine = WeightCompositionEngine()
        base = {"a": 1.0}
        model = _model(rules={"cluster_type": {"analyst": {"a": 0.3}}}, base=base)
        effective, trace = engine.compose_persona_weights_with_trace(
            model, _context(cluster_type=None)
        )
        assert effective == _expected_base_bias(base, cluster_type=None)
        assert trace["skipped"] == [{"context_key": "cluster_type", "reason": "context-value-absent"}]

    def test_empty_string_context_value_does_not_execute(self):
        modifications, trace = evaluate_dynamic_rules(
            {"user_intent": {"strict": {"a": 0.2}}}, SimpleNamespace(user_intent="")
        )
        assert modifications == {}
        assert trace["skipped"] == [{"context_key": "user_intent", "reason": "context-value-absent"}]

    def test_non_string_context_value_fails_closed(self):
        modifications, trace = evaluate_dynamic_rules(
            {"user_intent": {"strict": {"a": 0.2}}}, SimpleNamespace(user_intent=123)
        )
        assert modifications == {}
        assert trace["skipped"] == [
            {"context_key": "user_intent", "reason": "context-value-not-string"}
        ]

    def test_execution_failure_preserves_composed_weights(self):
        """Unexpected failure during application reverts to pre-rule weights."""
        from cognition.weights.dynamic_rules import apply_rule_modifications

        composed = {"a": 1.0, "b": 0.5}
        trace = {"declared": True, "executed": [], "skipped": []}
        # An out-of-contract non-float modification forces a mid-application
        # failure; the pre-rule composed weights must be returned untouched.
        result = apply_rule_modifications(composed, {"c": object()}, trace)
        assert result == composed
        assert result is not composed
        assert any(s["reason"] == "rule-application-error" for s in trace["skipped"])


# ---------------------------------------------------------------------------
# RG-4 — explainability
# ---------------------------------------------------------------------------


class TestExplainability:
    def test_trace_identifies_rule_context_value_and_modification(self):
        _, trace = evaluate_dynamic_rules(
            {
                "user_intent": {"strict": {"logical_structure": 0.2}},
                "risk_level": {"high": {"consistency_checking": 0.3}},
            },
            _context(),
        )
        assert trace["declared"] is True
        assert {
            "context_key": "user_intent",
            "match_value": "strict",
            "context_value": "strict",
            "modifications": {"logical_structure": 0.2},
        } in trace["executed"]
        assert {
            "context_key": "risk_level",
            "match_value": "high",
            "context_value": "high",
            "modifications": {"consistency_checking": 0.3},
        } in trace["executed"]

    def test_trace_is_json_serialisable(self, resolved_personas):
        engine = WeightCompositionEngine()
        for name, model in resolved_personas.items():
            _, trace = engine.compose_persona_weights_with_trace(
                model, _context(user_intent="strict", risk_level="high")
            )
            decoded = json.loads(json.dumps(trace, sort_keys=True))
            assert decoded == trace, name


# ---------------------------------------------------------------------------
# Materialisation gating (builder / renderer / orchestrator)
# ---------------------------------------------------------------------------


class TestMaterialisationGating:
    def _minimal_build(self, trace):
        model = _model(rules={"user_intent": {"strict": {"a": 0.2}}}, base={"a": 1.0})
        return PersonaPromptBuilder().build(
            model=model,
            context=_context(),
            effective_weights={"a": 1.3},
            behaviour_state={"active_modes": []},
            memory_snapshot={"entries": []},
            dynamic_rule_trace=trace,
        )

    def test_builder_omits_surface_without_trace(self):
        prompt = self._minimal_build(None)
        assert "dynamic_rule_trace" not in prompt

    def test_builder_carries_trace_canonicalised(self):
        prompt = self._minimal_build(
            {"declared": True, "executed": [], "skipped": [{"reason": "x"}]}
        )
        carried = prompt["dynamic_rule_trace"]
        assert carried["skipped"] == [{"reason": "x"}]
        # canonicalised: mappings sorted by key
        assert list(carried.keys()) == sorted(carried.keys())

    def test_renderer_projects_trace_into_realised_state(self):
        prompt = self._minimal_build(
            {"declared": True, "executed": [{"context_key": "user_intent"}], "skipped": []}
        )
        rendered = render_text_prompt(prompt)
        assert "dynamic_rule_trace" in rendered
        assert "REALISED EXECUTION STATE:" in rendered

    def test_renderer_omits_trace_when_absent(self):
        prompt = self._minimal_build(None)
        rendered = render_text_prompt(prompt)
        assert "dynamic_rule_trace" not in rendered

    def test_orchestrator_gates_trace_on_fired_rules(self, runtime, resolved_personas):
        analyst = resolved_personas["analyst"]
        fired = runtime.orchestrator.prepare_persona_prompt(
            analyst, _context(user_intent="strict", risk_level="high", cluster_type="analyst")
        )
        assert "dynamic_rule_trace" in fired.prompt
        assert fired.prompt["dynamic_rule_trace"]["executed"]

        quiet = runtime.orchestrator.prepare_persona_prompt(
            analyst,
            _context(
                user_intent="Explain delegated cognition.", risk_level="low", cluster_type=None
            ),
        )
        assert "dynamic_rule_trace" not in quiet.prompt
        # RG-3 at the prompt level: no-rule-fire prompt carries baseline weights
        assert quiet.prompt["weights"] == _expected_base_bias(
            dict(analyst.weights or {}), "Explain delegated cognition.", "low", None
        )

    def test_rendered_prompt_byte_parity_for_non_firing_persona(self, runtime, resolved_personas):
        """Full rendered-prompt equality between a trace-less build and the
        orchestrator build for a persona whose rules did not fire."""
        analyst = resolved_personas["analyst"]
        quiet = runtime.orchestrator.prepare_persona_prompt(
            analyst,
            _context(user_intent="Explain delegated cognition.", risk_level="low", cluster_type=None),
        )
        manual = PersonaPromptBuilder().build(
            model=analyst,
            context=_context(
                user_intent="Explain delegated cognition.", risk_level="low", cluster_type=None
            ),
            effective_weights=quiet.prompt["weights"],
            behaviour_state=quiet.prompt["behaviour_state"],
            memory_snapshot=quiet.prompt["memory_snapshot"],
        )
        assert render_text_prompt(quiet.prompt) == render_text_prompt(manual)


# ---------------------------------------------------------------------------
# RG-5 — lossless migration / RG-6 — no provider dependency
# ---------------------------------------------------------------------------


class TestLosslessAndIndependence:
    def test_real_personas_resolve_with_rules_carried_verbatim(self, resolved_personas):
        analyst = resolved_personas["analyst"]
        rules = analyst.cognition["weights"]["dynamic_rules"]
        assert rules["user_intent"]["strict"] == {"logical_structure": 0.2}
        assert rules["cluster_type"]["analyst"] == {"logical_structure": 0.3}
        assert rules["risk_level"]["high"] == {"consistency_checking": 0.3}
        # flat base map unchanged
        assert analyst.weights == {
            "argument_decomposition": 0.8,
            "consistency_checking": 0.9,
            "logical_structure": 1.0,
        }

    def test_grammar_file_untouched_by_tranche(self):
        """RG-5: rules parse through the existing weightsField mapValue — the
        grammar carries no dynamic-rule production and was not modified."""
        grammar = (REPO_ROOT / "chord" / "grammar" / "Chord.g4").read_text()
        assert "dynamic_rules" not in grammar
        assert "weightsField" in grammar

    def test_cluster_composition_ignores_dynamic_rules(self, runtime):
        """Clusters are out of D-2 scope: cluster composition never consumes
        declared rules (unchanged behaviour)."""
        cluster = ClusterModel(
            cluster_id="cluster_test",
            version="1.0.0",
            cognition={"weights": {"base": {"a": 1.0}, "dynamic_rules": {
                "user_intent": {"strict": {"a": 0.9}}
            }}},
            config={},
            weights={"a": 1.0},
        )
        effective = runtime.weights.compose_cluster_weights(cluster, _context())
        assert effective == _expected_base_bias({"a": 1.0})

    def test_no_provider_surface_involved(self, resolved_personas):
        """RG-6: composition is pure engine computation — no provider/routing
        attribute is read from the context."""
        engine = WeightCompositionEngine()
        model = resolved_personas["strategist"]
        context = _context(user_intent="strategic", risk_level="high")
        before = engine.compose_persona_weights_with_trace(model, context)
        # add provider-ish attributes to the context object; results unchanged
        mutated = _context(user_intent="strategic", risk_level="high")
        object.__setattr__(mutated, "routing_metadata", {"provider": "x", "model": "y"})
        after = engine.compose_persona_weights_with_trace(model, mutated)
        assert before == after


# ---------------------------------------------------------------------------
# Corpus-level regression guard: every in-scope persona still materialises
# ---------------------------------------------------------------------------


class TestCorpusMaterialisation:
    @pytest.mark.parametrize("persona", EXPECTED_PERSONAS)
    def test_persona_prompt_stage_builds(self, runtime, resolved_personas, persona):
        model = resolved_personas[persona]
        stage = runtime.orchestrator.prepare_persona_prompt(model, _context())
        rendered = render_text_prompt(stage.prompt)
        assert rendered.startswith("SYSTEM:\n")
        assert "PERSONA SPECIFICATION:" in rendered
        assert "REALISED EXECUTION STATE:" in rendered
        assert stage.effective_weights, persona