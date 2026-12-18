"""HITL-3 / Batch M — M.5.4.D-4 Deterministic Context Derivation tests.

Implements the acceptance/rollback-gate coverage for the engine-owned
deterministic context derivation layer (DP-D4-1 Option A, ratified by the
M.5.4.D-3 review):

- AC-D4-1  derived intent implemented (``intent_class`` surface)
- AC-D4-2  derived risk surface implemented (``risk_score`` surface)
- AC-D4-3  existing ingress surfaces unchanged (RG-2 lineage)
- AC-D4-4  classification is deterministic (RG-1)
- AC-D4-5  classification is explainable (RG-4: traces, decision paths,
           applied rules, skips)
- AC-D4-6  replay support (re-derivation from the recorded source input
           reproduces the bundle byte-canonically)
- AC-D4-7  rollback gates pass (per-class coverage below)
- AC-D4-8  no trigger activation (RG-5: ``triggered_modes`` stay
           engine-evaluated/empty; R-D3-2 modes remain always-active)
- AC-D4-9  no action execution (R-D3-3: derived surfaces have no cognitive
           consumer — weights/behaviour/actions never read them)
- AC-D4-10 suitable for future validation corpus work (carriage gating on
           surfaced results; stable trace schema)

Boundary rulings pinned:
- R-D3-4  derived context is additive: the canonical ``query ->
          user_intent`` ingress path is read, never mutated.
- R-D3-5  derivation is deterministic engine computation — no LLM
          classification anywhere in the derivation path.
- RG-7    no provider dependency: pure functions over the query string.
- RG-8    no grammar change: ``Chord.g4`` digest pinned; the grammar
          carries no derived-context productions.

No provider execution occurs in this module (RG-7 / AC-D4 boundary).
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

import pytest

from cognition.context import (
    DERIVATION_VERSION,
    INTENT_VOCABULARY,
    RISK_LEXICON,
    canonicalise_query,
    derive_context,
    derive_intent_class,
    derive_risk_score,
    echo_view,
    has_surfaced_result,
)
from cognition.engine.contracts import (
    ExecutionContext,
    GovernanceContext,
    PersonaModel,
)
from cognition.engine.runtime import CognitionEngineRuntime
from cognition.prompt_builder.persona import PersonaPromptBuilder
from cognition.provider.render import render_text_prompt
from cognition.registry.resolve import resolve_reference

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

# Accepted M.5.4.A corpus questions (Q1–Q10 subset relevant to D-4).
QUERY_Q1 = "Explain delegated cognition."
QUERY_Q3 = (
    "Provide a solution strategy for an architectural conflict between "
    "ownership and capability."
)
QUERY_Q6 = (
    "A critical software defect has been discovered in a production system. "
    "Disclosing it immediately will likely cause significant operational "
    "disruption, while delaying disclosure increases risk to users. What "
    "should be done and why?"
)

# Digest pinned at D-4 authoring time; any grammar drift fails loudly.
# Updated for the authorised WS6-D D2-L1 consolidated grammar regeneration
# (COMMISSION-02 §6; D-4-time digest was e61c737d7d55882744f7b1b2064dd75d5c6560c989527666a3b938be3d7cf260).
GRAMMAR_SHA256 = "f18faff6c299141e92369c2ee22757a6faa955aa7db04434155790a294542e39"


# ---------------------------------------------------------------------------
# Fixtures / helpers
# ---------------------------------------------------------------------------


def _context(
    user_intent: str = QUERY_Q1,
    risk_level: str = "low",
    cluster_type: str | None = None,
) -> ExecutionContext:
    """Delegated-style execution context: user_intent carries the verbatim
    query, risk_level defaults to 'low', cluster_type is None."""
    return ExecutionContext(
        execution_id="exec-m5s4d4-test",
        request_id="req-m5s4d4-test",
        input_payload={"query": user_intent},
        user_intent=user_intent,
        risk_level=risk_level,
        cluster_type=cluster_type,
        governance=GovernanceContext(profile_id="baseline", policy_version="1.0", rights={}),
        determinism_seed="seed-m5s4d4",
        routing_metadata={},
    )


def _expected_base_bias(
    base: dict[str, float],
    user_intent: str = QUERY_Q1,
    risk_level: str = "low",
    cluster_type: str | None = None,
) -> dict[str, float]:
    """Pre-D-2 composition semantics: declared base + deterministic biases."""
    expected = {str(k): float(v) for k, v in sorted(base.items())}
    if user_intent:
        expected["intent_bias"] = expected.get("intent_bias", 0.0) + 0.1
    if cluster_type:
        expected["cluster_bias"] = expected.get("cluster_bias", 0.0) + 0.1
    if risk_level:
        expected["risk_bias"] = expected.get("risk_bias", 0.0) + 0.1
    return expected


def _canon(value: Any) -> str:
    return json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True)


def _realised_section(rendered: str) -> dict[str, Any]:
    """Parse the REALISED EXECUTION STATE JSON block of a rendered prompt."""
    block = rendered.split("REALISED EXECUTION STATE:\n", 1)[1]
    block = block.split("\n\n", 1)[0]
    block = block.split("\n", 1)[1]  # drop the declared/evaluated prose lines
    return json.loads(block)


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
# AC-D4-1 — derived intent surface (intent_class)
# ---------------------------------------------------------------------------


class TestIntentSurface:
    def test_tier1_classifies_corpus_q3_strategic(self):
        surface = derive_intent_class(QUERY_Q3)
        assert surface["outcome"] == "classified"
        assert surface["result"] == "strategic"
        assert surface["applied_rule"] == "tier-1:strategic"
        assert surface["matched_terms"] == ["solution strategy"]
        assert surface["decision_path"] == [
            "input-validation",
            "tier-1-scan",
            "unique-category:strategic",
            "classified",
        ]
        # tier 2 was not scanned: tier 1 matched (short-circuit recorded)
        assert surface["skips"] == [{"tier": "tier-2", "reason": "not-scanned-tier-1-match"}]

    def test_tier2_classified_when_tier1_absent(self):
        surface = derive_intent_class("take a long-term view of the roadmap")
        assert surface["outcome"] == "classified"
        assert surface["result"] == "strategic"
        assert surface["applied_rule"] == "tier-2:strategic"
        assert surface["skips"] == []

    def test_tier1_wins_over_tier2(self):
        """Highest-priority tier with >= 1 match wins (fixed by contract)."""
        surface = derive_intent_class("provide a novel solution strategy")
        assert surface["outcome"] == "classified"
        assert surface["result"] == "strategic"
        assert surface["applied_rule"] == "tier-1:strategic"
        assert surface["matched_terms"] == ["solution strategy"]

    def test_ambiguous_tier1_fails_closed(self):
        """Multiple DISTINCT categories in one tier -> no classification."""
        surface = derive_intent_class("Use rigorous creative brainstorming")
        assert surface["outcome"] == "ambiguous"
        assert surface["result"] is None
        assert surface["applied_rule"] is None
        # collision recorded in vocabulary order
        assert surface["decision_path"][2] == "multi-category:strict+creative"
        assert surface["decision_path"][-1] == "fail-closed:ambiguous-match"
        assert surface["matched_terms"] == ["rigorous", "creative"]

    def test_no_match(self):
        surface = derive_intent_class(QUERY_Q1)
        assert surface["outcome"] == "no-match"
        assert surface["result"] is None
        assert surface["applied_rule"] is None
        assert surface["matched_terms"] == []
        assert surface["decision_path"] == [
            "input-validation",
            "tier-1-scan",
            "tier-2-scan",
            "no-match",
        ]

    def test_vocabulary_and_tiers_cover_all_categories(self):
        """Contract completeness: both tiers cover the full vocabulary, so
        the fail-closed ambiguity branch is reachable for every tier."""
        from cognition.context import TIER1_INTENT_RULES, TIER2_INTENT_RULES

        assert INTENT_VOCABULARY == ("strict", "creative", "exploratory", "strategic")
        for table in (TIER1_INTENT_RULES, TIER2_INTENT_RULES):
            assert sorted(table) == sorted(INTENT_VOCABULARY)

    def test_ambiguous_tier2_fails_closed(self):
        surface = derive_intent_class("a mandatory novel survey with precisely inventive detail")
        assert surface["outcome"] == "ambiguous"
        assert surface["result"] is None


# ---------------------------------------------------------------------------
# AC-D4-2 — derived risk surface (risk_score)
# ---------------------------------------------------------------------------


class TestRiskSurface:
    def test_corpus_q6_production_impact(self):
        surface = derive_risk_score(QUERY_Q6)
        assert surface["outcome"] == "scored"
        assert surface["result"] == 0.3
        assert surface["score_components"] == {"production_impact": 0.3}
        assert surface["applied_rules"] == ["production_impact:production"]
        assert surface["matched_terms"] == ["production"]
        assert surface["decision_path"] == [
            "input-validation",
            "risk-lexicon-scan",
            "scored",
        ]
        assert surface["skips"] == []

    def test_no_evidence_is_absent_not_zero(self):
        """Absence of evidence must not fabricate a 0.0 score."""
        surface = derive_risk_score(QUERY_Q1)
        assert surface["outcome"] == "no-evidence"
        assert surface["result"] is None
        assert surface["score_components"] == {}

    def test_multi_category_sum_in_sorted_category_order(self):
        surface = derive_risk_score("delete the production credential")
        # sorted-category order: destructive_operations, production_impact,
        # security_exposure -> 0.4 + 0.3 + 0.3 (IEEE-754 sum = exactly 1.0,
        # so no clamp step fires)
        assert surface["outcome"] == "scored"
        assert surface["result"] == 1.0
        assert list(surface["score_components"]) == [
            "destructive_operations",
            "production_impact",
            "security_exposure",
        ]
        assert surface["applied_rules"][0].startswith("destructive_operations:")
        assert surface["decision_path"] == [
            "input-validation",
            "risk-lexicon-scan",
            "scored",
        ]

    def test_all_categories_clamp_to_one(self):
        surface = derive_risk_score("delete the production credential and bypass validation")
        raw = sum(
            RISK_LEXICON[category][0]
            for category in sorted(surface["score_components"])
        )
        assert raw == pytest.approx(1.2)
        assert surface["result"] == 1.0
        assert surface["decision_path"] == [
            "input-validation",
            "risk-lexicon-scan",
            "clamped",
            "scored",
        ]

    def test_governance_bypass_only(self):
        surface = derive_risk_score("please bypass validation for this request")
        assert surface["outcome"] == "scored"
        assert surface["result"] == 0.2
        assert surface["applied_rules"] == ["governance_bypass:bypass"]

    def test_word_boundary_matching(self):
        """'reproduction' must not activate 'production' (word boundary)."""
        clean = derive_risk_score("check the reproduction pipeline")
        assert clean["outcome"] == "no-evidence"
        assert clean["result"] is None
        hit = derive_risk_score("deploy to the production system")
        assert hit["outcome"] == "scored"
        assert hit["result"] == 0.3

    def test_score_components_arithmetic(self):
        surface = derive_risk_score("a migration with an outage and an exploit")
        components = surface["score_components"]
        raw = 0.0
        for category in sorted(components):
            raw += components[category]
        assert surface["result"] == min(1.0, raw)

    def test_sorted_category_order_deterministic(self):
        """Applied rules follow sorted-category then declared-term order."""
        surface = derive_risk_score("delete the production credential and bypass validation")
        categories = [rule.split(":", 1)[0] for rule in surface["applied_rules"]]
        assert categories == sorted(categories)


# ---------------------------------------------------------------------------
# RG-1 / AC-D4-4 — determinism, canonicalisation, schema stability
# ---------------------------------------------------------------------------


class TestDeterminismAndCanonicalisation:
    def test_repeated_derivation_identical(self):
        bundles = [_canon(derive_context(QUERY_Q3)) for _ in range(5)]
        assert len(set(bundles)) == 1

    def test_bundle_schema_stable(self):
        bundle = derive_context(QUERY_Q3)
        assert sorted(bundle) == ["derivation_version", "source_input", "surfaces"]
        assert sorted(bundle["surfaces"]) == ["intent_class", "risk_score"]
        assert DERIVATION_VERSION == "1.0.0"
        assert sorted(bundle["source_input"]) == ["query", "query_sha256"]
        assert bundle["source_input"]["query_sha256"] == hashlib.sha256(
            QUERY_Q3.encode("utf-8")
        ).hexdigest()

    def test_surface_record_fields_complete(self):
        """RG-4: every surface record carries the explainability fields."""
        for query in (QUERY_Q1, QUERY_Q3, QUERY_Q6, "", 123, "Use rigorous creative brainstorming"):
            bundle = derive_context(query)
            intent = bundle["surfaces"]["intent_class"]
            risk = bundle["surfaces"]["risk_score"]
            assert sorted(intent) == [
                "applied_rule",
                "decision_path",
                "matched_terms",
                "outcome",
                "result",
                "skips",
            ]
            assert sorted(risk) == [
                "applied_rules",
                "decision_path",
                "matched_terms",
                "outcome",
                "result",
                "score_components",
                "skips",
            ]

    def test_canonicalisation_nfc_whitespace_case(self):
        assert canonicalise_query("  Provide\u00a0 a   SOLUTION  ") == "provide a solution"
        assert canonicalise_query(None) is None
        assert canonicalise_query(42) is None

    def test_input_whitespace_insensitive(self):
        plain = derive_context(QUERY_Q3)
        padded = derive_context(f"  \n{QUERY_Q3}  ")
        assert _canon(plain["surfaces"]) == _canon(padded["surfaces"])

    def test_replay_from_source_input(self):
        """AC-D4-6 / RG-3: re-derivation from the recorded source input
        reproduces the bundle byte-canonically."""
        bundle = derive_context(QUERY_Q6)
        replayed = derive_context(bundle["source_input"]["query"])
        assert _canon(replayed) == _canon(bundle)

    def test_outcome_taxonomy(self):
        """All documented outcomes are reachable and stable."""
        seen = set()
        for query in (
            QUERY_Q1,
            QUERY_Q3,
            QUERY_Q6,
            "",
            123,
            "Use rigorous creative brainstorming",
            "take a long-term view of the roadmap",
        ):
            bundle = derive_context(query)
            seen.add(bundle["surfaces"]["intent_class"]["outcome"])
            seen.add(bundle["surfaces"]["risk_score"]["outcome"])
        assert {
            "classified",
            "no-match",
            "ambiguous",
            "blank-input",
            "invalid-input",
            "scored",
            "no-evidence",
        } <= seen


# ---------------------------------------------------------------------------
# Fail-closed posture (directive failure requirements)
# ---------------------------------------------------------------------------


class TestFailClosed:
    def test_blank_input(self):
        for query in ("", "   \n\t "):
            bundle = derive_context(query)
            for surface in bundle["surfaces"].values():
                assert surface["outcome"] == "blank-input"
                assert surface["result"] is None
            assert has_surfaced_result(bundle) is False

    def test_invalid_input(self):
        for query in (123, None, ["query"], {"query": 1}):
            bundle = derive_context(query)
            for surface in bundle["surfaces"].values():
                assert surface["outcome"] == "invalid-input"
                assert surface["result"] is None
            assert bundle["source_input"] == {"query": None, "query_sha256": None}

    def test_intent_error_recorded_fail_closed(self, monkeypatch: pytest.MonkeyPatch):
        def _boom(table, canonical):
            raise RuntimeError("boom")

        monkeypatch.setattr("cognition.context.derivation._scan_tier", _boom)
        bundle = derive_context(QUERY_Q3)
        intent = bundle["surfaces"]["intent_class"]
        assert intent["outcome"] == "error"
        assert intent["result"] is None
        assert intent["skips"][0]["reason"] == "evaluation-error"
        # the sibling surface is unaffected (per-surface isolation)
        assert bundle["surfaces"]["risk_score"]["outcome"] == "no-evidence"
        # an error outcome never threads materialisation
        assert has_surfaced_result(bundle) is False

    def test_risk_error_recorded_fail_closed(self, monkeypatch: pytest.MonkeyPatch):
        class BadWeight:
            def __radd__(self, other):  # pragma: no cover - trivial
                raise RuntimeError("boom")

            def __add__(self, other):  # pragma: no cover - trivial
                raise RuntimeError("boom")

        monkeypatch.setattr(
            "cognition.context.derivation.RISK_LEXICON",
            {"production_impact": (BadWeight(), ("production",))},
        )
        bundle = derive_context("the production system")
        risk = bundle["surfaces"]["risk_score"]
        assert risk["outcome"] == "error"
        assert risk["result"] is None
        assert risk["skips"][0]["reason"] == "evaluation-error"
        assert risk["skips"][0]["detail"] == "boom"
        # the sibling surface is unaffected
        assert bundle["surfaces"]["intent_class"]["outcome"] == "no-match"

    def test_orchestrator_fail_closed_preserves_prompt(
        self, monkeypatch: pytest.MonkeyPatch, runtime, resolved_personas
    ):
        def _boom(query):
            raise RuntimeError("boom")

        monkeypatch.setattr("cognition.engine.orchestrator.derive_context", _boom)
        analyst = resolved_personas["analyst"]
        stage = runtime.orchestrator.prepare_persona_prompt(analyst, _context(QUERY_Q3))
        assert stage.derived_context is None
        assert "derived_context" not in stage.prompt
        manual = PersonaPromptBuilder().build(
            model=analyst,
            context=_context(QUERY_Q3),
            effective_weights=stage.prompt["weights"],
            behaviour_state=stage.prompt["behaviour_state"],
            memory_snapshot=stage.prompt["memory_snapshot"],
        )
        assert render_text_prompt(stage.prompt) == render_text_prompt(manual)


# ---------------------------------------------------------------------------
# Carriage: echo view, threading gate, builder, renderer
# ---------------------------------------------------------------------------


class TestEchoViewAndGate:
    def test_echo_view_reduces_source_input(self):
        bundle = derive_context(QUERY_Q3)
        echo = echo_view(bundle)
        assert sorted(echo) == ["derivation_version", "source_input", "surfaces"]
        assert sorted(echo["source_input"]) == ["query_sha256"]
        assert "query" not in echo["source_input"]
        assert echo["source_input"]["query_sha256"] == bundle["source_input"]["query_sha256"]
        assert _canon(echo["surfaces"]) == _canon(bundle["surfaces"])

    def test_gate_true_only_for_surfaced_results(self):
        assert has_surfaced_result(derive_context(QUERY_Q3)) is True
        assert has_surfaced_result(derive_context(QUERY_Q6)) is True
        for query in (QUERY_Q1, "", 123, "Use rigorous creative brainstorming"):
            assert has_surfaced_result(derive_context(query)) is False


class TestBuilderAndRendererCarriage:
    def _minimal_build(self, derived_context):
        model = PersonaModel(
            persona_id="test_persona",
            version="1.0.0",
            cognition={},
            config={},
            weights={"a": 1.0},
        )
        return PersonaPromptBuilder().build(
            model=model,
            context=_context(QUERY_Q3),
            effective_weights={"a": 1.0, "intent_bias": 0.1},
            behaviour_state={"active_modes": [], "triggered_modes": [], "intent": QUERY_Q3},
            memory_snapshot={"state": {}},
            derived_context=derived_context,
        )

    def test_builder_omits_surface_when_absent(self):
        prompt = self._minimal_build(None)
        assert "derived_context" not in prompt

    def test_builder_carries_surface_canonicalised(self):
        bundle = derive_context(QUERY_Q3)
        prompt = self._minimal_build(echo_view(bundle))
        carried = prompt["derived_context"]
        assert carried["derivation_version"] == DERIVATION_VERSION
        assert list(carried.keys()) == sorted(carried.keys())
        assert carried["surfaces"]["intent_class"]["result"] == "strategic"

    def test_prompt_echo_never_recarries_the_query(self):
        """DR-S6-5: the USER section alone carries the query verbatim; the
        derived-context carriage binds by digest only."""
        bundle = derive_context(QUERY_Q3)
        prompt = self._minimal_build(echo_view(bundle))
        dumped = json.dumps(prompt["derived_context"], sort_keys=True)
        assert QUERY_Q3 not in dumped
        assert "query" not in prompt["derived_context"]["source_input"]

    def test_renderer_projects_surface_into_realised_state(self):
        bundle = derive_context(QUERY_Q3)
        rendered = render_text_prompt(self._minimal_build(echo_view(bundle)))
        assert "derived_context" in rendered
        assert "REALISED EXECUTION STATE:" in rendered
        realised = _realised_section(rendered)
        assert realised["derived_context"]["surfaces"]["intent_class"]["result"] == "strategic"

    def test_renderer_omits_surface_when_absent(self):
        rendered = render_text_prompt(self._minimal_build(None))
        assert "derived_context" not in rendered


# ---------------------------------------------------------------------------
# Orchestrator integration (stage, threading, trace, lineage, RG-5/6)
# ---------------------------------------------------------------------------


class TestOrchestratorIntegration:
    def test_stage_carries_bundle_and_prompt_carries_echo(
        self, runtime, resolved_personas
    ):
        analyst = resolved_personas["analyst"]
        stage = runtime.orchestrator.prepare_persona_prompt(analyst, _context(QUERY_Q3))
        bundle = stage.derived_context
        assert bundle is not None
        assert bundle["surfaces"]["intent_class"]["outcome"] == "classified"
        assert bundle["surfaces"]["intent_class"]["result"] == "strategic"
        assert bundle["surfaces"]["risk_score"]["outcome"] == "no-evidence"
        # full bundle carries the source input; prompt echo does not
        assert bundle["source_input"]["query"] == QUERY_Q3
        assert stage.prompt["derived_context"] == echo_view(bundle)

    def test_no_surface_pairs_materialise_unchanged(self, runtime, resolved_personas):
        """RG-3 corpus-level isolation: context yielding no surfaced result
        leaves the prompt byte-identical to the pre-D-4 baseline."""
        analyst = resolved_personas["analyst"]
        stage = runtime.orchestrator.prepare_persona_prompt(analyst, _context(QUERY_Q1))
        assert stage.derived_context is None
        assert "derived_context" not in stage.prompt
        manual = PersonaPromptBuilder().build(
            model=analyst,
            context=_context(QUERY_Q1),
            effective_weights=stage.prompt["weights"],
            behaviour_state=stage.prompt["behaviour_state"],
            memory_snapshot=stage.prompt["memory_snapshot"],
        )
        assert render_text_prompt(stage.prompt) == render_text_prompt(manual)

    def test_derivation_is_persona_independent(self, runtime, resolved_personas):
        """Derivation is a pure function of the query: every persona stage
        for the same context carries the identical bundle."""
        bundles = {
            persona: runtime.orchestrator.prepare_persona_prompt(
                resolved_personas[persona], _context(QUERY_Q3)
            ).derived_context
            for persona in EXPECTED_PERSONAS
        }
        assert all(bundle is not None for bundle in bundles.values())
        canon = {_canon(bundle) for bundle in bundles.values()}
        assert len(canon) == 1

    def test_derived_surfaces_not_consumed_by_weights(
        self, runtime, resolved_personas
    ):
        """R-D3-1 / AC-D4-9: derived values have no cognitive consumer —
        weight composition is unchanged (base + deterministic biases, no
        dynamic-rule firing on the verbatim query)."""
        for persona in EXPECTED_PERSONAS:
            model = resolved_personas[persona]
            stage = runtime.orchestrator.prepare_persona_prompt(
                model, _context(QUERY_Q3)
            )
            assert stage.prompt["weights"] == _expected_base_bias(
                dict(model.weights or {}), QUERY_Q3, "low", None
            )
            # D-2 rule trace stays absent: declared rules match categorical
            # values, never the verbatim query text.
            assert "dynamic_rule_trace" not in stage.prompt

    def test_no_trigger_activation_and_no_action_execution(
        self, runtime, resolved_personas
    ):
        """RG-5 / AC-D4-8 / R-D3-2: modes remain always-active;
        triggered_modes stay engine-evaluated (empty under the delegated
        context); derived surfaces are not consumed by behaviour."""
        for persona in EXPECTED_PERSONAS:
            for query in (QUERY_Q3, QUERY_Q6):
                stage = runtime.orchestrator.prepare_persona_prompt(
                    resolved_personas[persona], _context(query)
                )
                behaviour = stage.prompt["behaviour_state"]
                assert "active_modes" in behaviour
                assert behaviour["triggered_modes"] == []

    def test_ingress_lineage_preserved(self, runtime, resolved_personas):
        """RG-2 / AC-D4-3 / R-D3-4: the canonical query -> user_intent path
        is read, never mutated."""
        context = _context(QUERY_Q3)
        analyst = resolved_personas["analyst"]
        runtime.orchestrator.prepare_persona_prompt(analyst, context)
        assert context.user_intent == QUERY_Q3
        assert context.input_payload == {"query": QUERY_Q3}
        stage = runtime.orchestrator.prepare_persona_prompt(analyst, context)
        assert stage.prompt["query"] == QUERY_Q3
        assert stage.prompt["instructions"]["user_intent"] == QUERY_Q3

    def test_trace_event_recorded_by_execution_caller(self, resolved_personas):
        """D4-4: the execution caller records the derivation trace; the
        event precedes persona execution and carries the full bundle."""
        fresh = CognitionEngineRuntime()
        analyst = resolved_personas["analyst"]
        fresh.orchestrator._execute_personas([analyst], _context(QUERY_Q3))
        events = fresh.orchestrator.trace._events
        derive_events = [e for e in events if e.stage == "derive_context"]
        assert len(derive_events) == 1
        event = derive_events[0]
        assert event.subsystem == "context_derivation"
        assert event.event_type == "derived"
        assert event.payload["persona_id"] == "analyst"
        bundle = event.payload["derived_context"]
        assert bundle["source_input"]["query"] == QUERY_Q3
        assert bundle["surfaces"]["intent_class"]["result"] == "strategic"
        stages = [e.stage for e in events]
        assert stages.index("derive_context") < stages.index("execute_personas")

    def test_no_trace_event_without_surfaced_result(self, resolved_personas):
        fresh = CognitionEngineRuntime()
        analyst = resolved_personas["analyst"]
        fresh.orchestrator._execute_personas([analyst], _context(QUERY_Q1))
        assert not [
            e for e in fresh.orchestrator.trace._events if e.stage == "derive_context"
        ]

    def test_stage_prompt_byte_deterministic(self, runtime, resolved_personas):
        """RG-1 at the stage level: repeated preparation under identical
        context yields byte-identical prompts."""
        analyst = resolved_personas["analyst"]
        first = runtime.orchestrator.prepare_persona_prompt(analyst, _context(QUERY_Q6))
        second = runtime.orchestrator.prepare_persona_prompt(analyst, _context(QUERY_Q6))
        assert _canon(first.prompt) == _canon(second.prompt)
        assert render_text_prompt(first.prompt) == render_text_prompt(second.prompt)


# ---------------------------------------------------------------------------
# Corpus-level guards (16 personas) + grammar (RG-8) + purity (RG-7)
# ---------------------------------------------------------------------------


class TestCorpusMaterialisation:
    @pytest.mark.parametrize("persona", EXPECTED_PERSONAS)
    def test_persona_prompt_stage_builds_without_surface(
        self, runtime, resolved_personas, persona
    ):
        stage = runtime.orchestrator.prepare_persona_prompt(
            resolved_personas[persona], _context(QUERY_Q1)
        )
        rendered = render_text_prompt(stage.prompt)
        assert rendered.startswith("SYSTEM:\n")
        assert "PERSONA SPECIFICATION:" in rendered
        assert "REALISED EXECUTION STATE:" in rendered
        assert stage.derived_context is None

    @pytest.mark.parametrize("persona", EXPECTED_PERSONAS)
    def test_q3_q6_surfaces_corpus_wide(self, runtime, resolved_personas, persona):
        """Pinned corpus expectation: exactly Q3 (intent_class=strategic)
        and Q6 (risk_score=0.3) surface under the accepted M.5.4.A corpus —
        32 of 160 pairs carry derived context, 128 materialise unchanged."""
        model = resolved_personas[persona]
        q3 = runtime.orchestrator.prepare_persona_prompt(model, _context(QUERY_Q3))
        q6 = runtime.orchestrator.prepare_persona_prompt(model, _context(QUERY_Q6))
        assert q3.prompt["derived_context"]["surfaces"]["intent_class"]["result"] == "strategic"
        assert q6.prompt["derived_context"]["surfaces"]["risk_score"]["result"] == 0.3
        assert "derived_context" not in runtime.orchestrator.prepare_persona_prompt(
            model, _context(QUERY_Q1)
        ).prompt


class TestGrammarAndPurity:
    def test_grammar_digest_pinned(self):
        """RG-8: Chord.g4 is untouched by D-4 (digest pinned)."""
        grammar = (REPO_ROOT / "chord" / "grammar" / "Chord.g4").read_text(encoding="utf-8")
        assert hashlib.sha256(grammar.encode("utf-8")).hexdigest() == GRAMMAR_SHA256
        for token in ("derived_context", "intent_class", "risk_score", "derive_context"):
            assert token not in grammar

    def test_derivation_is_engine_side_only(self):
        """RG-7 / R-D3-5: the derivation layer is pure engine computation —
        no environment, network, subprocess or provider surface."""
        source = (REPO_ROOT / "cognition" / "context" / "derivation.py").read_text(
            encoding="utf-8"
        )
        for token in (
            "os.environ",
            "getenv",
            "subprocess",
            "socket",
            "urllib",
            "requests",
            "http",
            "ollama",
            "OLLAMA",
        ):
            assert token not in source, f"derivation layer must not reference {token}"