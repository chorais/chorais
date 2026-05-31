"""Tests for X.5.5.C.27 Registry Loader Governance & Plugin Security Semantics."""

import pytest

from chord.errors import ChordIRError
from chord.ir.types import ChorusEffectiveIR
from chorais.runtime import (
    RegistryLoaderGovernanceSemantics,
    RegistryLoaderGovernanceValidationResult,
    build_chorus_canonical,
    build_registry_loader_governance_semantics,
    validate_registry_loader_governance_semantics,
)


def _chorus_effective() -> ChorusEffectiveIR:
    return ChorusEffectiveIR(
        name="chorus.c27",
        version="1.0.0",
        assemblies={},
        routing={},
        providers={
            "default": "provider:openai:gpt-4",
        },
        memory={},
        safety={},
        execution={},
        uses=[],
        metadata={
            "governance": {
                "profile": "default",
                "safety_posture": {
                    "forbidden_providers": ["provider:forbidden"],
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
            },
            "provider:forbidden": {
                "id": "provider:forbidden",
                "sensitivity": "restricted",
                "capability_classes_required": ["invoke_provider:forbidden"],
            },
        },
        "governance": {
            "default": {
                "forbidden_providers": ["provider:forbidden"],
                "forbidden_capability_classes": ["invoke_provider:forbidden"],
                "forbidden_security_classes": ["security_class:orchestration.forbidden"],
                "max_provider_sensitivity": "sensitive",
            },
            "principal:loader_admin": {
                "display_name": "Loader Admin",
                "type": "user",
                "roles": ["role:plugin-admin", "role:registry-admin"],
                "direct_capabilities": [
                    "invoke_provider:openai",
                    "manage_registry:plugins",
                    "manage_registry:providers",
                    "manage_registry:security_classes",
                ],
            },
            "principal:loader_basic": {
                "display_name": "Loader Basic",
                "type": "user",
                "roles": ["role:developer"],
                "direct_capabilities": ["invoke_provider:openai"],
            },
            "role:plugin-admin": {
                "display_name": "Plugin Admin",
                "capabilities": ["manage_registry:plugins"],
            },
            "role:registry-admin": {
                "display_name": "Registry Admin",
                "capabilities": ["manage_registry:providers", "manage_registry:security_classes"],
            },
            "role:developer": {
                "display_name": "Developer",
                "capabilities": ["invoke_provider:openai"],
            },
            "security_class:orchestration.developer": {
                "security_class": "security_class:orchestration.developer",
                "satisfied_by_roles": ["role:developer", "role:plugin-admin"],
                "satisfied_by_capabilities": ["invoke_provider:openai"],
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
                "memory_scopes_introduced": ["memory:plugin_ok"],
            }
        },
        "workspace": {
            "provider:openai:gpt-4": {
                "kind": "provider",
                "base_id": "provider:openai:gpt-4",
                "sensitivity": "restricted",
                "requires_security_class": ["security_class:orchestration.developer"],
                "providers_introduced": [],
                "capability_classes_introduced": [],
                "security_classes_introduced": [],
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
class TestC27PluginLoadGovernance:
    def test_plugin_load_accepted_for_authorized_principal(self):
        canonical = build_chorus_canonical(_chorus_effective())
        result = validate_registry_loader_governance_semantics(
            canonical,
            "loader_admin",
            registries=_registries(),
        )
        assert isinstance(result, RegistryLoaderGovernanceValidationResult)
        assert result.is_valid is True
        assert any(item.accepted for item in result.plugin_decisions)

    def test_plugin_load_rejected_when_security_class_missing(self):
        canonical = build_chorus_canonical(_chorus_effective())
        result = validate_registry_loader_governance_semantics(
            canonical,
            "loader_basic",
            registries=_registries(),
        )
        assert result.is_valid is False
        assert any("plugin_load_rejected:plugin:ok" in err for err in result.errors)

    def test_plugin_load_rejected_when_introducing_forbidden_capability(self):
        canonical = build_chorus_canonical(_chorus_effective())
        regs = _registries()
        regs["plugin"]["plugin:bad"] = {
            "kind": "plugin",
            "id": "plugin:bad",
            "display_name": "Bad Plugin",
            "sensitivity": "restricted",
            "requires_security_class": ["security_class:orchestration.plugin-admin"],
            "capability_classes_introduced": ["invoke_provider:forbidden"],
        }
        result = validate_registry_loader_governance_semantics(
            canonical,
            "loader_admin",
            registries=regs,
        )
        assert result.is_valid is False
        assert any("plugin_load_rejected:plugin:bad" in err for err in result.errors)


@pytest.mark.slow
class TestC27WorkspaceGovernance:
    def test_workspace_override_rejected_when_undercutting_std_floor(self):
        canonical = build_chorus_canonical(_chorus_effective())
        regs = _registries()
        regs["workspace"]["provider:openai:gpt-4"] = {
            "kind": "provider",
            "base_id": "provider:openai:gpt-4",
            "sensitivity": "restricted",
            "requires_security_class": [],
        }
        result = validate_registry_loader_governance_semantics(
            canonical,
            "loader_admin",
            registries=regs,
        )
        assert result.is_valid is False
        assert any("workspace_override_rejected:provider:openai:gpt-4" in err for err in result.errors)

    def test_workspace_override_rejected_when_exceeding_ceiling(self):
        canonical = build_chorus_canonical(_chorus_effective())
        regs = _registries()
        regs["workspace"]["provider:openai:gpt-4"] = {
            "kind": "provider",
            "base_id": "provider:openai:gpt-4",
            "sensitivity": "critical",
            "requires_security_class": ["security_class:orchestration.developer"],
        }
        result = validate_registry_loader_governance_semantics(
            canonical,
            "loader_admin",
            registries=regs,
        )
        assert result.is_valid is False
        assert any("workspace_override_rejected:provider:openai:gpt-4" in err for err in result.errors)


@pytest.mark.slow
class TestC27MutationGovernance:
    def test_registry_mutation_rejected_without_capability(self):
        canonical = build_chorus_canonical(_chorus_effective())
        result = validate_registry_loader_governance_semantics(
            canonical,
            "loader_basic",
            registries=_registries(),
        )
        assert result.is_valid is False
        assert any("registry_mutation_denied:modify:providers" in err for err in result.errors)


@pytest.mark.slow
class TestC27SnapshotDeterminism:
    def test_snapshot_is_deterministic(self):
        canonical = build_chorus_canonical(_chorus_effective())
        regs = _registries()
        r1 = validate_registry_loader_governance_semantics(canonical, "loader_admin", registries=regs)
        r2 = validate_registry_loader_governance_semantics(canonical, "loader_admin", registries=regs)
        assert r1.snapshot.snapshot_id == r2.snapshot.snapshot_id
        assert r1.validation_hash == r2.validation_hash

    def test_snapshot_changes_when_registry_changes(self):
        canonical = build_chorus_canonical(_chorus_effective())
        regs_a = _registries()
        regs_b = _registries()
        regs_b["plugin"]["plugin:ok"]["display_name"] = "OK Plugin v2"

        r1 = validate_registry_loader_governance_semantics(canonical, "loader_admin", registries=regs_a)
        r2 = validate_registry_loader_governance_semantics(canonical, "loader_admin", registries=regs_b)
        assert r1.snapshot.snapshot_id != r2.snapshot.snapshot_id


@pytest.mark.slow
class TestC27ReplayAndRuntime:
    def test_build_semantics_requires_validated_snapshot(self):
        canonical = build_chorus_canonical(_chorus_effective())
        semantics = build_registry_loader_governance_semantics(
            canonical,
            "loader_admin",
            registries=_registries(),
        )
        assert isinstance(semantics, RegistryLoaderGovernanceSemantics)
        assert semantics.runtime_enforcement["validated_snapshot_required"] is True
        assert semantics.runtime_enforcement["snapshot_immutable_during_execution"] is True

    def test_build_semantics_fails_when_validation_fails(self):
        canonical = build_chorus_canonical(_chorus_effective())
        with pytest.raises(ChordIRError):
            build_registry_loader_governance_semantics(
                canonical,
                "loader_basic",
                registries=_registries(),
            )

    def test_replay_semantics_requires_same_snapshot_id(self):
        canonical = build_chorus_canonical(_chorus_effective())
        semantics = build_registry_loader_governance_semantics(
            canonical,
            "loader_admin",
            registries=_registries(),
        )
        assert semantics.replay_integration["replay_requires_same_snapshot_id"] is True
        assert semantics.replay_integration["fail_if_snapshot_unavailable_or_changed"] is True


@pytest.mark.slow
class TestC27C26Integration:
    def test_registry_loader_includes_provider_governance_validation(self):
        canonical = build_chorus_canonical(_chorus_effective())
        regs = _registries()
        # break provider access on openai to fail C26 integration path
        regs["provider"]["provider:openai:gpt-4"]["capability_classes_required"] = ["invoke_provider:forbidden"]

        result = validate_registry_loader_governance_semantics(
            canonical,
            "loader_admin",
            registries=regs,
        )
        assert result.is_valid is False
        assert any(err.startswith("provider_governance:") for err in result.errors)
