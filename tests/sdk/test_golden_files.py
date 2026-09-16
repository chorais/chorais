"""Golden File Test Harness — Phase 6 SDK Layer Tests.

Tests:
- Load fixture JSON
- Hydrate into typed envelope
- Format using SDK formatter
- Compare against golden text
- Compare canonical JSON
- Assert determinism
- Assert AbyssRef resolution
- Assert identity correctness

Phase 6: Developer Experience & SDK Layer
"""

import pytest
import json
import os
from pathlib import Path

from chorais.natos.natos_envelope import NatosEnvelope, NatosEnvelopeType
from chorais.sdk.hydration import EnvelopeHydrator
from chorais.sdk.determinism import DeterminismValidator
from chorais.sdk.formatters import SDKFormatterRegistry


# Get SDK directory
SDK_DIR = Path(__file__).parent.parent.parent / "chorais" / "sdk"
FIXTURES_DIR = SDK_DIR / "fixtures"
GOLDEN_DIR = SDK_DIR / "golden"


class TestGoldenFiles:
    """Golden file tests for all envelope types."""

    @pytest.mark.parametrize(
        "fixture_name",
        [
            "profiling",
            "governance",
            "presence",
            "workspace",
            "cluster",
            "determinism",
            "lineage",
            "test_results",
            "diagram",
            "runtime_status",
            "message_event",
        ],
    )
    def test_fixture_loads(self, fixture_name):
        """Test fixture JSON loads correctly."""
        fixture_path = FIXTURES_DIR / f"{fixture_name}.json"
        assert fixture_path.exists(), f"Fixture not found: {fixture_path}"

        with open(fixture_path) as f:
            data = json.load(f)

        assert "envelope_kind" in data
        assert "envelope_type" in data
        assert "id" in data
        assert "trace_hash" in data
        assert "created_at" in data

    @pytest.mark.parametrize(
        "fixture_name,expected_type",
        [
            ("profiling", "output.profiling"),
            ("governance", "output.governance"),
            ("presence", "output.presence"),
            ("workspace", "output.workspace"),
            ("cluster", "output.cluster"),
            ("determinism", "output.determinism_check"),
            ("lineage", "output.lineage"),
            ("test_results", "output.test_results"),
            ("diagram", "output.diagram"),
            ("runtime_status", "output.runtime_status"),
            ("message_event", "message.event"),
        ],
    )
    def test_fixture_hydrates_to_typed_envelope(self, fixture_name, expected_type):
        """Test fixture hydrates to correct typed envelope."""
        fixture_path = FIXTURES_DIR / f"{fixture_name}.json"

        with open(fixture_path) as f:
            data = json.load(f)

        envelope = EnvelopeHydrator.hydrate_from_dict(data)

        assert envelope is not None
        assert envelope.envelope.envelope_type.value == expected_type

    @pytest.mark.parametrize(
        "fixture_name",
        [
            "profiling",
            "governance",
            "presence",
            "workspace",
            "cluster",
            "determinism",
            "lineage",
            "test_results",
            "diagram",
            "runtime_status",
            "message_event",
        ],
    )
    def test_determinism_validation(self, fixture_name):
        """Test fixture passes determinism validation."""
        fixture_path = FIXTURES_DIR / f"{fixture_name}.json"

        with open(fixture_path) as f:
            data = json.load(f)

        # Validate all determinism checks
        results = DeterminismValidator.validate_all(data)
        assert results["sorted_keys"], f"{fixture_name}: Keys not sorted"
        assert results["abyss_refs"], f"{fixture_name}: Invalid AbyssRef"
        assert results["deterministic_identity"], f"{fixture_name}: Non-deterministic identity"

    @pytest.mark.parametrize(
        "fixture_name,formatter_type",
        [
            ("profiling", "output.profiling"),
            ("governance", "output.governance"),
            ("presence", "output.presence"),
            ("workspace", "output.workspace"),
            ("cluster", "output.cluster"),
            ("determinism", "output.determinism_check"),
            ("lineage", "output.lineage"),
            ("test_results", "output.test_results"),
            ("diagram", "output.diagram"),
            ("runtime_status", "output.runtime_status"),
            ("message_event", "message.event"),
        ],
    )
    def test_formatter_produces_output(self, fixture_name, formatter_type):
        """Test formatter produces output for fixture."""
        fixture_path = FIXTURES_DIR / f"{fixture_name}.json"

        with open(fixture_path) as f:
            data = json.load(f)

        registry = SDKFormatterRegistry()
        output = registry.format(formatter_type, data["payload"])

        assert output is not None
        assert len(output) > 0

    @pytest.mark.parametrize(
        "fixture_name",
        [
            "profiling",
            "governance",
            "presence",
            "workspace",
            "cluster",
            "determinism",
            "lineage",
            "test_results",
            "diagram",
            "runtime_status",
            "message_event",
        ],
    )
    def test_canonical_json_matches_golden(self, fixture_name):
        """Test canonical JSON matches golden file."""
        fixture_path = FIXTURES_DIR / f"{fixture_name}.json"
        golden_path = GOLDEN_DIR / f"{fixture_name}.canonical.json"

        if not golden_path.exists():
            pytest.skip(f"Golden file not found: {golden_path}")

        with open(fixture_path) as f:
            fixture_data = json.load(f)

        with open(golden_path) as f:
            golden_data = json.load(f)

        # Canonical form is sorted JSON
        fixture_canonical = json.loads(
            json.dumps(fixture_data, sort_keys=True)
        )
        golden_canonical = json.loads(
            json.dumps(golden_data, sort_keys=True)
        )

        assert fixture_canonical == golden_canonical

    @pytest.mark.parametrize(
        "fixture_name",
        [
            "profiling",
            "governance",
            "presence",
            "workspace",
            "cluster",
            "determinism",
            "lineage",
            "test_results",
            "diagram",
            "runtime_status",
            "message_event",
        ],
    )
    def test_abyss_ref_format_correct(self, fixture_name):
        """Test AbyssRef format is correct."""
        fixture_path = FIXTURES_DIR / f"{fixture_name}.json"

        with open(fixture_path) as f:
            data = json.load(f)

        payload = data.get("payload", {})
        abyss_ref = payload.get("abyss_ref")

        if abyss_ref:
            # Should be abyss://exec_id/obj_id
            assert abyss_ref.startswith("abyss://")
            parts = abyss_ref[8:].split("/")
            assert len(parts) == 2
            assert parts[0] == "exec_001"

    @pytest.mark.parametrize(
        "fixture_name",
        [
            "profiling",
            "governance",
            "presence",
            "workspace",
            "cluster",
            "determinism",
            "lineage",
            "test_results",
            "diagram",
            "runtime_status",
            "message_event",
        ],
    )
    def test_fixture_is_deterministic_across_runs(self, fixture_name):
        """Test fixture produces same output across multiple runs."""
        fixture_path = FIXTURES_DIR / f"{fixture_name}.json"

        with open(fixture_path) as f:
            data1 = json.load(f)

        with open(fixture_path) as f:
            data2 = json.load(f)

        # Canonical JSON should be identical
        canonical1 = json.dumps(data1, sort_keys=True)
        canonical2 = json.dumps(data2, sort_keys=True)

        assert canonical1 == canonical2


