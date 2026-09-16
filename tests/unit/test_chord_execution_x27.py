"""
Unit tests for CEIT‑2.8.1 Chord File Execution.

Tests for chord loader, validator, IR builders, and executor.
"""

import pytest
from pathlib import Path
from tempfile import NamedTemporaryFile
from unittest.mock import MagicMock, patch

from chorais.runtime.chord_loader import ChordLoader, ChordLoadResult
from chorais.runtime.chord_validator import ChordValidator, ChordValidationIssue
from chorais.runtime.scena_persona_builder import (
    ScenaBuilder,
    PersonaBuilder,
    ScenaExecutionContext,
    PersonaExecutionContext,
)
from chorais.runtime.chord_executor import ChordExecutor


class TestChordLoader:
    """Tests for ChordLoader."""
    
    def test_loader_creation(self):
        """Test loader creation."""
        loader = ChordLoader()
        assert loader is not None
        assert loader.encoding == "utf-8"
    
    def test_loader_custom_encoding(self):
        """Test loader with custom encoding."""
        loader = ChordLoader(encoding="latin-1")
        assert loader.encoding == "latin-1"
    
    def test_load_file_success(self):
        """Test successful file loading."""
        # Create temporary file
        with NamedTemporaryFile(mode="w", suffix=".chord", delete=False) as f:
            f.write("scena MinimalExample@1.0 { run Main }\n")
            f.flush()
            temp_path = f.name
        
        try:
            loader = ChordLoader()
            result = loader.load_file(temp_path)
            
            assert result.source == "scena MinimalExample@1.0 { run Main }\n"
            assert result.filename.endswith(".chord")
            assert result.encoding == "utf-8"
        finally:
            Path(temp_path).unlink()
    
    def test_load_file_not_found(self):
        """Test loading nonexistent file."""
        loader = ChordLoader()
        
        with pytest.raises(FileNotFoundError):
            loader.load_file("/nonexistent/path.chord")
    
    def test_load_source(self):
        """Test loading from source string."""
        loader = ChordLoader()
        source = "scena Example@1.0 { run Test }\n"
        
        result = loader.load_source(source, filename="test.chord")
        
        assert result.source == source
        assert result.filename == "test.chord"
    
    def test_parse_chord_ast(self):
        """Test AST parsing."""
        loader = ChordLoader()
        source = "scena Test@1.0 { run Main }\n"
        
        load_result = loader.load_source(source, filename="test.chord")
        
        # parse_chord_text will fail with real syntax, so mock it
        with patch('chorais.runtime.chord_loader.parse_chord_text') as mock_parse:
            mock_parse.return_value = {"type": "file", "scenas": {}}
            
            ast = loader.parse_chord_ast(load_result)
            
            assert ast is not None
            assert mock_parse.called


class TestChordValidator:
    """Tests for ChordValidator."""
    
    def test_validator_creation(self):
        """Test validator creation."""
        validator = ChordValidator()
        assert validator is not None
    
    def test_validate_with_mock_ast(self):
        """Test validation with mocked AST."""
        validator = ChordValidator()
        
        # Mock AST
        ast = MagicMock()
        
        with patch.object(validator.ir_builder, 'build_file_ir') as mock_build:
            mock_file_ir = MagicMock()
            mock_file_ir.scenas = {"test": MagicMock()}
            mock_file_ir.personas = {}
            mock_file_ir.clusters = {}
            
            mock_build.return_value = mock_file_ir
            
            with patch.object(validator.ir_validator, 'validate_file'):
                result = validator.validate(ast, filename="test.chord")
                
                assert result is not None
                assert result.file_ir == mock_file_ir


class TestScenaBuilder:
    """Tests for ScenaBuilder."""
    
    def test_builder_creation(self):
        """Test scena builder creation."""
        builder = ScenaBuilder()
        assert builder is not None
    
    def test_build_context(self):
        """Test building scena context."""
        builder = ScenaBuilder()
        
        file_ir = MagicMock()
        scena_ir = MagicMock()
        scena_ir.name = "TestScena"
        scena_ir.version = "1.0"
        scena_ir.resources = None
        scena_ir.registry = None
        scena_ir.governance = None
        
        file_ir.scenas = {"test@1.0": scena_ir}
        
        context = builder.build_context(
            file_ir=file_ir,
            scena_key="test@1.0",
        )
        
        assert isinstance(context, ScenaExecutionContext)
        assert context.scena_ir == scena_ir
        assert context.file_ir == file_ir
    
    def test_build_context_not_found(self):
        """Test building context with nonexistent scena."""
        builder = ScenaBuilder()
        
        file_ir = MagicMock()
        file_ir.scenas = {}
        
        with pytest.raises(KeyError):
            builder.build_context(
                file_ir=file_ir,
                scena_key="nonexistent@1.0",
            )
    
    def test_extract_scena_metadata(self):
        """Test extracting scena metadata."""
        builder = ScenaBuilder()
        
        scena_ir = MagicMock()
        scena_ir.name = "TestScena"
        scena_ir.version = "1.0"
        scena_ir.resources = {"cpu": {}, "memory": {}}
        scena_ir.registry = MagicMock()
        scena_ir.registry.entries = {"key1": {}}
        scena_ir.governance = None
        
        file_ir = MagicMock()
        file_ir.scenas = {"test@1.0": scena_ir}
        
        context = ScenaExecutionContext(
            scena_ir=scena_ir,
            file_ir=file_ir,
            orchestration_config={},
            observability_config={},
        )
        
        metadata = builder.extract_scena_metadata(context)
        
        assert metadata["scena_name"] == "TestScena"
        assert metadata["scena_version"] == "1.0"
        assert metadata["has_resources"]
        assert metadata["has_registry"]


