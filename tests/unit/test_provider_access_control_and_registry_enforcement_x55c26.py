"""Tests for X.5.5.C.26: Provider Access Control & Registry Enforcement."""

import pytest

from chord.ir.types import ChorusEffectiveIR
from chorais.runtime import (
    ProviderAccessControlSemantics,
    ProviderAccessControlValidationResult,
    ProviderAccessDecision,
    ProviderAccessRuleCanonical,
    build_chorus_canonical,
    build_chorus_provider_access_control_semantics,
    validate_chorus_provider_access_control_semantics,
)


def _make_chorus_effective_ir() -> ChorusEffectiveIR:
    return ChorusEffectiveIR(
        name="chorus.c26",
        version="1.0.0",
        assemblies={},
        routing={},
        metadata={
            "governance": {
                "profile": "default",
                "safety_posture": {
                    "forbidden_providers": ["provider:blocked"],
                },
            }
        },
        providers={
            "default": "provider:openai:gpt-4",
            "sensitive": "provider:internal:sensitive",
            "critical": "provider:internal:critical",
        },
        memory={},
        safety={},
        execution={},
        uses=[],
    )


def _make_registries() -> dict[str, dict[str, object]]:
    return {
        "provider": {
            "provider:openai:gpt-4": {
                "kind": "provider",
                "id": "provider:openai:gpt-4",
                "display_name": "OpenAI GPT-4",
                "sensitivity": "restricted",
                "capability_classes_required": ["invoke_provider:openai"],
                "authority_required": [],
                "requires_security_class": ["security_class:orchestration.developer"],
                "safety_posture": {
                    "max_retries": 3,
                    "forbid_replay": False,
                    "forbid_sensitive_trace": False,
                },
            },
            "provider:internal:sensitive": {
                "kind": "provider",
                "id": "provider:internal:sensitive",
                "display_name": "Sensitive Internal Provider",
                "sensitivity": "sensitive",
                "capability_classes_required": ["invoke_provider:internal_sensitive"],
                "authority_required": ["role:developer"],
                "requires_security_class": ["security_class:orchestration.sensitive-provider"],
                "safety_posture": {
                    "max_retries": 0,
                    "forbid_replay": True,
                    "forbid_sensitive_trace": True,
                },
            },
            "provider:internal:critical": {
                "kind": "provider",
                "id": "provider:internal:critical",
                "display_name": "Critical Internal Provider",
                "sensitivity": "critical",
                "capability_classes_required": ["invoke_provider:internal_critical"],
                "authority_required": ["role:admin"],
                "requires_security_class": ["security_class:orchestration.sensitive-provider"],
                "safety_posture": {
                    "max_retries": 0,
                    "forbid_replay": True,
                    "forbid_sensitive_trace": True,
                },
            },
            "provider:blocked": {
                "kind": "provider",
                "id": "provider:blocked",
                "display_name": "Blocked Provider",
                "sensitivity": "restricted",
                "capability_classes_required": ["invoke_provider:blocked"],
            },
        },
        "governance": {
            "principal:alice": {
                "type": "user",
                "display_name": "Alice",
                "roles": ["role:developer"],
                "direct_capabilities": ["invoke_provider:openai", "invoke_provider:internal_sensitive"],
            },
            "principal:admin": {
                "type": "user",
                "display_name": "Admin",
                "roles": ["role:developer", "role:admin", "orchestration.admin"],
                "direct_capabilities": [
                    "invoke_provider:openai",
                    "invoke_provider:internal_sensitive",
                    "invoke_provider:internal_critical",
                ],
            },
            "role:developer": {
                "display_name": "Developer",
                "capabilities": ["invoke_provider:openai", "invoke_provider:internal_sensitive"],
            },
            "role:admin": {
                "display_name": "Admin",
                "capabilities": ["invoke_provider:internal_critical"],
            },
            "orchestration.admin": {
                "display_name": "Orchestration Admin Binding",
                "capabilities": ["invoke_provider:internal_critical"],
            },
            "security_class:orchestration.developer": {
                "security_class": "security_class:orchestration.developer",
                "satisfied_by_roles": ["role:developer"],
                "satisfied_by_capabilities": ["invoke_provider:openai"],
            },
            "security_class:orchestration.sensitive-provider": {
                "security_class": "security_class:orchestration.sensitive-provider",
                "satisfied_by_roles": ["role:admin"],
                "satisfied_by_capabilities": ["invoke_provider:internal_sensitive"],
            },
            "security_class:orchestration.admin": {
                "security_class": "security_class:orchestration.admin",
                "satisfied_by_roles": ["orchestration.admin", "role:admin"],
                "satisfied_by_capabilities": ["invoke_provider:internal_critical"],
            },
        },
    }


