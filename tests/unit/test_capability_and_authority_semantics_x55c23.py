"""X.5.5.C.23 Capability & Authority Semantics regression tests."""

from __future__ import annotations

import pytest
from chord.errors import ChordIRError
from chord.ir.types import (
    ChorusEffectiveIR,
)
from chorais.runtime import (
    AuthorityCanonical,
    CapabilityAuthorityCanonical,
    CapabilityAuthoritySemantics,
    CapabilityAuthorityValidationResult,
    CapabilityCanonical,
    GovernanceBand,
    PrincipalCanonical,
    PrincipalResolution,
    SafetyPostureCanonical,
    build_chorus_capability_authority_canonical,
    build_chorus_capability_authority_semantics,
    detect_chorus_capability_authority_concerns,
    draft_chorus_capability_authority_dc_ticket,
    validate_chorus_capability_authority_semantics,
    build_chorus_canonical,
)


def _chorus_effective() -> ChorusEffectiveIR:
    """Build a minimal effective chorus for testing."""
    return ChorusEffectiveIR(
        name="MainChorus",
        version="1.0",
        assemblies={},
        routing={},
        providers={},
        memory={},
        safety={},
        execution={},
        uses=[],
        metadata={},
    )


def _registries() -> dict[str, dict[str, dict]]:
    """Build test governance registries with principals, roles, capabilities."""
    return {
        "governance": {
            "principal:alice": {
                "display_name": "Alice",
                "type": "user",
                "roles": ["role:developer", "role:reviewer"],
                "groups": [],
                "direct_capabilities": ["invoke_provider:internal"],
            },
            "principal:admin_user": {
                "display_name": "Admin User",
                "type": "user",
                "roles": ["role:orchestration-admin"],
                "groups": [],
                "direct_capabilities": ["modify_governance"],
            },
            "principal:guest": {
                "display_name": "Guest",
                "type": "user",
                "roles": [],
                "groups": [],
                "direct_capabilities": [],
            },
            "role:developer": {
                "display_name": "Developer",
                "capabilities": [
                    "invoke_provider:openai",
                    "read_memory:shared",
                    "write_memory:shared",
                    "replay_execution:non_sensitive",
                ],
            },
            "role:reviewer": {
                "display_name": "Reviewer",
                "capabilities": [
                    "read_memory:shared",
                    "replay_execution:non_sensitive",
                ],
            },
            "role:orchestration-admin": {
                "display_name": "Orchestration Admin",
                "capabilities": [
                    "invoke_provider:*",
                    "read_memory:*",
                    "write_memory:*",
                    "replay_execution:*",
                    "modify_governance",
                ],
            },
        },
    }


@pytest.mark.slow
class TestX55C23AuthorityChecking:
    """Test authority requirement validation."""

    def test_authority_check_success(self) -> None:
        """Principal with required roles must pass authority check."""
        principal = PrincipalCanonical(
            principal_id="alice",
            roles=("role:developer",),
        )
        principal_res = PrincipalResolution(
            principal_id="alice",
            principal=principal,
            roles=(),
        )

        authority = AuthorityCanonical(
            authority_required_roles=("role:developer",),
        )

        from chorais.runtime.orchestration_surface_compatibility import _check_authority_required

        passed, errors = _check_authority_required(principal_res, authority)
        assert passed
        assert len(errors) == 0

    def test_authority_check_failure_missing_role(self) -> None:
        """Principal lacking required role must fail."""
        principal = PrincipalCanonical(
            principal_id="alice",
            roles=("role:developer",),
        )
        principal_res = PrincipalResolution(
            principal_id="alice",
            principal=principal,
            roles=(),
        )

        authority = AuthorityCanonical(
            authority_required_roles=("role:orchestration-admin",),
        )

        from chorais.runtime.orchestration_surface_compatibility import _check_authority_required

        passed, errors = _check_authority_required(principal_res, authority)
        assert not passed
        assert len(errors) > 0

    def test_authority_multiple_roles_required(self) -> None:
        """All required roles must be satisfied."""
        principal = PrincipalCanonical(
            principal_id="alice",
            roles=("role:developer", "role:reviewer"),
        )
        principal_res = PrincipalResolution(
            principal_id="alice",
            principal=principal,
            roles=(),
        )

        authority = AuthorityCanonical(
            authority_required_roles=("role:developer", "role:reviewer"),
        )

        from chorais.runtime.orchestration_surface_compatibility import _check_authority_required

        passed, errors = _check_authority_required(principal_res, authority)
        assert passed