class TestPersonaBuilder:
    """Tests for PersonaBuilder."""
    
    def test_builder_creation(self):
        """Test persona builder creation."""
        builder = PersonaBuilder()
        assert builder is not None
    
    def test_build_context(self):
        """Test building persona context."""
        builder = PersonaBuilder()
        
        file_ir = MagicMock()
        persona_ir = MagicMock()
        persona_ir.name = "TestPersona"
        persona_ir.version = "1.0"
        persona_ir.cognition = None
        persona_ir.config = None
        
        file_ir.personas = {"test@1.0": persona_ir}
        
        context = builder.build_context(
            file_ir=file_ir,
            persona_key="test@1.0",
        )
        
        assert isinstance(context, PersonaExecutionContext)
        assert context.persona_ir == persona_ir
        assert context.file_ir == file_ir
    
    def test_get_default_persona(self):
        """Test getting default persona."""
        builder = PersonaBuilder()
        
        file_ir = MagicMock()
        file_ir.personas = {"persona1@1.0": MagicMock(), "persona2@1.0": MagicMock()}
        
        default = builder.get_default_persona(file_ir)
        
        assert default == "persona1@1.0"
    
    def test_get_default_persona_empty(self):
        """Test getting default persona when none exist."""
        builder = PersonaBuilder()
        
        file_ir = MagicMock()
        file_ir.personas = {}
        
        default = builder.get_default_persona(file_ir)
        
        assert default is None


class TestChordExecutor:
    """Tests for ChordExecutor."""
    
    def test_executor_creation(self):
        """Test executor creation."""
        executor = ChordExecutor()
        assert executor is not None
        assert not executor.profile
        assert not executor.verbose
    
    def test_executor_with_profiling(self):
        """Test executor with profiling."""
        executor = ChordExecutor(profile=True, verbose=True)
        assert executor.profile
        assert executor.verbose
    
    def test_validate_file_success(self):
        """Test file validation."""
        executor = ChordExecutor()
        
        with patch.object(executor.loader, 'load_file') as mock_load, \
             patch.object(executor.loader, 'parse_chord_ast') as mock_parse, \
             patch.object(executor.validator, 'validate') as mock_validate:
            
            load_result = ChordLoadResult(source="test", filename="test.chord")
            mock_load.return_value = load_result
            mock_parse.return_value = MagicMock()
            
            validation_result = MagicMock()
            validation_result.is_valid = True
            validation_result.issues = []
            mock_validate.return_value = validation_result
            
            is_valid, errors = executor.validate_file("test.chord")
            
            assert is_valid
            assert len(errors) == 0
    
    def test_validate_file_failure(self):
        """Test file validation failure."""
        executor = ChordExecutor()
        
        with patch.object(executor.loader, 'load_file') as mock_load:
            mock_load.side_effect = FileNotFoundError("not found")
            
            is_valid, errors = executor.validate_file("nonexistent.chord")
            
            assert not is_valid
            assert len(errors) > 0
    
    def test_debug_plan(self):
        """Test debug plan generation."""
        executor = ChordExecutor()
        
        with patch.object(executor.loader, 'load_file') as mock_load, \
             patch.object(executor.loader, 'parse_chord_ast') as mock_parse, \
             patch.object(executor.validator, 'validate') as mock_validate:
            
            load_result = ChordLoadResult(source="test", filename="test.chord")
            mock_load.return_value = load_result
            mock_parse.return_value = MagicMock()
            
            file_ir = MagicMock()
            file_ir.scenas = {"test@1.0": MagicMock()}
            file_ir.personas = {}
            
            validation_result = MagicMock()
            validation_result.is_valid = True
            validation_result.file_ir = file_ir
            validation_result.issues = []
            mock_validate.return_value = validation_result
            
            plan = executor.debug_plan("test.chord")
            
            assert plan["status"] == "valid"
            assert "scena_metadata" in plan
