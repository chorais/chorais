"""
Test Suite for Batch H.1: Assembly Lowering
Comprehensive wired tests (not synthetic/mocked)
"""

import pytest
from chord.pipeline_v2.assembly_lowering import (
    AssemblyLoweringBundle,
    AssemblyLoweringError,
    PersonaResolutionRecord,
    PersonaResolutionError,
    ScenaNormalizationError,
    ScenaIRWithPersonaMetadata,
    inject_defaults,
    lower_assembly,
    normalize_scenas,
    resolve_personas,
)


# ============================================================================
# FIXTURE: Sample Personas
# ============================================================================

@pytest.fixture
def simple_personas():
    """Simple personas without inheritance."""
    return {
        "Worker": {
            "metadata": {
                "model": "gpt-4",
                "temperature": 0.2,
            }
        },
        "Reviewer": {
            "metadata": {
                "model": "gpt-4",
                "temperature": 0.5,
            }
        },
    }


@pytest.fixture
def inherited_personas():
    """Personas with inheritance."""
    return {
        "BaseLLM": {
            "metadata": {
                "model": "gpt-4",
                "temperature": 0.3,
                "max_tokens": 1024,
            }
        },
        "SpecialistLLM": {
            "extends": "BaseLLM",
            "metadata": {
                "temperature": 0.1,  # Override parent
            }
        },
    }


@pytest.fixture
def deep_inherited_personas():
    """Three levels of persona inheritance with standard metadata keys."""
    return {
        "Level1": {
            "metadata": {
                "model": "gpt-4",
                "temperature": 0.2,
                "max_tokens": 1024,
            }
        },
        "Level2": {
            "extends": "Level1",
            "metadata": {
                "temperature": 0.5,  # Override from parent
                "top_p": 0.95,  # Add new standard key
            }
        },
        "Level3": {
            "extends": "Level2",
            "metadata": {
                "max_tokens": 2048,  # Override from ancestor
            }
        },
    }


# ============================================================================
# TESTS: Persona Resolution
# ============================================================================

class TestPersonaResolution:
    """Test persona inheritance and metadata merging."""
    
    def test_simple_personas_no_inheritance(self, simple_personas):
        """Personas without inheritance should resolve with normalized metadata (H.2)."""
        result = resolve_personas(simple_personas)
        
        assert len(result) == 2
        assert "Worker" in result
        assert "Reviewer" in result
        
        worker = result["Worker"]
        assert worker.name == "Worker"
        assert worker.extends is None
        # H.2: Metadata is normalized with defaults injected
        assert worker.metadata["model"] == "gpt-4"
        assert worker.metadata["temperature"] == 0.2
        assert "max_tokens" in worker.metadata  # Injected default
        assert "capabilities" in worker.metadata  # Injected default
    
    def test_single_inheritance(self, inherited_personas):
        """Single-level inheritance: child overrides parent (H.2 normalized)."""
        result = resolve_personas(inherited_personas)
        
        assert len(result) == 2
        
        base = result["BaseLLM"]
        assert base.extends is None
        # H.2: Metadata is normalized with defaults injected
        assert base.metadata["model"] == "gpt-4"
        assert base.metadata["temperature"] == 0.3
        assert base.metadata["max_tokens"] == 1024  # Explicit
        assert "capabilities" in base.metadata  # Injected default
        
        specialist = result["SpecialistLLM"]
        assert specialist.extends == "BaseLLM"
        # Child overrides temperature, inherits model and max_tokens
        assert specialist.metadata["model"] == "gpt-4"  # Inherited
        assert specialist.metadata["temperature"] == 0.1  # Overridden
        assert specialist.metadata["max_tokens"] == 1024  # Inherited
        assert "capabilities" in specialist.metadata  # Injected default
    
    def test_deep_inheritance(self, deep_inherited_personas):
        """Multi-level inheritance: metadata flows through chain (H.2 normalized)."""
        result = resolve_personas(deep_inherited_personas)
        
        assert len(result) == 3
        
        level1 = result["Level1"]
        assert level1.metadata["model"] == "gpt-4"
        assert level1.metadata["temperature"] == 0.2
        assert level1.metadata["max_tokens"] == 1024
        
        level2 = result["Level2"]
        assert level2.extends == "Level1"
        # Level2 inherits model and max_tokens from Level1, overrides temperature, adds top_p
        assert level2.metadata["model"] == "gpt-4"
        assert level2.metadata["temperature"] == 0.5  # Overridden
        assert level2.metadata["max_tokens"] == 1024  # Inherited
        assert level2.metadata["top_p"] == 0.95  # Overridden
        
        level3 = result["Level3"]
        assert level3.extends == "Level2"
        # Level3 overrides max_tokens, inherits everything else from Level2
        assert level3.metadata["model"] == "gpt-4"  # Inherited from Level1
        assert level3.metadata["temperature"] == 0.5  # Inherited from Level2
        assert level3.metadata["max_tokens"] == 2048  # Overridden
        assert level3.metadata["top_p"] == 0.95  # Inherited from Level2
    
    def test_circular_inheritance_detection(self):
        """Circular inheritance should raise error."""
        circular = {
            "A": {"extends": "B", "metadata": {}},
            "B": {"extends": "A", "metadata": {}},
        }
        
        with pytest.raises(PersonaResolutionError) as exc_info:
            resolve_personas(circular)
        
        assert "Circular" in str(exc_info.value) or "circular" in str(exc_info.value).lower()
    
    def test_missing_parent_persona(self):
        """Reference to non-existent parent should raise error."""
        invalid = {
            "Child": {"extends": "NonExistent", "metadata": {}},
        }
        
        with pytest.raises(PersonaResolutionError) as exc_info:
            resolve_personas(invalid)
        
        assert "NonExistent" in str(exc_info.value) or "not found" in str(exc_info.value).lower()
    
    def test_deterministic_ordering(self, simple_personas):
        """Persona resolution should be deterministic (same order)."""
        result1 = resolve_personas(simple_personas)
        result2 = resolve_personas(simple_personas)
        
        keys1 = sorted(result1.keys())
        keys2 = sorted(result2.keys())
        assert keys1 == keys2
        
        for key in keys1:
            assert result1[key].to_dict() == result2[key].to_dict()


