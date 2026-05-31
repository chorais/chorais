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
    ChorusReplayGovernanceCanonical,
    ChorusReplayGovernanceSemantics,
    ChorusReplayGovernanceValidationResult,
    build_chorus_canonical,
    build_chorus_replay_governance_canonical,
    build_chorus_replay_governance_semantics,
    build_cluster_canonical,
    build_persona_canonical,
    validate_chorus_replay_governance_semantics,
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


def _persona_effective(*, governance: MapIR | None = None) -> PersonaEffectiveIR:
    return PersonaEffectiveIR(
        name="Analyst",
        version="1.0",
        fields={
            "provider": StringIR("openai"),
            "governance": governance
            if governance is not None
            else MapIR(entries={"replay_policy": StringIR("restricted")}),
        },
    )


def _cluster_effective(*, governance: MapIR | None = None) -> ClusterEffectiveIR:
    return ClusterEffectiveIR(
        name="ReviewCluster",
        version="1.0",
        fields={
            "personas": ListIR(items=[StringIR("Analyst@1.0")]),
            "governance": governance if governance is not None else MapIR(entries={}),
        },
    )


def _retry_map() -> MapIR:
    return MapIR(
        entries={
            "mode": StringIR("fixed"),
            "max_attempts": NumberIR(3),
            "initial_delay": StringIR("500ms"),
            "max_delay": StringIR("30s"),
            "multiplier": NumberIR(2.0),
            "jitter": StringIR("none"),
            "retryable_errors": ListIR(items=[StringIR("provider_timeout"), StringIR("network_error")]),
            "non_retryable_errors": ListIR(items=[StringIR("safety_violation")]),
        }
    )


def _chorus_effective(
    *,
    governance: MapIR | None = None,
    annotations: MapIR | None = None,
) -> ChorusEffectiveIR:
    return ChorusEffectiveIR(
        name="MainChorus",
        version="1.0",
        assemblies={"alpha": _assembly("AlphaPipeline", "1.0")},
        routing={
            "edges": ListIR(items=[MapIR(entries={"from": StringIR("ask"), "to": StringIR("review")})]),
        },
        providers={"default": StringIR("openai")},
        memory={"scope": StringIR("shared")},
        safety={"posture": StringIR("strict")},
        execution={
            "temperature": NumberIR(0.1),
            "max_tokens": NumberIR(256),
            "retry": _retry_map(),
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
                        items=[StringIR("success/terminal_stage_reached"), StringIR("error/provider_error")]
                    ),
                    "replay_required_capabilities": ListIR(items=[StringIR("audit")]),
                    "replay_required_authority": ListIR(items=[StringIR("owner")]),
                    "replay_cleanup_behavior": StringIR("strict"),
                    "replay_user_interrupt_behavior": StringIR("preserve"),
                }
            ),
            "schedule": MapIR(entries={}),
            "context": MapIR(entries={"topic": StringIR("analysis")}),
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
                "initial_delay": "500ms",
                "max_delay": "30s",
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
    }


