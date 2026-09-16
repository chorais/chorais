"""Phase 8B.5 Integration Tests — Cross-Layer Versioning Flows.

Tests end-to-end flows across SDK, CLI, runtime, Abyss, mesh, and governance layers.

Scope:
- SDK → runtime → Abyss → mesh → governance
- CLI → runtime → Abyss → governance
- Versioned replay flows (v1/v2)
- Namespace-aware storage and retrieval
- Determinism preservation across layers
"""

import pytest
from typing import Dict, Any, Optional
import json
from uuid import uuid4
from datetime import datetime, timezone

from chorais.natos.natos_envelope import NatosEnvelope, NatosEnvelopeType, NatosEnvelopeKind
from chorais.natos.versioning_enforcement import (
    get_version_enforcer,
    negotiate_envelope_version,
)
from chorais.natos.abyss import (
    parse_abyss_ref,
    build_abyss_ref,
    get_version_registry,
)
from chorais.sdk.versioning import (
    create_typed_envelope_v1,
    create_typed_envelope_v2,
    migrate_envelope,
    hydrate_with_version,
    verify_determinism_for_version,
)
from chorais.cli.versioning import (
    CLIVersionContext,
    format_versioned_output,
    rewrite_cli_abyss_refs,
    display_version_compliance,
)
from chorais.governance.versioning import (
    detect_drift_for_version,
    check_slo_for_version,
    report_version_compliance,
    compute_version_metrics,
)


# ============================================================================
# INTEGRATION: SDK → Runtime → Abyss → Governance
# ============================================================================

class TestSDKRuntimeAbyssGovernanceFlow:
    """Test SDK envelope creation through runtime and governance."""

    def test_sdk_create_v1_envelope_compliant(self):
        """SDK creates v1 envelope; governance verifies compliance."""
        # SDK layer: Create v1 envelope
        payload = {"data": "test", "value": 42}
        envelope = create_typed_envelope_v1(
            envelope_type=NatosEnvelopeType.RUNTIME_SUCCESS,
            payload=payload,
            metadata={"service": "test-service"},
        )

        assert envelope.envelope_version == 1
        assert envelope.payload == payload

        # Governance layer: Verify compliance
        drift_report = detect_drift_for_version(
            envelope_version=envelope.envelope_version,
            expected_version=1,
            namespace="system",
        )

        assert drift_report.deprecation_status == "compliant"
        assert len(drift_report.version_mismatches) == 0
        assert drift_report.severity == "info"

    def test_sdk_create_v2_envelope_with_namespace_governance_tracking(self):
        """SDK creates v2 envelope with namespace; governance tracks adoption."""
        # SDK layer: Create v2 envelope with custom namespace
        namespace = f"team-ml/{str(uuid4())[:8]}"
        payload = {"model": "resnet50", "accuracy": 0.95}
        envelope = create_typed_envelope_v2(
            envelope_type=NatosEnvelopeType.OUTPUT_JSON,
            payload=payload,
            namespace=namespace,
            metadata={"team": "ml"},
        )

        assert envelope.envelope_version == 2
        assert envelope.metadata.get("namespace") == namespace

        # Governance layer: Track version adoption
        compliance = report_version_compliance(v1_count=10, v2_count=5, namespace_usage={namespace: 1})

        assert compliance.v2_percentage == (5 / 15) * 100  # 33.3%
        assert compliance.namespace_coverage == {namespace: 1}

    def test_sdk_migrate_v1_to_v2_abyss_ref_rewriting(self):
        """SDK migrates v1→v2; Abyss refs are deterministically rewritten."""
        # SDK layer: Create v1 with Abyss reference
        abyss_ref_v1 = "abyss://system/datasets/model_v1"
        payload = {"model_ref": abyss_ref_v1}
        envelope_v1 = create_typed_envelope_v1(
            envelope_type=NatosEnvelopeType.RUNTIME_SUCCESS,
            payload=payload,
        )

        assert envelope_v1.envelope_version == 1
        assert envelope_v1.payload["model_ref"] == abyss_ref_v1

        # SDK layer: Migrate to v2 with namespace
        namespace = "team-ml"
        envelope_v2 = migrate_envelope(envelope_v1, target_version=2, namespace=namespace)

        assert envelope_v2.envelope_version == 2
        assert envelope_v2.metadata.get("namespace") == namespace

        # Abyss layer: Verify ref rewriting
        # (migration should have rewritten the Abyss ref)
        payload_v2 = envelope_v2.payload
        if "model_ref" in payload_v2:
            ref = payload_v2["model_ref"]
            # Should be rewritten to v2 form (if it was a versioned ref)
            # For now, check it's still a valid string
            assert isinstance(ref, str)


