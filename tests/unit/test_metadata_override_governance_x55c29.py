"""Tests for X.5.5.C.29: Metadata Override Governance."""

import pytest

from chord.errors import ChordIRError
from chord.ir.types import ChorusEffectiveIR
from chorais.runtime import (
    MetadataOverrideDecisionCanonical,
    MetadataOverrideGovernanceSemantics,
    MetadataOverrideGovernanceValidationResult,
    MetadataOverrideRequestCanonical,
    build_chorus_canonical,
    build_metadata_override_governance_semantics,
    validate_metadata_override_governance_semantics,
)


def _chorus_effective() -> ChorusEffectiveIR:
    return ChorusEffectiveIR(
        name="chorus.c29",
        version="1.0.0",
        assemblies={},
        routing={},
        providers={
            "default": "provider:openai:gpt-4",
            "sensitive": "provider:internal:sensitive",
        },
        memory={
            "required_scopes": ["memory:shared"],
            "memory:shared": {
                "read_capability_class": "read_memory:shared",
                "write_capability_class": "write_memory:shared",
                "sensitivity_level": "restricted",
                "cleanup_profile": "on_success",
                "requires_security_class": ["security_class:orchestration.developer"],
            },
        },
        safety={},
        execution={},
        uses=[],
        metadata={
            "governance": {
                "profile": "default",
                "context_surfaces": {
                    "context:public_input": {
                        "visibility": "public",
                    },
                },
                "override_rules": {
                    "retry_policy": {
                        "max_attempts": 2,
                    },
                    "provider_metadata": {
                        "provider_id": "provider:openai:gpt-4",
                        "provider_sensitivity": "restricted",
                    },
                },
            },
            "annotations": {
                "@override": {
                    "trace_metadata": {
                        "trace_sensitivity": "sensitive",
                        "deterministic_redaction_supported": True,
                        "replay_applies": True,
                    }
                }
            },
        },
    )


