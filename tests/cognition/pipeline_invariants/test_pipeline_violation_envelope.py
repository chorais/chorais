"""Test suite for pipeline_violation_envelope.py - PWI 1.0 violations."""

import pytest
from cognition.pipeline_invariants.pipeline_violation_envelope import (
    ViolationSeverity, PipelineViolationEnvelope, PipelineViolationEnvelopeList,
    PipelineViolationBuilder, PipelineViolationAnalyzer, PipelineViolationReporter
)


class TestPipelineViolationEnvelope:
    """Test violation envelope."""
    
    def test_envelope_creation(self):
        envelope = PipelineViolationEnvelope(
            pipeline_stage="CIC",
            invariant_name="test_invariant",
            severity=ViolationSeverity.CRITICAL,
            error_code="PWI_001",
            error_message="Test violation"
        )
        
        assert envelope.pipeline_stage == "CIC"
        assert envelope.invariant_name == "test_invariant"
        assert envelope.severity == ViolationSeverity.CRITICAL
    
    def test_envelope_has_violation_id(self):
        envelope = PipelineViolationEnvelope()
        
        assert envelope.violation_id is not None
        assert len(envelope.violation_id) > 0
    
    def test_envelope_has_timestamp(self):
        envelope = PipelineViolationEnvelope()
        
        assert envelope.timestamp is not None
        assert "Z" in envelope.timestamp  # ISO-8601 with Z


class TestPipelineViolationEnvelopeList:
    """Test violation envelope list."""
    
    def test_list_creation(self):
        violations = PipelineViolationEnvelopeList()
        
        assert violations.violation_count() == 0
    
    def test_add_violation(self):
        violations = PipelineViolationEnvelopeList()
        envelope = PipelineViolationEnvelope(
            pipeline_stage="CIC",
            invariant_name="test",
            severity=ViolationSeverity.HIGH
        )
        
        violations.add_violation(envelope)
        
        assert violations.violation_count() == 1
    
    def test_get_critical_violations(self):
        violations = PipelineViolationEnvelopeList()
        
        violations.add_violation(
            PipelineViolationEnvelope(
                pipeline_stage="CIC",
                invariant_name="critical",
                severity=ViolationSeverity.CRITICAL
            )
        )
        violations.add_violation(
            PipelineViolationEnvelope(
                pipeline_stage="CRC",
                invariant_name="high",
                severity=ViolationSeverity.HIGH
            )
        )
        
        critical = violations.get_critical_violations()
        assert len(critical) == 1
    
    def test_get_violations_by_stage(self):
        violations = PipelineViolationEnvelopeList()
        
        violations.add_violation(
            PipelineViolationEnvelope(
                pipeline_stage="CIC",
                invariant_name="test1",
                severity=ViolationSeverity.HIGH
            )
        )
        violations.add_violation(
            PipelineViolationEnvelope(
                pipeline_stage="CIC",
                invariant_name="test2",
                severity=ViolationSeverity.MEDIUM
            )
        )
        
        cic_violations = violations.get_violations_by_stage("CIC")
        assert len(cic_violations) == 2
    
    def test_has_critical_violations(self):
        violations = PipelineViolationEnvelopeList()
        
        assert violations.has_critical_violations() is False
        
        violations.add_violation(
            PipelineViolationEnvelope(
                pipeline_stage="CIC",
                severity=ViolationSeverity.CRITICAL
            )
        )
        
        assert violations.has_critical_violations() is True


class TestPipelineViolationBuilder:
    """Test violation builder."""
    
    def test_builder_chain(self):
        violation = (
            PipelineViolationBuilder()
            .stage("CIC")
            .invariant("test_invariant")
            .severity(ViolationSeverity.CRITICAL)
            .error_code("PWI_001")
            .error_message("Test error")
            .build()
        )
        
        assert violation.pipeline_stage == "CIC"
        assert violation.invariant_name == "test_invariant"
        assert violation.severity == ViolationSeverity.CRITICAL
    
    def test_builder_add_context(self):
        violation = (
            PipelineViolationBuilder()
            .stage("CIC")
            .add_context("key1", "value1")
            .add_context("key2", "value2")
            .build()
        )
        
        assert violation.context["key1"] == "value1"
        assert violation.context["key2"] == "value2"