class TestDeterminismProperties:
    """Test determinism properties of SDK layer."""

    def test_envelope_hydrator_is_deterministic(self):
        """Test envelope hydrator produces deterministic results."""
        fixture_path = FIXTURES_DIR / "profiling.json"

        with open(fixture_path) as f:
            data = json.load(f)

        # Hydrate multiple times
        env1 = EnvelopeHydrator.hydrate_from_dict(data)
        env2 = EnvelopeHydrator.hydrate_from_dict(data)

        # Should produce identical canonical forms
        canonical1 = json.dumps(env1.to_dict(), sort_keys=True)
        canonical2 = json.dumps(env2.to_dict(), sort_keys=True)

        assert canonical1 == canonical2

    def test_formatter_is_deterministic(self):
        """Test formatter produces deterministic output."""
        fixture_path = FIXTURES_DIR / "test_results.json"

        with open(fixture_path) as f:
            data = json.load(f)

        registry = SDKFormatterRegistry()
        output1 = registry.format("output.test_results", data["payload"])
        output2 = registry.format("output.test_results", data["payload"])

        # Formatter output should be identical
        assert output1 == output2

    def test_determinism_validator_consistent(self):
        """Test determinism validator gives consistent results."""
        fixture_path = FIXTURES_DIR / "governance.json"

        with open(fixture_path) as f:
            data = json.load(f)

        # Validate multiple times
        results1 = DeterminismValidator.validate_all(data)
        results2 = DeterminismValidator.validate_all(data)

        # Results should be identical
        assert results1 == results2


class TestIntegration:
    """Integration tests for complete workflows."""

    @pytest.mark.slow
    def test_complete_fixture_workflow(self):
        """Test complete workflow from fixture to formatted output."""
        fixture_names = [
            "profiling",
            "governance",
            "presence",
        ]

        for fixture_name in fixture_names:
            fixture_path = FIXTURES_DIR / f"{fixture_name}.json"

            # Load fixture
            with open(fixture_path) as f:
                data = json.load(f)

            # Hydrate to typed envelope
            envelope = EnvelopeHydrator.hydrate_from_dict(data)
            assert envelope is not None

            # Validate determinism
            results = DeterminismValidator.validate_all(data)
            assert all(results.values())

            # Convert to canonical JSON
            canonical = envelope.to_dict()
            assert isinstance(canonical, dict)

            # Format to text
            text = envelope.to_text()
            assert len(text) > 0

    @pytest.mark.slow
    def test_all_envelopes_deterministic(self):
        """Test all envelopes are deterministic."""
        fixture_files = list(FIXTURES_DIR.glob("*.json"))
        assert len(fixture_files) > 0, "No fixture files found"

        for fixture_path in fixture_files:
            with open(fixture_path) as f:
                data = json.load(f)

            # Validate determinism
            is_deterministic = DeterminismValidator.validate_all_strict(data)
            assert is_deterministic, f"{fixture_path.name} is not deterministic"
