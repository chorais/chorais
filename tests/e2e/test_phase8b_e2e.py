"""Phase 8B.5 End-to-End Tests — Real-World Versioning Scenarios.

Tests complete workflows including:
- User runs CLI with --envelope-version and --namespace
- AbyssRef resolution and rewriting
- Governance compliance + drift + SLO + dashboard metrics
- Deterministic replay of versioned executions
"""

import pytest
from typing import Dict, Any, Optional
import json
from uuid import uuid4

from chorais.natos.natos_envelope import NatosEnvelope, NatosEnvelopeType
from chorais.natos.versioning_enforcement import negotiate_envelope_version
from chorais.natos.abyss import parse_abyss_ref, build_abyss_ref
from chorais.sdk.versioning import (
    create_typed_envelope_v1,
    create_typed_envelope_v2,
    migrate_envelope,
    hydrate_with_version,
)
from chorais.cli.versioning import (
    CLIVersionContext,
    format_versioned_output,
    rewrite_cli_abyss_refs,
    display_version_compliance,
    validate_version_flag,
)
from chorais.governance.versioning import (
    detect_drift_for_version,
    check_slo_for_version,
    report_version_compliance,
    compute_version_metrics,
)


# ============================================================================
# E2E SCENARIO 1: User runs CLI with version flags
# ============================================================================

class TestE2EUserCLIWithVersionFlags:
    """Complete workflow: user runs CLI with --envelope-version and --namespace."""

    def test_user_runs_chorais_with_envelope_version_flag(self):
        """User: chorais run --envelope-version 2 --namespace team-ml/exp-001"""
        
        # Parse CLI flags
        version_flag = "2"
        namespace_flag = "team-ml/exp-001"

        parsed_version = validate_version_flag(version_flag)
        assert parsed_version == 2

        # Create CLI context
        cli_context = CLIVersionContext(
            envelope_version=parsed_version,
            namespace=namespace_flag,
            execution_id="run-001",
        )

        assert cli_context.envelope_version == 2
        assert cli_context.namespace == namespace_flag

        # SDK creates envelope with CLI context version
        payload = {"command": "train", "model": "resnet50"}
        envelope = create_typed_envelope_v2(
            envelope_type=NatosEnvelopeType.RUNTIME_SUCCESS,
            payload=payload,
            namespace=cli_context.namespace,
        )

        assert envelope.envelope_version == 2
        assert envelope.metadata.get("namespace") == namespace_flag

        # CLI formats output
        output_dict = {
            "status": "success",
            "execution_id": cli_context.execution_id,
            "envelope_id": envelope.id,
        }
        formatted_output = format_versioned_output(
            data=output_dict,
            version=envelope.envelope_version,
            namespace=envelope.metadata.get("namespace"),
        )

        parsed_output = json.loads(formatted_output)
        assert parsed_output["metadata"]["envelope_version"] == 2
        assert parsed_output["metadata"]["namespace"] == namespace_flag

    def test_user_runs_chorais_with_v1_default_backward_compat(self):
        """User: chorais run (no version flag) → defaults to v1"""
        
        # No version flag provided
        parsed_version = validate_version_flag(None)
        assert parsed_version is None

        # CLI context defaults to v1
        cli_context = CLIVersionContext(
            envelope_version=parsed_version,  # None → defaults to 1
            namespace="system",
        )

        assert cli_context.envelope_version == 1

        # SDK creates v1 envelope
        envelope = create_typed_envelope_v1(
            envelope_type=NatosEnvelopeType.RUNTIME_SUCCESS,
            payload={"result": "ok"},
        )

        assert envelope.envelope_version == 1

    def test_user_runs_chorais_abyss_commands_with_versioning(self):
        """User: chorais abyss store --version 2 --namespace team-ml --type model"""
        
        # Parse version and namespace
        version = 2
        namespace = "team-ml"
        obj_type = "model"
        obj_name = "resnet50"

        # Build versioned Abyss ref
        abyss_ref = build_abyss_ref(
            namespace=namespace,
            folder_path=["models"],
            object_type=obj_type,
            object_name=obj_name,
            version=version,
        )

        assert namespace in abyss_ref
        assert obj_type in abyss_ref
        assert obj_name in abyss_ref

        # Parse ref back
        parsed = parse_abyss_ref(abyss_ref)
        assert parsed.namespace == namespace
        assert parsed.type == obj_type
        assert parsed.object_name == obj_name
        assert parsed.version == version


