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
    ChorusRetryCanonical,
    ChorusRetrySemantics,
    ChorusRetryValidationResult,
    build_chorus_canonical,
    build_chorus_retry_canonical,
    build_chorus_retry_semantics,
    build_cluster_canonical,
    build_persona_canonical,
    validate_chorus_retry_semantics,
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


def _persona_effective(name: str) -> PersonaEffectiveIR:
    return PersonaEffectiveIR(
        name=name,
        version="1.0",
        fields={
            "provider": StringIR("openai"),
            "context": MapIR(entries={"persona_tag": StringIR("analyst")}),
        },
    )


def _cluster_effective() -> ClusterEffectiveIR:
    return ClusterEffectiveIR(
        name="ReviewCluster",
        version="1.0",
        fields={
            "personas": ListIR(items=[StringIR("Analyst@1.0")]),
            "context": MapIR(entries={"cluster_tag": StringIR("review")}),
        },
    )


def _retry_map(
    *,
    mode: str = "fixed",
    max_attempts: int = 3,
    initial_delay: str = "500ms",
    max_delay: str = "30s",
    multiplier: float = 2.0,
    jitter: str = "none",
    retryable_errors: tuple[str, ...] = ("provider_timeout", "network_error"),
    non_retryable_errors: tuple[str, ...] = ("safety_violation",),
    per_provider_overrides: MapIR | None = None,
) -> MapIR:
    return MapIR(
        entries={
            "mode": StringIR(mode),
            "max_attempts": NumberIR(max_attempts),
            "initial_delay": StringIR(initial_delay),
            "max_delay": StringIR(max_delay),
            "multiplier": NumberIR(multiplier),
            "jitter": StringIR(jitter),
            "retryable_errors": ListIR(items=[StringIR(item) for item in retryable_errors]),
            "non_retryable_errors": ListIR(items=[StringIR(item) for item in non_retryable_errors]),
            "per_provider_overrides": per_provider_overrides
            if per_provider_overrides is not None
            else MapIR(entries={}),
        }
    )


def _chorus_effective(
    *,
    retry: MapIR | None = None,
    metadata_annotations: MapIR | None = None,
    metadata_governance: MapIR | None = None,
) -> ChorusEffectiveIR:
    return ChorusEffectiveIR(
        name="MainChorus",
        version="1.0",
        assemblies={"alpha": _assembly("AlphaPipeline", "1.0")},
        routing={
            "edges": ListIR(
                items=[MapIR(entries={"from": StringIR("ask"), "to": StringIR("review")})]
            ),
        },
        providers={"default": StringIR("openai")},
        memory={"scope": StringIR("shared")},
        safety={"posture": StringIR("strict")},
        execution={
            "temperature": NumberIR(0.1),
            "max_tokens": NumberIR(256),
            "authority": MapIR(
                entries={
                    "granted": ListIR(items=[StringIR("provider:invoke"), StringIR("retry:aggressive")])
                }
            ),
            "retry": retry if retry is not None else _retry_map(),
        },
        metadata={
            "governance": metadata_governance
            if metadata_governance is not None
            else MapIR(
                entries={
                    "safety_posture": StringIR("strict"),
                    "required_authority": ListIR(items=[StringIR("provider:invoke")]),
                }
            ),
            "schedule": MapIR(entries={}),
            "context": MapIR(entries={"topic": StringIR("analysis")}),
            "expansions": MapIR(entries={}),
            "annotations": metadata_annotations if metadata_annotations is not None else MapIR(entries={}),
            "meta": MapIR(entries={"owner": StringIR("ops")}),
        },
        uses=[],
    )


def _retry_registries() -> dict[str, dict]:
    return {
        "retry": {
            "default": {
                "mode": "fixed",
                "max_attempts": 3,
                "initial_delay": "500ms",
                "max_delay": "30s",
                "multiplier": 2.0,
                "jitter": "none",
                "retryable_errors": ["provider_timeout", "network_error", "rate_limited"],
                "non_retryable_errors": ["governance_violation", "safety_violation"],
            },
            "max_attempts_global": 5,
            "max_total_delay": "120s",
            "allowed_modes": ["fixed", "incremental", "exponential", "exponential_jitter", "none"],
            "forbidden_providers": ["dangerous_provider"],
            "global_non_retryable_errors": ["governance_violation"],
        },
        "provider": {
            "openai": {"id": "openai", "version": "1"},
        },
        "governance": {
            "chorus-default": {},
            "default": {
                "required_authority": ["provider:invoke"],
            }
        },
    }