# ============================================================================
# TESTS: Scena Normalization
# ============================================================================

class TestScenaNormalization:
    """Test scena normalization and persona binding."""
    
    @pytest.fixture
    def simple_scenas(self):
        """Simple scenas without complexity."""
        return {
            "MainFlow": {
                "name": "MainFlow",
                "version": "1.0",
                "stages": {"A": "stage_a_ir", "B": "stage_b_ir"},
                "personas_used": ["Worker"],
            }
        }
    
    @pytest.fixture
    def scenas_multiple_personas(self):
        """Scenas using multiple personas."""
        return {
            "Flow1": {
                "name": "Flow1",
                "version": "1.0",
                "stages": {},
                "personas_used": ["Worker", "Reviewer"],
            }
        }
    
    def test_simple_scena_normalization(self, simple_personas, simple_scenas):
        """Simple scena should normalize correctly with H.2 metadata."""
        personas_ir = resolve_personas(simple_personas)
        result = normalize_scenas(simple_scenas, personas_ir)
        
        assert len(result) == 1
        assert "MainFlow" in result
        
        scena = result["MainFlow"]
        assert scena.name == "MainFlow"
        assert scena.version == "1.0"
        assert "Worker" in scena.persona_metadata
        # H.2: Worker metadata is normalized with defaults
        worker_meta = scena.persona_metadata["Worker"]
        assert worker_meta["model"] == "gpt-4"
        assert worker_meta["temperature"] == 0.2
        assert "max_tokens" in worker_meta  # Injected default
        assert "capabilities" in worker_meta  # Injected default
    
    def test_scena_missing_persona_reference(self, simple_personas):
        """Scena referencing non-existent persona should raise error."""
        personas_ir = resolve_personas(simple_personas)
        
        invalid_scenas = {
            "Flow": {
                "name": "Flow",
                "version": "1.0",
                "stages": {},
                "personas_used": ["NonExistent"],
            }
        }
        
        with pytest.raises(ScenaNormalizationError) as exc_info:
            normalize_scenas(invalid_scenas, personas_ir)
        
        assert "undefined" in str(exc_info.value).lower() or "not found" in str(exc_info.value).lower()
    
    def test_scena_missing_name_field(self, simple_personas):
        """Scena without name should raise error."""
        personas_ir = resolve_personas(simple_personas)
        
        invalid_scenas = {
            "Flow": {
                "version": "1.0",  # Missing 'name'
                "stages": {},
                "personas_used": [],
            }
        }
        
        with pytest.raises(ScenaNormalizationError):
            normalize_scenas(invalid_scenas, personas_ir)
    
    def test_scena_missing_version_field(self, simple_personas):
        """Scena without version should raise error."""
        personas_ir = resolve_personas(simple_personas)
        
        invalid_scenas = {
            "Flow": {
                "name": "Flow",
                # Missing 'version'
                "stages": {},
                "personas_used": [],
            }
        }
        
        with pytest.raises(ScenaNormalizationError):
            normalize_scenas(invalid_scenas, personas_ir)
    
    def test_scena_multiple_personas(self, simple_personas, scenas_multiple_personas):
        """Scena with multiple personas should attach all."""
        personas_ir = resolve_personas(simple_personas)
        result = normalize_scenas(scenas_multiple_personas, personas_ir)
        
        scena = result["Flow1"]
        assert len(scena.persona_metadata) == 2
        assert "Worker" in scena.persona_metadata
        assert "Reviewer" in scena.persona_metadata


