"""Tests for OVC2 Certification Bundle - 40 tests."""

import pytest
import json
from cognition.runtime_orchestration.ovc2_certification_bundle import (
    OVC2Report, OVC2CertificationBundle, OVC2CertificationBundleValidator
)


class TestOVC2Report:
    """Tests for OVC2 report."""
    
    def test_create_report(self):
        report = OVC2Report()
        assert report.verification_passed is True
    
    def test_report_to_dict(self):
        report = OVC2Report(
            verification_passed=True,
            matrix_cells=252,
            average_determinism=0.95
        )
        d = report.to_dict()
        assert d["matrix_cells"] == 252
        assert d["average_determinism"] == 0.95
    
    def test_report_to_json(self):
        report = OVC2Report(average_determinism=0.95)
        json_str = report.to_json()
        data = json.loads(json_str)
        assert data["average_determinism"] == 0.95
    
    def test_report_passed_flag(self):
        report = OVC2Report(verification_passed=True)
        assert report.verification_passed is True
    
    def test_report_metrics(self):
        report = OVC2Report(
            matrix_cells=252,
            average_determinism=0.92,
            total_failures=5
        )
        assert report.matrix_cells == 252
        assert report.total_failures == 5


class TestOVC2CertificationBundle:
    """Tests for certification bundle."""
    
    def test_create_bundle(self):
        bundle = OVC2CertificationBundle()
        assert bundle.bundle_id is not None
        assert bundle.report is not None
    
    def test_generate_report(self):
        bundle = OVC2CertificationBundle()
        report = bundle.generate_report(
            matrix_cells=252,
            matrix_regressions=0,
            verification_cycles=2000,
            avg_determinism=0.95,
            avg_drift=0.25,
            total_violations=0,
            total_failures=0,
            blocking=0,
            critical=0
        )
        assert report.verification_passed is True
    
    def test_generate_report_with_failures(self):
        bundle = OVC2CertificationBundle()
        report = bundle.generate_report(
            matrix_cells=252,
            matrix_regressions=5,
            verification_cycles=2000,
            avg_determinism=0.95,
            avg_drift=0.25,
            total_violations=10,
            total_failures=5,
            blocking=3,
            critical=5
        )
        assert report.verification_passed is False
    
    def test_generate_matrix_json(self):
        bundle = OVC2CertificationBundle()
        cells = [{"layer": "emm", "mode": "det"}, {"layer": "ele", "mode": "prob"}]
        json_str = bundle.generate_matrix_json(cells)
        data = json.loads(json_str)
        assert data["cell_count"] == 2
    
    def test_generate_regressions_json(self):
        bundle = OVC2CertificationBundle()
        regressions = [
            {"type": "rol_violation", "message": "ROL failed"},
            {"type": "mes_violation", "message": "MES failed"}
        ]
        json_str = bundle.generate_regressions_json(regressions)
        data = json.loads(json_str)
        assert data["regression_count"] == 2
    
    def test_generate_determinism_json(self):
        bundle = OVC2CertificationBundle()
        json_str = bundle.generate_determinism_json(0.95, 0.85, 1.0, 2000)
        data = json.loads(json_str)
        assert data["average_determinism"] == 0.95
        assert data["cycle_count"] == 2000
    
    def test_generate_summary_markdown(self):
        bundle = OVC2CertificationBundle()
        bundle.generate_report(252, 0, 2000, 0.95, 0.25, 0, 0, 0, 0)
        markdown = bundle.generate_summary_markdown()
        assert "OVC 2.0" in markdown
        assert "✅ PASSED" in markdown
    
    def test_generate_summary_markdown_failed(self):
        bundle = OVC2CertificationBundle()
        bundle.generate_report(252, 5, 2000, 0.95, 0.25, 10, 5, 3, 5)
        markdown = bundle.generate_summary_markdown()
        assert "❌ FAILED" in markdown