def _build_canonical(
    chorus: ChorusEffectiveIR,
    *,
    persona_governance: MapIR | None = None,
    cluster_governance: MapIR | None = None,
):
    persona_canonical = build_persona_canonical(
        _persona_effective(governance=persona_governance),
        registries={"provider": {"openai": {}}},
    )
    cluster_canonical = build_cluster_canonical(
        _cluster_effective(governance=cluster_governance),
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


class TestX55C201ReplayPolicyDeterminism(unittest.TestCase):
    @pytest.mark.slow
    def test_replay_governance_canonical_is_deterministic(self) -> None:
        canonical = _build_canonical(_chorus_effective())

        first = build_chorus_replay_governance_canonical(canonical, registries=_registries())
        second = build_chorus_replay_governance_canonical(canonical, registries=_registries())

        self.assertEqual(first.replay_policy_hash, second.replay_policy_hash)
        self.assertEqual(first.to_dict(), second.to_dict())

    def test_replay_governance_semantics_is_deterministic(self) -> None:
        canonical = _build_canonical(_chorus_effective())

        first = build_chorus_replay_governance_semantics(canonical, registries=_registries())
        second = build_chorus_replay_governance_semantics(canonical, registries=_registries())

        self.assertEqual(first.semantics_hash, second.semantics_hash)
        self.assertEqual(first.to_dict(), second.to_dict())


class TestX55C201ReplayPolicyModes(unittest.TestCase):
    @pytest.mark.slow
    def test_none_policy_disables_replay(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                governance=MapIR(entries={"profile": StringIR("strict"), "replay_policy": StringIR("none")})
            )
        )
        replay = build_chorus_replay_governance_canonical(canonical, registries=_registries())

        self.assertEqual(replay.effective_policy.get("replay_policy"), "none")
        self.assertEqual(tuple(replay.effective_policy.get("replay_allowed_terminations", ())), ())

    def test_restricted_policy_requires_allowed_terminations(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                governance=MapIR(
                    entries={
                        "profile": StringIR("strict"),
                        "replay_policy": StringIR("restricted"),
                    }
                )
            )
        )
        validation = validate_chorus_replay_governance_semantics(canonical, registries={**_registries(), "replay": {"default": {"replay_policy": "restricted"}}})

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("restricted replay_policy requires non-empty" in err for err in validation.errors))

    def test_full_policy_allows_all_replay_compatible_terminations(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                governance=MapIR(entries={"profile": StringIR("strict"), "replay_policy": StringIR("full")})
            )
        )
        regs = _registries()
        regs["replay"]["default"] = {"replay_policy": "full"}
        replay = build_chorus_replay_governance_canonical(canonical, registries=regs)

        allowed = set(replay.effective_policy.get("replay_allowed_terminations", ()))
        self.assertIn("success/terminal_stage_reached", allowed)
        self.assertIn("user_interrupt/user_cancelled_execution", allowed)


class TestX55C201ReplayPrecedence(unittest.TestCase):
    @pytest.mark.slow
    def test_registry_none_cannot_be_overridden_by_annotation(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                annotations=MapIR(entries={"@replay": MapIR(entries={"replay_policy": StringIR("full")})})
            )
        )
        regs = _registries()
        regs["replay"]["default"]["replay_policy"] = "none"
        replay = build_chorus_replay_governance_canonical(canonical, registries=regs)

        self.assertEqual(replay.effective_policy.get("replay_policy"), "none")

    def test_annotation_can_narrow_but_not_widen_terminations(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                annotations=MapIR(
                    entries={
                        "@replay": MapIR(
                            entries={
                                "replay_allowed_terminations": ListIR(items=[StringIR("success/terminal_stage_reached")]),
                            }
                        )
                    }
                )
            )
        )
        replay = build_chorus_replay_governance_canonical(canonical, registries=_registries())

        self.assertEqual(tuple(replay.effective_policy.get("replay_allowed_terminations", ())), ("success/terminal_stage_reached",))

    def test_persona_none_forbids_replay_globally(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(),
            persona_governance=MapIR(entries={"replay_policy": StringIR("none")}),
        )
        replay = build_chorus_replay_governance_canonical(canonical, registries=_registries())

        self.assertEqual(replay.effective_policy.get("replay_policy"), "none")


class TestX55C201ReplayTerminationCompatibility(unittest.TestCase):
    @pytest.mark.slow
    def test_termination_matrix_contains_safe_and_constrained_entries(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        replay = build_chorus_replay_governance_canonical(canonical, registries=_registries())

        self.assertIn("success/terminal_stage_reached", replay.termination_matrix)
        self.assertIn("user_interrupt/user_cancelled_execution", replay.termination_matrix)
        self.assertEqual(replay.termination_matrix["success/terminal_stage_reached"].get("classification"), "safe")
        self.assertEqual(replay.termination_matrix["user_interrupt/user_cancelled_execution"].get("classification"), "constrained")

    def test_unknown_allowed_termination_fails_validation(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                governance=MapIR(
                    entries={
                        "profile": StringIR("strict"),
                        "replay_policy": StringIR("restricted"),
                        "replay_allowed_terminations": ListIR(items=[StringIR("weird/unknown")]),
                    }
                )
            )
        )
        validation = validate_chorus_replay_governance_semantics(canonical, registries=_registries())

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("unknown termination refs" in err for err in validation.errors))