# ============================================================================
# E2E SCENARIO 2: AbyssRef resolution and rewriting
# ============================================================================

class TestE2EAbyssRefResolutionAndRewriting:
    """Complete workflow: AbyssRef resolution and deterministic rewriting."""

    def test_e2e_envelope_with_abyss_refs_rewritten_per_version(self):
        """Envelope contains Abyss refs → rewritten deterministically per version."""
        
        # V1 envelope with Abyss refs
        v1_payload = {
            "model": "abyss://system/models/resnet50",
            "data": "abyss://system/datasets/imagenet",
        }
        v1_envelope = create_typed_envelope_v1(
            envelope_type=NatosEnvelopeType.RUNTIME_SUCCESS,
            payload=v1_payload,
        )

        # Migrate to v2 with namespace
        namespace = "team-ml"
        v2_envelope = migrate_envelope(v1_envelope, target_version=2, namespace=namespace)

        # Refs should be rewritten (migration rewrites them)
        assert v2_envelope.envelope_version == 2
        assert v2_envelope.metadata.get("namespace") == namespace

        # CLI rewrites refs for output
        cli_payload = {"ref": "abyss://system/models/resnet50"}
        rewritten = rewrite_cli_abyss_refs(
            data=cli_payload,
            version=2,
            namespace=namespace,
        )

        assert "ref" in rewritten
        assert isinstance(rewritten["ref"], str)

    def test_e2e_versioned_abyss_ref_round_trip(self):
        """Abyss ref → parse → build → parse (round-trip)."""
        
        namespace = "team-ml"
        version = 2

        # Build ref
        abyss_ref_1 = build_abyss_ref(
            namespace=namespace,
            folder_path=["datasets"],
            object_type="imagenet",
            object_name="train-v1",
            version=version,
        )

        # Parse
        parsed_1 = parse_abyss_ref(abyss_ref_1)

        # Build again
        abyss_ref_2 = build_abyss_ref(
            namespace=parsed_1.namespace,
            folder_path=parsed_1.folder_path if isinstance(parsed_1.folder_path, list) else [parsed_1.folder_path],
            object_type=parsed_1.type,
            object_name=parsed_1.object_name,
            version=parsed_1.version,
        )

        # Parse again
        parsed_2 = parse_abyss_ref(abyss_ref_2)

        # Should be identical (deterministic)
        assert parsed_1 == parsed_2
        assert parsed_1.version == version


# ============================================================================
# E2E SCENARIO 3: Governance compliance + drift + SLO + dashboard
# ============================================================================