@pytest.mark.slow
class TestProviderAccessRuleCanonical:
    def test_valid_rule_creation(self):
        rule = ProviderAccessRuleCanonical(
            provider_id="provider:openai:gpt-4",
            sensitivity="restricted",
            capability_classes_required=("invoke_provider:openai",),
        )
        assert rule.provider_id == "provider:openai:gpt-4"
        assert rule.sensitivity == "restricted"
        assert rule.provider_hash

    def test_invalid_sensitivity_rejected(self):
        with pytest.raises(ValueError, match="provider sensitivity"):
            ProviderAccessRuleCanonical(
                provider_id="provider:bad",
                sensitivity="unknown",
            )


@pytest.mark.slow
class TestProviderDecisionCanonical:
    def test_decision_is_deterministic(self):
        d1 = ProviderAccessDecision(
            provider_id="provider:openai:gpt-4",
            principal_id="alice",
            allowed=True,
        )
        d2 = ProviderAccessDecision(
            provider_id="provider:openai:gpt-4",
            principal_id="alice",
            allowed=True,
        )
        assert d1.decision_hash == d2.decision_hash


@pytest.mark.slow
class TestProviderPreExecutionValidation:
    def test_pre_execution_validation_passes_for_authorized_admin(self):
        canonical = build_chorus_canonical(_make_chorus_effective_ir())
        registries = _make_registries()

        result = validate_chorus_provider_access_control_semantics(
            canonical,
            "admin",
            registries=registries,
        )

        assert isinstance(result, ProviderAccessControlValidationResult)
        assert result.pre_execution_allowed is True
        assert len(result.errors) == 0

    def test_pre_execution_validation_fails_for_non_admin_on_critical(self):
        canonical = build_chorus_canonical(_make_chorus_effective_ir())
        registries = _make_registries()

        result = validate_chorus_provider_access_control_semantics(
            canonical,
            "alice",
            registries=registries,
        )

        assert result.pre_execution_allowed is False
        assert any("provider_access_denied:provider:internal:critical" in e for e in result.errors)


@pytest.mark.slow
class TestProviderSensitivityEnforcement:
    def test_restricted_provider_requires_capability_class(self):
        canonical = build_chorus_canonical(_make_chorus_effective_ir())
        registries = _make_registries()

        # Remove openai capability from alice
        registries["governance"]["principal:alice"] = {
            "type": "user",
            "display_name": "Alice",
            "roles": ["role:developer"],
            "direct_capabilities": ["invoke_provider:internal_sensitive"],
        }
        registries["governance"]["role:developer"] = {
            "display_name": "Developer",
            "capabilities": ["invoke_provider:internal_sensitive"],
        }

        result = validate_chorus_provider_access_control_semantics(
            canonical,
            "alice",
            registries=registries,
        )

        assert any("provider:openai:gpt-4" in e for e in result.errors)

    def test_sensitive_provider_requires_security_class(self):
        canonical = build_chorus_canonical(_make_chorus_effective_ir())
        registries = _make_registries()

        # Remove sensitivity binding pathway
        registries["governance"]["security_class:orchestration.sensitive-provider"] = {
            "security_class": "security_class:orchestration.sensitive-provider",
            "satisfied_by_roles": ["role:admin"],
            "satisfied_by_capabilities": [],
        }

        result = validate_chorus_provider_access_control_semantics(
            canonical,
            "alice",
            registries=registries,
        )

        assert result.pre_execution_allowed is False
        assert any("provider:internal:sensitive" in e for e in result.errors)

    def test_critical_provider_requires_admin_binding(self):
        canonical = build_chorus_canonical(_make_chorus_effective_ir())
        registries = _make_registries()

        result = validate_chorus_provider_access_control_semantics(
            canonical,
            "alice",
            registries=registries,
        )

        assert any("provider:internal:critical" in e for e in result.errors)


@pytest.mark.slow
class TestProviderAuthorityAndSecurityFloors:
    def test_authority_required_enforced(self):
        canonical = build_chorus_canonical(_make_chorus_effective_ir())
        registries = _make_registries()

        # Remove role:developer from alice to fail authority on sensitive provider
        registries["governance"]["principal:alice"] = {
            "type": "user",
            "display_name": "Alice",
            "roles": [],
            "direct_capabilities": ["invoke_provider:openai", "invoke_provider:internal_sensitive"],
        }

        result = validate_chorus_provider_access_control_semantics(
            canonical,
            "alice",
            registries=registries,
        )

        assert any("provider:internal:sensitive" in e for e in result.errors)

    def test_security_class_floor_enforced(self):
        canonical = build_chorus_canonical(_make_chorus_effective_ir())
        registries = _make_registries()

        # Break developer security class binding
        registries["governance"]["security_class:orchestration.developer"] = {
            "security_class": "security_class:orchestration.developer",
            "satisfied_by_roles": [],
            "satisfied_by_capabilities": [],
        }

        result = validate_chorus_provider_access_control_semantics(
            canonical,
            "alice",
            registries=registries,
        )

        assert result.pre_execution_allowed is False
        assert any("provider:openai:gpt-4" in e for e in result.errors)


