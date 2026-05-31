from __future__ import annotations

import unittest

import pytest

from chord.errors import ChordIRError
from chord.ir.types import (
    ChorusEffectiveIR,
    ClusterEffectiveIR,
    EffectiveAssemblyIR,
    ListIR,
    MapIR,
    NormalizedGraph,
    NumberIR,
    PersonaEffectiveIR,
    StringIR,
)
from chorais.runtime import (
    ChorusErrorPropagationCanonical,
    ChorusErrorPropagationSemantics,
    ChorusErrorPropagationValidationResult,
    build_chorus_canonical,
    build_chorus_error_propagation_canonical,
    build_chorus_error_propagation_semantics,
    build_cluster_canonical,
    build_persona_canonical,
    validate_chorus_error_propagation_semantics,
)


def _assembly(name: str, version: str) -> EffectiveAssemblyIR:
    return EffectiveAssemblyIR(
        name=name,
        version=version,
        description=None,
        metadata={},
        inputs={},
        outputs={},
        uses={},
        nodes={},
        graph=NormalizedGraph(
            nodes=[],
            edges=[],
            event_routes=[],
            error_routes=[],
            adjacency={},
            reverse_adjacency={},
        ),
        memory={},
        hooks={},
        signals={},
    )


def _persona_effective() -> PersonaEffectiveIR:
    return PersonaEffectiveIR(
        name="Analyst",
        version="1.0",
        fields={
            "provider": StringIR("openai"),
            "governance": MapIR(entries={"replay_policy": StringIR("restricted")}),
        },
    )


def _cluster_effective() -> ClusterEffectiveIR:
    return ClusterEffectiveIR(
        name="ReviewCluster",
        version="1.0",
        fields={
            "personas": ListIR(items=[StringIR("Analyst@1.0")]),
            "governance": MapIR(entries={}),
        },
    )


def _retry_map(*, retryable_errors: list[str] | None = None, non_retryable_errors: list[str] | None = None) -> MapIR:
    retryable = retryable_errors if retryable_errors is not None else ["provider_timeout", "network_error"]
    non_retryable = non_retryable_errors if non_retryable_errors is not None else ["safety_violation"]
    return MapIR(
        entries={
            "mode": StringIR("fixed"),
            "max_attempts": NumberIR(3),
            "initial_delay": StringIR("200ms"),
            "max_delay": StringIR("2s"),
            "multiplier": NumberIR(2.0),
            "jitter": StringIR("none"),
            "retryable_errors": ListIR(items=[StringIR(item) for item in retryable]),
            "non_retryable_errors": ListIR(items=[StringIR(item) for item in non_retryable]),
        }
    )


def _termination_map(*, state: str = "success", reason: str = "terminal_stage_reached") -> MapIR:
    return MapIR(
        entries={
            "termination_state": StringIR(state),
            "termination_reason": StringIR(reason),
            "max_transitions": NumberIR(100),
        }
    )


def _chorus_effective(
    *,
    annotations: MapIR | None = None,
    retryable_errors: list[str] | None = None,
    non_retryable_errors: list[str] | None = None,
    termination_state: str = "success",
    termination_reason: str = "terminal_stage_reached",
) -> ChorusEffectiveIR:
    return ChorusEffectiveIR(
        name="MainChorus",
        version="1.0",
        assemblies={"alpha": _assembly("AlphaPipeline", "1.0")},
        routing={
            "edges": ListIR(items=[MapIR(entries={"from": StringIR("ask"), "to": StringIR("review")})]),
        },
        providers={"default": StringIR("openai")},
        memory={
            "scope": StringIR("shared"),
            "ephemeral_scopes": ListIR(items=[StringIR("scratch")]),
            "redaction_rules": ListIR(items=[StringIR("mask_secrets")]),
        },
        safety={"posture": StringIR("strict")},
        execution={
            "temperature": NumberIR(0.1),
            "max_tokens": NumberIR(256),
            "retry": _retry_map(retryable_errors=retryable_errors, non_retryable_errors=non_retryable_errors),
            "termination": _termination_map(state=termination_state, reason=termination_reason),
        },
        metadata={
            "governance": MapIR(
                entries={
                    "profile": StringIR("strict"),
                    "safety_posture": StringIR("strict"),
                    "replay_policy": StringIR("restricted"),
                    "replay_allowed_terminations": ListIR(
                        items=[
                            StringIR("success/terminal_stage_reached"),
                            StringIR("error/provider_error"),
                            StringIR("error/transition_error"),
                            StringIR("user_interrupt/user_cancelled_execution"),
                        ]
                    ),
                    "replay_required_capabilities": ListIR(items=[StringIR("audit")]),
                    "replay_required_authority": ListIR(items=[StringIR("owner")]),
                    "replay_cleanup_behavior": StringIR("strict"),
                    "replay_user_interrupt_behavior": StringIR("preserve"),
                }
            ),
            "schedule": MapIR(entries={}),
            "context": MapIR(
                entries={
                    "topic": StringIR("analysis"),
                    "ephemeral_keys": ListIR(items=[StringIR("draft")]),
                }
            ),
            "expansions": MapIR(entries={}),
            "annotations": annotations if annotations is not None else MapIR(entries={}),
            "meta": MapIR(entries={"owner": StringIR("ops")}),
        },
        uses=[],
    )


