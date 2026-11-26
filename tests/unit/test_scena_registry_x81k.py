"""X.8.1.K — ScenaRegistry canonicalization tests."""

from __future__ import annotations

import unittest

from chorais.execution.admission import RuntimeRegistryHubBuilder
from chorais.scena.registry import (
    ScenaCapabilityContract,
    ScenaConfig,
    ScenaLifecycleState,
    ScenaMetadataError,
    ScenaNotFoundError,
    ScenaRegistry,
    ScenaTransitionError,
)


def _scena_metadata(*, state: str = "PENDING") -> dict:
    return {
        "governance_contract": {
            "allowed_postures": ["default", "trusted"],
            "retention_policy": {"purge": "manual"},
        },
        "security_contract": {
            "trust_level": "authorized",
            "allow_cross_workspace": False,
        },
        "provenance_contract": {
            "source_type": "workspace",
            "source_id": "workspace:ws-a",
            "workspace_id": "ws-a",
        },
        "federation_contract": {
            "source_id": "workspace:ws-a",
            "source_type": "workspace",
            "source_uri": "workspace://unit",
            "trust_level": "trusted",
            "precedence_policy": "local-default",
            "conflict_policy": "local-default",
            "federation_boundary": "local",
            "extension_points": [],
            "source_lineage": ["workspace:ws-a"],
        },
        "precedence_contract": {
            "layer": "workspace_overlay",
            "source_type": "workspace",
            "overlay_depth": 0,
            "override_flags": {"workspace": True},
            "precedence_policy": "authoritative",
            "federation_precedence": None,
        },
        "scena_lifecycle_contract": {
            "state": state,
            "storage_tier": "HOT",
        },
    }


def _scena_config(run_id: str = "run-001") -> ScenaConfig:
    return ScenaConfig(
        run_id=run_id,
        assembly_id="assembly.alpha",
        parameters_hash="sha256:abc123",
        owner="unit-test",
        version="1.0.0",
        posture="default",
    )


def _scena_caps() -> ScenaCapabilityContract:
    return ScenaCapabilityContract(
        required_providers=frozenset({"openai"}),
        required_personas=frozenset({"analyst"}),
        required_pipes=frozenset({"text.normalize"}),
        required_posture="default",
        supports_streaming=True,
        input_schema="schema:input",
        output_schema="schema:output",
    )


class TestScenaRegistryUnitX81K(unittest.TestCase):
    def test_register_scena_creates_registry_entry(self) -> None:
        reg = ScenaRegistry()
        reg.register(
            "run-001",
            _scena_config(),
            capabilities=_scena_caps(),
            metadata_extensions=_scena_metadata(),
        )

        entry = reg.get_entry("run-001")
        self.assertEqual(entry.id, "run-001")
        self.assertEqual(entry.namespace, "scena")
        self.assertEqual(entry.category.value, "scena")
        self.assertIn("scena_lifecycle_contract", entry.metadata_extensions)
        self.assertIn("capabilities_contract", entry.metadata_extensions)
        self.assertEqual(reg.get("run-001").run_id, "run-001")
        self.assertEqual(reg.get_scena("run-001").assembly_id, "assembly.alpha")

    def test_register_requires_unique_run_id(self) -> None:
        reg = ScenaRegistry()
        reg.register("run-001", _scena_config(), metadata_extensions=_scena_metadata())
        with self.assertRaises(ScenaMetadataError):
            reg.register("run-001", _scena_config(), metadata_extensions=_scena_metadata())

    def test_missing_required_domains_emits_x7c_warning(self) -> None:
        reg = ScenaRegistry()
        reg.register(
            "run-002",
            _scena_config("run-002"),
            metadata_extensions={
                "security_contract": {"trust_level": "authorized"},
            },
        )
        codes = [d.code for d in reg.boundary_diagnostics]
        self.assertTrue(any(code.startswith("X7C") for code in codes))

    def test_invalid_lifecycle_state_is_rejected(self) -> None:
        reg = ScenaRegistry()
        meta = _scena_metadata(state="BROKEN")
        with self.assertRaises(ScenaMetadataError):
            reg.register("run-003", _scena_config("run-003"), metadata_extensions=meta)

    def test_archive_and_purge_follow_allowed_transitions(self) -> None:
        reg = ScenaRegistry()
        reg.register("run-004", _scena_config("run-004"), metadata_extensions=_scena_metadata())

        with self.assertRaises(ScenaTransitionError):
            reg.archive_scena("run-004")

        entry = reg.get_entry("run-004")
        entry.metadata_extensions["scena_lifecycle_contract"]["state"] = ScenaLifecycleState.ACTIVE.value
        with self.assertRaises(ScenaTransitionError):
            reg.archive_scena("run-004")

        entry.metadata_extensions["scena_lifecycle_contract"]["state"] = ScenaLifecycleState.GREEN_END.value
        reg.archive_scena("run-004")
        self.assertEqual(
            entry.metadata_extensions["scena_lifecycle_contract"]["state"],
            ScenaLifecycleState.ARCHIVED.value,
        )
        self.assertEqual(
            entry.metadata_extensions["scena_lifecycle_contract"]["storage_tier"],
            "WARM",
        )

        reg.purge_scena("run-004")
        with self.assertRaises(ScenaNotFoundError):
            reg.get_scena("run-004")

    def test_promote_requires_archived_state(self) -> None:
        reg = ScenaRegistry()
        reg.register("run-005", _scena_config("run-005"), metadata_extensions=_scena_metadata())
        with self.assertRaises(ScenaTransitionError):
            reg.promote_scena("run-005")

        entry = reg.get_entry("run-005")
        entry.metadata_extensions["scena_lifecycle_contract"]["state"] = ScenaLifecycleState.ARCHIVED.value
        reg.promote_scena("run-005")
        self.assertTrue(entry.metadata_extensions["scena_lifecycle_contract"]["replay_eligible"])


class TestScenaRegistryIntegrationX81K(unittest.TestCase):
    def test_builder_populates_scena_registry_and_hub_get_scena(self) -> None:
        hub = (
            RuntimeRegistryHubBuilder()
            .with_provider("prov", object(), identity_version="1.0")
            .with_memory("mem", object(), identity_version="1.0")
            .with_safety("safe", object(), identity_version="1.0")
            .with_scena_entry(
                "run-101",
                _scena_config("run-101"),
                capabilities=_scena_caps(),
                metadata_extensions=_scena_metadata(),
            )
            .build()
        )

        scena = hub.get_scena("run-101")
        self.assertEqual(scena.run_id, "run-101")
        entry = hub.get_entry("scenas", "run-101")
        self.assertEqual(entry.category.value, "scena")
        self.assertIn("scena_lifecycle_contract", entry.metadata_extensions)

    def test_scenas_are_listed_via_hub_category_surface(self) -> None:
        hub = (
            RuntimeRegistryHubBuilder()
            .with_provider("prov", object(), identity_version="1.0")
            .with_memory("mem", object(), identity_version="1.0")
            .with_safety("safe", object(), identity_version="1.0")
            .with_scena_entry(
                "run-102",
                _scena_config("run-102"),
                metadata_extensions=_scena_metadata(),
            )
            .build()
        )

        entries = hub.list_entries("scenas")
        names = [entry.id for entry in entries]
        self.assertIn("run-102", names)


if __name__ == "__main__":
    unittest.main()