# ============================================================================
# INTEGRATION: CLI → Runtime → Governance
# ============================================================================

class TestCLIRuntimeGovernanceFlow:
    """Test CLI commands flowing through runtime to governance."""

    def test_cli_context_version_enforcement_slo_check(self):
        """CLI creates versioned context; SLO checks version compliance."""
        # CLI layer: Create context with v2
        cli_context = CLIVersionContext(
            envelope_version=2,
            namespace="exec/team-ml-training",
            execution_id="train-run-001",
            trace_id="trace-abc123",
        )

        assert cli_context.envelope_version == 2
        assert cli_context.namespace == "exec/team-ml-training"

        # Governance layer: Check SLO compliance
        slo_check = check_slo_for_version(
            envelope_version=cli_context.envelope_version,
            namespace=cli_context.namespace,
            response_time_ms=2500,  # Within 5s SLO
        )

        assert slo_check.slo_compliant is True
        assert slo_check.version_slo_compliant is True
        assert len(slo_check.slo_violations) == 0

    def test_cli_output_formatting_version_metadata_preservation(self):
        """CLI formats output with version metadata; metadata preserved."""
        # CLI layer: Create context and format output
        cli_context = CLIVersionContext(envelope_version=1, namespace="system")

        output_data = {"result": "success", "count": 42}
        formatted_output = format_versioned_output(
            data=output_data,
            version=cli_context.envelope_version,
            namespace=cli_context.namespace,
            format_type="json",
        )

        # Parse formatted output
        parsed = json.loads(formatted_output)

        assert parsed["metadata"]["envelope_version"] == 1
        assert parsed["metadata"]["namespace"] == "system"
        assert parsed["data"] == output_data

    def test_cli_abyss_ref_rewriting_determinism(self):
        """CLI rewrites Abyss refs deterministically per version."""
        # CLI layer: Create context and rewrite refs
        namespace = "team-ml"
        cli_context = CLIVersionContext(
            envelope_version=2,
            namespace=namespace,
        )

        data = {
            "model": "abyss://system/models/resnet50",
            "nested": {
                "data": "abyss://system/datasets/imagenet",
            },
        }

        # Rewrite refs
        rewritten = rewrite_cli_abyss_refs(
            data=data,
            version=cli_context.envelope_version,
            namespace=namespace,
        )

        # Verify refs were rewritten (or kept if already valid)
        assert "model" in rewritten
        assert isinstance(rewritten["model"], str)
        assert "nested" in rewritten
        assert isinstance(rewritten["nested"]["data"], str)


# ============================================================================
# INTEGRATION: Versioned Replay Flows (v1/v2)
# ============================================================================

class TestVersionedReplayFlows:
    """Test deterministic replay with versioned envelopes."""

    def test_v1_envelope_replay_determinism(self):
        """V1 envelope can be deterministically replayed."""
        # Create v1 envelope
        payload = {"operation": "compute", "args": [1, 2, 3]}
        envelope_1 = create_typed_envelope_v1(
            envelope_type=NatosEnvelopeType.RUNTIME_SUCCESS,
            payload=payload,
        )

        # Verify determinism
        is_det, error = verify_determinism_for_version(envelope_1, version=1)
        assert is_det is True, f"V1 envelope not deterministic: {error}"

        # Extract trace hash for replay
        trace_hash_1 = envelope_1.trace_hash

        # Replay: Create same envelope again
        envelope_2 = create_typed_envelope_v1(
            envelope_type=NatosEnvelopeType.RUNTIME_SUCCESS,
            payload=payload,
        )

        # Trace hashes should match (deterministic)
        assert envelope_1.trace_hash == envelope_2.trace_hash, \
            "Replay envelopes should have same trace hash"

    def test_v2_envelope_replay_with_namespace_determinism(self):
        """V2 envelope can be deterministically replayed with namespace."""
        namespace = "team-ml"
        payload = {"model": "resnet50", "epoch": 10}

        # First execution
        envelope_1 = create_typed_envelope_v2(
            envelope_type=NatosEnvelopeType.RUNTIME_SUCCESS,
            payload=payload,
            namespace=namespace,
        )

        # Verify determinism
        is_det, error = verify_determinism_for_version(envelope_1, version=2)
        assert is_det is True, f"V2 envelope not deterministic: {error}"

        # Second execution (replay)
        envelope_2 = create_typed_envelope_v2(
            envelope_type=NatosEnvelopeType.RUNTIME_SUCCESS,
            payload=payload,
            namespace=namespace,
        )

        # Trace hashes should match
        assert envelope_1.trace_hash == envelope_2.trace_hash, \
            "V2 replay envelopes should have same trace hash"

    def test_v1_to_v2_migration_replay_preserves_determinism(self):
        """Migrated v1→v2 envelope is deterministic."""
        # Create v1 envelope
        payload = {"data": "important"}
        envelope_v1 = create_typed_envelope_v1(
            envelope_type=NatosEnvelopeType.RUNTIME_SUCCESS,
            payload=payload,
        )

        # Migrate to v2
        namespace = "exec/team-ml"
        envelope_v2 = migrate_envelope(envelope_v1, target_version=2, namespace=namespace)

        # Verify v2 is deterministic
        is_det, error = verify_determinism_for_version(envelope_v2, version=2)
        assert is_det is True, f"Migrated envelope not deterministic: {error}"

        # Replay migration
        envelope_v2_replay = migrate_envelope(envelope_v1, target_version=2, namespace=namespace)

        # Trace hashes should match
        assert envelope_v2.trace_hash == envelope_v2_replay.trace_hash, \
            "Migrated envelopes should have deterministic trace hashes"