def _registries() -> dict[str, dict]:
    return {
        "persona": {"ask": {}},
        "cluster": {"review": {}},
        "provider": {"openai": {}},
        "governance": {
            "strict": {},
            "default": {"required_authority": ["provider:invoke"]},
        },
        "retry": {
            "default": {
                "mode": "fixed",
                "max_attempts": 3,
                "initial_delay": "200ms",
                "max_delay": "2s",
                "multiplier": 2.0,
                "jitter": "none",
                "retryable_errors": ["provider_timeout", "network_error"],
                "non_retryable_errors": ["governance_violation", "safety_violation"],
            }
        },
        "replay": {
            "default": {
                "replay_policy": "restricted",
                "replay_allowed_terminations": [
                    "success/terminal_stage_reached",
                    "error/provider_error",
                    "error/transition_error",
                    "user_interrupt/user_cancelled_execution",
                ],
                "replay_required_capabilities": ["audit"],
                "replay_required_authority": ["owner"],
                "replay_cleanup_behavior": "strict",
                "replay_user_interrupt_behavior": "preserve",
            },
            "allow_cleanup_skip": False,
            "allow_user_interrupt_ignore": False,
            "forbid_retry_exhausted": False,
        },
        "termination": {
            "default": {
                "max_transitions": 150,
                "logical_timeout": "180s",
                "cpu_budget": "120s",
                "memory_quota": 1024,
                "provider_timeout": "30s",
                "session_close_as_interrupt": True,
            }
        },
    }


def _build_canonical(chorus: ChorusEffectiveIR):
    persona_canonical = build_persona_canonical(
        _persona_effective(),
        registries={"provider": {"openai": {}}},
    )
    cluster_canonical = build_cluster_canonical(
        _cluster_effective(),
        registries={"persona": {"Analyst@1.0": {}}},
    )
    return build_chorus_canonical(
        chorus,
        persona_members=["ask"],
        cluster_members=["review"],
        registries={
            "persona": {"ask": persona_canonical},
            "cluster": {"review": cluster_canonical},
            "governance": {"strict": {}},
            "provider": {"openai": {}},
        },
    )


def _error_annotation(*, error_class: str | None = None, error_code: str | None = None, extra_transition_entries: list[MapIR] | None = None) -> MapIR:
    entries: dict[str, object] = {}
    if error_class is not None or error_code is not None:
        payload: dict[str, object] = {}
        if error_class is not None:
            payload["error_class"] = StringIR(error_class)
        if error_code is not None:
            payload["error_code"] = StringIR(error_code)
        entries["@error_propagation"] = MapIR(entries=payload)

    if extra_transition_entries:
        entries["@transition"] = ListIR(items=extra_transition_entries)

    return MapIR(entries=entries)


