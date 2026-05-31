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
    ChorusTerminationCanonical,
    ChorusTerminationSemantics,
    ChorusTerminationValidationResult,
    build_chorus_canonical,
    build_chorus_termination_canonical,
    build_chorus_termination_semantics,
    build_cluster_canonical,
    build_persona_canonical,
    validate_chorus_termination_semantics,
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


def _retry_map() -> MapIR:
    return MapIR(
        entries={
            "mode": StringIR("fixed"),
            "max_attempts": NumberIR(3),
            "initial_delay": StringIR("200ms"),
            "max_delay": StringIR("2s"),
            "multiplier": NumberIR(2.0),
            "jitter": StringIR("none"),
            "retryable_errors": ListIR(items=[StringIR("provider_timeout"), StringIR("network_error")]),
            "non_retryable_errors": ListIR(items=[StringIR("safety_violation")]),
        }
    )


def _termination_map(
    *,
    state: str | None = None,
    reason: str | None = None,
    max_transitions: int | None = None,
) -> MapIR:
    entries: dict[str, object] = {}
    if state is not None:
        entries["termination_state"] = StringIR(state)
    if reason is not None:
        entries["termination_reason"] = StringIR(reason)
    if max_transitions is not None:
        entries["max_transitions"] = NumberIR(max_transitions)
    return MapIR(entries=entries)