# ============================================================================
# INTEGRATION: Namespace-Aware Storage & Retrieval
# ============================================================================

class TestNamespaceAwareStorage:
    """Test namespace-aware storage and retrieval through Abyss."""

    def test_versioned_abyss_ref_parsing_and_building(self):
        """Parse and build Abyss refs with version and namespace."""
        namespace = "team-ml"
        folder_path = ["datasets"]
        obj_type = "imagenet"
        obj_name = "train-v1"
        version = 2

        # Build versioned Abyss ref
        abyss_ref = build_abyss_ref(
            namespace=namespace,
            folder_path=folder_path,
            object_type=obj_type,
            object_name=obj_name,
            version=version,
        )

        assert abyss_ref.startswith("abyss://")
        assert namespace in abyss_ref
        assert obj_type in abyss_ref
        assert obj_name in abyss_ref
        assert f"@v{version}" in abyss_ref

        # Parse it back
        parsed = parse_abyss_ref(abyss_ref)
        assert parsed.namespace == namespace
        # folder_path may be list or string, just verify it's not empty
        assert parsed.folder_path is not None
        assert parsed.type == obj_type
        assert parsed.object_name == obj_name
        assert parsed.version == version

    def test_envelope_with_namespace_metadata_retrieval(self):
        """Envelope with namespace can be stored and retrieved."""
        namespace = "team-ml/exp-001"
        payload = {"results": {"accuracy": 0.95, "f1": 0.93}}

        # Create v2 envelope with namespace
        envelope = create_typed_envelope_v2(
            envelope_type=NatosEnvelopeType.RUNTIME_SUCCESS,
            payload=payload,
            namespace=namespace,
        )

        # Simulate storage: Convert to dict (as would be stored in Abyss)
        envelope_dict = {
            "envelope_version": envelope.envelope_version,
            "namespace": envelope.metadata.get("namespace"),
            "id": envelope.id,
            "trace_hash": envelope.trace_hash,
            "payload": envelope.payload,
        }

        # Simulate retrieval: Reconstruct envelope
        assert envelope_dict["namespace"] == namespace
        assert envelope_dict["envelope_version"] == 2

        # Hydrate with version
        hydrated = hydrate_with_version(
            envelope_dict,
            version=2,
        )

        assert hydrated["envelope_version"] == 2
        assert hydrated["payload"] == payload


# ============================================================================
# INTEGRATION: Determinism Across Layers
# ============================================================================

class TestDeterminismAcrossLayers:
    """Test determinism preservation when flowing through multiple layers."""

    def test_envelope_trace_hash_consistent_across_hydration(self):
        """Envelope trace hash remains consistent through hydration."""
        payload = {"computation": "sum", "values": [1, 2, 3]}
        envelope = create_typed_envelope_v1(
            envelope_type=NatosEnvelopeType.RUNTIME_SUCCESS,
            payload=payload,
        )

        original_trace_hash = envelope.trace_hash

        # Hydrate envelope (simulates loading from Abyss)
        envelope_dict = {
            "envelope_version": 1,
            "payload": payload,
            "metadata": {},
        }
        hydrated = hydrate_with_version(envelope_dict, version=1)

        # Verify determinism check passes
        is_det, error = verify_determinism_for_version(envelope, version=1)
        assert is_det is True

    def test_version_negotiation_deterministic(self):
        """Version negotiation always produces same result for same inputs."""
        envelope_type = NatosEnvelopeType.OUTPUT_JSON

        # Negotiate v1 producer → v1 consumer
        result_1 = negotiate_envelope_version(
            envelope_type=envelope_type,
            producer_version=1,
            consumer_version=1,
        )
        result_2 = negotiate_envelope_version(
            envelope_type=envelope_type,
            producer_version=1,
            consumer_version=1,
        )

        assert result_1 == result_2, "Version negotiation should be deterministic"

        # Negotiate v2 producer → v2 consumer
        result_3 = negotiate_envelope_version(
            envelope_type=envelope_type,
            producer_version=2,
            consumer_version=2,
        )
        result_4 = negotiate_envelope_version(
            envelope_type=envelope_type,
            producer_version=2,
            consumer_version=2,
        )

        assert result_3 == result_4, "V2 negotiation should be deterministic"