def _build_canonical(chorus: ChorusEffectiveIR):
    persona_canonical = build_persona_canonical(
        _persona_effective("Analyst"),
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
class TestX55C202RetryDeterminism(unittest.TestCase):
    def test_retry_canonical_is_deterministic(self) -> None:
        canonical = _build_canonical(_chorus_effective())

        first = build_chorus_retry_canonical(canonical, registries=_retry_registries())
        second = build_chorus_retry_canonical(canonical, registries=_retry_registries())

        self.assertEqual(first.retry_hash, second.retry_hash)
        self.assertEqual(first.to_dict(), second.to_dict())

    def test_retry_semantics_is_deterministic(self) -> None:
        canonical = _build_canonical(_chorus_effective())

        first = build_chorus_retry_semantics(canonical, registries=_retry_registries())
        second = build_chorus_retry_semantics(canonical, registries=_retry_registries())

        self.assertEqual(first.semantics_hash, second.semantics_hash)
        self.assertEqual(first.to_dict(), second.to_dict())


@pytest.mark.slow
class TestX55C202RetryBackoffModes(unittest.TestCase):
    def test_fixed_backoff_sequence(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                retry=_retry_map(mode="fixed", max_attempts=4, initial_delay="500ms", max_delay="30s")
            )
        )
        retry = build_chorus_retry_canonical(canonical, registries=_retry_registries())
        delays = [int(item["delay_before_attempt_ms"]) for item in retry.backoff_schedule]
        self.assertEqual(delays, [0, 500, 500, 500])

    def test_incremental_backoff_sequence(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                retry=_retry_map(mode="incremental", max_attempts=4, initial_delay="200ms", max_delay="10s")
            )
        )
        retry = build_chorus_retry_canonical(canonical, registries=_retry_registries())
        delays = [int(item["delay_before_attempt_ms"]) for item in retry.backoff_schedule]
        self.assertEqual(delays, [0, 200, 400, 600])

    def test_exponential_backoff_sequence(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                retry=_retry_map(
                    mode="exponential",
                    max_attempts=5,
                    initial_delay="100ms",
                    max_delay="300ms",
                    multiplier=2.0,
                )
            )
        )
        retry = build_chorus_retry_canonical(canonical, registries=_retry_registries())
        delays = [int(item["delay_before_attempt_ms"]) for item in retry.backoff_schedule]
        self.assertEqual(delays, [0, 100, 200, 300, 300])

    def test_exponential_jitter_backoff_is_deterministic(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                retry=_retry_map(
                    mode="exponential_jitter",
                    max_attempts=4,
                    initial_delay="100ms",
                    max_delay="1000ms",
                    multiplier=2.0,
                    jitter="bounded",
                )
            )
        )
        first = build_chorus_retry_canonical(canonical, registries=_retry_registries())
        second = build_chorus_retry_canonical(canonical, registries=_retry_registries())

        self.assertEqual(first.backoff_schedule, second.backoff_schedule)
        self.assertEqual(first.retry_hash, second.retry_hash)


