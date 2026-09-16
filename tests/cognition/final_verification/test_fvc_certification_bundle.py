"""Tests for FVC Certification Bundle."""

import pytest
from cognition.final_verification.fvc_certification_bundle import (
    FVCEnvelopeSnapshot, FVCCertificationBundle, FVCBundleGenerator
)


class TestFVCEnvelopeSnapshot:
    """Tests for FVCEnvelopeSnapshot."""
    
    def test_snapshot_creation(self):
        snapshot = FVCEnvelopeSnapshot(
            envelope_id="ECE_001",
            envelope_hash="abc123",
            status="validated",
            contract_count=14,
            invariant_count=5
        )
        assert snapshot.envelope_id == "ECE_001"
        assert snapshot.status == "validated"
    
    def test_snapshot_to_dict(self):
        snapshot = FVCEnvelopeSnapshot(
            envelope_id="ECE_001",
            envelope_hash="abc123",
            status="validated",
            contract_count=14,
            invariant_count=5
        )
        snap_dict = snapshot.to_dict()
        assert snap_dict["envelope_id"] == "ECE_001"
        assert snap_dict["contract_count"] == 14


class TestFVCCertificationBundle:
    """Tests for FVCCertificationBundle."""
    
    def test_bundle_creation(self):
        bundle = FVCCertificationBundle(bundle_id="FVC_001")
        assert bundle.bundle_id == "FVC_001"
        assert bundle.all_passed is True
    
    def test_bundle_to_dict(self):
        bundle = FVCCertificationBundle(bundle_id="FVC_001")
        bundle_dict = bundle.to_dict()
        assert bundle_dict["bundle_id"] == "FVC_001"
        assert "timestamp" in bundle_dict
    
    def test_bundle_to_json(self):
        bundle = FVCCertificationBundle(bundle_id="FVC_001")
        json_str = bundle.to_json()
        assert "FVC_001" in json_str
    
    def test_bundle_add_envelope_snapshot(self):
        bundle = FVCCertificationBundle(bundle_id="FVC_001")
        snapshot = FVCEnvelopeSnapshot(
            envelope_id="ECE_001",
            envelope_hash="abc123",
            status="validated",
            contract_count=14,
            invariant_count=5
        )
        bundle.add_envelope_snapshot(snapshot)
        assert len(bundle.envelope_snapshots) == 1
    
    def test_bundle_set_results(self):
        bundle = FVCCertificationBundle(bundle_id="FVC_001")
        bundle.set_verification_results({"status": "passed"})
        bundle.set_matrix_results({"cells": 256})
        bundle.set_failure_results({"failures": 0})
        assert bundle.verification_results["status"] == "passed"


class TestFVCBundleGenerator:
    """Tests for FVCBundleGenerator."""
    
    def test_generator_creation(self):
        generator = FVCBundleGenerator("FVC_001")
        assert generator.bundle.bundle_id == "FVC_001"
    
    def test_generate_report_json(self):
        generator = FVCBundleGenerator("FVC_001")
        generator.bundle.set_verification_results({"passed": 8, "total_checks": 8})
        generator.bundle.set_failure_results({"total_failures": 0, "blocking_failures": 0})
        report = generator.generate_report_json()
        assert "fvc_report" in report
        assert report["fvc_report"]["bundle_id"] == "FVC_001"
    
    def test_generate_matrix_json(self):
        generator = FVCBundleGenerator("FVC_001")
        generator.bundle.set_matrix_results({
            "cell_count": 256,
            "consistency_failures": 0,
            "determinism_failures": 0
        })
        matrix = generator.generate_matrix_json()
        assert "fvc_matrix" in matrix
        assert matrix["fvc_matrix"]["matrix_cells"] == 256
        assert matrix["fvc_matrix"]["subsystems"] == 16
    
    def test_generate_failures_json(self):
        generator = FVCBundleGenerator("FVC_001")
        generator.bundle.set_failure_results({
            "total_failures": 0,
            "blocking_failures": 0,
            "critical_failures": 0,
            "failures": []
        })
        failures = generator.generate_failures_json()
        assert "fvc_failures" in failures
        assert failures["fvc_failures"]["total_failures"] == 0
    
    def test_generate_envelopes_json(self):
        generator = FVCBundleGenerator("FVC_001")
        snapshot = FVCEnvelopeSnapshot(
            envelope_id="ECE_001",
            envelope_hash="abc123",
            status="validated",
            contract_count=14,
            invariant_count=5
        )
        generator.bundle.add_envelope_snapshot(snapshot)
        envelopes = generator.generate_envelopes_json()
        assert "fvc_envelopes" in envelopes
        assert envelopes["fvc_envelopes"]["envelope_count"] == 1
    
    def test_generate_summary_markdown(self):
        generator = FVCBundleGenerator("FVC_001")
        summary = generator.generate_summary_markdown()
        assert "CEIT-2.5.14" in summary
        assert "Verification Results" in summary
    
    def test_build(self):
        generator = FVCBundleGenerator("FVC_001")
        bundle = generator.build()
        assert bundle.bundle_id == "FVC_001"
    
    def test_add_envelope_snapshot(self):
        generator = FVCBundleGenerator("FVC_001")
        generator.add_envelope_snapshot(
            "ECE_001", "abc123", "validated", 14, 5
        )
        assert len(generator.bundle.envelope_snapshots) == 1
    
    def test_finalize(self):
        generator = FVCBundleGenerator("FVC_001")
        bundle = generator.finalize(0.95, True)
        assert bundle.determinism_score == 0.95
        assert bundle.all_passed is True


class TestBundleIntegration:
    """Integration tests for certification bundle."""
    
    def test_full_bundle_generation(self):
        generator = FVCBundleGenerator("FVC_001")
        
        # Add verification results
        generator.bundle.set_verification_results({
            "total_checks": 8,
            "passed": 8,
            "failed": 0
        })
        
        # Add matrix results
        generator.bundle.set_matrix_results({
            "cell_count": 256,
            "consistency_failures": 0,
            "determinism_failures": 0
        })
        
        # Add failure results
        generator.bundle.set_failure_results({
            "total_failures": 0,
            "blocking_failures": 0,
            "critical_failures": 0,
            "failures": []
        })
        
        # Add envelope snapshots
        generator.add_envelope_snapshot(
            "ECE_001", "abc123", "validated", 14, 5
        )
        
        # Finalize
        generator.finalize(0.95, True)
        
        # Generate all reports
        report = generator.generate_report_json()
        matrix = generator.generate_matrix_json()
        failures = generator.generate_failures_json()
        envelopes = generator.generate_envelopes_json()
        summary = generator.generate_summary_markdown()
        
        assert "fvc_report" in report
        assert "fvc_matrix" in matrix
        assert "fvc_failures" in failures
        assert "fvc_envelopes" in envelopes
        assert len(summary) > 0
    
    def test_failed_certification_bundle(self):
        generator = FVCBundleGenerator("FVC_002")
        generator.bundle.set_verification_results({
            "total_checks": 8,
            "passed": 6,
            "failed": 2
        })
        generator.bundle.set_failure_results({
            "total_failures": 3,
            "blocking_failures": 2
        })
        generator.finalize(0.70, False)
        
        summary = generator.generate_summary_markdown()
        assert "FAILED" in summary