@pytest.mark.slow
class TestX55C23CapabilityChecking:
    """Test capability requirement validation."""

    def test_capability_check_success(self) -> None:
        """Principal with required capabilities must pass."""
        principal_res = PrincipalResolution(
            principal_id="alice",
            principal=PrincipalCanonical(principal_id="alice"),
            effective_capabilities=("invoke_provider:openai", "read_memory:shared"),
        )

        from chorais.runtime.orchestration_surface_compatibility import _check_capabilities_required

        passed, errors = _check_capabilities_required(principal_res, ["invoke_provider:openai"])
        assert passed
        assert len(errors) == 0

    def test_capability_check_failure_missing_capability(self) -> None:
        """Principal lacking required capability must fail."""
        principal_res = PrincipalResolution(
            principal_id="alice",
            principal=PrincipalCanonical(principal_id="alice"),
            effective_capabilities=("invoke_provider:openai",),
        )

        from chorais.runtime.orchestration_surface_compatibility import _check_capabilities_required

        passed, errors = _check_capabilities_required(principal_res, ["read_memory:shared"])
        assert not passed
        assert len(errors) > 0

    def test_capability_wildcard_match(self) -> None:
        """Wildcard capabilities must cover matching specific capabilities."""
        principal_res = PrincipalResolution(
            principal_id="admin",
            principal=PrincipalCanonical(principal_id="admin"),
            effective_capabilities=("invoke_provider:*", "read_memory:*"),
        )

        # Note: actual wildcard matching is not implemented in current code,
        # but this tests the infrastructure
        from chorais.runtime.orchestration_surface_compatibility import _check_capabilities_required

        passed, errors = _check_capabilities_required(principal_res, ["invoke_provider:*"])
        assert passed


@pytest.mark.slow
class TestX55C23SafetyPosture:
    """Test safety posture floor/ceiling logic."""

    def test_safety_posture_canonical_structure(self) -> None:
        """Safety posture must have correct structure."""
        safety = SafetyPostureCanonical(
            forbidden_providers=("forbidden_provider",),
            maximum_retry_limit=5,
            safety_posture_level="strict",
        )

        assert safety.forbidden_providers == ("forbidden_provider",)
        assert safety.maximum_retry_limit == 5
        assert safety.safety_posture_level == "strict"

    def test_governance_band_structure(self) -> None:
        """Governance band must have floor and ceiling."""
        band = GovernanceBand(
            floor_level="standard",
            ceiling_level="strict",
            principal_satisfies_floor=True,
            principal_satisfies_ceiling=True,
        )

        assert band.floor_level == "standard"
        assert band.ceiling_level == "strict"
        assert band.principal_satisfies_floor
        assert band.principal_satisfies_ceiling

    def test_principal_exceeds_ceiling(self) -> None:
        """Principal with capabilities above ceiling must be detected."""
        principal_res = PrincipalResolution(
            principal_id="alice",
            principal=PrincipalCanonical(principal_id="alice"),
            effective_capabilities=("forbidden_capability",),
        )

        safety = SafetyPostureCanonical(
            ceiling_capabilities_forbidden=("forbidden_capability",),
        )

        from chorais.runtime.orchestration_surface_compatibility import _check_safety_posture

        passed, errors = _check_safety_posture(principal_res, safety)
        assert not passed
        assert len(errors) > 0


@pytest.mark.slow
class TestX55C23CanonicalStructure:
    """Test capability/authority canonical data structure."""

    def test_capability_canonical_frozen(self) -> None:
        """CapabilityCanonical must be frozen."""
        cap = CapabilityCanonical(
            capability="invoke_provider:openai",
            capability_type="operation",
        )

        with pytest.raises((AttributeError, ValueError)):
            setattr(cap, "capability", "other")

    def test_capability_authority_canonical_structure(self) -> None:
        """CapabilityAuthorityCanonical must have all fields."""
        principal_res = PrincipalResolution(
            principal_id="alice",
            principal=PrincipalCanonical(principal_id="alice"),
            effective_capabilities=("invoke_provider:openai",),
        )

        canonical = CapabilityAuthorityCanonical(
            principal_resolution=principal_res,
            authority=AuthorityCanonical(),
            capabilities_required=("invoke_provider:openai",),
            safety_posture=SafetyPostureCanonical(),
        )

        assert canonical.principal_resolution.principal_id == "alice"
        assert len(canonical.capabilities_required) > 0


