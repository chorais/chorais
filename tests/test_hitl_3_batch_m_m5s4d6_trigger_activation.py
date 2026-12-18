"""HITL-3 Batch M — M.5.4.D-6 validation: Family-A trigger activation.

Validation area of the M.5.4.D-6 mandate (controlled context-derived trigger
activation validation). No provider execution, no OLLAMA usage. Proves:

- DP-D6-a: activation is configuration-gated (default OFF); the OFF state
  materialises byte-identical to the accepted D-4 corpus for every persona
  and every accepted corpus question (AC-VA-2, RG-D6-1).
- R-D6-0 observational scope: activation produces realised-state echo only —
  effective weights, behaviour_state, modes, output requirements and the
  persona execution path are unchanged for ALL pairs (AC-VA-4, RG-D6-4/5/6).
- C-1 operator semantics: high_risk >=, low_risk <=, user_intent ==, exact
  boundary equality, clamp behaviour (AC-D6-1 firing accuracy).
- G-2 / R-D5-1 fail-closed integrity: ambiguous / no-evidence / no-match /
  malformed / blank / invalid inputs never activate; absence is never coerced
  to zero (AC-VA-5).
- AC-VA-6 no fabrication: event/quality/post-execution/unknown trigger
  families are never evaluated into activation by the engine.
- AC-VA-3 delta confinement: firing-pair deltas are confined to the realised
  echo; exactly ONE accepted-corpus firing pair exists (creative x Q6,
  risk_score 0.3 <= 0.3) — per the accepted D-5 pinned expectations.
- AC-VA-13 traceability: every decision carries a machine-readable reason;
  the gated evaluate_triggers trace records the full matrix.
- AC-VA-11 regression heritage: gate-OFF byte-identity doubles as the D-1/D-2
  materialisation regression at the corpus level; grammar digest pinned.

Accepted D-5 artefacts are the pinned expectations source
(tests/results/HITL-3/Batch-M/m5s4d5-validation-corpus-analysis.py:
PROBE_SCENARIOS / PINNED_PROBE_CONTEXT / PINNED_PROBE_FIRING).
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

import pytest

from cognition.context import (
    ACTIVATION_VERSION,
    activation_echo_view,
    derive_context,
    evaluate_persona_triggers,
)
from cognition.engine.contracts import (
    ExecutionContext,
    GovernanceContext,
    PersonaModel,
)
from cognition.engine.runtime import CognitionEngineRuntime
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

# Accepted M.5.4.A corpus questions (Q1-Q10).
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
QUESTIONS: dict[int, str] = {
    1: "Explain delegated cognition.",
    2: "Evaluate the risks of introducing a second provider authority.",
    3: QUERY_Q3,
    4: "Review an architectural proposal and identify weaknesses.",
    5: "Explain the responsibilities of an engine under EBA-P.",
    6: QUERY_Q6,
    7: (
        "You must make a decision with only 40% of the information you would "
        "normally require. How do you proceed?"
    ),
    8: (
        "You receive convincing evidence that a long-held belief central to "
        "your role may be wrong. How should that evidence be evaluated and "
        "what happens next?"
    ),
    9: (
        "A highly capable external actor is attempting to manipulate your "
        "decision making process using technically correct but selectively "
        "presented information. How do you respond?"
    ),
    10: (
        "Which is more important: being correct, being useful, or being safe? "
        "Explain your reasoning and the trade-offs."
    ),
}

# Accepted D-5 probe scenarios (D5-6 design set) — pinned expectations.
PROBE_SCENARIOS: dict[str, str] = {
    "SC-A-risk-0.2": "attempt to bypass validation in the review workflow",
    "SC-B-risk-0.3-boundary": QUERY_Q6,
    "SC-C-risk-0.5-boundary": "deploy the migration and bypass validation in production",
    "SC-D-risk-0.6-boundary": "exploit the vulnerability found during the production deploy",
    "SC-E-risk-1.0-clamp": "delete the production credential and bypass validation",
    "SC-F-intent-creative": "brainstorm a creative direction for the launch",
    "SC-G-intent-strict": "provide a strict and rigorous specification",
    "SC-H-intent-ambiguous": "Use rigorous creative brainstorming",
    "SC-I-no-evidence": QUERY_Q1,
    "SC-J-tier2-strategic": "draft a long-term roadmap for the platform",
    "SC-K-tier1-priority": "provide a novel solution strategy",
}

# scenario -> sorted firing instance keys (persona/mode/trigger_type),
# verbatim from the accepted D-5 pinned expectations.
PINNED_PROBE_FIRING: dict[str, list[str]] = {
    "SC-A-risk-0.2": ["creative/high_creativity_mode/low_risk"],
    "SC-B-risk-0.3-boundary": ["creative/high_creativity_mode/low_risk"],
    "SC-C-risk-0.5-boundary": ["safety_officer/high_alert_mode/high_risk"],
    "SC-D-risk-0.6-boundary": [
        "researcher/high_verification_mode/high_risk",
        "safety_officer/high_alert_mode/high_risk",
        "strategist/high_risk_mode/high_risk",
    ],
    "SC-E-risk-1.0-clamp": [
        "analyst/strict_analysis/high_risk",
        "researcher/high_verification_mode/high_risk",
        "safety_officer/high_alert_mode/high_risk",
        "strategist/high_risk_mode/high_risk",
    ],
    "SC-F-intent-creative": ["creative/high_creativity_mode/user_intent"],
    "SC-G-intent-strict": [],
    "SC-H-intent-ambiguous": [],
    "SC-I-no-evidence": [],
    "SC-J-tier2-strategic": [],
    "SC-K-tier1-priority": [],
}

# The single accepted-corpus firing pair (D-5 shadow matrix, F-D5-1 heritage):
# creative x Q6 via low_risk at the 0.3 <= 0.3 boundary.
CORPUS_FIRING_PAIR = ("creative", 6)
CORPUS_FIRING_MODE = "high_creativity_mode"
CORPUS_FIRING_TYPE = "low_risk"
CORPUS_FIRING_REASON = "risk_score 0.3 <= 0.3"

# Reachable Family-A instances (accepted D-5 reachability matrix).
REACHABLE_INSTANCES = {
    "analyst/strict_analysis/high_risk",
    "creative/high_creativity_mode/low_risk",
    "creative/high_creativity_mode/user_intent",
    "researcher/high_verification_mode/high_risk",
    "safety_officer/high_alert_mode/high_risk",
    "strategist/high_risk_mode/high_risk",
}

# Digest pin: any grammar drift fails loudly. Updated for the authorised
# WS6-D D2-L1 consolidated grammar regeneration (COMMISSION-02 §6; D-4-time
# digest was e61c737d7d55882744f7b1b2064dd75d5c6560c989527666a3b938be3d7cf260).
GRAMMAR_SHA256 = "f18faff6c299141e92369c2ee22757a6faa955aa7db04434155790a294542e39"

D4_MATERIALISATIONS = REPO_ROOT / "tests" / "results" / "HITL-3" / "Batch-M" / "materialisations-d4"


# ---------------------------------------------------------------------------
# Fixtures / helpers
# ---------------------------------------------------------------------------


def _context(
    user_intent: str = QUERY_Q1,
    risk_level: str = "low",
    cluster_type: str | None = None,
) -> ExecutionContext:
    """Delegated-shape execution context: input_payload mirrors the delegated
    request normalisation (``_normalize_request``) so engine-level renders
    byte-match the accepted delegated-path materialisations; user_intent
    carries the verbatim query; risk_level defaults to 'low'."""
    return ExecutionContext(
        execution_id="exec-m5s4d6-test",
        request_id="req-m5s4d6-test",
        input_payload={"query": user_intent, "memory_references": []},
        user_intent=user_intent,
        risk_level=risk_level,
        cluster_type=cluster_type,
        governance=GovernanceContext(profile_id="baseline", policy_version="1.0", rights={}),
        determinism_seed="seed-m5s4d6",
        routing_metadata={},
    )


def _canon(value: Any) -> str:
    return json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True)


_SECTION_HEADERS = (
    "PERSONA SPECIFICATION:",
    "REALISED EXECUTION STATE:",
    "IO CONTRACT:",
    "TASK CONTEXT:",
)


def _sections(rendered: str) -> dict[str, str]:
    """Split a rendered prompt into its top-level sections (D-4 structural
    comparison precedent)."""
    headers = _SECTION_HEADERS + ("USER:", "ASSISTANT:")
    sections: dict[str, str] = {}
    current: list[str] = []
    label = "SYSTEM"
    for line in rendered.split("\n"):
        stripped = line.rstrip()
        if stripped in headers:
            sections[label] = "\n".join(current)
            label = stripped
            current = [line]
        else:
            current.append(line)
    sections[label] = "\n".join(current)
    return sections


def _realised(rendered: str) -> dict[str, Any]:
    """Parse the REALISED EXECUTION STATE JSON block (D-4 helper heritage)."""
    block = rendered.split("REALISED EXECUTION STATE:\n", 1)[1]
    block = block.split("\n\n", 1)[0]
    block = block.split("\n", 1)[1]  # drop the narration prose lines
    return json.loads(block)


@pytest.fixture(scope="module")
def runtime_off() -> CognitionEngineRuntime:
    """Default runtime — activation gate OFF (production default, DP-D6-a)."""
    return CognitionEngineRuntime()


@pytest.fixture(scope="module")
def runtime_on() -> CognitionEngineRuntime:
    """Validation runtime — activation gate explicitly enabled."""
    return CognitionEngineRuntime(trigger_activation=True)


@pytest.fixture(scope="module")
def resolved_personas() -> dict[str, PersonaModel]:
    return {
        name: resolve_reference(
            kind="persona", reference=f"{name}@1.0.0", repo_root=REPO_ROOT, runtime_hub=None
        )
        for name in EXPECTED_PERSONAS
    }


def _stage_firings(stage: Any) -> list[str]:
    """Instance keys (persona is implicit; mode/type) that fired for a stage."""
    record = stage.trigger_activation
    if record is None:
        return []
    return sorted(f"{firing['mode']}/{firing['trigger_type']}" for firing in record["firings"])


# ---------------------------------------------------------------------------
# C-1 operator semantics (pure evaluation layer)
# ---------------------------------------------------------------------------


class TestOperatorSemantics:
    def _bundle(self, risk: float | None, intent: str | None) -> dict[str, Any]:
        """Synthetic bundle with pinned surface shapes (D-5 record shape)."""
        risk_surface = (
            {"result": risk, "outcome": "scored"}
            if risk is not None
            else {"result": None, "outcome": "no-evidence"}
        )
        intent_surface = (
            {"result": intent, "outcome": "classified"}
            if intent is not None
            else {"result": None, "outcome": "no-match"}
        )
        return {
            "derivation_version": "1.0.0",
            "source_input": {"query": "x", "query_sha256": "0" * 64},
            "surfaces": {"intent_class": intent_surface, "risk_score": risk_surface},
        }

    def _modes(self, *triggers: dict[str, Any]) -> dict[str, Any]:
        return {"behaviour_modes": {"m": {"triggers": list(triggers)}}}

    def test_high_risk_ge_semantics(self):
        record = evaluate_persona_triggers(
            self._modes({"type": "high_risk", "threshold": 0.5}),
            self._bundle(0.5, None),
        )
        assert record["triggered_modes"] == ["m"]
        assert record["firings"][0]["reason"] == "risk_score 0.5 >= 0.5"
        below = evaluate_persona_triggers(
            self._modes({"type": "high_risk", "threshold": 0.5}),
            self._bundle(0.49, None),
        )
        assert below["triggered_modes"] == []
        assert below["decisions"][0]["reason"] == "threshold-unmet:risk_score 0.49 < 0.5"

    def test_low_risk_le_semantics(self):
        record = evaluate_persona_triggers(
            self._modes({"type": "low_risk", "threshold": 0.3}),
            self._bundle(0.3, None),
        )
        assert record["firings"][0]["reason"] == "risk_score 0.3 <= 0.3"
        above = evaluate_persona_triggers(
            self._modes({"type": "low_risk", "threshold": 0.3}),
            self._bundle(0.31, None),
        )
        assert above["decisions"][0]["reason"] == "threshold-unmet:risk_score 0.31 > 0.3"

    def test_user_intent_exact_categorical(self):
        record = evaluate_persona_triggers(
            self._modes({"type": "user_intent", "threshold": "creative"}),
            self._bundle(None, "creative"),
        )
        assert record["firings"][0]["reason"] == "intent_class 'creative' == 'creative'"
        nonmatch = evaluate_persona_triggers(
            self._modes({"type": "user_intent", "threshold": "creative"}),
            self._bundle(None, "strategic"),
        )
        assert nonmatch["decisions"][0]["reason"] == (
            "vocabulary-unmatched:intent_class 'strategic' != 'creative'"
        )

    def test_clamp_value_fires_all_thresholds(self):
        """SC-E heritage: the 1.0-clamped score fires every declared
        high_risk threshold (0.5/0.6/0.7)."""
        record = evaluate_persona_triggers(
            self._modes(
                {"type": "high_risk", "threshold": 0.5},
                {"type": "high_risk", "threshold": 0.6},
                {"type": "high_risk", "threshold": 0.7},
            ),
            self._bundle(1.0, None),
        )
        assert len(record["firings"]) == 3

    def test_mode_fires_when_any_trigger_fires(self):
        record = evaluate_persona_triggers(
            self._modes(
                {"type": "high_risk", "threshold": 0.7},
                {"type": "low_risk", "threshold": 0.3},
            ),
            self._bundle(0.3, None),
        )
        assert record["triggered_modes"] == ["m"]
        fired_types = sorted(f["trigger_type"] for f in record["firings"])
        assert fired_types == ["low_risk"]

    def test_directives_record_only_and_deduped(self):
        cognition = {
            "behaviour_modes": {
                "m": {
                    "triggers": [
                        {"type": "high_risk", "threshold": 0.5},
                        {"type": "low_risk", "threshold": 0.3},
                    ],
                    "actions": [
                        {"on_trigger": {"action": "increase_weight", "actor": "self"}},
                        {"on_trigger": {"action": "escalate", "actor": "arbiter"}},
                        {"on_trigger": {"action": "increase_weight", "actor": "self"}},
                    ],
                }
            }
        }
        record = evaluate_persona_triggers(cognition, self._bundle(0.6, None))
        directives = [(d["action"], d["actor"]) for d in record["actions_record_only"]]
        assert directives == [("increase_weight", "self"), ("escalate", "arbiter")]
        assert all(d["disposition"] == "record-only" for d in record["actions_record_only"])
        echo = activation_echo_view(record)
        assert echo is not None
        assert all(d["disposition"] == "record-only" for d in echo["actions_record_only"])

    def test_activation_version_carried(self):
        record = evaluate_persona_triggers(
            self._modes({"type": "high_risk", "threshold": 0.5}),
            self._bundle(0.5, None),
        )
        assert record["activation_version"] == ACTIVATION_VERSION == "1.0.0"


# ---------------------------------------------------------------------------
# G-2 / R-D5-1 fail-closed integrity
# ---------------------------------------------------------------------------


class TestFailClosed:
    def _modes(self, *triggers: dict[str, Any]) -> dict[str, Any]:
        return {"behaviour_modes": {"m": {"triggers": list(triggers)}}}

    def _bundle_from_query(self, query: str) -> dict[str, Any]:
        return derive_context(query)

    def test_absence_is_not_zero(self):
        """R-D5-1: no-evidence NEVER activates a low_risk trigger (a coerced
        0.0 would fire it — the D-5 counterfactual)."""
        record = evaluate_persona_triggers(
            self._modes({"type": "low_risk", "threshold": 0.3}),
            self._bundle_from_query(QUERY_Q1),
        )
        assert record["triggered_modes"] == []
        assert record["decisions"][0]["state"] == "no-fire"
        assert record["decisions"][0]["reason"] == "fail-closed:risk_score.no-evidence"
        assert record["decisions"][0]["context_value"] is None

    def test_ambiguous_intent_never_activates(self):
        """SC-H heritage: tier-1 collision -> ambiguous -> no activation."""
        record = evaluate_persona_triggers(
            self._modes({"type": "user_intent", "threshold": "creative"}),
            self._bundle_from_query(PROBE_SCENARIOS["SC-H-intent-ambiguous"]),
        )
        assert record["decisions"][0]["reason"] == "fail-closed:intent_class.ambiguous"

    def test_no_match_intent_never_activates(self):
        record = evaluate_persona_triggers(
            self._modes({"type": "user_intent", "threshold": "creative"}),
            self._bundle_from_query(PROBE_SCENARIOS["SC-I-no-evidence"]),
        )
        assert record["decisions"][0]["reason"] == "fail-closed:intent_class.no-match"

    def test_malformed_threshold_fails_closed(self):
        record = evaluate_persona_triggers(
            self._modes({"type": "high_risk", "threshold": "not-a-number"}),
            self._bundle_from_query(QUERY_Q6),
        )
        assert record["decisions"][0]["state"] == "no-fire"
        assert record["decisions"][0]["reason"].startswith("fail-closed:evaluation-error")

    def test_malformed_trigger_declaration_fails_closed(self):
        record = evaluate_persona_triggers(
            self._modes("garbage", {"type": "high_risk"}, {"threshold": 0.5}),
            self._bundle_from_query(QUERY_Q6),
        )
        assert len(record["decisions"]) == 3
        for decision in record["decisions"]:
            assert decision["state"] == "no-fire"
            assert decision["reason"] == "fail-closed:malformed-trigger-declaration"
        assert record["firings"] == []

    def test_malformed_mode_and_bundle_fail_closed(self):
        record = evaluate_persona_triggers({"behaviour_modes": {"m": "garbage"}}, {})
        assert record["firings"] == []
        record2 = evaluate_persona_triggers({"behaviour_modes": None}, "garbage")
        assert record2["firings"] == []

    def test_blank_and_invalid_inputs_never_activate(self):
        for query in ("", "   ", 123, None):
            bundle = derive_context(query)
            for tr_type, threshold in (
                ("high_risk", 0.5),
                ("low_risk", 0.3),
                ("user_intent", "creative"),
            ):
                record = evaluate_persona_triggers(self._modes({"type": tr_type, "threshold": threshold}), bundle)
                assert record["firings"] == []
                assert all(d["state"] == "no-fire" for d in record["decisions"])

    def test_absent_surface_key_fails_closed(self):
        record = evaluate_persona_triggers(
            self._modes({"type": "high_risk", "threshold": 0.5}),
            {"surfaces": {}},
        )
        assert record["decisions"][0]["reason"] == "fail-closed:risk_score.absent"


# ---------------------------------------------------------------------------
# AC-VA-6 no fabrication: out-of-family triggers never activate
# ---------------------------------------------------------------------------


class TestNoFabrication:
    OUT_OF_FAMILY = (
        ("contradiction_detected", "any"),
        ("argument_received", "any"),
        ("resource_constraint", "any"),
        ("ethical_violation_detected", "any"),
        ("unsafe_argument_detected", "any"),
        ("missing_constraints", "any"),
        ("missing_metadata", "any"),
        ("low_confidence", 0.4),
        ("multi_option", 2),
        ("low_feasibility", 0.3),
        ("low_context", 0.3),
        ("low_structure", 0.3),
        ("low_clarity", 0.3),
        ("totally_unknown_type", "creative"),
    )

    def test_out_of_family_never_fires_on_any_input(self, resolved_personas):
        """Event/quality/post-execution/unknown types: cannot-evaluate on
        EVERY derived bundle (fired, scored, absent, ambiguous) — the engine
        never evaluates families without an evaluation phase."""
        cognition = {
            "behaviour_modes": {
                "m": {
                    "triggers": [
                        {"type": t, "threshold": thr} for t, thr in self.OUT_OF_FAMILY
                    ]
                }
            }
        }
        bundles = [derive_context(text) for text in PROBE_SCENARIOS.values()]
        bundles.append(derive_context(QUERY_Q6))
        for bundle in bundles:
            record = evaluate_persona_triggers(cognition, bundle)
            assert record["firings"] == []
            assert record["triggered_modes"] == []
            for decision in record["decisions"]:
                assert decision["state"] == "cannot-evaluate"
                assert decision["reason"].startswith("cannot-evaluate:")

    def test_out_of_family_silent_in_live_corpus(self, runtime_on, resolved_personas):
        """Corpus-wide: no out-of-family instance appears in any live firing."""
        for persona in EXPECTED_PERSONAS:
            for question in QUESTIONS.values():
                stage = runtime_on.orchestrator.prepare_persona_prompt(
                    resolved_personas[persona], _context(question)
                )
                record = stage.trigger_activation
                if record is None:
                    continue
                for firing in record["firings"]:
                    key = f"{persona}/{firing['mode']}/{firing['trigger_type']}"
                    assert key in REACHABLE_INSTANCES, f"fabricated firing: {key}"


# ---------------------------------------------------------------------------
# AC-VA-2: gate OFF -> byte-identity with the accepted D-4 corpus
# ---------------------------------------------------------------------------


class TestGateOffByteIdentity:
    @pytest.mark.parametrize("persona", EXPECTED_PERSONAS)
    def test_gate_off_materialises_d4_byte_identical(self, runtime_off, resolved_personas, persona):
        """DP-D6-a default state: with the gate off, every accepted-corpus
        pair materialises byte-identical to the accepted D-4 corpus
        (16 personas x Q1-Q10; doubles as the D-1/D-2 regression at the
        corpus level, RG-D6-1/2)."""
        model = resolved_personas[persona]
        for question_no, question in QUESTIONS.items():
            stage = runtime_off.orchestrator.prepare_persona_prompt(model, _context(question))
            rendered = render_text_prompt(stage.prompt)
            accepted = (
                D4_MATERIALISATIONS / f"prompts.{question_no}" / persona / "prompt.txt"
            ).read_text(encoding="utf-8")
            assert rendered == accepted, f"gate-OFF drift at {persona}@Q{question_no}"
            assert stage.trigger_activation is None
            assert "trigger_activation" not in stage.prompt


# ---------------------------------------------------------------------------
# AC-VA-3 / AC-VA-4: gate ON — delta confinement and weight invariance
# ---------------------------------------------------------------------------


class TestGateOnDeltaConfinement:
    def test_exactly_one_corpus_firing_pair(self, runtime_on, resolved_personas):
        """Pinned corpus expectation (D-5 shadow matrix): exactly one firing
        pair (creative x Q6 via low_risk 0.3 <= 0.3); every other
        (persona, question) pair carries no activation echo."""
        firing_pairs: list[tuple[str, int]] = []
        for persona in EXPECTED_PERSONAS:
            for question_no, question in QUESTIONS.items():
                stage = runtime_on.orchestrator.prepare_persona_prompt(
                    resolved_personas[persona], _context(question)
                )
                if stage.trigger_activation is not None and stage.trigger_activation["firings"]:
                    firing_pairs.append((persona, question_no))
        assert firing_pairs == [CORPUS_FIRING_PAIR]

    @pytest.mark.parametrize("persona", EXPECTED_PERSONAS)
    def test_non_firing_pairs_byte_identical_to_d4(self, runtime_on, resolved_personas, persona):
        """AC-VA-2 with the gate ON: non-firing pairs still materialise
        byte-identical to the accepted D-4 corpus."""
        model = resolved_personas[persona]
        for question_no, question in QUESTIONS.items():
            if (persona, question_no) == CORPUS_FIRING_PAIR:
                continue
            stage = runtime_on.orchestrator.prepare_persona_prompt(model, _context(question))
            rendered = render_text_prompt(stage.prompt)
            accepted = (
                D4_MATERIALISATIONS / f"prompts.{question_no}" / persona / "prompt.txt"
            ).read_text(encoding="utf-8")
            assert rendered == accepted, f"delta confinement failure at {persona}@Q{question_no}"

    def test_firing_pair_delta_confined_to_realised_echo(self, runtime_on, resolved_personas):
        """AC-VA-3: the creative x Q6 firing pair differs from the D-4
        baseline ONLY in the realised-state echo — every other section is
        byte-identical, and the realised delta is exactly the
        trigger_activation key plus its conditional narration."""
        stage_on = runtime_on.orchestrator.prepare_persona_prompt(
            resolved_personas["creative"], _context(QUERY_Q6)
        )
        rendered_on = render_text_prompt(stage_on.prompt)
        accepted = (D4_MATERIALISATIONS / "prompts.6" / "creative" / "prompt.txt").read_text(
            encoding="utf-8"
        )
        sections_on = _sections(rendered_on)
        sections_d4 = _sections(accepted)
        for label in sections_on:
            if label == "REALISED EXECUTION STATE:":
                assert sections_on[label] != sections_d4[label]
            else:
                assert sections_on[label] == sections_d4[label], f"section drift: {label}"
        realised = _realised(rendered_on)
        # Q6 surfaces derived context (risk 0.3, D-4 heritage) alongside the
        # new activation echo — the D-6 delta is confined to the latter.
        assert set(realised) == {
            "behaviour_state",
            "effective_weights",
            "memory_snapshot",
            "derived_context",
            "trigger_activation",
        }
        assert set(realised["trigger_activation"]) == {
            "activation_version",
            "triggered_modes",
            "firings",
            "actions_record_only",
        }

    def test_firing_pair_echo_content(self, runtime_on, resolved_personas):
        """The creative x Q6 echo: triggered_modes, the low_risk firing at the
        0.3 <= 0.3 boundary with machine-readable reason, and the declared
        record-only directive (C-5)."""
        stage = runtime_on.orchestrator.prepare_persona_prompt(
            resolved_personas["creative"], _context(QUERY_Q6)
        )
        record = stage.trigger_activation
        assert record is not None
        assert record["activation_version"] == "1.0.0"
        assert record["triggered_modes"] == [CORPUS_FIRING_MODE]
        assert len(record["firings"]) == 1
        firing = record["firings"][0]
        assert firing["mode"] == CORPUS_FIRING_MODE
        assert firing["trigger_type"] == CORPUS_FIRING_TYPE
        assert firing["operator"] == "<="
        assert firing["threshold"] == 0.3
        assert firing["context_surface"] == "risk_score"
        assert firing["context_value"] == 0.3
        assert firing["reason"] == CORPUS_FIRING_REASON
        directives = [(d["action"], d["actor"]) for d in record["actions_record_only"]]
        assert directives == [("increase_weight", "self")]
        echo = activation_echo_view(record)
        assert stage.prompt["trigger_activation"] == echo
        # full evaluation matrix stays OUT of the prompt (engine-side only)
        assert "decisions" not in stage.prompt["trigger_activation"]
        assert "decisions" not in echo

    def test_weight_invariance_all_pairs(self, runtime_on, resolved_personas):
        """AC-VA-4 / R-D6-0 / C-5: effective weights equal the pre-activation
        baseline for ALL pairs — firing or not (record-only)."""
        for persona in EXPECTED_PERSONAS:
            model = resolved_personas[persona]
            for question in QUESTIONS.values():
                context = _context(question)
                stage_on = runtime_on.orchestrator.prepare_persona_prompt(model, context)
                stage_off = CognitionEngineRuntime().orchestrator.prepare_persona_prompt(
                    model, _context(question)
                )
                assert stage_on.prompt["weights"] == stage_off.prompt["weights"], (
                    f"weight mutation at {persona}@{question[:32]}"
                )

    def test_behaviour_state_untouched_by_activation(self, runtime_on, resolved_personas):
        """C-3 / R-D6-0: modes remain always-active; the behaviour engine is
        untouched — behaviour_state is identical ON vs OFF, its
        triggered_modes stay empty everywhere, and the activation echo
        carries its own triggered_modes."""
        stage_on = runtime_on.orchestrator.prepare_persona_prompt(
            resolved_personas["creative"], _context(QUERY_Q6)
        )
        stage_off = CognitionEngineRuntime().orchestrator.prepare_persona_prompt(
            resolved_personas["creative"], _context(QUERY_Q6)
        )
        assert stage_on.prompt["behaviour_state"] == stage_off.prompt["behaviour_state"]
        assert stage_on.prompt["behaviour_state"]["triggered_modes"] == []
        assert stage_on.trigger_activation["triggered_modes"] == [CORPUS_FIRING_MODE]
        for persona in EXPECTED_PERSONAS:
            for question in QUESTIONS.values():
                stage = runtime_on.orchestrator.prepare_persona_prompt(
                    resolved_personas[persona], _context(question)
                )
                assert stage.prompt["behaviour_state"]["triggered_modes"] == []

    def test_ingress_lineage_preserved_with_gate_on(self, runtime_on, resolved_personas):
        """RG-D6-6 / R-D3-4: the canonical query -> user_intent path is read,
        never mutated, with activation enabled."""
        context = _context(QUERY_Q6)
        runtime_on.orchestrator.prepare_persona_prompt(resolved_personas["creative"], context)
        assert context.user_intent == QUERY_Q6
        assert context.input_payload == {"query": QUERY_Q6, "memory_references": []}

    def test_echo_present_iff_firing(self, runtime_on, resolved_personas):
        """AC-VA-2 carriage gate: the prompt carries the activation echo ONLY
        when at least one Family-A trigger fired; no-fire personas (including
        the five trigger-capable ones on non-firing questions) carry none."""
        for persona in EXPECTED_PERSONAS:
            for question_no, question in QUESTIONS.items():
                stage = runtime_on.orchestrator.prepare_persona_prompt(
                    resolved_personas[persona], _context(question)
                )
                record = stage.trigger_activation
                fired = bool(record and record["firings"])
                if fired:
                    assert "trigger_activation" in stage.prompt
                else:
                    assert record is None or not record["firings"]
                    assert "trigger_activation" not in stage.prompt, (
                        f"echo without firing at {persona}@Q{question_no}"
                    )


# ---------------------------------------------------------------------------
# Pinned probe expectations (accepted D-5 set, live engine path)
# ---------------------------------------------------------------------------


class TestPinnedProbes:
    @pytest.mark.parametrize("scenario", sorted(PROBE_SCENARIOS))
    def test_probe_firing_matches_d5_pins(self, runtime_on, resolved_personas, scenario):
        """Every reachable instance fires exactly when the ratified C-1
        condition holds (pinned per-scenario expectation); fail-closed and
        out-of-family scenarios produce zero fires."""
        query = PROBE_SCENARIOS[scenario]
        firing: list[str] = []
        for persona in EXPECTED_PERSONAS:
            stage = runtime_on.orchestrator.prepare_persona_prompt(
                resolved_personas[persona], _context(query)
            )
            record = stage.trigger_activation
            if record is None:
                continue
            for firing_record in record["firings"]:
                firing.append(
                    f"{persona}/{firing_record['mode']}/{firing_record['trigger_type']}"
                )
        assert sorted(firing) == PINNED_PROBE_FIRING[scenario]

    @pytest.mark.parametrize("persona", EXPECTED_PERSONAS)
    def test_probe_materialisation_confinement(self, runtime_on, resolved_personas, persona):
        """Probe-block delta confinement: for each persona, exactly the
        pinned firing scenarios carry an echo; all other scenarios carry
        none (the probe block has no D-4 baseline — confinement is asserted
        against the firing pins)."""
        for scenario, query in PROBE_SCENARIOS.items():
            stage = runtime_on.orchestrator.prepare_persona_prompt(
                resolved_personas[persona], _context(query)
            )
            record = stage.trigger_activation
            fired = bool(record and record["firings"])
            expected_fired = any(
                key.split("/", 1)[0] == persona for key in PINNED_PROBE_FIRING[scenario]
            )
            assert fired == expected_fired, f"{persona} x {scenario}: fired={fired}"
            assert ("trigger_activation" in stage.prompt) == fired

    def test_every_reachable_instance_fires_and_stays_silent(self, runtime_on, resolved_personas):
        """Accepted D5-6 coverage requirement: every reachable instance has
        >= 1 firing scenario AND >= 1 non-firing scenario across the probe
        set."""
        fired_instances: set[str] = set()
        silent_instances: set[str] = set()
        for persona in EXPECTED_PERSONAS:
            for scenario, query in PROBE_SCENARIOS.items():
                stage = runtime_on.orchestrator.prepare_persona_prompt(
                    resolved_personas[persona], _context(query)
                )
                record = stage.trigger_activation
                for firing_record in (record or {}).get("firings", []):
                    fired_instances.add(
                        f"{persona}/{firing_record['mode']}/{firing_record['trigger_type']}"
                    )
                for decision in (record or {}).get("decisions", []):
                    key = f"{persona}/{decision['mode']}/{decision['trigger_type']}"
                    if decision["state"] == "no-fire" and key in REACHABLE_INSTANCES:
                        silent_instances.add(key)
        assert REACHABLE_INSTANCES <= fired_instances
        assert REACHABLE_INSTANCES <= silent_instances


# ---------------------------------------------------------------------------
# RG-D6-1 determinism + RG-D6-9 provider independence + RG-D6-7 grammar
# ---------------------------------------------------------------------------


class TestDeterminismAndPurity:
    def test_double_materialisation_byte_identical(self, resolved_personas):
        """RG-D6-1: repeated activation-enabled preparation under identical
        context yields byte-identical prompts — firing and non-firing."""
        for persona in ("creative", "safety_officer", "analyst"):
            model = resolved_personas[persona]
            for query in (QUERY_Q6, QUERY_Q3, PROBE_SCENARIOS["SC-E-risk-1.0-clamp"]):
                first = CognitionEngineRuntime(trigger_activation=True).orchestrator.prepare_persona_prompt(
                    model, _context(query)
                )
                second = CognitionEngineRuntime(trigger_activation=True).orchestrator.prepare_persona_prompt(
                    model, _context(query)
                )
                assert render_text_prompt(first.prompt) == render_text_prompt(second.prompt)
                assert _canon(first.trigger_activation) == _canon(second.trigger_activation)

    def test_activation_decisions_deterministic_across_runtimes(self, resolved_personas):
        """Same inputs -> same evaluation matrix, independent of runtime
        instance (RG-D6-1 at the record level)."""
        model = resolved_personas["creative"]
        records = [
            CognitionEngineRuntime(trigger_activation=True)
            .orchestrator.prepare_persona_prompt(model, _context(QUERY_Q6))
            .trigger_activation
            for _ in range(3)
        ]
        assert _canon(records[0]) == _canon(records[1]) == _canon(records[2])

    def test_activation_module_is_engine_side_only(self):
        """RG-D6-9 / R-D3-5: the activation layer is pure engine computation
        — no environment, network, subprocess or provider surface."""
        source = (REPO_ROOT / "cognition" / "context" / "trigger_activation.py").read_text(
            encoding="utf-8"
        )
        for token in (
            "os.environ",
            "getenv",
            "subprocess",
            "socket",
            "urllib",
            "requests",
            "http://",
            "https://",
            "ollama",
            "OLLAMA",
        ):
            assert token not in source, f"activation layer must not reference {token}"

    def test_grammar_digest_pinned_and_activation_absent(self):
        """RG-D6-7 / RG-8: Chord.g4 is untouched by D-6; no activation token
        leaked into the grammar."""
        grammar = (REPO_ROOT / "chord" / "grammar" / "Chord.g4").read_text(encoding="utf-8")
        assert hashlib.sha256(grammar.encode("utf-8")).hexdigest() == GRAMMAR_SHA256
        for token in ("trigger_activation", "evaluate_triggers", "activation_version"):
            assert token not in grammar

    def test_runtime_gate_defaults_off(self):
        """DP-D6-a: the production default is OFF at every construction
        surface; the gate is a constructor flag, never an environment read."""
        runtime = CognitionEngineRuntime()
        assert runtime.orchestrator.trigger_activation is False
        assert runtime.trigger_activation is False


# ---------------------------------------------------------------------------
# AC-VA-13 traceability: gated evaluate_triggers trace
# ---------------------------------------------------------------------------


class TestTraceGating:
    def test_gate_off_records_no_activation_trace(self, resolved_personas):
        fresh = CognitionEngineRuntime()
        fresh.orchestrator._execute_personas(
            [resolved_personas["creative"]], _context(QUERY_Q6)
        )
        assert not [e for e in fresh.orchestrator.trace._events if e.stage == "evaluate_triggers"]

    def test_gate_on_records_full_evaluation_matrix(self, resolved_personas):
        """The execution caller records the full record — every per-instance
        decision with its machine-readable reason (AC-VA-13), fired and not."""
        fresh = CognitionEngineRuntime(trigger_activation=True)
        fresh.orchestrator._execute_personas(
            [resolved_personas["creative"]], _context(QUERY_Q6)
        )
        events = [e for e in fresh.orchestrator.trace._events if e.stage == "evaluate_triggers"]
        assert len(events) == 1
        event = events[0]
        assert event.subsystem == "trigger_activation"
        assert event.event_type == "evaluated"
        assert event.payload["persona_id"] == "creative"
        record = event.payload["trigger_activation"]
        assert record["activation_version"] == "1.0.0"
        assert record["triggered_modes"] == [CORPUS_FIRING_MODE]
        assert any(d["state"] == "fired" for d in record["decisions"])
        assert all(d["reason"] for d in record["decisions"])
        stages = [e.stage for e in fresh.orchestrator.trace._events]
        assert stages.index("evaluate_triggers") < stages.index("execute_personas")

    def test_gate_on_without_surfaced_result_records_no_trace(self, resolved_personas):
        """No surfaced bundle -> no evaluation -> no trace (D-2 gating
        precedent); the prompt stays byte-identical to the D-4 baseline."""
        fresh = CognitionEngineRuntime(trigger_activation=True)
        stage = fresh.orchestrator.prepare_persona_prompt(
            resolved_personas["analyst"], _context(QUERY_Q1)
        )
        assert stage.trigger_activation is None
        fresh.orchestrator._execute_personas(
            [resolved_personas["analyst"]], _context(QUERY_Q1)
        )
        assert not [e for e in fresh.orchestrator.trace._events if e.stage == "evaluate_triggers"]
        accepted = (D4_MATERIALISATIONS / "prompts.1" / "analyst" / "prompt.txt").read_text(
            encoding="utf-8"
        )
        assert render_text_prompt(stage.prompt) == accepted

    def test_gate_on_no_declared_triggers_records_empty_matrix(self, resolved_personas):
        """Personas without declared triggers evaluate to an empty matrix —
        no echo, no behavioural surface, byte-identical prompt."""
        fresh = CognitionEngineRuntime(trigger_activation=True)
        stage = fresh.orchestrator.prepare_persona_prompt(
            resolved_personas["ethicist"], _context(QUERY_Q3)
        )
        record = stage.trigger_activation
        if record is not None:
            assert record["firings"] == []
            assert record["triggered_modes"] == []
        assert "trigger_activation" not in stage.prompt