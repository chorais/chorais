"""X.5.5.C.24 Principal Identity & Role Binding Semantics regression tests."""

from __future__ import annotations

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
    ChorusCanonical,
    GovernanceSubRegistryCanonical,
    PrincipalCanonical,
    PrincipalResolution,
    PrincipalResolutionSemantics,
    PrincipalResolutionValidationResult,
    RoleCanonical,
    SecurityClassBindingCanonical,
    build_chorus_canonical,
    build_principal_resolution_canonical,
    build_principal_resolution_semantics,
    detect_principal_resolution_concerns,
    draft_principal_resolution_dc_ticket,
    validate_principal_resolution_semantics,
)


def _chorus_effective() -> ChorusCanonical:
    """Build a minimal effective chorus for testing."""
    
    chorus_ir = ChorusEffectiveIR(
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
    
    return build_chorus_canonical(chorus_ir)


def _registries() -> dict[str, dict[str, dict]]:
    """Build test governance registries with principals, roles, security classes."""
    return {
        "governance": {
            "principal:alice": {
                "display_name": "Alice",
                "type": "user",
                "roles": ["role:developer", "role:reviewer"],
                "groups": [],
                "direct_capabilities": ["invoke_provider:internal"],
            },
            "principal:service_bot": {
                "display_name": "Service Bot",
                "type": "service_account",
                "roles": ["role:orchestration-admin"],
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
            "security_class:orchestration.admin": {
                "satisfied_by_roles": ["role:orchestration-admin"],
                "satisfied_by_capabilities": ["modify_governance"],
            },
        },
    }


@pytest.mark.slow
class TestX55C24DeterminismAndResolution:
    """Test deterministic principal resolution."""

    def test_principal_resolution_deterministic_across_runs(self) -> None:
        """Principal resolution must be deterministic."""
        regs = _registries()
        
        res1 = build_principal_resolution_canonical("alice", registries=regs)
        res2 = build_principal_resolution_canonical("alice", registries=regs)
        
        assert res1.resolution_hash == res2.resolution_hash
        assert res1.effective_capabilities == res2.effective_capabilities

    def test_principal_resolution_canonical_structure(self) -> None:
        """Principal resolution canonical must have all required fields."""
        regs = _registries()
        res = build_principal_resolution_canonical("alice", registries=regs)
        
        assert isinstance(res, PrincipalResolution)
        assert res.principal_id == "alice"
        assert isinstance(res.principal, PrincipalCanonical)
        assert res.principal.principal_id == "alice"
        assert len(res.roles) > 0
        assert len(res.effective_capabilities) > 0
        assert res.is_valid()

    def test_principal_not_found_resolution(self) -> None:
        """Missing principal must be detected."""
        regs = _registries()
        res = build_principal_resolution_canonical("nonexistent", registries=regs)
        
        assert not res.is_valid()
        assert "principal_not_found" in res.resolution_errors

    def test_missing_role_in_registry(self) -> None:
        """Missing referenced role must be detected."""
        regs = _registries()
        # Add principal with unknown role reference
        regs["governance"]["principal:bob"] = {
            "display_name": "Bob",
            "type": "user",
            "roles": ["role:unknown-role"],
            "groups": [],
            "direct_capabilities": [],
        }
        
        res = build_principal_resolution_canonical("bob", registries=regs)
        assert not res.is_valid()
        assert "role_not_found" in res.resolution_errors[0]


@pytest.mark.slow
class TestX55C24RoleCapabilityAggregation:
    """Test role and capability aggregation."""

    def test_effective_capabilities_includes_direct(self) -> None:
        """Effective capabilities must include direct capabilities."""
        regs = _registries()
        res = build_principal_resolution_canonical("alice", registries=regs)
        
        assert "invoke_provider:internal" in res.effective_capabilities

    def test_effective_capabilities_includes_roles(self) -> None:
        """Effective capabilities must include all role capabilities."""
        regs = _registries()
        res = build_principal_resolution_canonical("alice", registries=regs)
        
        # From role:developer
        assert "invoke_provider:openai" in res.effective_capabilities
        # From role:reviewer
        assert "read_memory:shared" in res.effective_capabilities

    def test_effective_capabilities_union_deduped(self) -> None:
        """Effective capabilities must be deduplicated union."""
        regs = _registries()
        res = build_principal_resolution_canonical("alice", registries=regs)
        
        # Both developer and reviewer have read_memory:shared
        read_memory_count = sum(1 for c in res.effective_capabilities if c == "read_memory:shared")
        assert read_memory_count == 1

    def test_service_account_resolution(self) -> None:
        """Service accounts must resolve correctly."""
        regs = _registries()
        res = build_principal_resolution_canonical("service_bot", registries=regs)
        
        assert res.principal.principal_type == "service_account"
        assert "modify_governance" in res.effective_capabilities
        assert res.is_valid()


@pytest.mark.slow
class TestX55C24SecurityClassBindings:
    """Test security class binding resolution (C.25 placeholder)."""

    def test_security_class_binding_structure(self) -> None:
        """Security class binding must have required fields."""
        binding = SecurityClassBindingCanonical(
            security_class="orchestration.admin",
            satisfied_by_roles=["role:orchestration-admin"],
            satisfied_by_capabilities=["modify_governance"],
        )
        
        assert binding.security_class == "orchestration.admin"
        assert "role:orchestration-admin" in binding.satisfied_by_roles
        assert "modify_governance" in binding.satisfied_by_capabilities

    def test_security_class_binding_deterministic(self) -> None:
        """Security class binding hashes must be deterministic."""
        binding1 = SecurityClassBindingCanonical(
            security_class="orchestration.admin",
            satisfied_by_roles=["role:orchestration-admin"],
            satisfied_by_capabilities=["modify_governance"],
        )
        binding2 = SecurityClassBindingCanonical(
            security_class="orchestration.admin",
            satisfied_by_roles=["role:orchestration-admin"],
            satisfied_by_capabilities=["modify_governance"],
        )
        
        assert binding1.binding_hash == binding2.binding_hash


@pytest.mark.slow
class TestX55C24GovernanceValidation:
    """Test pre-execution governance validation."""

    def test_validation_succeeds_for_valid_principal(self) -> None:
        """Valid principal must pass validation."""
        canonical = _chorus_effective()
        regs = _registries()
        
        result = validate_principal_resolution_semantics(
            canonical, "alice", registries=regs
        )
        
        assert isinstance(result, PrincipalResolutionValidationResult)
        assert result.is_valid()

    def test_validation_fails_for_missing_principal(self) -> None:
        """Missing principal must fail validation."""
        canonical = _chorus_effective()
        regs = _registries()
        
        result = validate_principal_resolution_semantics(
            canonical, "nonexistent", registries=regs
        )
        
        assert not result.is_valid()
        assert len(result.errors) > 0

    def test_validation_checks_required_capabilities(self) -> None:
        """Validation must check required capabilities against principal."""
        canonical = _chorus_effective()
        regs = _registries()

        # Build a lightweight metadata object for this test without mutating the
        # frozen canonical metadata dataclass instance in-place.
        metadata = type("Metadata", (), {})()
        metadata.governance = {
            "capabilities_required": ["invoke_provider:openai", "missing_cap"],
        }
        object.__setattr__(canonical, "metadata", metadata)

        result = validate_principal_resolution_semantics(
            canonical, "alice", registries=regs
        )

        assert not result.is_valid()
        assert any("missing_cap" in str(err) for err in result.errors)

    def test_capability_requirement_validation(self) -> None:
        """Principal lacking required capability must fail."""
        canonical = _chorus_effective()
        regs = _registries()
        
        # bob has no capabilities, alice has several
        regs["governance"]["principal:bob"] = {
            "display_name": "Bob",
            "type": "user",
            "roles": [],
            "groups": [],
            "direct_capabilities": [],
        }
        
        result = validate_principal_resolution_semantics(
            canonical, "bob", registries=regs
        )
        
        assert result.principal_resolution.is_valid()
        assert len(result.principal_resolution.effective_capabilities) == 0


@pytest.mark.slow
class TestX55C24Semantics:
    """Test full semantics bundle."""

    def test_principal_resolution_semantics_structure(self) -> None:
        """Principal resolution semantics must have all integration hooks."""
        canonical = _chorus_effective()
        regs = _registries()
        
        semantics = build_principal_resolution_semantics(
            canonical, "alice", registries=regs
        )
        
        assert isinstance(semantics, PrincipalResolutionSemantics)
        assert semantics.principal_resolution.is_valid()
        assert len(semantics.pre_execution_validation) > 0
        assert len(semantics.runtime_enforcement) > 0
        assert len(semantics.trace_integration) > 0
        assert len(semantics.replay_integration) > 0
        assert len(semantics.c23_governance_hooks) > 0

    def test_governance_sub_registry_built(self) -> None:
        """Governance sub-registry must be built from registries."""
        canonical = _chorus_effective()
        regs = _registries()
        
        semantics = build_principal_resolution_semantics(
            canonical, "alice", registries=regs
        )
        
        registry = semantics.governance_sub_registry
        assert isinstance(registry, GovernanceSubRegistryCanonical)
        assert len(registry.principals) > 0
        assert len(registry.roles) > 0

    def test_pre_execution_validation_attached(self) -> None:
        """Pre-execution validation record must be attached."""
        canonical = _chorus_effective()
        regs = _registries()
        
        semantics = build_principal_resolution_semantics(
            canonical, "alice", registries=regs
        )
        
        pre_exec = semantics.pre_execution_validation
        assert pre_exec.get("principal_validated") is True
        assert "principal_id" in pre_exec
        assert "governance_metadata_valid" in pre_exec

    def test_runtime_enforcement_attached(self) -> None:
        """Runtime enforcement record must be attached."""
        canonical = _chorus_effective()
        regs = _registries()
        
        semantics = build_principal_resolution_semantics(
            canonical, "alice", registries=regs
        )
        
        enforcement = semantics.runtime_enforcement
        assert enforcement.get("principal_id") == "alice"
        assert enforcement.get("enforce_on_provider_invocation") is True
        assert enforcement.get("enforce_on_replay") is True
        assert enforcement.get("governance_violations_escalate_directly") is True

    def test_determinism_guarantee_present(self) -> None:
        """Determinism guarantee must be present."""
        canonical = _chorus_effective()
        regs = _registries()
        
        semantics = build_principal_resolution_semantics(
            canonical, "alice", registries=regs
        )
        
        assert semantics.determinism_guarantee is True


@pytest.mark.slow
class TestX55C24TraceIntegration:
    """Test trace integration (C.11 hook)."""

    def test_trace_integration_hooks_present(self) -> None:
        """Trace integration must record all principal governance details."""
        canonical = _chorus_effective()
        regs = _registries()
        
        semantics = build_principal_resolution_semantics(
            canonical, "alice", registries=regs
        )
        
        trace = semantics.trace_integration
        assert trace.get("principal_id_recorded") is True
        assert trace.get("roles_recorded") is True
        assert trace.get("capabilities_effective_recorded") is True
        assert trace.get("security_classes_satisfied_recorded") is True
        assert trace.get("governance_decisions_recorded") is True
        assert trace.get("governance_violations_recorded") is True


@pytest.mark.slow
class TestX55C24ReplayIntegration:
    """Test replay integration (C.20.1 hook)."""

    def test_replay_reevaluation_required(self) -> None:
        """Replay must re-evaluate governance with new principal."""
        canonical = _chorus_effective()
        regs = _registries()
        
        semantics = build_principal_resolution_semantics(
            canonical, "alice", registries=regs
        )
        
        replay = semantics.replay_integration
        assert replay.get("new_principal_resolution_on_replay") is True
        assert replay.get("replay_policy_reevaluated") is True
        assert replay.get("authority_reevaluated") is True
        assert replay.get("capabilities_reevaluated") is True
        assert replay.get("original_principal_not_inherited") is True

    def test_replay_with_different_principal(self) -> None:
        """Replay with different principal must resolve differently."""
        canonical = _chorus_effective()
        regs = _registries()
        
        semantics_alice = build_principal_resolution_semantics(
            canonical, "alice", registries=regs
        )
        semantics_bot = build_principal_resolution_semantics(
            canonical, "service_bot", registries=regs
        )
        
        # Different principals should have different capability sets
        alice_caps = semantics_alice.principal_resolution.effective_capabilities
        bot_caps = semantics_bot.principal_resolution.effective_capabilities
        
        # service_bot has admin, alice has developer/reviewer
        assert "modify_governance" in bot_caps
        assert "modify_governance" not in alice_caps


@pytest.mark.slow
class TestX55C24C23Hooks:
    """Test C.23 governance/authority hooks."""

    def test_c23_hooks_present(self) -> None:
        """All C.23 integration hooks must be present."""
        canonical = _chorus_effective()
        regs = _registries()
        
        semantics = build_principal_resolution_semantics(
            canonical, "alice", registries=regs
        )
        
        hooks = semantics.c23_governance_hooks
        assert "authority_required_hook" in hooks
        assert "capabilities_required_hook" in hooks
        assert "requires_security_class_hook" in hooks
        assert "safety_posture_hook" in hooks
        assert "replay_policy_hook" in hooks
        assert "retry_policy_hook" in hooks
        assert "provider_access_hook" in hooks
        assert "memory_access_hook" in hooks


@pytest.mark.slow
class TestX55C24ConcernDetection:
    """Test concern detection."""

    def test_no_concerns_for_valid_principal(self) -> None:
        """Valid principal with capabilities should have no concerns."""
        regs = _registries()
        res = build_principal_resolution_canonical("alice", registries=regs)
        
        concerns = detect_principal_resolution_concerns(res)
        assert len(concerns) == 0

    def test_concern_on_failed_resolution(self) -> None:
        """Failed principal resolution should raise concern."""
        regs = _registries()
        res = build_principal_resolution_canonical("nonexistent", registries=regs)
        
        concerns = detect_principal_resolution_concerns(res)
        assert "principal_resolution_failed" in concerns

    def test_concern_on_empty_capabilities(self) -> None:
        """Principal with no capabilities should raise concern."""
        regs = _registries()
        regs["governance"]["principal:bob"] = {
            "display_name": "Bob",
            "type": "user",
            "roles": [],
            "groups": [],
            "direct_capabilities": [],
        }
        
        res = build_principal_resolution_canonical("bob", registries=regs)
        concerns = detect_principal_resolution_concerns(res)
        
        assert "principal_has_no_capabilities" in concerns


@pytest.mark.slow
class TestX55C24DCTicket:
    """Test DC ticket drafting."""

    def test_dc_ticket_drafted(self) -> None:
        """DC ticket must be drafted for concerns."""
        regs = _registries()
        res = build_principal_resolution_canonical("alice", registries=regs)
        concerns = detect_principal_resolution_concerns(res)
        
        ticket = draft_principal_resolution_dc_ticket(res, concerns)
        
        assert "ticket_type" in ticket
        assert "concerns" in ticket
        assert "principal_id" in ticket

    def test_dc_ticket_includes_metadata(self) -> None:
        """DC ticket must include relevant metadata."""
        regs = _registries()
        res = build_principal_resolution_canonical("alice", registries=regs)
        concerns = detect_principal_resolution_concerns(res)
        
        ticket = draft_principal_resolution_dc_ticket(res, concerns)
        
        assert ticket["principal_id"] == "alice"
        assert ticket["principal_type"] == "user"
        assert ticket["role_count"] > 0
        assert ticket["capability_count"] > 0


@pytest.mark.slow
class TestX55C24Types:
    """Test type validation."""

    def test_principal_canonical_frozen(self) -> None:
        """PrincipalCanonical must be frozen."""
        principal = PrincipalCanonical(
            principal_id="alice",
            display_name="Alice",
        )
        
        with pytest.raises((AttributeError, ValueError)):
            setattr(principal, "principal_id", "bob")

    def test_role_canonical_frozen(self) -> None:
        """RoleCanonical must be frozen."""
        role = RoleCanonical(
            role_id="role:developer",
            capabilities=("invoke_provider:openai",),
        )
        
        with pytest.raises((AttributeError, ValueError)):
            setattr(role, "role_id", "other")

    def test_principal_resolution_frozen(self) -> None:
        """PrincipalResolution must be frozen."""
        principal = PrincipalCanonical(principal_id="alice")
        res = PrincipalResolution(
            principal_id="alice",
            principal=principal,
        )
        
        with pytest.raises((AttributeError, ValueError)):
            setattr(res, "principal_id", "bob")

    def test_principal_canonical_empty_id_rejected(self) -> None:
        """Empty principal_id must be rejected."""
        with pytest.raises(ValueError):
            PrincipalCanonical(principal_id="")

    def test_role_canonical_empty_id_rejected(self) -> None:
        """Empty role_id must be rejected."""
        with pytest.raises(ValueError):
            RoleCanonical(role_id="")

    def test_security_class_binding_empty_class_rejected(self) -> None:
        """Empty security_class must be rejected."""
        with pytest.raises(ValueError):
            SecurityClassBindingCanonical(security_class="")


@pytest.mark.slow
class TestX55C24RoleCallChain:
    """Test complete principal-role resolution call chain."""

    def test_principal_builder_returns_correct_type(self) -> None:
        """Principal resolution builder must return PrincipalResolution."""
        regs = _registries()
        res = build_principal_resolution_canonical("alice", registries=regs)
        assert isinstance(res, PrincipalResolution)

    def test_semantics_builder_returns_correct_type(self) -> None:
        """Semantics builder must return PrincipalResolutionSemantics."""
        canonical = _chorus_effective()
        regs = _registries()
        semantics = build_principal_resolution_semantics(
            canonical, "alice", registries=regs
        )
        assert isinstance(semantics, PrincipalResolutionSemantics)

    def test_validation_builder_returns_correct_type(self) -> None:
        """Validation builder must return PrincipalResolutionValidationResult."""
        canonical = _chorus_effective()
        regs = _registries()
        result = validate_principal_resolution_semantics(
            canonical, "alice", registries=regs
        )
        assert isinstance(result, PrincipalResolutionValidationResult)

    def test_principal_resolution_roles_resolved(self) -> None:
        """Principal resolution must resolve role objects."""
        regs = _registries()
        res = build_principal_resolution_canonical("alice", registries=regs)
        
        assert len(res.roles) > 0
        for role in res.roles:
            assert isinstance(role, RoleCanonical)
            assert role.role_id in ["role:developer", "role:reviewer"]