class TestPipelineViolationAnalyzer:
    """Test violation analyzer."""
    
    def test_get_violation_summary(self):
        violations = PipelineViolationEnvelopeList()
        
        violations.add_violation(
            PipelineViolationEnvelope(
                pipeline_stage="CIC",
                severity=ViolationSeverity.CRITICAL
            )
        )
        violations.add_violation(
            PipelineViolationEnvelope(
                pipeline_stage="CIC",
                severity=ViolationSeverity.HIGH
            )
        )
        violations.add_violation(
            PipelineViolationEnvelope(
                pipeline_stage="CRC",
                severity=ViolationSeverity.MEDIUM
            )
        )
        
        summary = PipelineViolationAnalyzer.get_violation_summary(violations)
        
        assert summary["total_violations"] == 3
        assert summary["critical"] == 1
        assert summary["high"] == 1
        assert summary["by_stage"]["CIC"] == 2
        assert summary["by_stage"]["CRC"] == 1
    
    def test_get_blocking_violations(self):
        violations = PipelineViolationEnvelopeList()
        
        # Critical violations always block
        violations.add_violation(
            PipelineViolationEnvelope(
                pipeline_stage="CIC",
                severity=ViolationSeverity.CRITICAL
            )
        )
        
        # High violations in critical path block
        violations.add_violation(
            PipelineViolationEnvelope(
                pipeline_stage="CEC",
                severity=ViolationSeverity.HIGH
            )
        )
        
        # High violations outside critical path don't block
        violations.add_violation(
            PipelineViolationEnvelope(
                pipeline_stage="QNC",
                severity=ViolationSeverity.HIGH
            )
        )
        
        blocking = PipelineViolationAnalyzer.get_blocking_violations(violations)
        
        # Should have 2 blocking violations
        assert len(blocking) == 2
    
    def test_get_severity_distribution(self):
        violations = PipelineViolationEnvelopeList()
        
        violations.add_violation(
            PipelineViolationEnvelope(severity=ViolationSeverity.CRITICAL)
        )
        violations.add_violation(
            PipelineViolationEnvelope(severity=ViolationSeverity.HIGH)
        )
        violations.add_violation(
            PipelineViolationEnvelope(severity=ViolationSeverity.MEDIUM)
        )
        violations.add_violation(
            PipelineViolationEnvelope(severity=ViolationSeverity.LOW)
        )
        
        distribution = PipelineViolationAnalyzer.get_severity_distribution(violations)
        
        assert distribution["critical"] == 1
        assert distribution["high"] == 1
        assert distribution["medium"] == 1
        assert distribution["low"] == 1


class TestPipelineViolationReporter:
    """Test violation reporter."""
    
    def test_generate_report(self):
        violations = PipelineViolationEnvelopeList()
        
        violations.add_violation(
            PipelineViolationEnvelope(
                pipeline_stage="CIC",
                invariant_name="test",
                severity=ViolationSeverity.CRITICAL,
                error_code="PWI_001"
            )
        )
        
        report = PipelineViolationReporter.generate_report(violations)
        
        assert "PWIV 1.0" in report
        assert "Total Violations: 1" in report
        assert "PWI_001" in report
    
    def test_export_json(self):
        violations = PipelineViolationEnvelopeList()
        
        violations.add_violation(
            PipelineViolationEnvelope(
                pipeline_stage="CIC",
                severity=ViolationSeverity.HIGH
            )
        )
        
        json_str = PipelineViolationReporter.export_json(violations)
        
        assert "violations" in json_str
        assert "CIC" in json_str


@pytest.mark.slow
class TestPipelineViolationEnvelopeIntegration:
    """Integration tests for violation envelopes."""
    
    def test_full_violation_workflow(self):
        violations = PipelineViolationEnvelopeList()
        
        # Create violations across pipeline
        for stage in ["CIC", "CEC", "CTC-R"]:
            violations.add_violation(
                PipelineViolationEnvelope(
                    pipeline_stage=stage,
                    invariant_name=f"{stage}_invariant",
                    severity=ViolationSeverity.HIGH,
                    error_code=f"PWI_{stage}"
                )
            )
        
        # Verify analysis
        summary = PipelineViolationAnalyzer.get_violation_summary(violations)
        assert summary["total_violations"] == 3
        
        blocking = PipelineViolationAnalyzer.get_blocking_violations(violations)
        assert len(blocking) == 3  # All critical path stages
        
        # Generate report
        report = PipelineViolationReporter.generate_report(violations)
        assert len(report) > 0
    
    def test_violation_determinism(self):
        violations1 = PipelineViolationEnvelopeList()
        violations2 = PipelineViolationEnvelopeList()
        
        # Same violations
        for violations in [violations1, violations2]:
            violations.add_violation(
                PipelineViolationEnvelope(
                    pipeline_stage="CIC",
                    severity=ViolationSeverity.CRITICAL
                )
            )
        
        # Should have same counts
        assert violations1.violation_count() == violations2.violation_count()
        assert len(violations1.get_critical_violations()) == len(violations2.get_critical_violations())
