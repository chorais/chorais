"""Test suite for contract_evolution_guard.py - CEG 1.0 evolution guard."""

import pytest
from cognition.contracts.contract_version import ContractVersion
from cognition.contracts.contract_diff import ContractDiff, FieldDiff
from cognition.contracts.contract_evolution_guard import (
    ContractEvolutionGuard, ContractFreezeEnforcer, ContractEvolutionValidator
)


class TestContractEvolutionGuard:
    """Test evolution guard."""
    
    def test_validate_evolution_major_version(self):
        diff = ContractDiff()
        diff.breaking_changes = [FieldDiff("f1", "removed")]
        
        valid, error = ContractEvolutionGuard.validate_evolution(
            "TestContract",
            ContractVersion(1, 0, 0),
            ContractVersion(2, 0, 0),
            diff
        )
        assert valid is True
    
    def test_validate_evolution_minor_version_with_breaking_change(self):
        diff = ContractDiff()
        diff.breaking_changes = [FieldDiff("f1", "removed")]
        
        valid, error = ContractEvolutionGuard.validate_evolution(
            "TestContract",
            ContractVersion(1, 0, 0),
            ContractVersion(1, 1, 0),
            diff
        )
        assert valid is False
        assert error == "CEG_COMPAT_001"
    
    def test_validate_evolution_minor_version_with_additive_change(self):
        diff = ContractDiff()
        diff.additive_changes = [FieldDiff("f1", "added")]
        
        valid, error = ContractEvolutionGuard.validate_evolution(
            "TestContract",
            ContractVersion(1, 0, 0),
            ContractVersion(1, 1, 0),
            diff
        )
        assert valid is True
    
    def test_validate_evolution_patch_version_no_changes(self):
        diff = ContractDiff()
        
        valid, error = ContractEvolutionGuard.validate_evolution(
            "TestContract",
            ContractVersion(1, 0, 0),
            ContractVersion(1, 0, 1),
            diff
        )
        assert valid is True
    
    def test_validate_evolution_patch_version_with_additive(self):
        diff = ContractDiff()
        diff.additive_changes = [FieldDiff("f1", "added")]
        
        valid, error = ContractEvolutionGuard.validate_evolution(
            "TestContract",
            ContractVersion(1, 0, 0),
            ContractVersion(1, 0, 1),
            diff
        )
        assert valid is False
        assert error == "CEG_COMPAT_003"


class TestContractFreezeEnforcer:
    """Test freeze enforcer."""
    
    def test_check_freeze_on_frozen_version(self):
        version = ContractVersion(1, 0, 0)
        
        valid, error = ContractFreezeEnforcer.check_freeze_violation("CIC", version)
        assert valid is False
        assert error == "CEG_FREEZE_002"
    
    def test_check_freeze_on_non_frozen_version(self):
        version = ContractVersion(1, 1, 0)
        
        valid, error = ContractFreezeEnforcer.check_freeze_violation("TestContract", version)
        assert valid is True


class TestContractEvolutionValidator:
    """Test evolution validator."""
    
    def test_validate_no_breaking_in_minor(self):
        diff = ContractDiff()
        diff.breaking_changes = [FieldDiff("f1", "removed")]
        
        valid, error = ContractEvolutionValidator.validate_breaking_change_in_minor(diff)
        assert valid is False
        assert error == "CEG_EVOLUTION_004"
    
    def test_validate_additive_only_in_minor(self):
        diff = ContractDiff()
        diff.additive_changes = [FieldDiff("f1", "added")]
        
        valid, error = ContractEvolutionValidator.validate_additive_only_in_minor(diff)
        assert valid is True
    
    def test_validate_no_changes_in_patch(self):
        diff = ContractDiff()
        
        valid, error = ContractEvolutionValidator.validate_no_changes_in_patch(diff)
        assert valid is True


@pytest.mark.slow
class TestContractEvolutionGuardIntegration:
    """Integration tests for evolution guard."""
    
    def test_contract_evolution_sequence(self):
        diffs = [
            ContractDiff(additive_changes=[FieldDiff("f1", "added")]),
            ContractDiff(additive_changes=[FieldDiff("f2", "added")]),
            ContractDiff(),  # patch version - no changes
            ContractDiff(breaking_changes=[FieldDiff("f3", "removed")])  # major version
        ]
        
        versions = [
            ContractVersion(1, 0, 0),
            ContractVersion(1, 1, 0),
            ContractVersion(1, 2, 0),
            ContractVersion(1, 2, 1),
            ContractVersion(2, 0, 0)
        ]
        
        for i in range(len(diffs)):
            valid, error = ContractEvolutionGuard.validate_evolution(
                "TestContract",
                versions[i],
                versions[i + 1],
                diffs[i]
            )
            assert valid is True
