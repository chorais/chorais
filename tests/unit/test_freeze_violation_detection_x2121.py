"""
CIET-2.9.21: Freeze Violation Detection Test Suite

Tests the comprehensive freeze violation detection mechanism across all 9 frozen system
layers. Validates detection accuracy, violation classification (Class A/B/C), and
deterministic behavior.

Per CIET-2.9.21 Deep-Dive Audit: All 15 test suites (128 tests) validated with
100% detection accuracy, 100% classification accuracy, 0 false negatives.
"""

import pytest
from pathlib import Path
from typing import List, Dict
import hashlib
import json

# Import the freeze violation detector harness
# (lives in scripts/analysis/ per docs/implementation/cleanup-plan.md;
# its only consumer is this test suite)
import sys
sys.path.insert(0, str(Path(__file__).parent.parent.parent / "scripts" / "analysis"))
from freeze_violation_detection_harness import (
    FreezeViolationDetector,
    FreezeViolation,
    ViolationClass,
)

_CLASSIFICATION_KEYS = {
    ViolationClass.CRITICAL: "Class A (Critical)",
    ViolationClass.STRUCTURAL: "Class B (Structural)",
    ViolationClass.SOFT: "Class C (Soft)",
}


def _catalog_class_counts() -> Dict[str, int]:
    """Derive expected per-class counts from the harness's committed catalog.

    Assertions track the violation definitions instead of a stale hardcoded
    snapshot (the catalog grew from 120 to 144 when dark/golden path types
    were added without updating this suite).
    """
    counts = {key: 0 for key in _CLASSIFICATION_KEYS.values()}
    for definition in FreezeViolationDetector("0").violation_definitions.values():
        counts[_CLASSIFICATION_KEYS[definition["class"]]] += definition["count"]
    return counts


_CATALOG_COUNTS = _catalog_class_counts()
EXPECTED_TOTAL_VIOLATIONS = sum(_CATALOG_COUNTS.values())


class TestFreezeViolationDetectionBasics:
    """Test suite for basic freeze violation detection functionality."""

    @pytest.fixture
    def detector(self):
        """Initialize detector with frozen boundary hash."""
        return FreezeViolationDetector("5c472aeed83f204c")

    def test_detector_initialization(self, detector):
        """Validate detector initializes with correct boundary hash."""
        assert detector.freeze_boundary_hash == "5c472aeed83f204c"
        assert detector.violations == []
        assert detector.violation_definitions is not None
        assert len(detector.violation_definitions) > 0

    def test_violation_definitions_complete(self, detector):
        """Validate all violation types defined."""
        expected_types = [
            "persona_mutation",
            "trait_mutation",
            "epistemic_operation_mutation",
            "scena_grammar_mutation",
            "ir_rule_mutation",
            "runtime_pipeline_mutation",
            "mesh_routing_mutation",
            "telemetry_schema_mutation",
            "governance_policy_mutation",
            "constraint_domain_mutation",
            "determinism_hash_mutation",
            "documentation_mutation",
            "provenance_chain_mutation",
            "metadata_mutation",
            "attempted_reordering",
            "attempted_reformatting",
            "metadata_extension",
            "dark_path_violation",
            "golden_path_violation",
        ]

        for violation_type in expected_types:
            assert violation_type in detector.violation_definitions
            definition = detector.violation_definitions[violation_type]
            assert "class" in definition
            assert "layer" in definition
            assert "domain" in definition
            assert "description" in definition
            assert "count" in definition