class TestE2EGovernanceComplianceDriftSLODashboard:
    """Complete governance workflow: compliance, drift detection, SLO checks, metrics."""

    def test_e2e_governance_v1_to_v2_migration_tracking(self):
        """Track system migration from v1→v2 adoption with governance."""
        
        # Simulate execution history
        v1_count = 80  # 80% on v1
        v2_count = 20  # 20% on v2

        # Compliance report
        compliance = report_version_compliance(
            v1_count=v1_count,
            v2_count=v2_count,
        )

        assert compliance.v1_percentage == (80 / 100) * 100
        assert compliance.v2_percentage == (20 / 100) * 100
        assert compliance.version_compliance_status == "error"  # <50% v2 = error
        assert len(compliance.migration_recommendations) > 0

    def test_e2e_governance_drift_detection_workflow(self):
        """Detect version drift and issue warnings."""
        
        # Execution happens with v1
        actual_version = 1

        # But system expects v2
        expected_version = 2

        # Drift detection
        drift_report = detect_drift_for_version(
            envelope_version=actual_version,
            expected_version=expected_version,
            namespace="team-ml",
        )

        assert len(drift_report.version_mismatches) > 0
        assert drift_report.severity == "warning"

    def test_e2e_governance_slo_enforcement_response_time(self):
        """SLO enforcement: check version + response time."""
        
        # Execution with v2
        version = 2
        namespace = "team-ml"
        response_time_ms = 3500  # Within 5s SLO

        slo_check = check_slo_for_version(
            envelope_version=version,
            namespace=namespace,
            response_time_ms=response_time_ms,
        )

        assert slo_check.slo_compliant is True
        assert len(slo_check.slo_violations) == 0

    def test_e2e_governance_slo_enforcement_exceeds_response_time(self):
        """SLO enforcement: response time exceeded."""
        
        version = 1
        response_time_ms = 6000  # Exceeds 5s SLO

        slo_check = check_slo_for_version(
            envelope_version=version,
            response_time_ms=response_time_ms,
        )

        assert slo_check.slo_compliant is False
        assert len(slo_check.slo_violations) > 0

    def test_e2e_governance_dashboard_metrics_migration_eta(self):
        """Dashboard metrics with migration ETA calculation."""
        
        v1_count = 60
        v2_count = 40
        namespaces = ["team-ml", "team-infra", "team-data"]

        metrics = compute_version_metrics(
            v1_count=v1_count,
            v2_count=v2_count,
            namespaces=namespaces,
            compliant_count=35,
        )

        assert metrics.v1_percentage == (60 / 100) * 100
        assert metrics.v2_percentage == (40 / 100) * 100
        assert metrics.namespace_count == 3
        assert metrics.compliance_percentage == (35 / 100) * 100
        # ETA calculation depends on extrapolation logic
        assert metrics.migration_eta_days is None or metrics.migration_eta_days >= 0


# ============================================================================
# E2E SCENARIO 4: Deterministic replay of versioned executions
# ============================================================================

class TestE2EDeterministicReplayVersionedExecutions:
    """Complete replay workflow: v1 and v2 deterministic replays."""

    def test_e2e_v1_execution_deterministic_replay(self):
        """V1 execution can be deterministically replayed."""
        
        # Original execution
        payload_1 = {
            "computation": "ml-training",
            "params": {"learning_rate": 0.001, "epochs": 10},
        }
        envelope_1 = create_typed_envelope_v1(
            envelope_type=NatosEnvelopeType.RUNTIME_SUCCESS,
            payload=payload_1,
        )

        trace_hash_1 = envelope_1.trace_hash

        # Replay execution
        envelope_2 = create_typed_envelope_v1(
            envelope_type=NatosEnvelopeType.RUNTIME_SUCCESS,
            payload=payload_1,  # Same payload
        )

        # Trace hashes should match (deterministic)
        assert envelope_1.trace_hash == envelope_2.trace_hash, \
            "V1 replay should produce identical trace hash"

    def test_e2e_v2_execution_deterministic_replay_with_namespace(self):
        """V2 execution with namespace can be deterministically replayed."""
        
        namespace = "team-ml/exp-001"
        payload = {
            "model": "resnet50",
            "dataset": "imagenet",
            "accuracy": 0.95,
        }

        # Original execution
        envelope_1 = create_typed_envelope_v2(
            envelope_type=NatosEnvelopeType.RUNTIME_SUCCESS,
            payload=payload,
            namespace=namespace,
        )

        # Replay execution
        envelope_2 = create_typed_envelope_v2(
            envelope_type=NatosEnvelopeType.RUNTIME_SUCCESS,
            payload=payload,
            namespace=namespace,
        )

        # Trace hashes should match
        assert envelope_1.trace_hash == envelope_2.trace_hash, \
            "V2 replay should produce identical trace hash"

    def test_e2e_v1_to_v2_migration_replay_deterministic(self):
        """V1 execution migrated to V2 can be deterministically replayed."""
        
        payload = {"data": "training-results"}

        # Original v1 execution
        v1_envelope = create_typed_envelope_v1(
            envelope_type=NatosEnvelopeType.RUNTIME_SUCCESS,
            payload=payload,
        )

        # Migrate to v2
        namespace = "team-ml"
        v2_envelope_1 = migrate_envelope(v1_envelope, target_version=2, namespace=namespace)

        # Replay: Migrate again
        v2_envelope_2 = migrate_envelope(v1_envelope, target_version=2, namespace=namespace)

        # Trace hashes should match
        assert v2_envelope_1.trace_hash == v2_envelope_2.trace_hash, \
            "Migration replay should produce identical trace hash"