# ============================================================================
# TESTS: Full Assembly Lowering
# ============================================================================

class TestAssemblyLowering:
    """Test full assembly lowering pipeline."""
    
    def test_simple_assembly_lowering(self, simple_personas):
        """Simple assembly with personas and scenas should lower correctly."""
        scenas = {
            "MainFlow": {
                "name": "MainFlow",
                "version": "1.0",
                "stages": {},
                "personas_used": ["Worker"],
            }
        }
        
        result = lower_assembly(
            assembly_name="TestAssembly",
            assembly_version="1.0",
            personas_dict=simple_personas,
            scenas_dict=scenas,
        )
        
        assert isinstance(result, AssemblyLoweringBundle)
        assert result.name == "TestAssembly"
        assert result.version == "1.0"
        assert len(result.personas) == 2
        assert len(result.scenas) == 1
    
    def test_assembly_with_inherited_personas(self, inherited_personas):
        """Assembly with persona inheritance should lower correctly."""
        scenas = {
            "Flow": {
                "name": "Flow",
                "version": "1.0",
                "stages": {},
                "personas_used": ["SpecialistLLM"],
            }
        }
        
        result = lower_assembly(
            assembly_name="SpecialistAssembly",
            assembly_version="2.0",
            personas_dict=inherited_personas,
            scenas_dict=scenas,
        )
        
        assert result.personas["SpecialistLLM"].extends == "BaseLLM"
        assert result.personas["SpecialistLLM"].metadata["temperature"] == 0.1
        assert result.personas["SpecialistLLM"].metadata["max_tokens"] == 1024
    
    def test_assembly_lowering_deterministic(self, simple_personas):
        """Assembly lowering should be deterministic."""
        scenas = {
            "MainFlow": {
                "name": "MainFlow",
                "version": "1.0",
                "stages": {},
                "personas_used": ["Worker"],
            }
        }
        
        result1 = lower_assembly(
            assembly_name="Test",
            assembly_version="1.0",
            personas_dict=simple_personas,
            scenas_dict=scenas,
        )
        
        result2 = lower_assembly(
            assembly_name="Test",
            assembly_version="1.0",
            personas_dict=simple_personas,
            scenas_dict=scenas,
        )
        
        # Compare as dicts (easier than comparing dataclass instances)
        assert result1.to_dict() == result2.to_dict()
    
    def test_assembly_lowering_with_defaults(self, simple_personas):
        """Assembly lowering with default injection should track applied defaults."""
        scenas = {
            "Flow": {
                "name": "Flow",
                "version": "1.0",
                "stages": {},
                "personas_used": ["Worker"],
            }
        }
        
        defaults_registry = {
            "persona_defaults": {"model": "gpt-3.5"},
            "provider_defaults": {"timeout": "30s"},
        }
        
        result = lower_assembly(
            assembly_name="Test",
            assembly_version="1.0",
            personas_dict=simple_personas,
            scenas_dict=scenas,
            defaults_registry=defaults_registry,
        )
        
        # Defaults should be tracked
        assert "defaults_applied" in result.to_dict()
        assert result.defaults_applied.get("persona_defaults") is True or result.defaults_applied