def _chorus_effective(
    *,
    governance: MapIR | None = None,
    annotations: MapIR | None = None,
    execution_termination: MapIR | None = None,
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
            "retry": _retry_map(),
            "termination": execution_termination if execution_termination is not None else _termination_map(max_transitions=75),
        },
        metadata={
            "governance": governance
            if governance is not None
            else MapIR(
                entries={
                    "profile": StringIR("strict"),
                    "safety_posture": StringIR("strict"),
                    "replay_policy": StringIR("restricted"),
                    "replay_allowed_terminations": ListIR(
                        items=[
                            StringIR("success/terminal_stage_reached"),
                            StringIR("error/provider_error"),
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
            "default": {
                "required_authority": ["provider:invoke"],
            },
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


@pytest.mark.slow
class TestX55C21TerminationDeterminism(unittest.TestCase):
    def test_termination_canonical_is_deterministic(self) -> None:
        canonical = _build_canonical(_chorus_effective())

        first = build_chorus_termination_canonical(canonical, registries=_registries())
        second = build_chorus_termination_canonical(canonical, registries=_registries())

        self.assertEqual(first.termination_hash, second.termination_hash)
        self.assertEqual(first.to_dict(), second.to_dict())

    def test_termination_semantics_is_deterministic(self) -> None:
        canonical = _build_canonical(_chorus_effective())

        first = build_chorus_termination_semantics(canonical, registries=_registries())
        second = build_chorus_termination_semantics(canonical, registries=_registries())

        self.assertEqual(first.semantics_hash, second.semantics_hash)
        self.assertEqual(first.to_dict(), second.to_dict())


@pytest.mark.slow
class TestX55C21TerminationClassification(unittest.TestCase):
    def test_catalog_contains_all_required_states_and_reasons(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        termination = build_chorus_termination_canonical(canonical, registries=_registries())

        expected_states = {
            "success",
            "error",
            "governance_violation",
            "resource_exhaustion",
            "user_interrupt",
            "system_shutdown",
        }
        self.assertEqual(set(termination.termination_catalog.keys()), expected_states)
        self.assertIn("terminal_stage_reached", termination.termination_catalog["success"])
        self.assertIn("retry_exhausted", termination.termination_catalog["error"])
        self.assertIn("transition_error", termination.termination_catalog["error"])
        self.assertIn("provider_timeout", termination.termination_catalog["resource_exhaustion"])
        self.assertIn("user_cancelled_execution", termination.termination_catalog["user_interrupt"])

    def test_state_reason_mismatch_is_rejected(self) -> None:
        annotations = MapIR(
            entries={
                "@termination": MapIR(
                    entries={
                        "termination_state": StringIR("success"),
                        "termination_reason": StringIR("provider_error"),
                    }
                )
            }
        )
        canonical = _build_canonical(_chorus_effective(annotations=annotations))

        validation = validate_chorus_termination_semantics(canonical, registries=_registries())
        self.assertFalse(validation.is_valid)
        self.assertTrue(any("not valid for termination_state" in err for err in validation.errors))


@pytest.mark.slow
class TestX55C21InterruptAndCleanup(unittest.TestCase):
    def test_user_interrupt_path_and_replay_behavior(self) -> None:
        annotations = MapIR(
            entries={
                "@termination": MapIR(
                    entries={
                        "termination_state": StringIR("user_interrupt"),
                        "termination_reason": StringIR("user_cancelled_execution"),
                    }
                )
            }
        )
        canonical = _build_canonical(_chorus_effective(annotations=annotations))

        termination = build_chorus_termination_canonical(canonical, registries=_registries())
        self.assertEqual(termination.trace_termination["termination_state"], "user_interrupt")
        self.assertEqual(termination.trace_termination["termination_reason"], "user_cancelled_execution")
        self.assertEqual(termination.replay_integration["replay_user_interrupt_behavior"], "preserve")

    def test_cleanup_profile_engine_controlled_and_traceable(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        termination = build_chorus_termination_canonical(canonical, registries=_registries())

        cleanup = termination.cleanup_profile
        self.assertTrue(cleanup["engine_controlled"])
        self.assertFalse(cleanup["executes_user_logic"])
        self.assertIn("scratch", cleanup["ephemeral_scopes"])
        self.assertIn("draft", cleanup["ephemeral_context_keys"])
        self.assertIn("mask_secrets", cleanup["redaction_rules"])


@pytest.mark.slow
class TestX55C21LimitsRetryTransitionReplay(unittest.TestCase):
    def test_resource_exhaustion_reason_is_valid(self) -> None:
        annotations = MapIR(
            entries={
                "@termination": MapIR(
                    entries={
                        "termination_state": StringIR("resource_exhaustion"),
                        "termination_reason": StringIR("provider_timeout"),
                    }
                )
            }
        )
        canonical = _build_canonical(_chorus_effective(annotations=annotations))

        validation = validate_chorus_termination_semantics(canonical, registries=_registries())
        self.assertTrue(validation.is_valid)

    def test_retry_and_transition_mappings_are_present(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        termination = build_chorus_termination_canonical(canonical, registries=_registries())

        self.assertEqual(termination.retry_integration["retry_exhaustion_reason"], "retry_exhausted")
        self.assertTrue(termination.retry_integration["backoff_interruptible_at_cancellation_points"])
        self.assertEqual(termination.transition_integration["transition_errors_map_to_reason"], "transition_error")
        self.assertTrue(termination.transition_integration["termination_blocks_on_error_transitions"])

    def test_restricted_replay_blocks_unlisted_termination(self) -> None:
        annotations = MapIR(
            entries={
                "@termination": MapIR(
                    entries={
                        "termination_state": StringIR("resource_exhaustion"),
                        "termination_reason": StringIR("provider_timeout"),
                    }
                )
            }
        )
        canonical = _build_canonical(_chorus_effective(annotations=annotations))

        termination = build_chorus_termination_canonical(canonical, registries=_registries())
        self.assertEqual(termination.replay_integration["replay_policy"], "restricted")
        self.assertFalse(termination.replay_integration["replay_termination_permitted"])


@pytest.mark.slow
class TestX55C21TerminationTypes(unittest.TestCase):
    def test_validate_returns_expected_type(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        result = validate_chorus_termination_semantics(canonical, registries=_registries())

        self.assertIsInstance(result, ChorusTerminationValidationResult)
        self.assertTrue(result.is_valid)

    def test_builders_return_expected_types(self) -> None:
        canonical = _build_canonical(_chorus_effective())

        canonical_result = build_chorus_termination_canonical(canonical, registries=_registries())
        semantics_result = build_chorus_termination_semantics(canonical, registries=_registries())

        self.assertIsInstance(canonical_result, ChorusTerminationCanonical)
        self.assertIsInstance(semantics_result, ChorusTerminationSemantics)

    def test_invalid_termination_raises(self) -> None:
        annotations = MapIR(
            entries={
                "@termination": MapIR(
                    entries={
                        "termination_state": StringIR("success"),
                        "termination_reason": StringIR("transition_error"),
                    }
                )
            }
        )
        canonical = _build_canonical(_chorus_effective(annotations=annotations))

        with self.assertRaises(ChordIRError):
            build_chorus_termination_canonical(canonical, registries=_registries())