class TestBundleValidator:
    """Tests for bundle validator."""
    
    def test_validate_valid_report(self):
        report = OVC2Report(
            average_determinism=0.95,
            average_drift=0.25,
            total_failures=5
        )
        passed, error = OVC2CertificationBundleValidator.validate_report(report)
        assert passed is True
    
    def test_validate_report_invalid_determinism(self):
        report = OVC2Report(average_determinism=1.5)
        passed, error = OVC2CertificationBundleValidator.validate_report(report)
        assert passed is False
    
    def test_validate_report_invalid_drift(self):
        report = OVC2Report(average_drift=-0.5)
        passed, error = OVC2CertificationBundleValidator.validate_report(report)
        assert passed is False
    
    def test_validate_report_invalid_failures(self):
        report = OVC2Report(total_failures=-1)
        passed, error = OVC2CertificationBundleValidator.validate_report(report)
        assert passed is False
    
    def test_validate_valid_bundle(self):
        bundle = OVC2CertificationBundle()
        passed, error = OVC2CertificationBundleValidator.validate_bundle(bundle)
        assert passed is True
    
    def test_validate_bundle_missing_report(self):
        bundle = OVC2CertificationBundle()
        bundle.report = None
        passed, error = OVC2CertificationBundleValidator.validate_bundle(bundle)
        assert passed is False


class TestReportMetrics:
    """Tests for report metrics."""
    
    def test_matrix_cells_tracking(self):
        bundle = OVC2CertificationBundle()
        report = bundle.generate_report(252, 0, 2000, 0.95, 0.25, 0, 0, 0, 0)
        assert report.matrix_cells == 252
    
    def test_matrix_regressions_tracking(self):
        bundle = OVC2CertificationBundle()
        report = bundle.generate_report(252, 5, 2000, 0.95, 0.25, 0, 0, 0, 0)
        assert report.matrix_regressions == 5
    
    def test_verification_cycles_tracking(self):
        bundle = OVC2CertificationBundle()
        report = bundle.generate_report(252, 0, 2000, 0.95, 0.25, 0, 0, 0, 0)
        assert report.verification_cycles == 2000
    
    def test_average_determinism_tracking(self):
        bundle = OVC2CertificationBundle()
        report = bundle.generate_report(252, 0, 2000, 0.92, 0.25, 0, 0, 0, 0)
        assert report.average_determinism == 0.92
    
    def test_average_drift_tracking(self):
        bundle = OVC2CertificationBundle()
        report = bundle.generate_report(252, 0, 2000, 0.95, 0.30, 0, 0, 0, 0)
        assert report.average_drift == 0.30
    
    def test_violation_tracking(self):
        bundle = OVC2CertificationBundle()
        report = bundle.generate_report(252, 0, 2000, 0.95, 0.25, 15, 0, 0, 0)
        assert report.total_invariant_violations == 15
    
    def test_failure_tracking(self):
        bundle = OVC2CertificationBundle()
        report = bundle.generate_report(252, 0, 2000, 0.95, 0.25, 0, 7, 0, 0)
        assert report.total_failures == 7
    
    def test_blocking_failures_tracking(self):
        bundle = OVC2CertificationBundle()
        report = bundle.generate_report(252, 0, 2000, 0.95, 0.25, 0, 7, 3, 0)
        assert report.blocking_failures == 3
    
    def test_critical_failures_tracking(self):
        bundle = OVC2CertificationBundle()
        report = bundle.generate_report(252, 0, 2000, 0.95, 0.25, 0, 7, 3, 5)
        assert report.critical_failures == 5


