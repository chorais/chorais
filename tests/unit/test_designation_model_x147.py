"""PC-4 M-C7 — Designation model tests (ADR-0152; designation grants nothing).

Covers: designation classification (RCQ-10), valid-designation definition
(RCQ-9), fail-closed outcomes (RCQ-12), runtime designation arbitration, and
the non-widening assertion at the designation layer. Diagnostic code space
X7550–X7599.
"""

from __future__ import annotations

import pytest

import chorais.designation as designation_module
from chorais.designation import (
    DESIGNATION_NON_WIDENING,
    DECLARED_DESIGNATION_TOKENS,
    DECLARED_DESIGNATIONS,
    Designation,
    DesignationArbitrationOutcome,
    DesignationConflictError,
    DesignationError,
    DesignationExpansionError,
    DesignationOrigin,
    DesignationStatus,
    LEGACY_BOOTSTRAP_DESIGNATION_TOKENS,
    LEGACY_BOOTSTRAP_RECONCILED_DETERMINATION,
    arbitrate_designations,
    assert_designation_registry,
    classify_designation,
    designation_registry_snapshot,
    require_declared,
    resolve_designations,
)


class TestDeclaredRegistry:
    def test_registry_is_exactly_the_reconciled_legacy_bootstrap_set(self) -> None:
        assert DECLARED_DESIGNATION_TOKENS == frozenset(
            {"chorus-stdlib", "chorus-runtime", "workspace-root", "registry-hub"}
        )
        assert DECLARED_DESIGNATION_TOKENS == LEGACY_BOOTSTRAP_DESIGNATION_TOKENS

    def test_every_declared_designation_grants_nothing(self) -> None:
        for designation in DECLARED_DESIGNATIONS:
            assert designation.grants_nothing is True
            assert designation.origin == DesignationOrigin.LEGACY_BOOTSTRAP_RECONCILED

    def test_registry_hub_is_labelled_legacy_bootstrap_behaviour(self) -> None:
        hub = require_declared("registry-hub")
        assert hub.note is not None
        assert "V-C3/U-4" in hub.note
        assert "NOT an Authority Domain" in hub.note

    def test_non_widening_and_tier_scope_constants(self) -> None:
        assert DESIGNATION_NON_WIDENING is True
        assert designation_module.DISCOVERY_EXPRESSION_TIER_OUT_OF_SCOPE is True
        assert LEGACY_BOOTSTRAP_RECONCILED_DETERMINATION == "V-C3/U-4"

    def test_authority_declared_origin_is_currently_unused(self) -> None:
        assert all(
            designation.origin != DesignationOrigin.AUTHORITY_DECLARED
            for designation in DECLARED_DESIGNATIONS
        )

    def test_registry_guard_passes_on_frozen_state(self) -> None:
        assert_designation_registry()
        assert_designation_registry(
            {"declared_tokens": ["chorus-stdlib", "chorus-runtime", "workspace-root", "registry-hub"]}
        )

    def test_registry_guard_detects_widening(self) -> None:
        with pytest.raises(DesignationExpansionError):
            assert_designation_registry(
                {"declared_tokens": ["chorus-stdlib", "chorus-runtime", "workspace-root"]}
            )

    def test_registry_guard_detects_runtime_tampering(self) -> None:
        original = designation_module.DECLARED_DESIGNATION_TOKENS
        try:
            designation_module.DECLARED_DESIGNATION_TOKENS = frozenset(
                {*original, "rogue-authority"}
            )
            with pytest.raises(DesignationExpansionError):
                assert_designation_registry()
        finally:
            designation_module.DECLARED_DESIGNATION_TOKENS = original

    def test_snapshot_is_deterministic(self) -> None:
        snapshot = designation_registry_snapshot()
        assert snapshot == designation_registry_snapshot()
        assert snapshot["non_widening"] is True
        assert snapshot["declared_tokens"] == sorted(snapshot["declared_tokens"])
        assert snapshot["declared_tokens"] == [
            "chorus-runtime", "chorus-stdlib", "registry-hub", "workspace-root",
        ]

    def test_designation_construction_rejects_non_grant_invariant(self) -> None:
        with pytest.raises(DesignationError):
            Designation(token="x@1.0", origin=DesignationOrigin.AUTHORITY_DECLARED, grants_nothing=False)
        with pytest.raises(DesignationError):
            Designation(token="  padded  ", origin=DesignationOrigin.AUTHORITY_DECLARED, grants_nothing=True)

    def test_no_mutation_api_exists(self) -> None:
        # Non-widening: the public designation surface exposes no function that
        # adds, registers, or declares new designation tokens.
        forbidden = ("add", "register", "declare", "insert", "extend", "widen")
        public_callables = [
            name for name in vars(designation_module)
            if not name.startswith("_")
            and callable(getattr(designation_module, name))
            and getattr(designation_module, name).__module__ == designation_module.__name__
        ]
        for name in public_callables:
            lowered = name.lower()
            assert not any(lowered.startswith(token) for token in forbidden), name