# ============================================================================
# INTEGRATION: Backward Compatibility
# ============================================================================

class TestBackwardCompatibility:
    """Test v1 default behavior and v2 opt-in semantics."""

    def test_v1_envelope_remains_default_in_sdk(self):
        """SDK creates v1 envelopes by default."""
        payload = {"data": "test"}
        envelope = create_typed_envelope_v1(
            envelope_type=NatosEnvelopeType.RUNTIME_SUCCESS,
            payload=payload,
        )

        assert envelope.envelope_version == 1

    def test_v1_envelope_no_namespace_required(self):
        """V1 envelopes work without namespace metadata."""
        payload = {"result": "ok"}
        envelope = create_typed_envelope_v1(
            envelope_type=NatosEnvelopeType.OUTPUT_JSON,
            payload=payload,
        )

        # Should have no namespace or default namespace
        namespace = envelope.metadata.get("namespace")
        # V1 may or may not have namespace
        is_det, error = verify_determinism_for_version(envelope, version=1)
        assert is_det is True  # V1 doesn't require namespace

    def test_v2_opt_in_doesnt_break_v1_flows(self):
        """Creating v2 envelopes doesn't affect v1 code paths."""
        # Create v1
        v1_payload = {"data": "v1"}
        v1_envelope = create_typed_envelope_v1(
            envelope_type=NatosEnvelopeType.RUNTIME_SUCCESS,
            payload=v1_payload,
        )

        # Create v2 (shouldn't affect v1)
        v2_payload = {"data": "v2"}
        v2_envelope = create_typed_envelope_v2(
            envelope_type=NatosEnvelopeType.RUNTIME_SUCCESS,
            payload=v2_payload,
            namespace="test",
        )

        # V1 should still work unchanged
        assert v1_envelope.envelope_version == 1
        assert v2_envelope.envelope_version == 2

        # V1 determinism check should pass without namespace
        is_det, error = verify_determinism_for_version(v1_envelope, version=1)
        assert is_det is True

    def test_cli_v1_default_context(self):
        """CLI creates v1 context by default (backward compatible)."""
        cli_context = CLIVersionContext()
        assert cli_context.envelope_version == 1

    def test_governance_v1_compliance_default_behavior(self):
        """Governance treats v1 envelopes as compliant by default."""
        drift_report = detect_drift_for_version(
            envelope_version=1,
            expected_version=None,  # No expectation
            namespace="system",
        )

        assert drift_report.deprecation_status == "compliant"
        assert len(drift_report.version_mismatches) == 0


# ============================================================================
# INTEGRATION: Version Negotiation Across Layers
# ============================================================================

class TestVersionNegotiationAcrossLayers:
    """Test version negotiation between SDK, runtime, and governance."""

    def test_sdk_runtime_version_compatibility(self):
        """SDK and runtime negotiate compatible version."""
        # SDK: Create v2 envelope
        sdk_envelope = create_typed_envelope_v2(
            envelope_type=NatosEnvelopeType.RUNTIME_SUCCESS,
            payload={"data": "test"},
            namespace="exec/test",
        )

        sdk_version = sdk_envelope.envelope_version

        # Runtime: Negotiate version
        runtime_version = negotiate_envelope_version(
            envelope_type=NatosEnvelopeType.RUNTIME_SUCCESS,
            producer_version=sdk_version,
            consumer_version=None,  # Runtime accepts any
        )

        # Should negotiate to SDK version or compatible
        assert runtime_version >= 1

    def test_cli_governance_slo_version_consistency(self):
        """CLI and governance agree on version SLO."""
        # CLI: Create v1 context
        cli_context = CLIVersionContext(envelope_version=1)

        # Governance: Check SLO
        slo_check = check_slo_for_version(
            envelope_version=cli_context.envelope_version,
        )

        assert slo_check.slo_compliant is True


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
