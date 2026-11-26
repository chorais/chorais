from __future__ import annotations

import json
from pathlib import Path

import pytest

from chorais.execution.admission import RuntimeRegistryHubBuilder
from chorais.execution.registry_version_compatibility_contract import (
    RegistryVersion,
    evaluate_protected_core_version_contract,
)
from chorais.pipes.adapter import PipeAdapter, PipeContext
from chorais.pipes.registry import PipeRegistry
from chorais.core_identity import PROTECTION_PROTECTED_CORE, protected_core_hash_catalog


class _EchoPipe(PipeAdapter):
    def __call__(self, input: object, *, context: PipeContext | None = None) -> object:
        del context
        return input


def _pipe_metadata() -> dict[str, object]:
    return {
        "security_contract": {"trust_level": "authorized"},
        "provenance_contract": {
            "source_type": "workspace",
            "source_id": "test",
            "source_uri": "workspace://test",
        },
    }


def test_protected_core_registration_defaults_contract_and_hash() -> None:
    registry = PipeRegistry()
    registry.register("sanitize", _EchoPipe(), metadata_extensions=_pipe_metadata(), identity_version="1.0")

    entry = registry.get_entry("sanitize")
    protection_contract = dict(entry.metadata_extensions.get("protection_contract") or {})
    identity_contract = dict(entry.metadata_extensions.get("identity_contract") or {})

    assert protection_contract.get("class") == PROTECTION_PROTECTED_CORE
    assert isinstance(identity_contract.get("hash"), str)
    assert len(str(identity_contract.get("hash"))) == 64


def test_protected_core_overwrite_is_blocked() -> None:
    registry = PipeRegistry()
    registry.register("sanitize", _EchoPipe(), metadata_extensions=_pipe_metadata(), identity_version="1.0")

    with pytest.raises(ValueError, match="Protected core overwrite blocked"):
        registry.register("sanitize", _EchoPipe(), metadata_extensions=_pipe_metadata(), identity_version="1.0")


def test_protected_core_version_gazumping_is_blocked() -> None:
    registry = PipeRegistry()
    registry.register("sanitize@1.0", _EchoPipe(), metadata_extensions=_pipe_metadata())

    with pytest.raises(ValueError, match="version gazumping blocked"):
        registry.register("sanitize@1.1", _EchoPipe(), metadata_extensions=_pipe_metadata())


def test_namespace_impersonation_is_blocked() -> None:
    registry = PipeRegistry()
    with pytest.raises(ValueError, match="Namespace impersonation blocked"):
        registry.register(
            "workspace.pipe",
            _EchoPipe(),
            metadata_extensions=_pipe_metadata(),
            namespace="stdlib",
            source="runtime_registry",
         identity_version="1.0")


def test_hub_get_entry_blocks_protected_core_identity_mismatch() -> None:
    hub = RuntimeRegistryHubBuilder().with_pipe_entry("sanitize", _EchoPipe(), identity_version="1.0").build()
    entry = hub.get_registry("pipes").get_entry("sanitize")
    entry.metadata_extensions["identity_contract"]["hash"] = "0" * 64

    with pytest.raises(PermissionError, match="Protected core identity mismatch"):
        hub.get_entry("pipes", "sanitize")


def test_protected_core_version_contract_requires_exact_match() -> None:
    required = RegistryVersion(major=1, minor=0, patch=0)
    candidate = RegistryVersion(major=1, minor=1, patch=0)

    result = evaluate_protected_core_version_contract(required=required, candidate=candidate)
    assert result.compatible is False
    assert result.rejection_reason == "protected_core_version_mismatch"


def test_generated_core_hash_spec_matches_runtime_catalog() -> None:
    spec_path = Path(__file__).resolve().parents[2] / "spec" / "core" / "core-artefact-hashes-v1.json"
    payload = json.loads(spec_path.read_text(encoding="utf-8"))

    assert payload["version"] == "1.0"
    artefacts = payload["artefacts"]

    expected_ids = set(protected_core_hash_catalog())
    expected_artefact_keys = {canonical_id.replace(":", "/", 1) for canonical_id in expected_ids}
    assert expected_artefact_keys.issubset(set(artefacts))

    for key in expected_artefact_keys:
        node = artefacts[key]
        assert isinstance(node.get("identity"), dict)
        assert isinstance(node.get("sha256"), str)
        assert len(str(node.get("sha256"))) == 64
