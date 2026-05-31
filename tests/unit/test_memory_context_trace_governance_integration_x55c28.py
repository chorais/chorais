"""Tests for X.5.5.C.28: Memory, Context & Trace Governance Integration."""

import pytest

from chord.errors import ChordIRError
from chord.ir.types import ChorusEffectiveIR
from chorais.runtime import (
    ContextVisibilityGovernanceCanonical,
    MemoryContextTraceGovernanceSemantics,
    MemoryContextTraceGovernanceValidationResult,
    MemoryScopeGovernanceCanonical,
    TraceRedactionDecisionCanonical,
    build_chorus_canonical,
    build_chorus_memory_context_trace_governance_semantics,
    validate_chorus_memory_context_trace_governance_semantics,
)


def _chorus_effective() -> ChorusEffectiveIR:
    return ChorusEffectiveIR(
        name="chorus.c28",
        version="1.0.0",
        assemblies={},
        routing={},
        providers={
            "default": "provider:openai:gpt-4",
            "sensitive": "provider:internal:sensitive",
        },
        memory={
            "required_scopes": ["memory:shared", "memory:provider_sensitive"],
            "memory:shared": {
                "read_capability_class": "read_memory:shared",
                "write_capability_class": "write_memory:shared",
                "sensitivity_level": "restricted",
                "cleanup_profile": "on_success",
                "requires_security_class": ["security_class:orchestration.developer"],
            },
            "memory:provider_sensitive": {
                "read_capability_class": "read_memory:provider_sensitive",
                "write_capability_class": "write_memory:provider_sensitive",
                "sensitivity_level": "sensitive",
                "cleanup_profile": "always",
                "requires_security_class": ["security_class:orchestration.sensitive-provider"],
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
                        "required_capabilities": [],
                    },
                    "context:sensitive_provider_payload": {
                        "visibility": "sensitive",
                        "required_capabilities": ["read_context:sensitive"],
                        "requires_security_class": ["security_class:orchestration.sensitive-provider"],
                    },
                },
            }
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
            "memory:provider_sensitive": {
                "read_capability_class": "read_memory:provider_sensitive",
                "write_capability_class": "write_memory:provider_sensitive",
                "sensitivity_level": "sensitive",
                "cleanup_profile": "always",
                "requires_security_class": ["security_class:orchestration.sensitive-provider"],
            },
        },
        "context": {
            "context:public_input": {
                "visibility": "public",
            },
            "context:sensitive_provider_payload": {
                "visibility": "sensitive",
                "required_capabilities": ["read_context:sensitive"],
                "requires_security_class": ["security_class:orchestration.sensitive-provider"],
            },
        },
        "governance": {
            "default": {
                "forbidden_providers": [],
                "forbidden_capability_classes": [],
                "forbidden_security_classes": [],
                "max_provider_sensitivity": "critical",
            },
            "principal:memory_admin": {
                "type": "user",
                "display_name": "Memory Admin",
                "roles": ["role:developer", "role:plugin-admin", "role:registry-admin"],
                "direct_capabilities": [
                    "invoke_provider:openai",
                    "invoke_provider:internal_sensitive",
                    "read_memory:shared",
                    "write_memory:shared",
                    "read_memory:provider_sensitive",
                    "write_memory:provider_sensitive",
                    "read_context:sensitive",
                    "trace_visibility:sensitive",
                    "manage_registry:providers",
                    "manage_registry:plugins",
                    "manage_registry:security_classes",
                ],
            },
            "principal:memory_basic": {
                "type": "user",
                "display_name": "Memory Basic",
                "roles": ["role:developer"],
                "direct_capabilities": [
                    "invoke_provider:openai",
                    "read_memory:shared",
                    "write_memory:shared",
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
                    "read_memory:provider_sensitive",
                    "read_context:sensitive",
                ],
            },
            "security_class:orchestration.plugin-admin": {
                "security_class": "security_class:orchestration.plugin-admin",
                "satisfied_by_roles": ["role:plugin-admin"],
                "satisfied_by_capabilities": ["manage_registry:plugins"],
            },
        },
        "plugin": {
            "plugin:ok": {
                "kind": "plugin",
                "id": "plugin:ok",
                "display_name": "OK Plugin",
                "sensitivity": "restricted",
                "requires_security_class": ["security_class:orchestration.plugin-admin"],
                "capability_classes_introduced": ["invoke_provider:openai"],
                "security_classes_introduced": ["security_class:orchestration.developer"],
                "providers_introduced": ["provider:openai:gpt-4"],
                "memory_scopes_introduced": ["memory:shared"],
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
            }
        },
        "registry_mutation": {
            "mutation:providers": {
                "action": "modify",
                "target_kind": "providers",
                "required_capabilities": ["manage_registry:providers"],
                "requires_security_class": ["security_class:orchestration.plugin-admin"],
            }
        },
    }


