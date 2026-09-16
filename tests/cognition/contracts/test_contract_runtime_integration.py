"""Test suite for contract_runtime_integration.py - CEG 1.0 runtime integration."""

import pytest
from cognition.contracts.contract_runtime_integration import (
    ContractVersionLogEntry, ContractDiffLogEntry, ContractEvolutionViolationEntry,
    ContractVersionLog, ContractDiffLog, ContractEvolutionViolationLog,
    ContractEvolutionExecutor
)


class TestContractVersionLogEntry:
    """Test version log entry."""
    
    def test_version_log_entry_creation(self):
        entry = ContractVersionLogEntry(
            contract_name="TestContract",
            old_version="1.0.0",
            new_version="1.1.0",
            version_type="minor"
        )
        
        assert entry.contract_name == "TestContract"
        assert entry.old_version == "1.0.0"
        assert entry.new_version == "1.1.0"
    
    def test_version_log_entry_to_dict(self):
        entry = ContractVersionLogEntry(
            contract_name="TestContract",
            old_version="1.0.0",
            new_version="1.1.0",
            version_type="minor"
        )
        
        d = entry.to_dict()
        assert d["contract_name"] == "TestContract"
        assert d["old_version"] == "1.0.0"


class TestContractDiffLogEntry:
    """Test diff log entry."""
    
    def test_diff_log_entry_creation(self):
        entry = ContractDiffLogEntry(
            contract_name="TestContract",
            old_version="1.0.0",
            new_version="1.1.0",
            breaking_changes_count=0,
            additive_changes_count=1,
            patch_changes_count=0,
            compatible=True
        )
        
        assert entry.compatible is True
        assert entry.additive_changes_count == 1


class TestContractEvolutionViolationEntry:
    """Test violation entry."""
    
    def test_violation_entry_creation(self):
        entry = ContractEvolutionViolationEntry(
            contract_name="TestContract",
            violation_code="CEG_COMPAT_001",
            violation_message="Breaking changes in minor version",
            old_version="1.0.0",
            new_version="1.1.0",
            severity="critical"
        )
        
        assert entry.violation_code == "CEG_COMPAT_001"
        assert entry.severity == "critical"


class TestContractVersionLog:
    """Test version log."""
    
    def test_version_log_creation(self):
        log = ContractVersionLog()
        assert len(log.entries) == 0
    
    def test_version_log_to_dict(self):
        log = ContractVersionLog()
        d = log.to_dict()
        assert "entries" in d


class TestContractEvolutionExecutor:
    """Test executor."""
    
    def test_executor_creation(self):
        executor = ContractEvolutionExecutor()
        assert len(executor.version_log.entries) == 0
        assert len(executor.diff_log.entries) == 0
        assert len(executor.violation_log.violations) == 0
    
    def test_check_contract_evolution_valid(self):
        executor = ContractEvolutionExecutor()
        
        old_schema = {"field1": {"type": "string"}}
        new_schema = {"field1": {"type": "string"}, "field2": {"type": "int"}}
        
        valid, error = executor.check_contract_evolution(
            "TestContract",
            "1.0.0",
            "1.1.0",
            old_schema,
            new_schema
        )
        
        assert valid is True
        assert len(executor.version_log.entries) == 1
    
    def test_check_contract_evolution_invalid(self):
        executor = ContractEvolutionExecutor()
        
        old_schema = {"field1": {"type": "string"}, "field2": {"type": "int"}}
        new_schema = {"field1": {"type": "string"}}
        
        valid, error = executor.check_contract_evolution(
            "TestContract",
            "1.0.0",
            "1.1.0",
            old_schema,
            new_schema
        )
        
        assert valid is False
        assert len(executor.violation_log.violations) == 1
    
    def test_get_audit_trail(self):
        executor = ContractEvolutionExecutor()
        
        trail = executor.get_audit_trail()
        assert "versions" in trail
        assert "diffs" in trail
        assert "violations" in trail


@pytest.mark.slow
class TestContractEvolutionRuntimeIntegration:
    """Integration tests for runtime evolution checking."""
    
    def test_batch_evolution_checking(self):
        executor = ContractEvolutionExecutor()
        
        versions = ["1.0.0", "1.1.0", "1.1.1"]
        schemas = [
            {"field1": {"type": "string"}},
            {"field1": {"type": "string"}, "field2": {"type": "int"}},
            {"field1": {"type": "string"}, "field2": {"type": "int"}}
        ]
        
        valid, error = executor.check_batch_evolution(
            "TestContract",
            versions,
            schemas
        )
        
        assert valid is True
        assert len(executor.version_log.entries) == 2
    
    def test_evolution_with_violation_logging(self):
        executor = ContractEvolutionExecutor()
        
        old_schema = {"field1": {"type": "string"}, "field2": {"type": "int"}}
        new_schema = {"field1": {"type": "string"}}
        
        executor.check_contract_evolution(
            "TestContract",
            "1.0.0",
            "1.1.0",
            old_schema,
            new_schema
        )
        
        violations = executor.get_violation_log()
        assert len(violations) == 1
        assert violations[0]["violation_code"] == "CEG_COMPAT_001"