class TestDesignationClassification:
    def test_declared_tokens_classify_declared(self) -> None:
        for token in sorted(DECLARED_DESIGNATION_TOKENS):
            classification = classify_designation(token)
            assert classification.status == DesignationStatus.DECLARED
            assert classification.declared is True
            assert classification.designation is not None
            assert classification.designation.token == token

    def test_case_variants_are_undeclared_no_implicit_equivalence(self) -> None:
        for variant in ("Registry-Hub", "REGISTRY-HUB", "registry_hub", "registry-hub "):
            classification = classify_designation(variant)
            assert classification.status == DesignationStatus.UNDECLARED
            assert classification.designation is None

    def test_unknown_tokens_are_undeclared_no_fallback(self) -> None:
        for token in ("rogue-ca", "", None, 42):
            assert classify_designation(token).status == DesignationStatus.UNDECLARED

    def test_require_declared_fails_closed_on_undeclared(self) -> None:
        with pytest.raises(Exception) as excinfo:
            require_declared("rogue-authority")
        assert "X7550" in str(excinfo.value)

    def test_require_declared_returns_the_designation(self) -> None:
        hub = require_declared("registry-hub")
        assert hub.grants_nothing is True


class TestDesignationResolution:
    def test_resolution_splits_declared_from_undeclared(self) -> None:
        resolution = resolve_designations(["registry-hub", "rogue-ca", "workspace-root"])
        assert [d.token for d in resolution.declared] == ["registry-hub", "workspace-root"]
        assert resolution.undeclared == ("rogue-ca",)
        assert resolution.fail_closed is True

    def test_resolution_all_declared(self) -> None:
        resolution = resolve_designations(DECLARED_DESIGNATION_TOKENS)
        assert resolution.undeclared == ()
        assert resolution.fail_closed is False
        assert len(resolution.declared) == 4

    def test_resolution_deduplicates_and_never_drops_candidates(self) -> None:
        resolution = resolve_designations(["registry-hub", "registry-hub", "ghost"])
        assert [d.token for d in resolution.declared] == ["registry-hub"]
        assert resolution.undeclared == ("ghost",)


class TestDesignationArbitration:
    def test_single_declared_designation_resolves(self) -> None:
        arbitration = arbitrate_designations("providers:openai@1.0", ["registry-hub"])
        assert arbitration.outcome == DesignationArbitrationOutcome.RESOLVED
        assert arbitration.designation is not None
        assert arbitration.designation.token == "registry-hub"
        assert arbitration.fail_closed is False

    def test_no_tokens_is_undesignated_never_defaulted(self) -> None:
        arbitration = arbitrate_designations("providers:openai@1.0", [])
        assert arbitration.outcome == DesignationArbitrationOutcome.UNDESIGNATED
        assert arbitration.designation is None
        assert arbitration.fail_closed is False

    def test_multiple_distinct_declared_designations_conflict_fail_closed(self) -> None:
        arbitration = arbitrate_designations(
            "providers:openai@1.0", ["registry-hub", "workspace-root"]
        )
        assert arbitration.outcome == DesignationArbitrationOutcome.CONFLICT
        assert arbitration.designation is None
        assert arbitration.conflicting == ("registry-hub", "workspace-root")
        assert arbitration.fail_closed is True

    def test_undeclared_token_fails_closed(self) -> None:
        arbitration = arbitrate_designations("providers:openai@1.0", ["rogue-ca"])
        assert arbitration.outcome == DesignationArbitrationOutcome.FAIL_CLOSED
        assert arbitration.undeclared == ("rogue-ca",)
        assert arbitration.fail_closed is True

    def test_undeclared_token_outranks_conflict_detection(self) -> None:
        arbitration = arbitrate_designations(
            "providers:openai@1.0", ["registry-hub", "workspace-root", "rogue-ca"]
        )
        assert arbitration.outcome == DesignationArbitrationOutcome.FAIL_CLOSED

    def test_arbitration_payload_is_deterministic(self) -> None:
        arbitration = arbitrate_designations("providers:openai@1.0", ["registry-hub"])
        assert arbitration.as_dict() == {
            "target": "providers:openai@1.0",
            "outcome": "resolved",
            "designation": "registry-hub",
            "conflicting": [],
            "undeclared": [],
        }

    def test_conflict_error_is_raisable_directly(self) -> None:
        with pytest.raises(DesignationConflictError):
            raise DesignationConflictError("X7551: conflicting designations")