def _registries() -> dict[str, dict[str, object]]:
    return {
        "provider": {
            "provider:openai:gpt-4": {
                "id": "provider:openai:gpt-4",
                "sensitivity": "restricted",
                "capability_classes_required": ["invoke_provider:openai"],
                "requires_security_class": ["security_class:orchestration.developer"],
                "safety_posture": {
                    "forbid_sensitive_trace": False,
                    "require_redaction_on_replay": False,
                    "deterministic_redaction_supported": True,
                },
            },
            "provider:internal:sensitive": {
                "id": "provider:internal:sensitive",
                "sensitivity": "sensitive",
                "capability_classes_required": ["invoke_provider:internal_sensitive"],
                "authority_required": ["role:developer"],
                "requires_security_class": ["security_class:orchestration.sensitive-provider"],
                "safety_posture": {
                    "forbid_sensitive_trace": True,
                    "require_redaction_on_replay": True,
                    "deterministic_redaction_supported": True,
                },
            },
        },
        "memory": {
            "memory:shared": {
                "read_capability_class": "read_memory:shared",
                "write_capability_class": "write_memory:shared",
                "sensitivity_level": "restricted",
                "cleanup_profile": "on_success",
                "requires_security_class": ["security_class:orchestration.developer"],
            },
        },
        "context": {
            "context:public_input": {
                "visibility": "public",
            },
        },
        "governance": {
            "default": {
                "forbidden_providers": ["provider:forbidden"],
                "forbidden_capability_classes": [],
                "forbidden_security_classes": [],
                "max_provider_sensitivity": "sensitive",
                "forbidden_override_surfaces": [],
                "override_floors": {
                    "minimum_context_visibility": "restricted",
                    "minimum_trace_sensitivity": "restricted",
                },
            },
            "principal:override_admin": {
                "type": "user",
                "display_name": "Override Admin",
                "roles": ["role:developer", "role:plugin-admin", "role:registry-admin"],
                "direct_capabilities": [
                    "invoke_provider:openai",
                    "invoke_provider:internal_sensitive",
                    "read_memory:shared",
                    "write_memory:shared",
                    "read_context:sensitive",
                    "trace_visibility:sensitive",
                    "manage_registry:providers",
                    "manage_registry:plugins",
                    "manage_registry:security_classes",
                    "override_retry_policy",
                    "override_replay_policy",
                    "override_safety_posture",
                    "override_provider_metadata",
                    "override_memory_context",
                    "override_trace_metadata",
                    "override_persona_cluster_defaults",
                ],
            },
            "principal:override_basic": {
                "type": "user",
                "display_name": "Override Basic",
                "roles": ["role:developer"],
                "direct_capabilities": [
                    "invoke_provider:openai",
                    "read_memory:shared",
                    "write_memory:shared",
                    "override_retry_policy",
                ],
            },
            "role:developer": {
                "display_name": "Developer",
                "capabilities": [
                    "invoke_provider:openai",
                    "invoke_provider:internal_sensitive",
                    "read_memory:shared",
                    "write_memory:shared",
                ],
            },
            "role:plugin-admin": {
                "display_name": "Plugin Admin",
                "capabilities": ["manage_registry:plugins"],
            },
            "role:registry-admin": {
                "display_name": "Registry Admin",
                "capabilities": ["manage_registry:providers", "manage_registry:security_classes"],
            },
            "security_class:orchestration.developer": {
                "security_class": "security_class:orchestration.developer",
                "satisfied_by_roles": ["role:developer", "role:plugin-admin"],
                "satisfied_by_capabilities": ["invoke_provider:openai", "read_memory:shared"],
            },
            "security_class:orchestration.sensitive-provider": {
                "security_class": "security_class:orchestration.sensitive-provider",
                "satisfied_by_roles": ["role:developer"],
                "satisfied_by_capabilities": [
                    "invoke_provider:internal_sensitive",
                    "read_context:sensitive",
                ],
            },
            "security_class:orchestration.memory-admin": {
                "security_class": "security_class:orchestration.memory-admin",
                "satisfied_by_roles": ["role:developer"],
                "satisfied_by_capabilities": ["override_memory_context"],
            },
            "security_class:orchestration.trace-admin": {
                "security_class": "security_class:orchestration.trace-admin",
                "satisfied_by_roles": ["role:developer"],
                "satisfied_by_capabilities": ["override_trace_metadata"],
            },
            "security_class:orchestration.admin": {
                "security_class": "security_class:orchestration.admin",
                "satisfied_by_roles": ["role:registry-admin"],
                "satisfied_by_capabilities": ["override_safety_posture"],
            },
            "override_registry": {
                "override_rules": {
                    "retry_policy": {
                        "max_attempts": 3,
                    },
                    "replay_policy": {
                        "allow_replay": False,
                    },
                    "provider_metadata": {
                        "provider_id": "provider:openai:gpt-4",
                        "provider_sensitivity": "restricted",
                    },
                    "trace_metadata": {
                        "trace_sensitivity": "restricted",
                        "replay_applies": True,
                        "deterministic_redaction_supported": True,
                    },
                },
            },
        },
        "plugin": {
            "plugin:ok": {
                "kind": "plugin",
                "id": "plugin:ok",
                "display_name": "OK Plugin",
                "sensitivity": "restricted",
                "requires_security_class": ["security_class:orchestration.developer"],
                "capability_classes_introduced": ["invoke_provider:openai"],
                "security_classes_introduced": ["security_class:orchestration.developer"],
                "providers_introduced": ["provider:openai:gpt-4"],
                "memory_scopes_introduced": ["memory:shared"],
                "override_rules": {
                    "memory_context": {
                        "context_visibility": "restricted",
                    }
                },
            }
        },
        "workspace": {
            "provider:openai:gpt-4": {
                "kind": "provider",
                "base_id": "provider:openai:gpt-4",
                "sensitivity": "restricted",
                "requires_security_class": ["security_class:orchestration.developer"],
            }
        },
        "stdlib": {
            "provider:openai:gpt-4": {
                "kind": "provider",
                "sensitivity": "restricted",
                "requires_security_class": ["security_class:orchestration.developer"],
            },
            "override_floors": {
                "minimum_context_visibility": "restricted",
                "minimum_trace_sensitivity": "restricted",
            },
        },
        "registry_mutation": {
            "mutation:providers": {
                "action": "modify",
                "target_kind": "providers",
                "required_capabilities": ["manage_registry:providers"],
                "requires_security_class": ["security_class:orchestration.developer"],
            }
        },
    }


@pytest.mark.slow
class TestC29CanonicalTypes:
    def test_override_request_is_deterministic(self):
        r1 = MetadataOverrideRequestCanonical(
            request_id="chorus:x:retry_policy",
            layer="chorus",
            surface="retry_policy",
            target_id="x",
            required_capability_class="override_retry_policy",
            override_payload={"max_attempts": 2},
        )
        r2 = MetadataOverrideRequestCanonical(
            request_id="chorus:x:retry_policy",
            layer="chorus",
            surface="retry_policy",
            target_id="x",
            required_capability_class="override_retry_policy",
            override_payload={"max_attempts": 2},
        )
        assert r1.request_hash == r2.request_hash

    def test_override_decision_hash_is_deterministic(self):
        d1 = MetadataOverrideDecisionCanonical(
            request_id="r1",
            layer="chorus",
            surface="retry_policy",
            accepted=True,
            precedence_rank=2,
        )
        d2 = MetadataOverrideDecisionCanonical(
            request_id="r1",
            layer="chorus",
            surface="retry_policy",
            accepted=True,
            precedence_rank=2,
        )
        assert d1.decision_hash == d2.decision_hash