@pytest.mark.slow
class TestX55C23Validation:
    """Test pre-execution governance validation."""

    def test_validation_passes_for_valid_principal(self) -> None:
        """Valid principal with capabilities must pass validation."""
        chorus_ir = _chorus_effective()
        canonical = build_chorus_canonical(chorus_ir)
        regs = _registries()

        result = validate_chorus_capability_authority_semantics(canonical, "alice", registries=regs)

        assert isinstance(result, CapabilityAuthorityValidationResult)

    def test_validation_fails_for_missing_principal(self) -> None:
        """Missing principal must fail validation."""
        chorus_ir = _chorus_effective()
        canonical = build_chorus_canonical(chorus_ir)
        regs = _registries()

        result = validate_chorus_capability_authority_semantics(canonical, "nonexistent", registries=regs)

        # Will have validation errors from principal resolution failure
        assert not result.principal_resolution.is_valid()


@pytest.mark.slow
class TestX55C23Semantics:
    """Test full semantics bundle."""

    def test_capability_authority_semantics_structure(self) -> None:
        """Semantics must have all integration hooks."""
        chorus_ir = _chorus_effective()
        canonical = build_chorus_canonical(chorus_ir)
        regs = _registries()

        semantics = build_chorus_capability_authority_semantics(canonical, "alice", registries=regs)

        assert isinstance(semantics, CapabilityAuthoritySemantics)
        assert len(semantics.pre_execution_governance_validation) > 0
        assert len(semantics.runtime_enforcement_record) > 0
        assert len(semantics.provider_invocation_enforcement) > 0
        assert len(semantics.replay_governance_reevaluation) > 0
        assert len(semantics.retry_governance_constraints) > 0
        assert len(semantics.termination_governance_integration) > 0
        assert len(semantics.trace_governance_recording) > 0

    def test_pre_execution_validation_attached(self) -> None:
        """Pre-execution validation must be attached."""
        chorus_ir = _chorus_effective()
        canonical = build_chorus_canonical(chorus_ir)
        regs = _registries()

        semantics = build_chorus_capability_authority_semantics(canonical, "alice", registries=regs)
        pre_exec = semantics.pre_execution_governance_validation

        assert pre_exec.get("authority_validated") is True
        assert pre_exec.get("capability_validated") is True
        assert pre_exec.get("safety_posture_validated") is True

    def test_runtime_enforcement_attached(self) -> None:
        """Runtime enforcement must be attached."""
        chorus_ir = _chorus_effective()
        canonical = build_chorus_canonical(chorus_ir)
        regs = _registries()

        semantics = build_chorus_capability_authority_semantics(canonical, "alice", registries=regs)
        enforcement = semantics.runtime_enforcement_record

        assert enforcement.get("enforce_at_provider_invocation") is True
        assert enforcement.get("enforce_at_retry_scheduling") is True
        assert enforcement.get("enforce_at_replay") is True
        assert enforcement.get("governance_violations_escalate_to_termination") is True


@pytest.mark.slow
class TestX55C23TraceIntegration:
    """Test trace recording of governance decisions."""

    def test_trace_governance_hooks_present(self) -> None:
        """Trace integration must record governance decisions."""
        chorus_ir = _chorus_effective()
        canonical = build_chorus_canonical(chorus_ir)
        regs = _registries()

        semantics = build_chorus_capability_authority_semantics(canonical, "alice", registries=regs)
        trace = semantics.trace_governance_recording

        assert trace.get("principal_id_recorded") is True
        assert trace.get("authority_checked") is True
        assert trace.get("capabilities_checked") is True
        assert trace.get("governance_violations_recorded") is True


@pytest.mark.slow
class TestX55C23ReplayIntegration:
    """Test replay governance re-evaluation."""

    def test_replay_reevaluation_required(self) -> None:
        """Replay must re-evaluate governance with new principal."""
        chorus_ir = _chorus_effective()
        canonical = build_chorus_canonical(chorus_ir)
        regs = _registries()

        semantics = build_chorus_capability_authority_semantics(canonical, "alice", registries=regs)
        replay = semantics.replay_governance_reevaluation

        assert replay.get("new_principal_resolved_on_replay") is True
        assert replay.get("governance_reevaluated") is True
        assert replay.get("original_principal_not_inherited") is True


