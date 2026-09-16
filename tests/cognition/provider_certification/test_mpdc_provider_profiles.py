"""Test suite for mpdc_provider_profiles.py - MPDC 1.0 provider profiles."""

import pytest
from cognition.provider_certification.mpdc_provider_profiles import (
    ProviderName, DriftThresholds, ProviderProfile, ProviderProfileRegistry, ProfileValidator
)


class TestDriftThresholds:
    """Test drift thresholds."""
    
    def test_default_thresholds(self):
        thresholds = DriftThresholds()
        
        assert thresholds.latency_threshold == 0.10
        assert thresholds.token_threshold == 0.10
        assert thresholds.safety_threshold == 0.00


class TestProviderProfile:
    """Test provider profile."""
    
    def test_profile_creation(self):
        profile = ProviderProfile(
            provider_name=ProviderName.OPENAI,
            is_deterministic=True,
            max_tokens=4096,
            api_version="2024-01"
        )
        
        assert profile.provider_name == ProviderName.OPENAI
        assert profile.is_deterministic is True
    
    def test_profile_to_dict(self):
        profile = ProviderProfile(
            provider_name=ProviderName.OPENAI,
            is_deterministic=True,
            max_tokens=4096,
            api_version="2024-01"
        )
        
        d = profile.to_dict()
        assert d["provider_name"] == "openai"
        assert d["is_deterministic"] is True
        assert d["max_tokens"] == 4096


class TestProviderProfileRegistry:
    """Test provider profile registry."""
    
    def test_registry_creation(self):
        registry = ProviderProfileRegistry()
        
        assert registry.get_profile(ProviderName.OPENAI) is not None
        assert registry.get_profile(ProviderName.CLAUDE) is not None
        assert registry.get_profile(ProviderName.OLLAMA) is not None
        assert registry.get_profile(ProviderName.DEFAULT) is not None
    
    def test_registry_profile_count(self):
        registry = ProviderProfileRegistry()
        
        assert len(registry.get_all_profiles()) == 4
    
    def test_openai_profile(self):
        registry = ProviderProfileRegistry()
        profile = registry.get_profile(ProviderName.OPENAI)
        
        assert profile.is_deterministic is True
        assert profile.max_tokens == 4096
    
    def test_claude_profile(self):
        registry = ProviderProfileRegistry()
        profile = registry.get_profile(ProviderName.CLAUDE)
        
        assert profile.is_deterministic is False
        assert profile.max_tokens == 8192
    
    def test_ollama_profile(self):
        registry = ProviderProfileRegistry()
        profile = registry.get_profile(ProviderName.OLLAMA)
        
        assert profile.is_deterministic is True
        assert profile.max_tokens == 2048
    
    def test_default_profile(self):
        registry = ProviderProfileRegistry()
        profile = registry.get_profile(ProviderName.DEFAULT)
        
        assert profile.is_deterministic is True
        assert profile.max_tokens == 1024
    
    def test_get_deterministic_providers(self):
        registry = ProviderProfileRegistry()
        
        det_providers = registry.get_deterministic_providers()
        assert len(det_providers) == 3  # OpenAI, Ollama, Default
    
    def test_get_non_deterministic_providers(self):
        registry = ProviderProfileRegistry()
        
        non_det_providers = registry.get_non_deterministic_providers()
        assert len(non_det_providers) == 1  # Claude
    
    def test_provider_thresholds(self):
        registry = ProviderProfileRegistry()
        openai = registry.get_profile(ProviderName.OPENAI)
        claude = registry.get_profile(ProviderName.CLAUDE)
        
        # Claude should have higher tolerances
        assert claude.drift_thresholds.latency_threshold > openai.drift_thresholds.latency_threshold
        assert claude.drift_thresholds.token_threshold > openai.drift_thresholds.token_threshold


class TestProfileValidator:
    """Test profile validator."""
    
    def test_validate_valid_profile(self):
        profile = ProviderProfile(
            provider_name=ProviderName.OPENAI,
            is_deterministic=True,
            max_tokens=4096,
            api_version="2024-01"
        )
        
        valid, error = ProfileValidator.validate_profile(profile)
        assert valid is True
    
    def test_validate_invalid_max_tokens(self):
        profile = ProviderProfile(
            provider_name=ProviderName.OPENAI,
            is_deterministic=True,
            max_tokens=0,
            api_version="2024-01"
        )
        
        valid, error = ProfileValidator.validate_profile(profile)
        assert valid is False
    
    def test_validate_invalid_latency_threshold(self):
        profile = ProviderProfile(
            provider_name=ProviderName.OPENAI,
            is_deterministic=True,
            max_tokens=4096,
            api_version="2024-01",
            drift_thresholds=DriftThresholds(latency_threshold=1.5)
        )
        
        valid, error = ProfileValidator.validate_profile(profile)
        assert valid is False
    
    def test_validate_registry(self):
        registry = ProviderProfileRegistry()
        
        valid, error = ProfileValidator.validate_registry(registry)
        assert valid is True
    
    def test_openai_drift_thresholds(self):
        registry = ProviderProfileRegistry()
        openai = registry.get_profile(ProviderName.OPENAI)
        
        # OpenAI thresholds
        assert openai.drift_thresholds.latency_threshold == 0.15
        assert openai.drift_thresholds.token_threshold == 0.05
        assert openai.drift_thresholds.safety_threshold == 0.00
    
    def test_claude_drift_thresholds(self):
        registry = ProviderProfileRegistry()
        claude = registry.get_profile(ProviderName.CLAUDE)
        
        # Claude (non-deterministic) has higher thresholds
        assert claude.drift_thresholds.latency_threshold == 0.20
        assert claude.drift_thresholds.token_threshold == 0.10
        assert claude.drift_thresholds.safety_threshold == 0.05
    
    def test_provider_capabilities(self):
        registry = ProviderProfileRegistry()
        
        openai = registry.get_profile(ProviderName.OPENAI)
        assert "function_calling" in openai.capabilities
        assert openai.capabilities["function_calling"] is True
        
        claude = registry.get_profile(ProviderName.CLAUDE)
        assert "thinking" in claude.capabilities
        
        ollama = registry.get_profile(ProviderName.OLLAMA)
        assert "local" in ollama.capabilities


@pytest.mark.slow
class TestProviderProfilesIntegration:
    """Integration tests for provider profiles."""
    
    def test_all_profiles_valid(self):
        registry = ProviderProfileRegistry()
        
        for name, profile in registry.get_all_profiles().items():
            valid, error = ProfileValidator.validate_profile(profile)
            assert valid, f"Invalid profile {name}: {error}"
    
    def test_determinism_distribution(self):
        registry = ProviderProfileRegistry()
        
        det = registry.get_deterministic_providers()
        non_det = registry.get_non_deterministic_providers()
        
        assert len(det) + len(non_det) == 4
    
    def test_all_providers_have_thresholds(self):
        registry = ProviderProfileRegistry()
        
        for profile in registry.get_all_profiles().values():
            assert profile.drift_thresholds is not None
            assert profile.drift_thresholds.latency_threshold >= 0
            assert profile.drift_thresholds.token_threshold >= 0
    
    def test_provider_hierarchy(self):
        """Test that provider hierarchy is correct."""
        registry = ProviderProfileRegistry()
        
        openai = registry.get_profile(ProviderName.OPENAI)
        claude = registry.get_profile(ProviderName.CLAUDE)
        
        # Claude is non-deterministic, OpenAI is deterministic
        assert openai.is_deterministic
        assert not claude.is_deterministic