# ============================================================================
# TESTS: Serialization (to_dict)
# ============================================================================

class TestSerializationRoundTrip:
    """Test serialization and round-trip equivalence."""
    
    def test_persona_ir_to_dict(self, simple_personas):
        """PersonaResolutionRecord should serialize to dict correctly."""
        personas_ir = resolve_personas(simple_personas)
        
        for persona in personas_ir.values():
            d = persona.to_dict()
            assert isinstance(d, dict)
            assert "name" in d
            assert "metadata" in d
            assert "extends" in d
    
    def test_assembly_ir_to_dict(self, simple_personas):
        """AssemblyLoweringBundle should serialize to dict correctly."""
        scenas = {
            "MainFlow": {
                "name": "MainFlow",
                "version": "1.0",
                "stages": {},
                "personas_used": ["Worker"],
            }
        }
        
        result = lower_assembly(
            assembly_name="Test",
            assembly_version="1.0",
            personas_dict=simple_personas,
            scenas_dict=scenas,
        )
        
        d = result.to_dict()
        assert isinstance(d, dict)
        assert "name" in d
        assert "version" in d
        assert "personas" in d
        assert "scenas" in d
        assert "defaults_applied" in d


# ============================================================================
# TESTS: Edge Cases & Error Handling
# ============================================================================

class TestEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def test_empty_personas(self):
        """Empty personas dict should handle gracefully."""
        result = resolve_personas({})
        assert result == {}
    
    def test_empty_scenas(self):
        """Empty scenas dict should handle gracefully."""
        personas_ir = {}
        result = normalize_scenas({}, personas_ir)
        assert result == {}
    
    def test_persona_with_empty_metadata(self):
        """Persona with empty metadata should be normalized with defaults (H.2)."""
        personas = {
            "Empty": {
                "metadata": {}
            }
        }
        
        result = resolve_personas(personas)
        # H.2: Empty metadata is filled with all defaults
        assert "model" in result["Empty"].metadata
        assert "temperature" in result["Empty"].metadata
        assert "capabilities" in result["Empty"].metadata
        assert result["Empty"].metadata["model"] == "gpt-4.1"  # Default
        assert result["Empty"].metadata["temperature"] == 0.2  # Default
    
    def test_scena_with_empty_personas_used(self):
        """Scena with no personas_used should be valid."""
        personas_ir = {}
        scenas = {
            "Flow": {
                "name": "Flow",
                "version": "1.0",
                "stages": {},
                "personas_used": [],
            }
        }
        
        result = normalize_scenas(scenas, personas_ir)
        assert result["Flow"].persona_metadata == {}


# ============================================================================
# TESTS: Defaults Injection Point
# ============================================================================

class TestDefaultsInjection:
    """Test the defaults injection point (for H.4/H.5)."""
    
    def test_no_defaults_passthrough(self, simple_personas):
        """Without defaults_registry, should pass through unchanged."""
        scenas = {
            "Flow": {
                "name": "Flow",
                "version": "1.0",
                "stages": {},
                "personas_used": ["Worker"],
            }
        }
        
        assembly_ir = lower_assembly(
            assembly_name="Test",
            assembly_version="1.0",
            personas_dict=simple_personas,
            scenas_dict=scenas,
            defaults_registry=None,
        )
        
        assert assembly_ir.defaults_applied == {}
    
    def test_defaults_registry_recorded(self, simple_personas):
        """With defaults_registry, should record what was applied."""
        scenas = {
            "Flow": {
                "name": "Flow",
                "version": "1.0",
                "stages": {},
                "personas_used": ["Worker"],
            }
        }
        
        defaults = {
            "persona_defaults": {"timeout": "30s"},
        }
        
        assembly_ir = lower_assembly(
            assembly_name="Test",
            assembly_version="1.0",
            personas_dict=simple_personas,
            scenas_dict=scenas,
            defaults_registry=defaults,
        )
        
        # Should record that defaults were applied
        assert "persona_defaults" in assembly_ir.defaults_applied or \
               assembly_ir.defaults_applied.get("persona_defaults") is True


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