@pytest.mark.slow
class TestX55C22DeterminismAndTypes(unittest.TestCase):
    def test_error_propagation_canonical_is_deterministic(self) -> None:
        canonical = _build_canonical(_chorus_effective())

        first = build_chorus_error_propagation_canonical(canonical, registries=_registries())
        second = build_chorus_error_propagation_canonical(canonical, registries=_registries())

        self.assertEqual(first.error_propagation_hash, second.error_propagation_hash)
        self.assertEqual(first.to_dict(), second.to_dict())

    def test_result_types_are_correct(self) -> None:
        canonical = _build_canonical(_chorus_effective())

        validation = validate_chorus_error_propagation_semantics(canonical, registries=_registries())
        canonical_result = build_chorus_error_propagation_canonical(canonical, registries=_registries())
        semantics_result = build_chorus_error_propagation_semantics(canonical, registries=_registries())

        self.assertIsInstance(validation, ChorusErrorPropagationValidationResult)
        self.assertIsInstance(canonical_result, ChorusErrorPropagationCanonical)
        self.assertIsInstance(semantics_result, ChorusErrorPropagationSemantics)


@pytest.mark.slow
class TestX55C22ClassificationCatalog(unittest.TestCase):
    def test_catalog_contains_all_required_error_classes(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        result = build_chorus_error_propagation_canonical(canonical, registries=_registries())

        expected = {
            "scena_error",
            "provider_error",
            "retry_error",
            "governance_violation",
            "safety_violation",
            "memory_context_error",
            "transition_error",
            "system_error",
        }
        self.assertEqual(set(result.classification_catalog.keys()), expected)
        self.assertIn("provider_timeout", result.classification_catalog["provider_error"])
        self.assertIn("retry_exhausted", result.classification_catalog["retry_error"])
        self.assertIn("capability_missing", result.classification_catalog["governance_violation"])
        self.assertIn("safety_posture_violation", result.classification_catalog["safety_violation"])

    def test_unknown_error_class_is_rejected(self) -> None:
        annotations = _error_annotation(error_class="not_a_class", error_code="provider_timeout")
        canonical = _build_canonical(_chorus_effective(annotations=annotations))

        validation = validate_chorus_error_propagation_semantics(canonical, registries=_registries())
        self.assertFalse(validation.is_valid)
        self.assertTrue(any("error_class must be one of" in err for err in validation.errors))


@pytest.mark.slow
class TestX55C22RetryIntegration(unittest.TestCase):
    def test_retryable_error_schedules_retry(self) -> None:
        annotations = _error_annotation(error_code="provider_timeout")
        canonical = _build_canonical(_chorus_effective(annotations=annotations))

        result = build_chorus_error_propagation_canonical(canonical, registries=_registries())

        self.assertTrue(result.retry_integration["retryable_error"])
        self.assertTrue(result.retry_integration["retry_allowed"])
        self.assertEqual(result.retry_integration["retry_action"], "retry")
        self.assertEqual(result.termination_integration["propagation_outcome"], "retry_scheduled")

    def test_non_retryable_error_skips_retry(self) -> None:
        annotations = _error_annotation(error_code="safety_violation")
        canonical = _build_canonical(_chorus_effective(annotations=annotations))

        result = build_chorus_error_propagation_canonical(canonical, registries=_registries())

        self.assertFalse(result.retry_integration["retry_allowed"])
        self.assertEqual(result.retry_integration["retry_action"], "no_retry")

    def test_retry_exhausted_escalates_deterministically(self) -> None:
        annotations = _error_annotation(error_code="retry_exhausted")
        canonical = _build_canonical(_chorus_effective(annotations=annotations))

        result = build_chorus_error_propagation_canonical(canonical, registries=_registries())

        self.assertEqual(result.termination_integration["termination_reason"], "retry_exhausted")


@pytest.mark.slow
class TestX55C22TransitionIntegration(unittest.TestCase):
    def test_on_error_transition_path_is_used_when_single(self) -> None:
        on_error_transition = MapIR(
            entries={
                "from": StringIR("ask"),
                "target": StringIR("review"),
                "type": StringIR("on_error"),
            }
        )
        annotations = _error_annotation(
            error_code="provider_invalid_response",
            extra_transition_entries=[on_error_transition],
        )
        canonical = _build_canonical(_chorus_effective(annotations=annotations))

        result = build_chorus_error_propagation_canonical(canonical, registries=_registries())

        self.assertTrue(result.transition_integration["on_error_evaluated"])
        self.assertEqual(result.transition_integration["on_error_outcome"], "single_match")
        self.assertEqual(result.termination_integration["propagation_outcome"], "on_error_transition")

    def test_multiple_on_error_matches_escalate_transition_error(self) -> None:
        first = MapIR(
            entries={
                "from": StringIR("ask"),
                "target": StringIR("review"),
                "type": StringIR("on_error"),
            }
        )
        second = MapIR(
            entries={
                "from": StringIR("ask"),
                "target": StringIR("review"),
                "type": StringIR("on_error"),
            }
        )
        annotations = _error_annotation(
            error_code="provider_invalid_response",
            extra_transition_entries=[first, second],
        )
        canonical = _build_canonical(_chorus_effective(annotations=annotations))

        result = build_chorus_error_propagation_canonical(canonical, registries=_registries())

        self.assertEqual(result.transition_integration["on_error_outcome"], "multiple_match")
        self.assertEqual(result.termination_integration["termination_reason"], "transition_error")


@pytest.mark.slow
class TestX55C22PrecedenceAndEscalation(unittest.TestCase):
    def test_governance_violation_bypasses_retry_and_transitions(self) -> None:
        annotations = _error_annotation(error_class="governance_violation", error_code="capability_missing")
        canonical = _build_canonical(_chorus_effective(annotations=annotations))

        result = build_chorus_error_propagation_canonical(canonical, registries=_registries())

        self.assertFalse(result.retry_integration["retry_allowed"])
        self.assertFalse(result.transition_integration["on_error_evaluated"])
        self.assertEqual(result.termination_integration["termination_state"], "governance_violation")

    def test_safety_violation_bypasses_retry_and_transitions(self) -> None:
        annotations = _error_annotation(error_class="safety_violation", error_code="safety_posture_violation")
        canonical = _build_canonical(_chorus_effective(annotations=annotations))

        result = build_chorus_error_propagation_canonical(canonical, registries=_registries())

        self.assertFalse(result.retry_integration["retry_allowed"])
        self.assertFalse(result.transition_integration["on_error_evaluated"])
        self.assertEqual(result.termination_integration["termination_reason"], "safety_violation")

    def test_memory_context_error_escalates_directly(self) -> None:
        annotations = _error_annotation(error_class="memory_context_error", error_code="context_merge_error")
        canonical = _build_canonical(_chorus_effective(annotations=annotations))

        result = build_chorus_error_propagation_canonical(canonical, registries=_registries())

        self.assertFalse(result.retry_integration["retry_allowed"])
        self.assertEqual(result.termination_integration["termination_state"], "error")
        self.assertIn(result.termination_integration["termination_reason"], {"context_error", "memory_error"})


@pytest.mark.slow
class TestX55C22ReplayAndTraceIntegration(unittest.TestCase):
    def test_replay_constraints_are_enforced(self) -> None:
        annotations = _error_annotation(error_code="provider_invalid_response")
        canonical = _build_canonical(_chorus_effective(annotations=annotations))

        result = build_chorus_error_propagation_canonical(canonical, registries=_registries())

        self.assertTrue(result.replay_integration["reconstructs_error_classification"])
        self.assertTrue(result.replay_integration["reconstructs_propagation_path"])
        self.assertTrue(result.replay_integration["no_provider_reinvocation"])
        self.assertTrue(result.replay_integration["no_user_logic_rerun"])

    def test_trace_surface_records_propagation_details(self) -> None:
        annotations = _error_annotation(error_code="provider_timeout")
        canonical = _build_canonical(_chorus_effective(annotations=annotations))

        result = build_chorus_error_propagation_canonical(canonical, registries=_registries())
        surface = result.trace_error_surface

        self.assertIn("error_classification", surface)
        self.assertIn("error_propagation_path", surface)
        self.assertIn("retry_attempts", surface)
        self.assertIn("transition_decisions", surface)
        self.assertIn("termination", surface)


@pytest.mark.slow
class TestX55C22BuilderFailures(unittest.TestCase):
    def test_builder_raises_for_invalid_configuration(self) -> None:
        annotations = _error_annotation(error_code="this_is_unknown")
        canonical = _build_canonical(_chorus_effective(annotations=annotations))

        with self.assertRaises(ChordIRError):
            build_chorus_error_propagation_canonical(canonical, registries=_registries())
