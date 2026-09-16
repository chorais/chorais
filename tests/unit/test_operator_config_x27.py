"""
Tests for operator configuration system (Phase 7).

Covers:
- Operator config loading and validation
- Environment variable parsing
- Config variations (default, permissive, stress-test)
- Sub-config validation
- Immutability and freezing
"""

import pytest
from chorais.runtime.operator_config import (
    DeterminismOperatorConfig,
    EnvelopeOperatorConfig,
    GovernanceOperatorConfig,
    OperatorConfig,
    ProvenanceOperatorConfig,
    RegistryOperatorConfig,
    DistributedExecutionOperatorConfig,
)


class TestDeterminismOperatorConfig:
    """Test determinism configuration."""

    def test_default_config_is_strict(self):
        """Default config should have strict enforcement."""
        cfg = DeterminismOperatorConfig()
        assert cfg.confidence_threshold == 0.95
        assert cfg.drift_sensitivity == "strict"
        assert cfg.enable_drift_detection is True
        assert cfg.determinism_timeout_seconds == 30.0

    def test_validate_default_passes(self):
        """Default config should validate successfully."""
        cfg = DeterminismOperatorConfig()
        is_valid, errors = cfg.validate()
        assert is_valid is True
        assert len(errors) == 0

    def test_validate_invalid_confidence(self):
        """Invalid confidence threshold should fail validation."""
        cfg = DeterminismOperatorConfig(confidence_threshold=1.5)
        is_valid, errors = cfg.validate()
        assert is_valid is False
        assert any("confidence_threshold" in e for e in errors)

    def test_validate_invalid_drift_sensitivity(self):
        """Invalid drift sensitivity should fail validation."""
        cfg = DeterminismOperatorConfig(drift_sensitivity="invalid")
        is_valid, errors = cfg.validate()
        assert is_valid is False
        assert any("drift_sensitivity" in e for e in errors)

    def test_config_is_immutable(self):
        """Config should be frozen."""
        cfg = DeterminismOperatorConfig()
        with pytest.raises(Exception):  # FrozenInstanceError
            cfg.confidence_threshold = 0.80

    def test_custom_drift_tolerance(self):
        """Should allow custom drift tolerance for moderate mode."""
        cfg = DeterminismOperatorConfig(
            drift_sensitivity="moderate",
            drift_tolerance_percent=5.0
        )
        is_valid, errors = cfg.validate()
        assert is_valid is True


class TestGovernanceOperatorConfig:
    """Test governance configuration."""

    def test_default_governance_is_strict(self):
        """Default config should have strict governance."""
        cfg = GovernanceOperatorConfig()
        assert cfg.governance_posture == "strict"
        assert cfg.require_governance_consistency is True
        assert cfg.decision_ordering_strict is True

    def test_validate_default_passes(self):
        """Default config should validate."""
        cfg = GovernanceOperatorConfig()
        is_valid, errors = cfg.validate()
        assert is_valid is True

    def test_validate_invalid_posture(self):
        """Invalid governance posture should fail."""
        cfg = GovernanceOperatorConfig(governance_posture="invalid")
        is_valid, errors = cfg.validate()
        assert is_valid is False

    def test_permissive_posture(self):
        """Should allow permissive governance posture."""
        cfg = GovernanceOperatorConfig(governance_posture="permissive")
        is_valid, errors = cfg.validate()
        assert is_valid is True
        assert cfg.governance_posture == "permissive"


class TestRegistryOperatorConfig:
    """Test registry configuration."""

    def test_default_registry_is_strong_consistency(self):
        """Default should require strong consistency and consensus."""
        cfg = RegistryOperatorConfig()
        assert cfg.consistency_level == "strong"
        assert cfg.conflict_strategy == "consensus-required"
        assert cfg.require_registry_consensus is True

    def test_validate_default_passes(self):
        """Default should validate."""
        cfg = RegistryOperatorConfig()
        is_valid, errors = cfg.validate()
        assert is_valid is True

    def test_validate_invalid_conflict_strategy(self):
        """Invalid conflict strategy should fail."""
        cfg = RegistryOperatorConfig(conflict_strategy="invalid")
        is_valid, errors = cfg.validate()
        assert is_valid is False

    def test_eventual_consistency_mode(self):
        """Should support eventual consistency."""
        cfg = RegistryOperatorConfig(consistency_level="eventual")
        is_valid, errors = cfg.validate()
        assert is_valid is True

    def test_first_write_wins_strategy(self):
        """Should support first-write-wins strategy."""
        cfg = RegistryOperatorConfig(conflict_strategy="first-write-wins")
        is_valid, errors = cfg.validate()
        assert is_valid is True