@pytest.mark.slow
class TestX55C202RetryClassification(unittest.TestCase):
    def test_non_retryable_errors_override_retryable_errors(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                retry=_retry_map(
                    retryable_errors=("provider_timeout", "governance_violation"),
                    non_retryable_errors=("safety_violation",),
                )
            )
        )
        retry = build_chorus_retry_canonical(canonical, registries=_retry_registries())
        retryable = set(retry.error_classification.get("retryable", ()))
        non_retryable = set(retry.error_classification.get("non_retryable", ()))

        self.assertNotIn("governance_violation", retryable)
        self.assertIn("governance_violation", non_retryable)

    def test_retryable_and_non_retryable_surfaces_are_recorded(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        retry = build_chorus_retry_canonical(canonical, registries=_retry_registries())

        self.assertIn("retryable", retry.error_classification)
        self.assertIn("non_retryable", retry.error_classification)


@pytest.mark.slow
class TestX55C202RetryGovernance(unittest.TestCase):
    def test_registry_max_attempts_global_is_enforced(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(retry=_retry_map(max_attempts=7))
        )
        validation = validate_chorus_retry_semantics(canonical, registries=_retry_registries())

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("retry_max_attempts_global" in err for err in validation.errors))

    def test_registry_allowed_modes_is_enforced(self) -> None:
        registries = _retry_registries()
        registries["retry"]["allowed_modes"] = ["fixed", "none"]

        canonical = _build_canonical(
            _chorus_effective(retry=_retry_map(mode="incremental"))
        )
        validation = validate_chorus_retry_semantics(canonical, registries=registries)

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("not allowed by registry governance" in err for err in validation.errors))

    def test_annotations_cannot_widen_beyond_registry_constraints(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                retry=_retry_map(max_attempts=3),
                metadata_annotations=MapIR(
                    entries={
                        "@retry": MapIR(
                            entries={
                                "max_attempts": NumberIR(9),
                            }
                        )
                    }
                ),
            )
        )
        validation = validate_chorus_retry_semantics(canonical, registries=_retry_registries())

        self.assertFalse(validation.is_valid)
        self.assertTrue(
            any(
                ("must not widen" in err) or ("retry_max_attempts_global" in err)
                for err in validation.errors
            )
        )

    def test_forbidden_provider_override_is_rejected(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                retry=_retry_map(
                    per_provider_overrides=MapIR(
                        entries={
                            "dangerous_provider": MapIR(
                                entries={
                                    "mode": StringIR("fixed"),
                                    "max_attempts": NumberIR(2),
                                    "initial_delay": StringIR("100ms"),
                                    "max_delay": StringIR("500ms"),
                                    "multiplier": NumberIR(2.0),
                                    "jitter": StringIR("none"),
                                }
                            )
                        }
                    )
                )
            )
        )
        validation = validate_chorus_retry_semantics(canonical, registries=_retry_registries())

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("registry-forbidden providers" in err for err in validation.errors))

    def test_aggressive_policy_requires_authority(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                metadata_governance=MapIR(
                    entries={
                        "safety_posture": StringIR("strict"),
                        "retry_policy": StringIR("aggressive"),
                        "required_authority": ListIR(items=[StringIR("provider:invoke")]),
                        "authority": ListIR(items=[StringIR("provider:invoke")]),
                    }
                )
            )
        )
        validation = validate_chorus_retry_semantics(canonical, registries=_retry_registries())

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("retry:aggressive" in err for err in validation.errors))


@pytest.mark.slow
class TestX55C202RetryIntegrations(unittest.TestCase):
    def test_retry_semantics_integrates_provider_termination_replay(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        retry = build_chorus_retry_canonical(canonical, registries=_retry_registries())

        self.assertTrue(bool(retry.governance_enforcement.get("registry_hard_limits_enforced", False)))
        self.assertEqual(len(retry.trace_retry), len(retry.replay_retry))

    def test_trace_entries_record_attempt_index_delay_and_decision(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        retry = build_chorus_retry_canonical(canonical, registries=_retry_registries())

        self.assertGreater(len(retry.trace_retry), 0)
        for entry in retry.trace_retry:
            self.assertIn("attempt_index", entry)
            self.assertIn("delay_before_attempt_ms", entry)
            self.assertIn("retry_decision", entry)

    def test_replay_entries_do_not_reinvoke_providers(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        retry = build_chorus_retry_canonical(canonical, registries=_retry_registries())

        for entry in retry.replay_retry:
            self.assertFalse(bool(entry.get("replay_reinvokes_provider", True)))


@pytest.mark.slow
class TestX55C202RetryTypes(unittest.TestCase):
    def test_validate_returns_expected_type(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        result = validate_chorus_retry_semantics(canonical, registries=_retry_registries())
        self.assertIsInstance(result, ChorusRetryValidationResult)

    def test_build_returns_expected_canonical_type(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        result = build_chorus_retry_canonical(canonical, registries=_retry_registries())
        self.assertIsInstance(result, ChorusRetryCanonical)

    def test_build_semantics_returns_expected_type(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        result = build_chorus_retry_semantics(canonical, registries=_retry_registries())
        self.assertIsInstance(result, ChorusRetrySemantics)

    def test_invalid_retry_mode_raises_error_on_build(self) -> None:
        canonical = _build_canonical(_chorus_effective(retry=_retry_map(mode="random")))
        with self.assertRaises(ChordIRError):
            build_chorus_retry_canonical(canonical, registries=_retry_registries())


if __name__ == "__main__":
    unittest.main()