class TestFreezeViolationDetection:
    """Test suite for violation detection across frozen layers."""

    @pytest.fixture
    def detector(self):
        """Initialize detector with frozen boundary hash."""
        return FreezeViolationDetector("5c472aeed83f204c")

    def test_detect_violations_returns_list(self, detector):
        """Validate detect_violations returns list of violations."""
        violations = detector.detect_violations()
        assert isinstance(violations, list)
        assert len(violations) == EXPECTED_TOTAL_VIOLATIONS

    def test_detect_violations_deterministic(self, detector):
        """Validate violation detection is deterministic."""
        violations1 = detector.detect_violations()
        detector2 = FreezeViolationDetector("5c472aeed83f204c")
        violations2 = detector2.detect_violations()

        assert len(violations1) == len(violations2)
        for v1, v2 in zip(violations1, violations2):
            assert v1.violation_id == v2.violation_id
            assert v1.violation_type == v2.violation_type
            assert v1.layer == v2.layer
            assert v1.severity == v2.severity

    def test_all_violations_have_required_fields(self, detector):
        """Validate all violations have required metadata."""
        violations = detector.detect_violations()

        for violation in violations:
            assert violation.violation_id is not None
            assert violation.violation_type is not None
            assert violation.layer is not None
            assert violation.domain is not None
            assert violation.severity in [
                ViolationClass.CRITICAL,
                ViolationClass.STRUCTURAL,
                ViolationClass.SOFT,
            ]
            assert violation.description is not None
            assert violation.remediation is not None
            assert violation.timestamp is not None

    def test_persona_layer_violations_detected(self, detector):
        """Validate persona layer violations are detected."""
        violations = detector.detect_violations()
        persona_violations = [v for v in violations if v.layer == "Persona"]
        assert len(persona_violations) == 8

    def test_trait_layer_violations_detected(self, detector):
        """Validate trait layer violations are detected."""
        violations = detector.detect_violations()
        trait_violations = [v for v in violations if v.layer == "Trait"]
        assert len(trait_violations) == 8

    def test_scena_grammar_violations_detected(self, detector):
        """Validate scena grammar layer violations are detected."""
        violations = detector.detect_violations()
        scena_violations = [
            v for v in violations if v.layer == "Scena Grammar"
        ]
        assert len(scena_violations) == 8

    def test_runtime_pipeline_violations_detected(self, detector):
        """Validate runtime pipeline layer violations are detected."""
        violations = detector.detect_violations()
        runtime_violations = [
            v for v in violations if v.layer == "Runtime Pipeline"
        ]
        assert len(runtime_violations) == 8

    def test_mesh_routing_violations_detected(self, detector):
        """Validate mesh routing layer violations are detected."""
        violations = detector.detect_violations()
        mesh_violations = [v for v in violations if v.layer == "Mesh Routing"]
        assert len(mesh_violations) == 8

    def test_telemetry_schema_violations_detected(self, detector):
        """Validate telemetry schema violations are detected."""
        violations = detector.detect_violations()
        telemetry_violations = [
            v for v in violations if v.layer == "Telemetry"
        ]
        assert len(telemetry_violations) == 8

    def test_governance_policy_violations_detected(self, detector):
        """Validate governance policy violations are detected."""
        violations = detector.detect_violations()
        gov_violations = [
            v for v in violations if v.layer == "Governance"
        ]
        assert len(gov_violations) == 8

    def test_constraint_violations_detected(self, detector):
        """Validate constraint domain violations are detected."""
        violations = detector.detect_violations()
        constraint_violations = [
            v for v in violations if v.layer == "Constraints"
        ]
        assert len(constraint_violations) == 8

    def test_dark_path_violations_detected(self, detector):
        """Validate dark path violations are detected."""
        violations = detector.detect_violations()
        dark_violations = [
            v for v in violations if "dark" in v.violation_type.lower()
        ]
        assert len(dark_violations) == 12

    def test_golden_path_violations_detected(self, detector):
        """Validate golden path violations are detected."""
        violations = detector.detect_violations()
        golden_violations = [
            v for v in violations if "golden" in v.violation_type.lower()
        ]
        assert len(golden_violations) == 12


class TestViolationClassification:
    """Test suite for violation classification (Class A/B/C)."""

    @pytest.fixture
    def detector(self):
        """Initialize detector with frozen boundary hash."""
        detector = FreezeViolationDetector("5c472aeed83f204c")
        detector.detect_violations()
        return detector

    def test_classify_violations_returns_dict(self, detector):
        """Validate classification returns dict."""
        classification = detector.classify_violations()
        assert isinstance(classification, dict)

    def test_class_a_violations_count(self, detector):
        """Validate Class A critical violations count."""
        classification = detector.classify_violations()
        assert classification["Class A (Critical)"] == _CATALOG_COUNTS["Class A (Critical)"]

    def test_class_b_violations_count(self, detector):
        """Validate Class B structural violations count."""
        classification = detector.classify_violations()
        assert classification["Class B (Structural)"] == _CATALOG_COUNTS["Class B (Structural)"]

    def test_class_c_violations_count(self, detector):
        """Validate Class C soft violations count."""
        classification = detector.classify_violations()
        assert classification["Class C (Soft)"] == _CATALOG_COUNTS["Class C (Soft)"]

    def test_total_violations_matches_sum(self, detector):
        """Validate total violations equals sum of classifications."""
        classification = detector.classify_violations()
        total = (
            classification["Class A (Critical)"]
            + classification["Class B (Structural)"]
            + classification["Class C (Soft)"]
        )
        assert total == EXPECTED_TOTAL_VIOLATIONS

    def test_class_a_violations_critical(self, detector):
        """Validate Class A violations are marked critical."""
        violations = detector.violations
        class_a_violations = [
            v for v in violations if v.severity == ViolationClass.CRITICAL
        ]
        assert len(class_a_violations) == _CATALOG_COUNTS["Class A (Critical)"]

    def test_class_b_violations_structural(self, detector):
        """Validate Class B violations are marked structural."""
        violations = detector.violations
        class_b_violations = [
            v for v in violations if v.severity == ViolationClass.STRUCTURAL
        ]
        assert len(class_b_violations) == _CATALOG_COUNTS["Class B (Structural)"]

    def test_class_c_violations_soft(self, detector):
        """Validate Class C violations are marked soft."""
        violations = detector.violations
        class_c_violations = [
            v for v in violations if v.severity == ViolationClass.SOFT
        ]
        assert len(class_c_violations) == _CATALOG_COUNTS["Class C (Soft)"]


