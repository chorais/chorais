"""Tests for OVC Certification Bundle - 35 tests."""

import pytest
import json
from cognition.runtime_orchestration.ovc_certification_bundle import (
    OVCCertificationBundle, OVCCertificationBundleBuilder,
    OVCCertificationValidator, OVCReportMetadata
)
from cognition.runtime_orchestration.ovc_verification_engine import OVCVerificationEngine


class TestOVCReportMetadata:
    """Tests for report metadata."""
    
    def test_create_metadata(self):
        metadata = OVCReportMetadata()
        assert metadata.report_id is not None
        assert metadata.orchestration_layers == 3
        assert metadata.pipeline_subsystems == 14


class TestOVCCertificationBundleCreation:
    """Tests for bundle creation."""
    
    def test_create_bundle(self):
        engine = OVCVerificationEngine()
        bundle = OVCCertificationBundle(engine)
        assert bundle is not None
        assert bundle.engine == engine
    
    def test_bundle_has_metadata(self):
        engine = OVCVerificationEngine()
        bundle = OVCCertificationBundle(engine)
        assert bundle.metadata is not None


class TestOVCReportGeneration:
    """Tests for report generation."""
    
    def test_generate_ovc_report(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        engine.run_verification_replay_loop(50)
        
        bundle = OVCCertificationBundle(engine)
        report = bundle.generate_ovc_report()
        
        assert "report_id" in report
        assert "title" in report
        assert "status" in report
    
    def test_report_has_layers(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        engine.run_verification_replay_loop(50)
        
        bundle = OVCCertificationBundle(engine)
        report = bundle.generate_ovc_report()
        
        assert "layers" in report
        assert len(report["layers"]) == 3
    
    def test_report_has_subsystems(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        engine.run_verification_replay_loop(50)
        
        bundle = OVCCertificationBundle(engine)
        report = bundle.generate_ovc_report()
        
        assert report["subsystems"] == 14


class TestOVCMatrixReport:
    """Tests for matrix report."""
    
    def test_generate_matrix_report(self):
        engine = OVCVerificationEngine()
        engine.verify_matrix_cells()
        
        bundle = OVCCertificationBundle(engine)
        report = bundle.generate_ovc_matrix_report()
        
        assert "matrix_id" in report
        assert "summary" in report
    
    def test_matrix_report_has_verified_cells(self):
        engine = OVCVerificationEngine()
        engine.verify_matrix_cells()
        
        bundle = OVCCertificationBundle(engine)
        report = bundle.generate_ovc_matrix_report()
        
        assert "verified_cells" in report
        assert report["verified_cells"] > 0


class TestOVCFailuresReport:
    """Tests for failures report."""
    
    def test_generate_failures_report(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        engine.run_verification_replay_loop(50)
        
        bundle = OVCCertificationBundle(engine)
        report = bundle.generate_ovc_failures_report()
        
        assert "total_failures" in report
        assert "critical_failures" in report
    
    def test_failures_report_has_status(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        engine.run_verification_replay_loop(50)
        
        bundle = OVCCertificationBundle(engine)
        report = bundle.generate_ovc_failures_report()
        
        assert "status" in report


class TestOVCTracesReport:
    """Tests for traces report."""
    
    def test_generate_traces_report(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        engine.run_verification_replay_loop(100)
        
        bundle = OVCCertificationBundle(engine)
        report = bundle.generate_ovc_traces_report()
        
        assert "cycle_count" in report
        assert "cycles" in report
    
    def test_traces_report_has_samples(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        engine.run_verification_replay_loop(100)
        
        bundle = OVCCertificationBundle(engine)
        report = bundle.generate_ovc_traces_report()
        
        assert "determinism_samples" in report
        assert len(report["determinism_samples"]) > 0


class TestOVCSummaryMarkdown:
    """Tests for summary markdown."""
    
    def test_generate_summary_markdown(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        engine.run_verification_replay_loop(50)
        
        bundle = OVCCertificationBundle(engine)
        markdown = bundle.generate_ovc_summary_markdown()
        
        assert markdown is not None
        assert len(markdown) > 0
    
    def test_markdown_has_title(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        engine.run_verification_replay_loop(50)
        
        bundle = OVCCertificationBundle(engine)
        markdown = bundle.generate_ovc_summary_markdown()
        
        assert "OVC 1.0" in markdown
    
    def test_markdown_has_status(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        engine.run_verification_replay_loop(50)
        
        bundle = OVCCertificationBundle(engine)
        markdown = bundle.generate_ovc_summary_markdown()
        
        assert "Status:" in markdown
    
    def test_markdown_has_verification_matrix(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        engine.run_verification_replay_loop(50)
        
        bundle = OVCCertificationBundle(engine)
        markdown = bundle.generate_ovc_summary_markdown()
        
        assert "Verification Matrix" in markdown
    
    def test_markdown_has_failure_gates(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        engine.run_verification_replay_loop(50)
        
        bundle = OVCCertificationBundle(engine)
        markdown = bundle.generate_ovc_summary_markdown()
        
        assert "Failure Gates" in markdown


class TestOVCAllReports:
    """Tests for generating all reports."""
    
    def test_generate_all_reports(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        engine.run_verification_replay_loop(50)
        engine.verify_matrix_cells()
        
        bundle = OVCCertificationBundle(engine)
        all_reports = bundle.generate_all_reports()
        
        assert "ovc_report" in all_reports
        assert "ovc_matrix" in all_reports
        assert "ovc_failures" in all_reports
        assert "ovc_traces" in all_reports


class TestOVCBundleJSON:
    """Tests for JSON serialization."""
    
    def test_bundle_to_json(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        engine.run_verification_replay_loop(50)
        
        bundle = OVCCertificationBundle(engine)
        json_str = bundle.to_json()
        
        assert json_str is not None
        assert len(json_str) > 0
    
    def test_json_is_valid(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        engine.run_verification_replay_loop(50)
        
        bundle = OVCCertificationBundle(engine)
        json_str = bundle.to_json()
        
        # Should be parseable JSON
        data = json.loads(json_str)
        assert data is not None


class TestOVCBundleBuilder:
    """Tests for bundle builder."""
    
    def test_create_builder(self):
        builder = OVCCertificationBundleBuilder()
        assert builder is not None
    
    def test_builder_with_engine(self):
        engine = OVCVerificationEngine()
        builder = OVCCertificationBundleBuilder()
        builder.with_engine(engine)
        
        bundle = builder.build()
        assert bundle is not None
        assert bundle.engine == engine
    
    def test_builder_build_without_engine_fails(self):
        builder = OVCCertificationBundleBuilder()
        
        with pytest.raises(ValueError):
            builder.build()


class TestOVCCertificationValidator:
    """Tests for certification validator."""
    
    def test_validate_report_generation(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        engine.run_verification_replay_loop(50)
        
        bundle = OVCCertificationBundle(engine)
        passed, error = OVCCertificationValidator.validate_report_generation(bundle)
        assert passed is True
    
    def test_validate_matrix_report(self):
        engine = OVCVerificationEngine()
        engine.verify_matrix_cells()
        
        bundle = OVCCertificationBundle(engine)
        passed, error = OVCCertificationValidator.validate_matrix_report(bundle)
        assert passed is True
    
    def test_validate_failures_report(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        engine.run_verification_replay_loop(50)
        
        bundle = OVCCertificationBundle(engine)
        passed, error = OVCCertificationValidator.validate_failures_report(bundle)
        assert passed is True
    
    def test_validate_summary_markdown(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        engine.run_verification_replay_loop(50)
        
        bundle = OVCCertificationBundle(engine)
        passed, error = OVCCertificationValidator.validate_summary_markdown(bundle)
        assert passed is True