@pytest.mark.slow
class TestC29Validation:
    def test_validation_passes_for_authorized_principal(self):
        canonical = build_chorus_canonical(_chorus_effective())
        result = validate_metadata_override_governance_semantics(
            canonical,
            "override_admin",
            registries=_registries(),
        )

        assert isinstance(result, MetadataOverrideGovernanceValidationResult)
        assert result.is_valid is True
        assert len(result.errors) == 0
        assert "retry_policy" in result.effective_overrides
        assert "trace_metadata" in result.effective_overrides

    def test_override_denied_when_capability_missing(self):
        canonical = build_chorus_canonical(_chorus_effective())
        result = validate_metadata_override_governance_semantics(
            canonical,
            "override_basic",
            registries=_registries(),
        )

        assert result.is_valid is False
        assert any(err.startswith("metadata_override_denied:") for err in result.errors)

    def test_override_denied_when_ceiling_forbids_surface(self):
        canonical = build_chorus_canonical(_chorus_effective())
        regs = _registries()
        regs["governance"]["default"]["forbidden_override_surfaces"] = ["trace_metadata"]

        result = validate_metadata_override_governance_semantics(
            canonical,
            "override_admin",
            registries=regs,
        )

        assert result.is_valid is False
        assert any("override_surface_forbidden_by_org_ceiling" in err for err in result.errors)


@pytest.mark.slow
class TestC29FloorsAndReplay:
    def test_memory_context_override_cannot_lower_floor(self):
        canonical = build_chorus_canonical(_chorus_effective())
        regs = _registries()
        regs["governance"]["override_registry"]["override_rules"] = {
            "memory_context": {
                "context_visibility": "public",
            }
        }

        result = validate_metadata_override_governance_semantics(
            canonical,
            "override_admin",
            registries=regs,
        )

        assert result.is_valid is False
        assert any("override_lowers_context_visibility_floor" in err for err in result.errors)

    def test_replay_override_denied_when_redaction_not_deterministic(self):
        canonical = build_chorus_canonical(_chorus_effective())
        regs = _registries()
        regs["governance"]["override_registry"]["override_rules"] = {
            "replay_policy": {
                "replay_applies": True,
                "deterministic_redaction_supported": False,
            }
        }

        result = validate_metadata_override_governance_semantics(
            canonical,
            "override_admin",
            registries=regs,
        )

        assert result.is_valid is False
        assert any("replay_override_denied" in err for err in result.errors)


@pytest.mark.slow
class TestC29BuildSemantics:
    def test_build_semantics_contains_runtime_and_replay_enforcement(self):
        canonical = build_chorus_canonical(_chorus_effective())
        semantics = build_metadata_override_governance_semantics(
            canonical,
            "override_admin",
            registries=_registries(),
        )

        assert isinstance(semantics, MetadataOverrideGovernanceSemantics)
        assert semantics.runtime_enforcement["bypass_retries_on_governance_violation"] is True
        assert semantics.runtime_enforcement["bypass_transitions_on_governance_violation"] is True
        assert semantics.replay_integration["replay_denied_reason"] == "replay_override_denied"

    def test_build_semantics_raises_on_invalid_overrides(self):
        canonical = build_chorus_canonical(_chorus_effective())
        regs = _registries()
        regs["governance"]["default"]["forbidden_override_surfaces"] = ["retry_policy"]

        with pytest.raises(ChordIRError):
            build_metadata_override_governance_semantics(
                canonical,
                "override_admin",
                registries=regs,
            )


@pytest.mark.slow
class TestC29C26C27C28Integration:
    def test_c29_surfaces_dependency_failures_from_c28(self):
        canonical = build_chorus_canonical(_chorus_effective())
        regs = _registries()
        regs["memory"]["memory:shared"]["cleanup_profile"] = "sometimes"

        result = validate_metadata_override_governance_semantics(
            canonical,
            "override_admin",
            registries=regs,
        )

        assert result.is_valid is False
        assert any(err.startswith("memory_context_governance:") for err in result.errors)