class TestX55C201ReplayCleanupAndInterrupts(unittest.TestCase):
    @pytest.mark.slow
    def test_cleanup_skip_requires_registry_allowance(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                governance=MapIR(
                    entries={
                        "profile": StringIR("strict"),
                        "replay_policy": StringIR("restricted"),
                        "replay_allowed_terminations": ListIR(items=[StringIR("success/terminal_stage_reached")]),
                        "replay_cleanup_behavior": StringIR("skip"),
                    }
                )
            )
        )
        validation = validate_chorus_replay_governance_semantics(canonical, registries=_registries())

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("cleanup_behavior='skip'" in err for err in validation.errors))

    def test_cleanup_skip_adds_capability_and_authority_requirements_when_allowed(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                governance=MapIR(
                    entries={
                        "profile": StringIR("strict"),
                        "replay_policy": StringIR("restricted"),
                        "replay_allowed_terminations": ListIR(items=[StringIR("success/terminal_stage_reached")]),
                        "replay_cleanup_behavior": StringIR("skip"),
                    }
                )
            )
        )
        regs = _registries()
        regs["replay"]["allow_cleanup_skip"] = True
        replay = build_chorus_replay_governance_canonical(canonical, registries=regs)

        self.assertIn("replay:cleanup_skip", tuple(replay.effective_policy.get("replay_required_capabilities", ())))
        self.assertIn("admin", tuple(replay.effective_policy.get("replay_required_authority", ())))

    def test_user_interrupt_ignore_requires_registry_allowance(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                governance=MapIR(
                    entries={
                        "profile": StringIR("strict"),
                        "replay_policy": StringIR("restricted"),
                        "replay_allowed_terminations": ListIR(items=[StringIR("user_interrupt/user_cancelled_execution")]),
                        "replay_user_interrupt_behavior": StringIR("ignore"),
                    }
                )
            )
        )
        validation = validate_chorus_replay_governance_semantics(canonical, registries=_registries())

        self.assertFalse(validation.is_valid)
        self.assertTrue(any("user_interrupt_behavior='ignore'" in err for err in validation.errors))


class TestX55C201ReplayRetryIntegration(unittest.TestCase):
    @pytest.mark.slow
    def test_retry_reconstruction_policy_is_present(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        replay = build_chorus_replay_governance_canonical(canonical, registries=_registries())

        self.assertTrue(bool(replay.retry_replay_policy.get("retries_reconstructed", False)))
        self.assertTrue(bool(replay.retry_replay_policy.get("providers_not_reinvoked", False)))

    def test_registry_can_forbid_retry_exhausted_replay(self) -> None:
        canonical = _build_canonical(_chorus_effective())
        regs = _registries()
        regs["replay"]["forbid_retry_exhausted"] = True
        replay = build_chorus_replay_governance_canonical(canonical, registries=regs)

        self.assertFalse(bool(replay.retry_replay_policy.get("retry_exhausted_replay_allowed", True)))


class TestX55C201ReplayTypes(unittest.TestCase):
    @pytest.mark.slow
    def test_result_types_are_correct(self) -> None:
        canonical = _build_canonical(_chorus_effective())

        validation = validate_chorus_replay_governance_semantics(canonical, registries=_registries())
        replay = build_chorus_replay_governance_canonical(canonical, registries=_registries())
        semantics = build_chorus_replay_governance_semantics(canonical, registries=_registries())

        self.assertIsInstance(validation, ChorusReplayGovernanceValidationResult)
        self.assertIsInstance(replay, ChorusReplayGovernanceCanonical)
        self.assertIsInstance(semantics, ChorusReplayGovernanceSemantics)

    def test_builder_raises_when_policy_invalid(self) -> None:
        canonical = _build_canonical(
            _chorus_effective(
                governance=MapIR(entries={"profile": StringIR("strict"), "replay_policy": StringIR("random")})
            )
        )
        with self.assertRaises(ChordIRError):
            build_chorus_replay_governance_canonical(canonical, registries=_registries())


if __name__ == "__main__":
    unittest.main()