@pytest.mark.slow
class TestC28CanonicalTypes:
    def test_memory_scope_canonical_validates_cleanup_profile(self):
        item = MemoryScopeGovernanceCanonical(
            scope_id="memory:workspace",
            read_capability_class="read_memory:workspace",
            write_capability_class="write_memory:workspace",
            sensitivity_level="restricted",
            cleanup_profile="on_termination",
        )
        assert item.scope_hash

    def test_context_visibility_canonical_rejects_invalid_visibility(self):
        with pytest.raises(ValueError):
            ContextVisibilityGovernanceCanonical(
                surface_id="context:bad",
                visibility="private",
            )

    def test_trace_redaction_decision_is_deterministic(self):
        d1 = TraceRedactionDecisionCanonical(
            element_id="provider:openai:gpt-4",
            source_kind="provider_output",
            trace_sensitivity="restricted",
            redacted=False,
        )
        d2 = TraceRedactionDecisionCanonical(
            element_id="provider:openai:gpt-4",
            source_kind="provider_output",
            trace_sensitivity="restricted",
            redacted=False,
        )
        assert d1.decision_hash == d2.decision_hash


@pytest.mark.slow
class TestC28PreExecutionValidation:
    def test_validation_passes_for_authorized_principal(self):
        canonical = build_chorus_canonical(_chorus_effective())
        result = validate_chorus_memory_context_trace_governance_semantics(
            canonical,
            "memory_admin",
            registries=_registries(),
        )

        assert isinstance(result, MemoryContextTraceGovernanceValidationResult)
        assert result.is_valid is True
        assert len(result.errors) == 0

    def test_memory_access_denied_when_write_capability_missing(self):
        canonical = build_chorus_canonical(_chorus_effective())
        regs = _registries()
        regs["governance"]["principal:memory_admin"]["direct_capabilities"] = [
            cap
            for cap in regs["governance"]["principal:memory_admin"]["direct_capabilities"]
            if cap != "write_memory:provider_sensitive"
        ]

        result = validate_chorus_memory_context_trace_governance_semantics(
            canonical,
            "memory_admin",
            registries=regs,
        )

        assert result.is_valid is False
        assert any(err.startswith("memory_access_denied:memory:provider_sensitive") for err in result.errors)
        assert "memory_context_governance_failure" in set(result.errors)

    def test_context_access_denied_for_sensitive_surface(self):
        canonical = build_chorus_canonical(_chorus_effective())
        regs = _registries()
        regs["governance"]["principal:memory_basic"]["direct_capabilities"] = [
            "invoke_provider:openai",
            "read_memory:shared",
            "write_memory:shared",
        ]

        result = validate_chorus_memory_context_trace_governance_semantics(
            canonical,
            "memory_basic",
            registries=regs,
        )

        assert result.is_valid is False
        assert any(err.startswith("context_access_denied:context:sensitive_provider_payload") for err in result.errors)


@pytest.mark.slow
class TestC28ReplayRedactionInvariants:
    def test_provider_replay_redaction_invariants_recorded(self):
        canonical = build_chorus_canonical(_chorus_effective())
        result = validate_chorus_memory_context_trace_governance_semantics(
            canonical,
            "memory_admin",
            registries=_registries(),
        )

        invariant_providers = set(result.replay_invariants["provider_require_redaction_on_replay"])
        assert "provider:internal:sensitive" in invariant_providers
        provider_trace = [
            item
            for item in result.trace_redaction_decisions
            if item.source_kind == "provider_output" and item.element_id == "provider:internal:sensitive"
        ][0]
        assert provider_trace.redacted is True

    def test_validation_fails_when_provider_redaction_not_deterministic(self):
        canonical = build_chorus_canonical(_chorus_effective())
        regs = _registries()
        regs["provider"]["provider:internal:sensitive"]["safety_posture"]["deterministic_redaction_supported"] = False

        result = validate_chorus_memory_context_trace_governance_semantics(
            canonical,
            "memory_admin",
            registries=regs,
        )

        assert result.is_valid is False
        assert any(err.startswith("replay_redaction_not_deterministic:provider:provider:internal:sensitive") for err in result.errors)


@pytest.mark.slow
class TestC28BuildSemantics:
    def test_build_semantics_requires_valid_validation(self):
        canonical = build_chorus_canonical(_chorus_effective())
        semantics = build_chorus_memory_context_trace_governance_semantics(
            canonical,
            "memory_admin",
            registries=_registries(),
        )

        assert isinstance(semantics, MemoryContextTraceGovernanceSemantics)
        assert semantics.runtime_enforcement["bypass_retries_on_governance_violation"] is True
        assert semantics.runtime_enforcement["bypass_transitions_on_governance_violation"] is True
        assert semantics.termination_integration["termination_reason"] == "memory_context_governance_failure"

    def test_build_semantics_raises_when_validation_fails(self):
        canonical = build_chorus_canonical(_chorus_effective())
        regs = _registries()
        regs["memory"]["memory:provider_sensitive"]["cleanup_profile"] = "sometimes"

        with pytest.raises(ChordIRError):
            build_chorus_memory_context_trace_governance_semantics(
                canonical,
                "memory_admin",
                registries=regs,
            )


@pytest.mark.slow
class TestC28C27Integration:
    def test_registry_governance_failures_propagate_to_c28(self):
        canonical = build_chorus_canonical(_chorus_effective())
        regs = _registries()
        regs["plugin"]["plugin:ok"]["requires_security_class"] = ["security_class:orchestration.missing"]

        result = validate_chorus_memory_context_trace_governance_semantics(
            canonical,
            "memory_admin",
            registries=regs,
        )

        assert result.is_valid is False
        assert any(err.startswith("registry_governance:") for err in result.errors)
