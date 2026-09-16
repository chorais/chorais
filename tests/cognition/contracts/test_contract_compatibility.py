"""Test suite for contract_compatibility.py - CEG 1.0 compatibility."""

import pytest
from cognition.contracts.contract_version import ContractVersion
from cognition.contracts.contract_diff import ContractDiff, FieldDiff
from cognition.contracts.contract_compatibility import (
    ContractCompatibilityMatrix, ContractCompatibilityValidator
)


class TestContractCompatibilityMatrix:
    """Test compatibility matrix."""
    
    def test_forward_compatibility_same_major(self):
        old = ContractVersion(1, 0, 0)
        new = ContractVersion(1, 1, 0)
        
        valid, error = ContractCompatibilityMatrix.check_forward_compatibility(old, new)
        assert valid is True
    
    def test_forward_compatibility_different_major(self):
        old = ContractVersion(1, 0, 0)
        new = ContractVersion(2, 0, 0)
        
        valid, error = ContractCompatibilityMatrix.check_forward_compatibility(old, new)
        assert valid is False
        assert error == "CEG_COMPAT_004"
    
    def test_backward_compatibility_same_major_same_minor(self):
        old = ContractVersion(1, 0, 0)
        new = ContractVersion(1, 0, 1)
        
        valid, error = ContractCompatibilityMatrix.check_backward_compatibility(old, new)
        assert valid is True
    
    def test_backward_compatibility_different_major(self):
        old = ContractVersion(1, 0, 0)
        new = ContractVersion(2, 0, 0)
        
        valid, error = ContractCompatibilityMatrix.check_backward_compatibility(old, new)
        assert valid is False
        assert error == "CEG_COMPAT_006"
    
    def test_check_compatibility_both(self):
        old = ContractVersion(1, 0, 0)
        new = ContractVersion(1, 0, 1)
        
        valid, error = ContractCompatibilityMatrix.check_compatibility(old, new, "both")
        assert valid is True


class TestContractCompatibilityValidator:
    """Test compatibility validator."""
    
    def test_validate_diff_for_major(self):
        diff = ContractDiff()
        diff.breaking_changes = [FieldDiff("f1", "removed")]
        
        old = ContractVersion(1, 0, 0)
        new = ContractVersion(2, 0, 0)
        
        valid, error = ContractCompatibilityValidator.validate_diff_compatibility(diff, old, new)
        assert valid is True
    
    def test_validate_diff_for_minor_with_breaking(self):
        diff = ContractDiff()
        diff.breaking_changes = [FieldDiff("f1", "removed")]
        
        old = ContractVersion(1, 0, 0)
        new = ContractVersion(1, 1, 0)
        
        valid, error = ContractCompatibilityValidator.validate_diff_compatibility(diff, old, new)
        assert valid is False
        assert error == "CEG_COMPAT_008"
    
    def test_validate_diff_for_patch_with_additive(self):
        diff = ContractDiff()
        diff.additive_changes = [FieldDiff("f1", "added")]
        
        old = ContractVersion(1, 0, 0)
        new = ContractVersion(1, 0, 1)
        
        valid, error = ContractCompatibilityValidator.validate_diff_compatibility(diff, old, new)
        assert valid is False
        assert error == "CEG_COMPAT_009"
    
    def test_build_compatibility_matrix(self):
        versions = [
            ContractVersion(1, 0, 0),
            ContractVersion(1, 1, 0),
            ContractVersion(2, 0, 0)
        ]
        
        matrix = ContractCompatibilityValidator.build_compatibility_matrix("TestContract", versions)
        
        assert "1.0.0" in matrix
        assert "1.1.0" in matrix
        assert "2.0.0" in matrix


@pytest.mark.slow
class TestContractCompatibilityIntegration:
    """Integration tests for compatibility checking."""
    
    def test_version_compatibility_chain(self):
        versions = [
            ContractVersion(1, 0, 0),
            ContractVersion(1, 1, 0),
            ContractVersion(1, 1, 1),
            ContractVersion(2, 0, 0)
        ]
        
        # Check forward compatibility
        for i in range(len(versions) - 1):
            valid, _ = ContractCompatibilityMatrix.check_forward_compatibility(versions[i], versions[i + 1])
            # 1.x -> 2.x should be incompatible
            if versions[i].major != versions[i + 1].major:
                assert valid is False
            else:
                assert valid is True