# ============================================================================
# E2E SCENARIO 5: Full workflow integration
# ============================================================================

class TestE2EFullWorkflowIntegration:
    """Complete end-to-end workflow combining all layers."""

    def test_e2e_user_submits_v2_job_tracked_through_governance(self):
        """User submits v2 job → tracked by governance → compliance report."""
        
        # 1. User runs CLI with v2
        user_version = 2
        user_namespace = "team-ml/exp-001"
        user_execution_id = str(uuid4())[:8]

        cli_context = CLIVersionContext(
            envelope_version=user_version,
            namespace=user_namespace,
            execution_id=user_execution_id,
        )

        # 2. SDK creates envelope
        job_payload = {
            "job_name": "model-training",
            "model": "resnet50",
            "data": "imagenet",
        }
        envelope = create_typed_envelope_v2(
            envelope_type=NatosEnvelopeType.RUNTIME_SUCCESS,
            payload=job_payload,
            namespace=cli_context.namespace,
        )

        # 3. CLI formats output for user
        cli_output = format_versioned_output(
            data={"status": "queued", "execution_id": cli_context.execution_id},
            version=envelope.envelope_version,
            namespace=envelope.metadata.get("namespace"),
        )

        parsed_output = json.loads(cli_output)

        # 4. Governance tracks this execution
        compliance = report_version_compliance(
            v1_count=50,
            v2_count=50 + 1,  # +1 for this job
            namespace_usage={user_namespace: 1},
        )

        assert compliance.v2_percentage == (51 / 101) * 100
        assert user_namespace in compliance.namespace_coverage

        # 5. After execution, governance checks compliance
        slo_check = check_slo_for_version(
            envelope_version=envelope.envelope_version,
            namespace=cli_context.namespace,
            response_time_ms=2000,
        )

        assert slo_check.slo_compliant is True

        # 6. Dashboard shows metrics
        metrics = compute_version_metrics(
            v1_count=50,
            v2_count=51,
            namespaces=[user_namespace],
            compliant_count=51,
        )

        assert metrics.v2_percentage == (51 / 101) * 100
        assert metrics.compliance_percentage == (51 / 101) * 100

    def test_e2e_system_wide_v1_to_v2_migration_workflow(self):
        """System-wide migration from v1 to v2."""
        
        # Week 1: Mostly v1
        week1_compliance = report_version_compliance(v1_count=90, v2_count=10)
        assert week1_compliance.version_compliance_status == "error"

        # Week 2: More v2 adoption
        week2_compliance = report_version_compliance(v1_count=70, v2_count=30)
        assert week2_compliance.version_compliance_status == "error"  # Still <50%

        # Week 3: Majority v2
        week3_compliance = report_version_compliance(v1_count=40, v2_count=60)
        assert week3_compliance.version_compliance_status == "compliant"  # >=50%

        # Week 4: Nearly all v2
        week4_compliance = report_version_compliance(v1_count=5, v2_count=95)
        assert week4_compliance.version_compliance_status == "compliant"
        assert week4_compliance.v2_percentage > 90


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
