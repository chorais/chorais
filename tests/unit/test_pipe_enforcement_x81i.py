"""X.8.1.I — governance, security, and compatibility enforcement for pipes."""

from __future__ import annotations

import unittest

from chorais.execution.admission import RuntimeRegistryHubBuilder
from chorais.pipes.adapter import (
    PipeCompatibilityError,
    PipeGovernanceError,
    PipeSecurityError,
)
from chorais.pipes.registry import PipeCapabilityContract, PipeRegistry


class _Pipe:
    def __call__(self, input, *, context=None):
        del context
        return input


class _ProviderAdapter:
    pass


class _MemoryAdapter:
    pass


class _SafetyAdapter:
    pass


def _make_hub(pipe_registry: PipeRegistry):
    builder = RuntimeRegistryHubBuilder()
    builder.with_provider("prov", _ProviderAdapter(), identity_version="1.0")
    builder.with_memory("mem", _MemoryAdapter(), identity_version="1.0")
    builder.with_safety("safe", _SafetyAdapter(), identity_version="1.0")
    builder.with_registry("pipes", pipe_registry)
    return builder.build()


def _base_metadata() -> dict:
    return {
        "security_contract": {
            "trust_level": "trusted",
            "sandboxed": True,
            "allow_cross_workspace": True,
        },
        "provenance_contract": {
            "source_type": "workspace",
            "source_id": "workspace:ws-a",
            "workspace_id": "ws-a",
        },
        "governance_contract": {
            "pipe_constraints": {
                "usage_scopes": {"workspaces": ["ws-a", "ws-b"]},
            }
        },
        "runtime_context": {
            "posture": "default",
            "workspace_id": "ws-a",
            "execution_environment": "default",
        },
        "compatibility_context": {},
    }


class TestPipeGovernanceEnforcementX81I(unittest.TestCase):
    def test_blocks_network_side_effect_in_strict_posture(self) -> None:
        reg = PipeRegistry()
        caps = PipeCapabilityContract(
            input_schema="text/plain",
            output_schema="text/plain",
            side_effects=["io:network"],
            tags={"transform"},
        )
        meta = _base_metadata()
        meta["runtime_context"]["posture"] = "strict"
        reg.register("pipe.strict", _Pipe(), capabilities=caps, metadata_extensions=meta, identity_version="1.0")

        hub = _make_hub(reg)
        with self.assertRaises(PipeGovernanceError):
            hub.get_pipe("pipe.strict")

        diags = hub.collect_boundary_diagnostics()
        self.assertTrue(any(d.code == "X7B20" for d in diags))

    def test_blocks_experimental_pipe_in_production(self) -> None:
        reg = PipeRegistry()
        caps = PipeCapabilityContract(
            input_schema="text/plain",
            output_schema="text/plain",
            side_effects=[],
            tags={"experimental"},
        )
        meta = _base_metadata()
        meta["runtime_context"].update({"environment": "production", "scena_tags": ["production"]})
        reg.register("pipe.experimental", _Pipe(), capabilities=caps, metadata_extensions=meta, identity_version="1.0")

        hub = _make_hub(reg)
        with self.assertRaises(PipeGovernanceError):
            hub.get_entry("pipes", "pipe.experimental")

        diags = hub.collect_boundary_diagnostics()
        self.assertTrue(any(d.code == "X7B21" for d in diags))