class TestReportGeneration:
    """Tests for report generation."""
    
    def test_report_passed_no_regressions(self):
        bundle = OVC2CertificationBundle()
        report = bundle.generate_report(252, 0, 2000, 0.95, 0.25, 0, 0, 0, 0)
        assert report.verification_passed is True
    
    def test_report_failed_with_regressions(self):
        bundle = OVC2CertificationBundle()
        report = bundle.generate_report(252, 1, 2000, 0.95, 0.25, 0, 0, 0, 0)
        assert report.verification_passed is False
    
    def test_report_failed_with_blocking(self):
        bundle = OVC2CertificationBundle()
        report = bundle.generate_report(252, 0, 2000, 0.95, 0.25, 0, 5, 1, 0)
        assert report.verification_passed is False


class TestArtifactGeneration:
    """Tests for artifact generation."""
    
    def test_matrix_json_has_cells(self):
        bundle = OVC2CertificationBundle()
        cells = [{"id": "1"}, {"id": "2"}]
        json_str = bundle.generate_matrix_json(cells)
        data = json.loads(json_str)
        assert "cells_sample" in data
    
    def test_matrix_json_has_timestamp(self):
        bundle = OVC2CertificationBundle()
        json_str = bundle.generate_matrix_json([])
        data = json.loads(json_str)
        assert "timestamp" in data
    
    def test_regressions_json_has_list(self):
        bundle = OVC2CertificationBundle()
        regressions = [{"type": "rot"}, {"type": "mes"}]
        json_str = bundle.generate_regressions_json(regressions)
        data = json.loads(json_str)
        assert "regressions" in data
        assert len(data["regressions"]) == 2
    
    def test_determinism_json_complete(self):
        bundle = OVC2CertificationBundle()
        json_str = bundle.generate_determinism_json(0.95, 0.85, 1.0, 2000)
        data = json.loads(json_str)
        assert data["average_determinism"] == 0.95
        assert data["min_determinism"] == 0.85
        assert data["max_determinism"] == 1.0


class TestMarkdownGeneration:
    """Tests for markdown report generation."""
    
    def test_markdown_has_report_id(self):
        bundle = OVC2CertificationBundle()
        bundle.generate_report(252, 0, 2000, 0.95, 0.25, 0, 0, 0, 0)
        markdown = bundle.generate_summary_markdown()
        assert "Report ID" in markdown
    
    def test_markdown_has_metrics(self):
        bundle = OVC2CertificationBundle()
        bundle.generate_report(252, 0, 2000, 0.95, 0.25, 0, 0, 0, 0)
        markdown = bundle.generate_summary_markdown()
        assert "Matrix Cells" in markdown
        assert "Average Determinism" in markdown
    
    def test_markdown_has_verification_status(self):
        bundle = OVC2CertificationBundle()
        bundle.generate_report(252, 0, 2000, 0.95, 0.25, 0, 0, 0, 0)
        markdown = bundle.generate_summary_markdown()
        assert "Verification Status" in markdown
    
    def test_markdown_shows_passed(self):
        bundle = OVC2CertificationBundle()
        bundle.generate_report(252, 0, 2000, 0.95, 0.25, 0, 0, 0, 0)
        markdown = bundle.generate_summary_markdown()
        assert "PASSED" in markdown
    
    def test_markdown_shows_failed(self):
        bundle = OVC2CertificationBundle()
        bundle.generate_report(252, 1, 2000, 0.95, 0.25, 0, 0, 0, 0)
        markdown = bundle.generate_summary_markdown()
        assert "FAILED" in markdown


class TestBundleMetadata:
    """Tests for bundle metadata."""
    
    def test_bundle_has_unique_id(self):
        b1 = OVC2CertificationBundle()
        b2 = OVC2CertificationBundle()
        assert b1.bundle_id != b2.bundle_id
    
    def test_bundle_has_timestamp(self):
        bundle = OVC2CertificationBundle()
        assert bundle.timestamp is not None
    
    def test_report_has_unique_id(self):
        r1 = OVC2Report()
        r2 = OVC2Report()
        assert r1.report_id != r2.report_id
    
    def test_report_has_timestamp(self):
        report = OVC2Report()
        assert report.timestamp is not None
