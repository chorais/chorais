"""
Test suite for replay_classifier.py - RDBC 1.0 provider classification.
"""

import pytest

from cognition.replay.replay_classifier import (
    ProviderType, ProviderDeterminismConfig, ReplayClassifier,
    ReplayClassifierValidator, PROVIDER_DETERMINISM_CONFIG
)
from cognition.replay.replay_envelope import ProviderDeterminismType


class TestProviderType:
    """Test provider types."""
    
    def test_provider_types(self):
        assert ProviderType.OPENAI.value == "openai"
        assert ProviderType.CLAUDE.value == "claude"
        assert ProviderType.OLLAMA.value == "ollama"
        assert ProviderType.DEFAULT.value == "default"


class TestProviderDeterminismConfig:
    """Test provider determinism config."""
    
    def test_openai_config(self):
        config = PROVIDER_DETERMINISM_CONFIG["openai"]
        assert config.supports_seed is True
        assert config.supports_deterministic_mode is True
        assert config.default_temperature == 0.0
    
    def test_claude_config(self):
        config = PROVIDER_DETERMINISM_CONFIG["claude"]
        assert config.supports_seed is False
        assert config.supports_deterministic_mode is False
        assert config.default_temperature == 1.0
    
    def test_ollama_config(self):
        config = PROVIDER_DETERMINISM_CONFIG["ollama"]
        assert config.supports_seed is True
        assert config.supports_deterministic_mode is True
    
    def test_default_config(self):
        config = PROVIDER_DETERMINISM_CONFIG["default"]
        assert config.supports_deterministic_mode is False


class TestReplayClassifier:
    """Test replay classifier."""
    
    def test_classify_openai_deterministic(self):
        success, determinism_type, error = ReplayClassifier.classify_provider(
            "openai", temperature=0.0, seed=42
        )
        assert success is True
        assert determinism_type == ProviderDeterminismType.DETERMINISTIC
        assert error is None
    
    def test_classify_openai_non_deterministic_temp(self):
        success, determinism_type, error = ReplayClassifier.classify_provider(
            "openai", temperature=0.7
        )
        assert success is True
        assert determinism_type == ProviderDeterminismType.NON_DETERMINISTIC
    
    def test_classify_openai_no_seed(self):
        success, determinism_type, error = ReplayClassifier.classify_provider(
            "openai", temperature=0.0, seed=None
        )
        assert success is False
        assert error == "RDBC_CLASS_002"
    
    def test_classify_claude_always_non_deterministic(self):
        success, determinism_type, error = ReplayClassifier.classify_provider(
            "claude", temperature=0.0
        )
        assert success is True
        assert determinism_type == ProviderDeterminismType.NON_DETERMINISTIC
    
    def test_classify_ollama_deterministic(self):
        success, determinism_type, error = ReplayClassifier.classify_provider(
            "ollama", temperature=0.0, seed=42
        )
        assert success is True
        assert determinism_type == ProviderDeterminismType.DETERMINISTIC
    
    def test_classify_invalid_temperature_type(self):
        success, determinism_type, error = ReplayClassifier.classify_provider(
            "openai", temperature="0.0"
        )
        assert success is False
        assert error == "RDBC_CLASS_001"
    
    def test_classify_default_provider(self):
        success, determinism_type, error = ReplayClassifier.classify_provider(
            "unknown_provider"
        )
        assert success is True
        assert determinism_type == ProviderDeterminismType.NON_DETERMINISTIC
    
    def test_is_provider_deterministic(self):
        assert ReplayClassifier.is_provider_deterministic("openai", 0.0, 42) is True
        assert ReplayClassifier.is_provider_deterministic("openai", 0.7) is False
        assert ReplayClassifier.is_provider_deterministic("claude", 0.0) is False
    
    def test_get_provider_config(self):
        config = ReplayClassifier.get_provider_config("openai")
        assert config.supports_seed is True
        
        config2 = ReplayClassifier.get_provider_config("CLAUDE")
        assert config2.supports_seed is False
    
    def test_get_determinism_requirements(self):
        reqs = ReplayClassifier.get_determinism_requirements("openai")
        assert reqs["supports_deterministic_mode"] is True
        assert reqs["requires_temperature_zero"] is True
        assert reqs["requires_seed"] is True
        
        reqs2 = ReplayClassifier.get_determinism_requirements("claude")
        assert reqs2["supports_deterministic_mode"] is False


class TestReplayClassifierValidator:
    """Test classifier validator."""
    
    def test_validate_provider_name(self):
        assert ReplayClassifierValidator.validate_provider_name("openai") is True
        assert ReplayClassifierValidator.validate_provider_name("CLAUDE") is True
        assert ReplayClassifierValidator.validate_provider_name("ollama") is True
        assert ReplayClassifierValidator.validate_provider_name("default") is True
        assert ReplayClassifierValidator.validate_provider_name(123) is False
    
    def test_validate_temperature(self):
        assert ReplayClassifierValidator.validate_temperature(0.0) is True
        assert ReplayClassifierValidator.validate_temperature(1.0) is True
        assert ReplayClassifierValidator.validate_temperature(2.0) is True
        assert ReplayClassifierValidator.validate_temperature(-0.1) is False
        assert ReplayClassifierValidator.validate_temperature(2.5) is False
        assert ReplayClassifierValidator.validate_temperature("0.5") is False
    
    def test_validate_seed(self):
        assert ReplayClassifierValidator.validate_seed(None) is True
        assert ReplayClassifierValidator.validate_seed(42) is True
        assert ReplayClassifierValidator.validate_seed(1) is True
        assert ReplayClassifierValidator.validate_seed(-1) is False
        assert ReplayClassifierValidator.validate_seed(0) is False
        assert ReplayClassifierValidator.validate_seed("42") is False
    
    def test_validate_classification_config(self):
        assert ReplayClassifierValidator.validate_classification_config("openai") is True
        assert ReplayClassifierValidator.validate_classification_config("claude") is True
        assert ReplayClassifierValidator.validate_classification_config("unknown") is True


@pytest.mark.slow
class TestReplayClassifierIntegration:
    """Integration tests for replay classifier."""
    
    def test_classify_all_providers_deterministic(self):
        deterministic_configs = [
            ("openai", 0.0, 42, True),
            ("ollama", 0.0, 100, True),
            ("claude", 0.0, None, False),
            ("default", 0.0, None, False)
        ]
        
        for provider, temp, seed, expected in deterministic_configs:
            success, deter_type, error = ReplayClassifier.classify_provider(provider, temp, seed)
            assert success is True
            is_det = deter_type == ProviderDeterminismType.DETERMINISTIC
            assert is_det == expected
    
    def test_classifier_consistency_across_calls(self):
        # Same classification should be consistent
        for _ in range(5):
            success1, type1, _ = ReplayClassifier.classify_provider("openai", 0.0, 42)
            success2, type2, _ = ReplayClassifier.classify_provider("openai", 0.0, 42)
            assert success1 == success2
            assert type1 == type2
    
    def test_classifier_temperature_ranges_per_provider(self):
        providers = ["openai", "claude", "ollama"]
        
        for provider in providers:
            # Test with temperature=0 (deterministic range)
            success, deter_type, _ = ReplayClassifier.classify_provider(provider, 0.0, 42)
            assert success is True
