"""
Integration tests for CEIT‑2.8.1 Chord File Execution.

Tests full end-to-end chord execution pipeline scenarios.
"""

import pytest
from unittest.mock import MagicMock, patch
from pathlib import Path
from tempfile import NamedTemporaryFile

from chorais.runtime.chord_executor import ChordExecutor


class TestChordExecutionPipeline:
    """Tests for full chord execution pipeline."""
    
    def test_execute_file_full_pipeline(self):
        """Test full chord execution pipeline."""
        executor = ChordExecutor()
        
        with patch('chorais.runtime.chord_executor.run_chord_source') as mock_run:
            mock_run.return_value = {"status": "success", "result": "ok"}
            
            with patch.object(executor.loader, 'load_file') as mock_load, \
                 patch.object(executor.loader, 'parse_chord_ast') as mock_parse, \
                 patch.object(executor.validator, 'validate') as mock_validate:
                
                # Setup mocks
                from chorais.runtime.chord_loader import ChordLoadResult
                load_result = ChordLoadResult(source="test", filename="test.chord")
                mock_load.return_value = load_result
                
                ast = MagicMock()
                mock_parse.return_value = ast
                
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
                
                # Execute
                result = executor.execute_file("test.chord", execution_target="scena")
                
                assert result.status == "success"
                assert result.plan is not None
                assert result.routing_decision is not None
                assert result.observability is not None
    
    def test_execute_file_validation_failure(self):
        """Test execution with validation failure."""
        executor = ChordExecutor()
        
        with patch.object(executor.loader, 'load_file') as mock_load, \
             patch.object(executor.loader, 'parse_chord_ast') as mock_parse, \
             patch.object(executor.validator, 'validate') as mock_validate:
            
            from chorais.runtime.chord_loader import ChordLoadResult
            load_result = ChordLoadResult(source="test", filename="test.chord")
            mock_load.return_value = load_result
            mock_parse.return_value = MagicMock()
            
            validation_result = MagicMock()
            validation_result.is_valid = False
            validation_result.file_ir = None
            validation_result.issues = [MagicMock(severity="error", message="Test error")]
            mock_validate.return_value = validation_result
            
            result = executor.execute_file("test.chord")
            
            assert result.status == "failure"
            assert result.error_message is not None
    
    def test_validate_file_integration(self):
        """Test file validation integration."""
        executor = ChordExecutor()
        
        with patch.object(executor.loader, 'load_file') as mock_load, \
             patch.object(executor.loader, 'parse_chord_ast') as mock_parse, \
             patch.object(executor.validator, 'validate') as mock_validate:
            
            from chorais.runtime.chord_loader import ChordLoadResult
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
    
    def test_debug_plan_integration(self):
        """Test debug plan generation integration."""
        executor = ChordExecutor()
        
        with patch.object(executor.loader, 'load_file') as mock_load, \
             patch.object(executor.loader, 'parse_chord_ast') as mock_parse, \
             patch.object(executor.validator, 'validate') as mock_validate:
            
            from chorais.runtime.chord_loader import ChordLoadResult
            load_result = ChordLoadResult(source="test", filename="test.chord")
            mock_load.return_value = load_result
            mock_parse.return_value = MagicMock()
            
            file_ir = MagicMock()
            scena_ir = MagicMock()
            scena_ir.name = "TestScena"
            scena_ir.version = "1.0"
            scena_ir.to_dict.return_value = {}
            scena_ir.resources = None
            scena_ir.registry = None
            scena_ir.governance = None
            file_ir.scenas = {"test@1.0": scena_ir}
            file_ir.personas = {}
            
            validation_result = MagicMock()
            validation_result.is_valid = True
            validation_result.file_ir = file_ir
            validation_result.issues = []
            mock_validate.return_value = validation_result
            
            plan = executor.debug_plan("test.chord")
            
            assert plan["status"] == "valid"
            assert "scena_metadata" in plan
            assert "routing_decision" in plan