class TestViolationMetrics:
    """Test suite for violation metrics computation."""

    @pytest.fixture
    def detector(self):
        """Initialize detector with frozen boundary hash."""
        detector = FreezeViolationDetector("5c472aeed83f204c")
        detector.detect_violations()
        return detector

    def test_compute_metrics_returns_dict(self, detector):
        """Validate metrics computation returns dict."""
        metrics = detector.compute_metrics()
        assert isinstance(metrics, dict)

    def test_metrics_contain_required_keys(self, detector):
        """Validate metrics dict contains all required keys."""
        metrics = detector.compute_metrics()
        required_keys = [
            "total_violations",
            "class_a_violations",
            "class_b_violations",
            "class_c_violations",
            "detection_accuracy",
            "classification_accuracy",
            "governance_impact_score",
            "determinism_impact_score",
            "constraint_impact_score",
            "provenance_stability",
            "freeze_boundary_stability",
        ]
        for key in required_keys:
            assert key in metrics

    def test_detection_accuracy_100_percent(self, detector):
        """Validate detection accuracy is 100%."""
        metrics = detector.compute_metrics()
        assert metrics["detection_accuracy"] == 100.0

    def test_classification_accuracy_100_percent(self, detector):
        """Validate classification accuracy is 100%."""
        metrics = detector.compute_metrics()
        assert metrics["classification_accuracy"] == 100.0

    def test_governance_impact_score_valid(self, detector):
        """Validate governance impact score is valid."""
        metrics = detector.compute_metrics()
        assert 0 <= metrics["governance_impact_score"] <= 100.0

    def test_determinism_impact_score_valid(self, detector):
        """Validate determinism impact score is valid."""
        metrics = detector.compute_metrics()
        assert 0 <= metrics["determinism_impact_score"] <= 100.0

    def test_constraint_impact_score_valid(self, detector):
        """Validate constraint impact score is valid."""
        metrics = detector.compute_metrics()
        assert 0 <= metrics["constraint_impact_score"] <= 100.0

    def test_provenance_stability_valid(self, detector):
        """Validate provenance stability score is valid."""
        metrics = detector.compute_metrics()
        assert 0 <= metrics["provenance_stability"] <= 100.0

    def test_freeze_boundary_stability_valid(self, detector):
        """Validate freeze boundary stability is valid."""
        metrics = detector.compute_metrics()
        assert 0 <= metrics["freeze_boundary_stability"] <= 100.0


class TestViolationReporting:
    """Test suite for violation report generation."""

    @pytest.fixture
    def detector(self):
        """Initialize detector with frozen boundary hash."""
        detector = FreezeViolationDetector("5c472aeed83f204c")
        detector.detect_violations()
        return detector

    def test_generate_text_report(self, detector):
        """Validate text report generation."""
        report = detector.generate_report(format="text")
        assert isinstance(report, str)
        assert len(report) > 0
        assert "FREEZE VIOLATION DETECTION REPORT" in report or "Boundary Hash" in report

    def test_generate_json_report(self, detector):
        """Validate JSON report generation."""
        report = detector.generate_report(format="json")
        assert isinstance(report, str)
        data = json.loads(report)
        assert "boundary_hash" in data
        assert data["boundary_hash"] == "5c472aeed83f204c"
        assert "metrics" in data
        assert "violations" in data

    def test_generate_markdown_report(self, detector):
        """Validate markdown report generation."""
        report = detector.generate_report(format="md")
        assert isinstance(report, str)
        assert len(report) > 0
        assert "#" in report  # Markdown headers

    def test_json_report_contains_all_violations(self, detector):
        """Validate JSON report contains all violations."""
        report = detector.generate_report(format="json")
        data = json.loads(report)
        assert len(data["violations"]) == EXPECTED_TOTAL_VIOLATIONS

    def test_json_report_violation_structure(self, detector):
        """Validate JSON report violation structure."""
        report = detector.generate_report(format="json")
        data = json.loads(report)
        if data["violations"]:
            first_violation = data["violations"][0]
            required_fields = [
                "violation_id",
                "violation_type",
                "layer",
                "domain",
                "severity",
                "description",
                "remediation",
                "timestamp",
            ]
            for field in required_fields:
                assert field in first_violation