@pytest.mark.slow
class TestProviderSafetyPostureCeilings:
    def test_forbidden_provider_from_governance_safety_posture(self):
        ir = _make_chorus_effective_ir()
        ir.providers["blocked"] = "provider:blocked"
        canonical = build_chorus_canonical(ir)
        registries = _make_registries()

        result = validate_chorus_provider_access_control_semantics(
            canonical,
            "admin",
            registries=registries,
        )

        assert any("provider:blocked" in e for e in result.errors)


@pytest.mark.slow
class TestProviderSemanticsBuild:
    def test_build_semantics_for_admin(self):
        canonical = build_chorus_canonical(_make_chorus_effective_ir())
        registries = _make_registries()

        semantics = build_chorus_provider_access_control_semantics(
            canonical,
            "admin",
            registries=registries,
        )

        assert isinstance(semantics, ProviderAccessControlSemantics)
        assert semantics.pre_execution_validation.pre_execution_allowed is True
        assert semantics.runtime_enforcement["enforce_at_provider_invocation"] is True
        assert semantics.retry_integration["provider_retry_ceilings_enforced"] is True
        assert semantics.replay_integration["replay_principal_revalidated"] is True
        assert semantics.termination_integration["termination_subtype"] == "provider_access_denied"
        assert semantics.error_propagation_integration["provider_governance_violations_bypass_retries"] is True
        assert len(semantics.trace_records) > 0

    def test_build_semantics_fails_when_preexecution_fails(self):
        canonical = build_chorus_canonical(_make_chorus_effective_ir())
        registries = _make_registries()

        with pytest.raises(Exception):
            build_chorus_provider_access_control_semantics(
                canonical,
                "alice",
                registries=registries,
            )

    def test_no_valid_provider_path_reported_as_first_class_reason(self):
        canonical = build_chorus_canonical(_make_chorus_effective_ir())
        registries = _make_registries()

        # Remove all provider invocation capabilities from both direct and role paths.
        registries["governance"]["principal:alice"] = {
            "type": "user",
            "display_name": "Alice",
            "roles": ["role:developer"],
            "direct_capabilities": [],
        }
        registries["governance"]["role:developer"] = {
            "display_name": "Developer",
            "capabilities": [],
        }

        validation = validate_chorus_provider_access_control_semantics(
            canonical,
            "alice",
            registries=registries,
        )
        assert validation.pre_execution_allowed is False
        assert "no_valid_provider_path" in validation.errors


@pytest.mark.slow
class TestReplayPrincipalReevaluation:
    def test_replay_revalidation_differs_by_principal(self):
        canonical = build_chorus_canonical(_make_chorus_effective_ir())
        registries = _make_registries()

        admin_result = validate_chorus_provider_access_control_semantics(
            canonical,
            "admin",
            registries=registries,
        )
        alice_result = validate_chorus_provider_access_control_semantics(
            canonical,
            "alice",
            registries=registries,
        )

        assert admin_result.pre_execution_allowed is True
        assert alice_result.pre_execution_allowed is False
        assert admin_result.validation_hash != alice_result.validation_hash


@pytest.mark.slow
class TestDeterminism:
    def test_validation_deterministic(self):
        canonical = build_chorus_canonical(_make_chorus_effective_ir())
        registries = _make_registries()

        r1 = validate_chorus_provider_access_control_semantics(
            canonical,
            "admin",
            registries=registries,
        )
        r2 = validate_chorus_provider_access_control_semantics(
            canonical,
            "admin",
            registries=registries,
        )

        assert r1.validation_hash == r2.validation_hash

    def test_semantics_deterministic(self):
        canonical = build_chorus_canonical(_make_chorus_effective_ir())
        registries = _make_registries()

        s1 = build_chorus_provider_access_control_semantics(
            canonical,
            "admin",
            registries=registries,
        )
        s2 = build_chorus_provider_access_control_semantics(
            canonical,
            "admin",
            registries=registries,
        )

        assert s1.semantics_hash == s2.semantics_hash
