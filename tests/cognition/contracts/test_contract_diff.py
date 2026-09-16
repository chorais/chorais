"""Test suite for contract_diff.py - CEG 1.0 diff engine."""

import pytest
from cognition.contracts.contract_diff import (
    FieldDiff, ContractDiff, ContractDiffEngine, ContractDiffAnalyzer
)


class TestFieldDiff:
    """Test field diff class."""
    
    def test_field_diff_creation(self):
        diff = FieldDiff(field_name="test_field", change_type="added")
        assert diff.field_name == "test_field"
        assert diff.change_type == "added"


class TestContractDiffEngine:
    """Test contract diff engine."""
    
    def test_diff_added_field(self):
        old = {"field1": {"type": "string"}}
        new = {"field1": {"type": "string"}, "field2": {"type": "int"}}
        
        diff = ContractDiffEngine.diff_schemas(old, new)
        
        assert len(diff.additive_changes) == 1
        assert diff.additive_changes[0].field_name == "field2"
        assert len(diff.breaking_changes) == 0
        assert diff.compatible is True
    
    def test_diff_removed_field(self):
        old = {"field1": {"type": "string"}, "field2": {"type": "int"}}
        new = {"field1": {"type": "string"}}
        
        diff = ContractDiffEngine.diff_schemas(old, new)
        
        assert len(diff.breaking_changes) == 1
        assert diff.breaking_changes[0].field_name == "field2"
        assert diff.compatible is False
    
    def test_diff_changed_type(self):
        old = {"field1": {"type": "string"}}
        new = {"field1": {"type": "int"}}
        
        diff = ContractDiffEngine.diff_schemas(old, new)
        
        assert len(diff.breaking_changes) == 1
        assert diff.breaking_changes[0].change_type == "changed_type"
        assert diff.compatible is False
    
    def test_diff_enum_added_value(self):
        old = {"values": ["ACTIVE", "INACTIVE"]}
        new = {"values": ["ACTIVE", "INACTIVE", "PENDING"]}
        
        diff = ContractDiffEngine.diff_enums(old, new)
        
        assert len(diff.additive_changes) == 1
        assert diff.compatible is True
    
    def test_diff_enum_removed_value(self):
        old = {"values": ["ACTIVE", "INACTIVE", "PENDING"]}
        new = {"values": ["ACTIVE", "INACTIVE"]}
        
        diff = ContractDiffEngine.diff_enums(old, new)
        
        assert len(diff.breaking_changes) == 1
        assert diff.compatible is False


class TestContractDiffAnalyzer:
    """Test diff analyzer."""
    
    def test_analyze_for_major_bump(self):
        diff = ContractDiff()
        diff.breaking_changes = [FieldDiff("f1", "removed")]
        
        valid, error = ContractDiffAnalyzer.analyze_for_major_bump(diff)
        assert valid is True
    
    def test_analyze_for_minor_bump_with_breaking_change(self):
        diff = ContractDiff()
        diff.breaking_changes = [FieldDiff("f1", "removed")]
        
        valid, error = ContractDiffAnalyzer.analyze_for_minor_bump(diff)
        assert valid is False
        assert error == "CEG_COMPAT_001"
    
    def test_analyze_for_minor_bump_with_additive_change(self):
        diff = ContractDiff()
        diff.additive_changes = [FieldDiff("f1", "added")]
        
        valid, error = ContractDiffAnalyzer.analyze_for_minor_bump(diff)
        assert valid is True
    
    def test_analyze_for_patch_bump_with_breaking_change(self):
        diff = ContractDiff()
        diff.breaking_changes = [FieldDiff("f1", "removed")]
        
        valid, error = ContractDiffAnalyzer.analyze_for_patch_bump(diff)
        assert valid is False
        assert error == "CEG_COMPAT_002"
    
    def test_analyze_for_patch_bump_with_additive_change(self):
        diff = ContractDiff()
        diff.additive_changes = [FieldDiff("f1", "added")]
        
        valid, error = ContractDiffAnalyzer.analyze_for_patch_bump(diff)
        assert valid is False
        assert error == "CEG_COMPAT_003"


@pytest.mark.slow
class TestContractDiffIntegration:
    """Integration tests for contract diffing."""
    
    def test_complex_schema_diff(self):
        old = {
            "field1": {"type": "string"},
            "field2": {"type": "int"},
            "field3": {"type": "bool"}
        }
        new = {
            "field1": {"type": "string"},
            "field2": {"type": "int"},
            "field4": {"type": "string"}
        }
        
        diff = ContractDiffEngine.diff_schemas(old, new)
        
        # field3 removed (breaking), field4 added (additive)
        assert len(diff.breaking_changes) == 1
        assert len(diff.additive_changes) == 1
        assert diff.compatible is False