class TestPipeSecurityEnforcementX81I(unittest.TestCase):
    def test_blocks_untrusted_plugin_in_high_trust_scena(self) -> None:
        reg = PipeRegistry()
        caps = PipeCapabilityContract(input_schema="x", output_schema="x")
        meta = _base_metadata()
        meta["security_contract"]["trust_level"] = "untrusted"
        meta["security_contract"]["high_trust_scena"] = True
        meta["provenance_contract"].update({"source_type": "plugin", "source_id": "plugin:bad"})
        reg.register("pipe.plugin", _Pipe(), capabilities=caps, metadata_extensions=meta, identity_version="1.0")

        hub = _make_hub(reg)
        with self.assertRaises(PipeSecurityError):
            hub.get_pipe("pipe.plugin")

        diags = hub.collect_boundary_diagnostics()
        self.assertTrue(any(d.code == "X7B30" for d in diags))

    def test_blocks_network_pipe_unsandboxed_in_restricted_env(self) -> None:
        reg = PipeRegistry()
        caps = PipeCapabilityContract(
            input_schema="x",
            output_schema="x",
            side_effects=["io:network"],
        )
        meta = _base_metadata()
        meta["security_contract"]["sandboxed"] = False
        meta["runtime_context"]["execution_environment"] = "restricted"
        reg.register("pipe.unsandboxed", _Pipe(), capabilities=caps, metadata_extensions=meta, identity_version="1.0")

        hub = _make_hub(reg)
        with self.assertRaises(PipeSecurityError):
            hub.get_pipe("pipe.unsandboxed")

        diags = hub.collect_boundary_diagnostics()
        self.assertTrue(any(d.code == "X7B31" for d in diags))


class TestPipeCompatibilityEnforcementX81I(unittest.TestCase):
    def test_detects_input_schema_mismatch(self) -> None:
        reg = PipeRegistry()
        caps = PipeCapabilityContract(input_schema="schema:a", output_schema="schema:b")
        meta = _base_metadata()
        meta["compatibility_context"] = {"upstream_output_schema": "schema:z"}
        reg.register("pipe.input_mismatch", _Pipe(), capabilities=caps, metadata_extensions=meta, identity_version="1.0")

        hub = _make_hub(reg)
        with self.assertRaises(PipeCompatibilityError):
            hub.get_pipe("pipe.input_mismatch")

        diags = hub.collect_boundary_diagnostics()
        self.assertTrue(any(d.code == "X7B40" for d in diags))

    def test_detects_output_schema_mismatch(self) -> None:
        reg = PipeRegistry()
        caps = PipeCapabilityContract(input_schema="schema:a", output_schema="schema:b")
        meta = _base_metadata()
        meta["compatibility_context"] = {"downstream_input_schema": "schema:next"}
        reg.register("pipe.output_mismatch", _Pipe(), capabilities=caps, metadata_extensions=meta, identity_version="1.0")

        hub = _make_hub(reg)
        with self.assertRaises(PipeCompatibilityError):
            hub.get_pipe("pipe.output_mismatch")

        diags = hub.collect_boundary_diagnostics()
        self.assertTrue(any(d.code == "X7B41" for d in diags))

    def test_detects_streaming_mode_mismatch(self) -> None:
        reg = PipeRegistry()
        caps = PipeCapabilityContract(input_schema="schema:a", output_schema="schema:b", supports_streaming=False)
        meta = _base_metadata()
        meta["compatibility_context"] = {"streaming_mode": True}
        reg.register("pipe.streaming_mismatch", _Pipe(), capabilities=caps, metadata_extensions=meta, identity_version="1.0")

        hub = _make_hub(reg)
        with self.assertRaises(PipeCompatibilityError):
            hub.get_pipe("pipe.streaming_mismatch")

        diags = hub.collect_boundary_diagnostics()
        self.assertTrue(any(d.code == "X7B42" for d in diags))


class TestNonWeakeningCoverageX81I(unittest.TestCase):
    def test_other_categories_still_resolve(self) -> None:
        reg = PipeRegistry()
        caps = PipeCapabilityContract(input_schema="x", output_schema="x")
        reg.register("pipe.safe", _Pipe(), capabilities=caps, metadata_extensions=_base_metadata(), identity_version="1.0")

        hub = _make_hub(reg)
        provider = hub.get_provider("prov")
        self.assertIsNotNone(provider)
        self.assertIs(hub.get_pipe("pipe.safe"), reg.get("pipe.safe"))


if __name__ == "__main__":
    unittest.main()
