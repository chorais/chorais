"""Test suite for contract_version.py - CEG 1.0 versioning."""

import pytest
from cognition.contracts.contract_version import (
    ContractVersion, ContractVersionParser, ContractVersionValidator, ContractVersionEnforcer
)


class TestContractVersion:
    """Test contract version class."""
    
    def test_version_creation(self):
        version = ContractVersion(1, 2, 3)
        assert version.major == 1
        assert version.minor == 2
        assert version.patch == 3
    
    def test_version_string_representation(self):
        version = ContractVersion(1, 2, 3)
        assert str(version) == "1.2.3"
    
    def test_version_equality(self):
        v1 = ContractVersion(1, 2, 3)
        v2 = ContractVersion(1, 2, 3)
        v3 = ContractVersion(1, 2, 4)
        
        assert v1 == v2
        assert not (v1 == v3)
    
    def test_version_less_than(self):
        v1 = ContractVersion(1, 2, 3)
        v2 = ContractVersion(1, 2, 4)
        v3 = ContractVersion(1, 3, 0)
        v4 = ContractVersion(2, 0, 0)
        
        assert v1 < v2
        assert v1 < v3
        assert v1 < v4
        assert not (v2 < v1)


class TestContractVersionParser:
    """Test version parser."""
    
    def test_parse_valid_version(self):
        version = ContractVersionParser.parse("1.2.3")
        assert version is not None
        assert version.major == 1
        assert version.minor == 2
        assert version.patch == 3
    
    def test_parse_invalid_version(self):
        assert ContractVersionParser.parse("1.2") is None
        assert ContractVersionParser.parse("1.2.3.4") is None
        assert ContractVersionParser.parse("a.b.c") is None


class TestContractVersionValidator:
    """Test version validator."""
    
    def test_is_major_version_bump(self):
        old = ContractVersion(1, 0, 0)
        new = ContractVersion(2, 0, 0)
        
        assert ContractVersionValidator.is_major_version_bump(old, new)
    
    def test_is_minor_version_bump(self):
        old = ContractVersion(1, 0, 0)
        new = ContractVersion(1, 1, 0)
        
        assert ContractVersionValidator.is_minor_version_bump(old, new)
    
    def test_is_patch_version_bump(self):
        old = ContractVersion(1, 0, 0)
        new = ContractVersion(1, 0, 1)
        
        assert ContractVersionValidator.is_patch_version_bump(old, new)
    
    def test_get_version_type(self):
        old = ContractVersion(1, 0, 0)
        
        assert ContractVersionValidator.get_version_type(old, ContractVersion(2, 0, 0)) == "major"
        assert ContractVersionValidator.get_version_type(old, ContractVersion(1, 1, 0)) == "minor"
        assert ContractVersionValidator.get_version_type(old, ContractVersion(1, 0, 1)) == "patch"


class TestContractVersionEnforcer:
    """Test version enforcer."""
    
    def test_frozen_version_detection(self):
        cic_frozen = ContractVersion(1, 0, 0)
        
        assert ContractVersionEnforcer.is_frozen("CIC", cic_frozen)
        assert not ContractVersionEnforcer.is_frozen("CIC", ContractVersion(1, 0, 1))
    
    def test_enforce_frozen_constraint(self):
        old = ContractVersion(1, 0, 0)
        new = ContractVersion(1, 0, 1)
        
        valid, error = ContractVersionEnforcer.enforce_version_constraint("CIC", old, new)
        assert not valid
        assert error == "CEG_FREEZE_001"


@pytest.mark.slow
class TestContractVersionIntegration:
    """Integration tests for contract versioning."""
    
    def test_version_evolution_sequence(self):
        versions = [
            ContractVersion(1, 0, 0),
            ContractVersion(1, 1, 0),
            ContractVersion(1, 1, 1),
            ContractVersion(1, 2, 0),
            ContractVersion(2, 0, 0)
        ]
        
        for i in range(len(versions) - 1):
            assert versions[i] < versions[i + 1]
    
    def test_version_freeze_across_sequence(self):
        # Freeze at 1.0.0
        old = ContractVersion(1, 0, 0)
        
        # Cannot advance any component
        for new_version in [
            ContractVersion(1, 0, 1),
            ContractVersion(1, 1, 0),
            ContractVersion(2, 0, 0)
        ]:
            valid, error = ContractVersionEnforcer.enforce_version_constraint("CIC", old, new_version)
            assert not valid
