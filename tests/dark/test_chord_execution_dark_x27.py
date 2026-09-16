"""
Dark tests for CEIT‑2.8.1 Chord File Execution.

Tests error scenarios, edge cases, and Byzantine conditions.
"""

import pytest
from unittest.mock import MagicMock, patch
from pathlib import Path

from chorais.runtime.chord_executor import ChordExecutor
from chorais.runtime.chord_loader import ChordLoader
from chorais.runtime.chord_validator import ChordValidator
from chord.errors import ChordParseError, ChordIRError


class TestChordLoaderDarkScenarios:
    """Dark tests for chord loader."""
    
    def test_load_nonexistent_file(self):
        """Test loading nonexistent file."""
        loader = ChordLoader()
        
        with pytest.raises(FileNotFoundError):
            loader.load_file("/nonexistent/path.chord")
    
    def test_load_file_permission_denied(self):
        """Test loading file with permission denied."""
        loader = ChordLoader()
        
        with patch('pathlib.Path.read_text') as mock_read:
            mock_read.side_effect = PermissionError("Permission denied")
            
            with pytest.raises(IOError):
                loader.load_file("test.chord")
    
    def test_load_file_encoding_error(self):
        """Test loading file with encoding error."""
        loader = ChordLoader(encoding="ascii")
        
        with patch('pathlib.Path.read_text') as mock_read:
            mock_read.side_effect = UnicodeDecodeError(
                "ascii", b"test", 0, 1, "invalid start byte"
            )
            
            with pytest.raises(IOError):
                loader.load_file("test.chord")


class TestChordValidatorDarkScenarios:
    """Dark tests for chord validator."""
    
    def test_validate_with_ir_builder_failure(self):
        """Test validation when IR builder fails."""
        validator = ChordValidator()
        
        ast = MagicMock()
        
        with patch.object(validator.ir_builder, 'build_file_ir') as mock_build:
            mock_build.side_effect = ChordIRError("IR build failed")
            
            result = validator.validate(ast, filename="test.chord")
            
            assert not result.is_valid
            assert len(result.issues) > 0
    
    def test_validate_with_empty_file(self):
        """Test validation of empty chord file."""
        validator = ChordValidator()
        
        ast = MagicMock()
        
        with patch.object(validator.ir_builder, 'build_file_ir') as mock_build:
            file_ir = MagicMock()
            file_ir.scenas = {}  # No scenas
            file_ir.personas = {}
            file_ir.clusters = {}
            
            mock_build.return_value = file_ir
            
            with patch.object(validator.ir_validator, 'validate_file'):
                result = validator.validate(ast, filename="test.chord")
                
                assert not result.is_valid
                assert any(issue.code == "scena.empty" for issue in result.issues)
    
    def test_validate_with_missing_run_block(self):
        """Test validation of scena without run block."""
        validator = ChordValidator()
        
        ast = MagicMock()
        
        with patch.object(validator.ir_builder, 'build_file_ir') as mock_build:
            scena_ir = MagicMock()
            scena_ir.run = None
            
            file_ir = MagicMock()
            file_ir.scenas = {"test@1.0": scena_ir}
            file_ir.personas = {}
            file_ir.clusters = {}
            
            mock_build.return_value = file_ir
            
            with patch.object(validator.ir_validator, 'validate_file'):
                result = validator.validate(ast, filename="test.chord")
                
                assert not result.is_valid
                assert any(issue.code == "scena.missing_run" for issue in result.issues)


class TestChordExecutorDarkScenarios:
    """Dark tests for chord executor."""
    
    def test_execute_file_with_chord_parse_error(self):
        """Test execution with chord parse error."""
        executor = ChordExecutor()
        
        with patch.object(executor.loader, 'load_file') as mock_load:
            mock_load.side_effect = ChordParseError("Parse failed")
            
            result = executor.execute_file("test.chord")
            
            assert result.status == "failure"
            assert result.error_message is not None
    
    def test_execute_file_with_unexpected_error(self):
        """Test execution with unexpected error."""
        executor = ChordExecutor()
        
        with patch.object(executor.loader, 'load_file') as mock_load:
            mock_load.side_effect = RuntimeError("Unexpected error")
            
            result = executor.execute_file("test.chord")
            
            assert result.status == "failure"
            assert "Unexpected error" in result.error_message
    
    def test_validate_file_with_exception(self):
        """Test file validation with exception."""
        executor = ChordExecutor()
        
        with patch.object(executor.loader, 'load_file') as mock_load:
            mock_load.side_effect = OSError("IO error")
            
            is_valid, errors = executor.validate_file("test.chord")
            
            assert not is_valid
            assert len(errors) > 0
    
    def test_debug_plan_with_invalid_chord(self):
        """Test debug plan with invalid chord."""
        executor = ChordExecutor()
        
        with patch.object(executor.loader, 'load_file') as mock_load, \
             patch.object(executor.loader, 'parse_chord_ast') as mock_parse, \
             patch.object(executor.validator, 'validate') as mock_validate:
            
            from chorais.runtime.chord_loader import ChordLoadResult
            load_result = ChordLoadResult(source="", filename="test.chord")
            mock_load.return_value = load_result
            mock_parse.return_value = MagicMock()
            
            validation_result = MagicMock()
            validation_result.is_valid = False
            validation_result.file_ir = None
            validation_result.issues = []
            mock_validate.return_value = validation_result
            
            plan = executor.debug_plan("test.chord")
            
            assert plan["status"] == "invalid"


class TestCorruptedStateScenarios:
    """Tests for corrupted registry/governance/provenance states."""
    
    def test_execute_with_corrupted_routing_decision(self):
        """Test execution with corrupted routing decision."""
        executor = ChordExecutor()
        
        with patch('chorais.runtime.chord_executor.run_chord_source') as mock_run:
            mock_run.return_value = {}
            
            with patch.object(executor.router, 'route_execution') as mock_route:
                mock_route.return_value = MagicMock(
                    route_id="",
                    route_score=-1.0,  # Invalid score
                    governance_approval=None,  # Invalid
                    registry_consistent=None,
                    provenance_sealed=None,
                    envelope_hash="invalid",
                )
                
                with patch.object(executor.loader, 'load_file') as mock_load, \
                     patch.object(executor.loader, 'parse_chord_ast') as mock_parse, \
                     patch.object(executor.validator, 'validate') as mock_validate:
                    
                    from chorais.runtime.chord_loader import ChordLoadResult
                    load_result = ChordLoadResult(source="test", filename="test.chord")
                    mock_load.return_value = load_result
                    mock_parse.return_value = MagicMock()
                    
                    file_ir = MagicMock()
                    scena_ir = MagicMock()
                    scena_ir.to_dict.return_value = {}
                    file_ir.scenas = {"test@1.0": scena_ir}
                    file_ir.personas = {}
                    
                    validation_result = MagicMock()
                    validation_result.is_valid = True
                    validation_result.file_ir = file_ir
                    validation_result.issues = []
                    mock_validate.return_value = validation_result
                    
                    # Should handle gracefully
                    result = executor.execute_file("test.chord")
                    
                    assert result is not None