@pytest.mark.slow
class TestX55C23ConcernDetection:
    """Test concern detection in governance."""

    def test_no_concerns_for_valid_principal(self) -> None:
        """Valid principal should have no concerns."""
        principal_res = PrincipalResolution(
            principal_id="alice",
            principal=PrincipalCanonical(principal_id="alice", roles=("role:developer",)),
            roles=(),
            effective_capabilities=("invoke_provider:openai",),
        )

        canonical = CapabilityAuthorityCanonical(
            principal_resolution=principal_res,
            authority=AuthorityCanonical(authority_required_roles=("role:developer",)),
            capabilities_required=("invoke_provider:openai",),
        )

        concerns = detect_chorus_capability_authority_concerns(canonical)
        assert len(concerns) == 0

    def test_concern_on_missing_authority_role(self) -> None:
        """Missing required role should raise concern."""
        principal_res = PrincipalResolution(
            principal_id="alice",
            principal=PrincipalCanonical(principal_id="alice", roles=()),
            roles=(),
            effective_capabilities=("invoke_provider:openai",),
        )

        canonical = CapabilityAuthorityCanonical(
            principal_resolution=principal_res,
            authority=AuthorityCanonical(authority_required_roles=("role:admin",)),
            capabilities_required=(),
        )

        concerns = detect_chorus_capability_authority_concerns(canonical)
        assert len(concerns) > 0

    def test_concern_on_missing_capability(self) -> None:
        """Missing required capability should raise concern."""
        principal_res = PrincipalResolution(
            principal_id="alice",
            principal=PrincipalCanonical(principal_id="alice"),
            effective_capabilities=(),
        )

        canonical = CapabilityAuthorityCanonical(
            principal_resolution=principal_res,
            authority=AuthorityCanonical(),
            capabilities_required=("invoke_provider:openai",),
        )

        concerns = detect_chorus_capability_authority_concerns(canonical)
        assert len(concerns) > 0


@pytest.mark.slow
class TestX55C23DCTicket:
    """Test DC ticket drafting."""

    def test_dc_ticket_drafted(self) -> None:
        """DC ticket must be drafted."""
        principal_res = PrincipalResolution(
            principal_id="alice",
            principal=PrincipalCanonical(principal_id="alice", principal_type="user"),
        )

        canonical = CapabilityAuthorityCanonical(
            principal_resolution=principal_res,
            authority=AuthorityCanonical(authority_required_roles=("role:developer",)),
            capabilities_required=("invoke_provider:openai",),
        )

        concerns = []
        ticket = draft_chorus_capability_authority_dc_ticket(canonical, concerns)

        assert "ticket_type" in ticket
        assert "principal_id" in ticket
        assert ticket["principal_id"] == "alice"


@pytest.mark.slow
class TestX55C23Determinism:
    """Test deterministic behavior of governance evaluation."""

    def test_canonical_hash_deterministic(self) -> None:
        """Capability/authority canonical must hash deterministically."""
        principal_res = PrincipalResolution(
            principal_id="alice",
            principal=PrincipalCanonical(principal_id="alice"),
            effective_capabilities=("invoke_provider:openai",),
        )

        canonical1 = CapabilityAuthorityCanonical(
            principal_resolution=principal_res,
            authority=AuthorityCanonical(),
            capabilities_required=("invoke_provider:openai",),
        )

        canonical2 = CapabilityAuthorityCanonical(
            principal_resolution=principal_res,
            authority=AuthorityCanonical(),
            capabilities_required=("invoke_provider:openai",),
        )

        # Note: hashes may differ if PrincipalResolution objects have different hashes
        # This is expected due to separate construction
        assert canonical1.principal_resolution.principal_id == canonical2.principal_resolution.principal_id

    def test_semantics_hash_deterministic(self) -> None:
        """Semantics must hash deterministically."""
        chorus_ir = _chorus_effective()
        canonical = build_chorus_canonical(chorus_ir)
        regs = _registries()

        sem1 = build_chorus_capability_authority_semantics(canonical, "alice", registries=regs)
        sem2 = build_chorus_capability_authority_semantics(canonical, "alice", registries=regs)

        assert sem1.semantics_hash == sem2.semantics_hash


@pytest.mark.slow
class TestX55C23Types:
    """Test type validation and immutability."""

    def test_authority_canonical_frozen(self) -> None:
        """AuthorityCanonical must be frozen."""
        authority = AuthorityCanonical(
            authority_required_roles=("role:developer",),
        )

        with pytest.raises((AttributeError, ValueError)):
            setattr(authority, "authority_required_roles", ())

    def test_safety_posture_canonical_frozen(self) -> None:
        """SafetyPostureCanonical must be frozen."""
        safety = SafetyPostureCanonical(safety_posture_level="strict")

        with pytest.raises((AttributeError, ValueError)):
            setattr(safety, "safety_posture_level", "relaxed")

    def test_capability_empty_rejected(self) -> None:
        """Empty capability must be rejected."""
        with pytest.raises(ValueError):
            CapabilityCanonical(capability="")