class TestProvenanceOperatorConfig:
    """Test provenance configuration."""

    def test_default_provenance_is_strict(self):
        """Default should require strict provenance."""
        cfg = ProvenanceOperatorConfig()
        assert cfg.provenance_strictness == "strict"
        assert cfg.require_lineage_consistency is True
        assert cfg.capture_restart_events is True
        assert cfg.capture_lowering_events is True

    def test_validate_default_passes(self):
        """Default should validate."""
        cfg = ProvenanceOperatorConfig()
        is_valid, errors = cfg.validate()
        assert is_valid is True

    def test_validate_invalid_strictness(self):
        """Invalid strictness should fail."""
        cfg = ProvenanceOperatorConfig(provenance_strictness="invalid")
        is_valid, errors = cfg.validate()
        assert is_valid is False

    def test_moderate_provenance(self):
        """Should support moderate provenance strictness."""
        cfg = ProvenanceOperatorConfig(provenance_strictness="moderate")
        is_valid, errors = cfg.validate()
        assert is_valid is True

    def test_lineage_compression(self):
        """Should support lineage compression."""
        cfg = ProvenanceOperatorConfig(enable_lineage_compression=True)
        is_valid, errors = cfg.validate()
        assert is_valid is True


class TestEnvelopeOperatorConfig:
    """Test envelope configuration."""

    def test_default_envelope_is_strict(self):
        """Default should require strict envelope sealing."""
        cfg = EnvelopeOperatorConfig()
        assert cfg.envelope_sealing_strictness == "strict"
        assert cfg.require_governance_metadata is True
        assert cfg.require_provenance_metadata is True
        assert cfg.envelope_signature_algorithm == "sha256"

    def test_validate_default_passes(self):
        """Default should validate."""
        cfg = EnvelopeOperatorConfig()
        is_valid, errors = cfg.validate()
        assert is_valid is True

    def test_validate_invalid_sealing_strictness(self):
        """Invalid sealing strictness should fail."""
        cfg = EnvelopeOperatorConfig(envelope_sealing_strictness="invalid")
        is_valid, errors = cfg.validate()
        assert is_valid is False

    def test_sha512_algorithm(self):
        """Should support SHA512 algorithm."""
        cfg = EnvelopeOperatorConfig(envelope_signature_algorithm="sha512")
        is_valid, errors = cfg.validate()
        assert is_valid is True

    def test_envelope_compression(self):
        """Should support envelope compression."""
        cfg = EnvelopeOperatorConfig(enable_envelope_compression=True)
        is_valid, errors = cfg.validate()
        assert is_valid is True

    def test_custom_max_size(self):
        """Should allow custom max envelope size."""
        cfg = EnvelopeOperatorConfig(max_envelope_size_bytes=50 * 1024 * 1024)
        is_valid, errors = cfg.validate()
        assert is_valid is True


class TestDistributedExecutionOperatorConfig:
    """Test distributed execution configuration."""

    def test_default_is_distributed(self):
        """Default should be distributed mode."""
        cfg = DistributedExecutionOperatorConfig()
        assert cfg.execution_mode == "distributed"
        assert cfg.partition_count == 4

    def test_validate_default_passes(self):
        """Default should validate."""
        cfg = DistributedExecutionOperatorConfig()
        is_valid, errors = cfg.validate()
        assert is_valid is True

    def test_single_node_mode(self):
        """Should support single-node mode."""
        cfg = DistributedExecutionOperatorConfig(execution_mode="single-node")
        is_valid, errors = cfg.validate()
        assert is_valid is True

    def test_hybrid_mode(self):
        """Should support hybrid mode."""
        cfg = DistributedExecutionOperatorConfig(execution_mode="hybrid")
        is_valid, errors = cfg.validate()
        assert is_valid is True

    def test_partition_counts(self):
        """Should allow various partition counts."""
        for count in [1, 4, 8, 16, 32]:
            cfg = DistributedExecutionOperatorConfig(partition_count=count)
            is_valid, errors = cfg.validate()
            assert is_valid is True

    def test_node_dropout_simulation(self):
        """Should support node dropout simulation."""
        cfg = DistributedExecutionOperatorConfig(
            node_dropout_simulation=True,
            node_dropout_probability=0.1
        )
        is_valid, errors = cfg.validate()
        assert is_valid is True

    def test_stress_test_mode(self):
        """Should support stress test configuration."""
        cfg = DistributedExecutionOperatorConfig(
            partition_count=32,
            node_dropout_simulation=True,
            registry_divergence_simulation=True,
            determinism_drift_simulation=True
        )
        is_valid, errors = cfg.validate()
        assert is_valid is True