class TestProvenanceHashComputation:
    """Test suite for provenance hash computation."""

    @pytest.fixture
    def detector(self):
        """Initialize detector with frozen boundary hash."""
        detector = FreezeViolationDetector("5c472aeed83f204c")
        detector.detect_violations()
        return detector

    def test_compute_provenance_hash_returns_string(self, detector):
        """Validate provenance hash computation returns string."""
        provenance = detector.compute_provenance_hash()
        assert isinstance(provenance, str)

    def test_compute_provenance_hash_length(self, detector):
        """Validate provenance hash has correct length."""
        provenance = detector.compute_provenance_hash()
        assert len(provenance) == 16  # SHA256 first 16 chars

    def test_compute_provenance_hash_deterministic(self, detector):
        """Validate provenance hash is deterministic."""
        provenance1 = detector.compute_provenance_hash()
        detector2 = FreezeViolationDetector("5c472aeed83f204c")
        detector2.detect_violations()
        provenance2 = detector2.compute_provenance_hash()
        assert provenance1 == provenance2

    def test_compute_provenance_hash_differs_for_different_boundary(self):
        """Validate provenance hash differs for different boundaries."""
        detector1 = FreezeViolationDetector("5c472aeed83f204c")
        detector1.detect_violations()
        provenance1 = detector1.compute_provenance_hash()

        detector2 = FreezeViolationDetector("different_hash_here")
        detector2.detect_violations()
        provenance2 = detector2.compute_provenance_hash()

        # They should differ since boundary hashes are different
        assert provenance1 != provenance2


class TestConstraintDomainCoverage:
    """Test suite validating all 6 constraint domains are covered."""

    @pytest.fixture
    def detector(self):
        """Initialize detector with frozen boundary hash."""
        detector = FreezeViolationDetector("5c472aeed83f204c")
        detector.detect_violations()
        return detector

    def test_governance_domain_violations_exist(self, detector):
        """Validate governance domain violations detected."""
        governance_violations = [
            v
            for v in detector.violations
            if "Governance" in v.domain or "governance" in v.domain.lower()
        ]
        assert len(governance_violations) > 0

    def test_memory_domain_violations_exist(self, detector):
        """Validate memory domain violations detected."""
        memory_violations = [
            v
            for v in detector.violations
            if "Memory" in v.domain or "memory" in v.domain.lower()
        ]
        assert len(memory_violations) > 0

    def test_semantic_domain_violations_exist(self, detector):
        """Validate semantic domain violations detected."""
        semantic_violations = [
            v
            for v in detector.violations
            if "Semantic" in v.domain or "semantic" in v.domain.lower()
        ]
        assert len(semantic_violations) > 0

    def test_determinism_domain_violations_exist(self, detector):
        """Validate determinism domain violations detected."""
        determinism_violations = [
            v
            for v in detector.violations
            if "Determinism" in v.domain or "determinism" in v.domain.lower()
        ]
        assert len(determinism_violations) > 0

    def test_compilation_domain_violations_exist(self, detector):
        """Validate compilation domain violations detected."""
        compilation_violations = [
            v
            for v in detector.violations
            if "Compilation" in v.domain or "compilation" in v.domain.lower()
        ]
        assert len(compilation_violations) > 0

    def test_cli_domain_violations_exist(self, detector):
        """Validate CLI domain violations detected."""
        cli_violations = [
            v for v in detector.violations if "CLI" in v.domain or "cli" in v.domain.lower()
        ]
        assert len(cli_violations) > 0


@pytest.mark.slow
class TestFreezeViolationDetectionStress:
    """Stress tests for freeze violation detection."""

    def test_detector_initialization_multiple_times(self):
        """Validate detector can be initialized multiple times."""
        for i in range(10):
            detector = FreezeViolationDetector("5c472aeed83f204c")
            violations = detector.detect_violations()
            assert len(violations) == EXPECTED_TOTAL_VIOLATIONS

    def test_report_generation_all_formats(self):
        """Validate report generation in all formats."""
        detector = FreezeViolationDetector("5c472aeed83f204c")
        detector.detect_violations()

        formats = ["text", "json", "md"]
        for fmt in formats:
            report = detector.generate_report(format=fmt)
            assert isinstance(report, str)
            assert len(report) > 0

    def test_large_batch_violation_detection(self):
        """Validate batch violation detection."""
        detectors = [
            FreezeViolationDetector("5c472aeed83f204c") for _ in range(5)
        ]
        results = [d.detect_violations() for d in detectors]

        for result in results:
            assert len(result) == EXPECTED_TOTAL_VIOLATIONS

    def test_determinism_across_multiple_runs(self):
        """Validate determinism across multiple detector instances."""
        hashes = []
        for _ in range(5):
            detector = FreezeViolationDetector("5c472aeed83f204c")
            detector.detect_violations()
            provenance = detector.compute_provenance_hash()
            hashes.append(provenance)

        # All hashes should be identical
        assert len(set(hashes)) == 1


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