class TestMasterOperatorConfig:
    """Test master operator configuration."""

    def test_default_config_all_strict(self):
        """Default master config should be all strict."""
        cfg = OperatorConfig.default()
        assert cfg.determinism.confidence_threshold == 0.95
        assert cfg.governance.governance_posture == "strict"
        assert cfg.registry.consistency_level == "strong"
        assert cfg.provenance.provenance_strictness == "strict"
        assert cfg.envelope.envelope_sealing_strictness == "strict"

    def test_default_validates(self):
        """Default config should validate completely."""
        cfg = OperatorConfig.default()
        is_valid, errors = cfg.validate()
        assert is_valid is True
        assert len(errors) == 0

    def test_from_dict_creation(self):
        """Should create config from dict."""
        cfg_dict = {
            "determinism": {"confidence_threshold": 0.90},
            "governance": {"governance_posture": "permissive"},
            "registry": {"consistency_level": "eventual"},
        }
        cfg = OperatorConfig.from_dict(cfg_dict)
        assert cfg.determinism.confidence_threshold == 0.90
        assert cfg.governance.governance_posture == "permissive"
        assert cfg.registry.consistency_level == "eventual"

    def test_from_dict_validates(self):
        """Config from dict should validate."""
        cfg_dict = {
            "determinism": {"confidence_threshold": 0.90},
        }
        cfg = OperatorConfig.from_dict(cfg_dict)
        is_valid, errors = cfg.validate()
        assert is_valid is True

    def test_permissive_preset(self):
        """Should provide permissive preset."""
        cfg = OperatorConfig.permissive()
        assert cfg.determinism.confidence_threshold == 0.80
        assert cfg.governance.governance_posture == "permissive"
        assert cfg.registry.consistency_level == "eventual"
        assert cfg.provenance.provenance_strictness == "moderate"

    def test_stress_test_preset(self):
        """Should provide stress test preset."""
        cfg = OperatorConfig.stress_test()
        assert cfg.distributed_execution.partition_count == 32
        assert cfg.distributed_execution.node_dropout_simulation is True
        assert cfg.distributed_execution.registry_divergence_simulation is True
        assert cfg.distributed_execution.determinism_drift_simulation is True

    def test_stress_test_validates(self):
        """Stress test config should validate."""
        cfg = OperatorConfig.stress_test()
        is_valid, errors = cfg.validate()
        assert is_valid is True

    def test_config_immutability(self):
        """Master config should be immutable."""
        cfg = OperatorConfig.default()
        with pytest.raises(Exception):  # FrozenInstanceError
            cfg.determinism = DeterminismOperatorConfig(confidence_threshold=0.80)

    def test_all_sub_configs_present(self):
        """All sub-configs should be present."""
        cfg = OperatorConfig.default()
        assert cfg.determinism is not None
        assert cfg.governance is not None
        assert cfg.registry is not None
        assert cfg.provenance is not None
        assert cfg.envelope is not None
        assert cfg.distributed_execution is not None


class TestOperatorConfigEnvLoading:
    """Test environment variable loading."""

    def test_load_from_env_determinism(self, monkeypatch):
        """Should load determinism config from env."""
        monkeypatch.setenv("CHORAIS_OPERATOR_DETERMINISM_CONFIDENCE_THRESHOLD", "0.90")
        monkeypatch.setenv("CHORAIS_OPERATOR_DETERMINISM_DRIFT_SENSITIVITY", "moderate")
        
        cfg = OperatorConfig.from_env()
        assert cfg.determinism.confidence_threshold == 0.90
        assert cfg.determinism.drift_sensitivity == "moderate"

    def test_load_from_env_governance(self, monkeypatch):
        """Should load governance config from env."""
        monkeypatch.setenv("CHORAIS_OPERATOR_GOVERNANCE_GOVERNANCE_POSTURE", "permissive")
        
        cfg = OperatorConfig.from_env()
        assert cfg.governance.governance_posture == "permissive"

    def test_load_from_env_registry(self, monkeypatch):
        """Should load registry config from env."""
        monkeypatch.setenv("CHORAIS_OPERATOR_REGISTRY_CONSISTENCY_LEVEL", "eventual")
        monkeypatch.setenv("CHORAIS_OPERATOR_REGISTRY_CONFLICT_STRATEGY", "last-write-wins")
        
        cfg = OperatorConfig.from_env()
        assert cfg.registry.consistency_level == "eventual"
        assert cfg.registry.conflict_strategy == "last-write-wins"

    def test_load_from_env_partition_count(self, monkeypatch):
        """Should load partition count from env."""
        monkeypatch.setenv("CHORAIS_OPERATOR_DISTRIBUTED_EXECUTION_PARTITION_COUNT", "32")
        
        cfg = OperatorConfig.from_env()
        assert cfg.distributed_execution.partition_count == 32

    def test_env_loaded_config_validates(self, monkeypatch):
        """Config loaded from env should validate."""
        monkeypatch.setenv("CHORAIS_OPERATOR_DETERMINISM_CONFIDENCE_THRESHOLD", "0.85")
        
        cfg = OperatorConfig.from_env()
        is_valid, errors = cfg.validate()
        assert is_valid is True
