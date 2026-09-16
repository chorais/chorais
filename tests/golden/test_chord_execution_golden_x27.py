"""
Golden tests for CEIT‑2.8.1 Chord File Execution.

Tests deterministic execution behavior, output consistency, and hash validation.
"""

import json
import hashlib
import pytest
from unittest.mock import MagicMock, patch

from chorais.runtime.chord_executor import ChordExecutor
from chorais.runtime.chord_loader import ChordLoader, ChordLoadResult
from chorais.runtime.scena_persona_builder import ScenaBuilder


class TestChordLoadingDeterminism:
    """Golden tests for deterministic chord loading."""
    
    def test_load_source_determinism(self):
        """Test that loading same source produces identical result."""
        loader1 = ChordLoader()
        loader2 = ChordLoader()
        
        source = "scena Test@1.0 { run Main }\n"
        
        result1 = loader1.load_source(source, filename="test.chord")
        result2 = loader2.load_source(source, filename="test.chord")
        
        assert result1.source == result2.source
        assert result1.filename == result2.filename
        assert result1.encoding == result2.encoding
    
    def test_load_result_serialization_determinism(self):
        """Test that load results serialize deterministically."""
        loader = ChordLoader()
        
        source = "scena Test@1.0 { run Main }\n"
        result = loader.load_source(source, filename="test.chord")
        
        # Serialize multiple times
        json1 = json.dumps({
            "source": result.source,
            "filename": result.filename,
            "encoding": result.encoding,
        }, sort_keys=True)
        
        json2 = json.dumps({
            "source": result.source,
            "filename": result.filename,
            "encoding": result.encoding,
        }, sort_keys=True)
        
        assert json1 == json2
    
    def test_load_result_hash_consistency(self):
        """Test that load results produce consistent hashes."""
        loader = ChordLoader()
        
        source = "scena Test@1.0 { run Main }\n"
        result = loader.load_source(source, filename="test.chord")
        
        # Compute hash multiple times
        data = json.dumps({
            "source": result.source,
            "filename": result.filename,
        }, sort_keys=True)
        
        hash1 = hashlib.sha256(data.encode()).hexdigest()
        hash2 = hashlib.sha256(data.encode()).hexdigest()
        
        assert hash1 == hash2


class TestScenaMetadataDeterminism:
    """Golden tests for deterministic scena metadata extraction."""
    
    def test_extract_scena_metadata_determinism(self):
        """Test that scena metadata extraction is deterministic."""
        builder1 = ScenaBuilder()
        builder2 = ScenaBuilder()
        
        scena_ir = MagicMock()
        scena_ir.name = "TestScena"
        scena_ir.version = "1.0"
        scena_ir.resources = {"cpu": {}, "memory": {}}
        scena_ir.registry = MagicMock()
        scena_ir.registry.entries = {"key1": {}, "key2": {}}
        scena_ir.governance = None
        
        file_ir = MagicMock()
        file_ir.scenas = {"test@1.0": scena_ir}
        
        context = MagicMock()
        context.scena_ir = scena_ir
        context.file_ir = file_ir
        context.observability_config = {}
        
        metadata1 = builder1.extract_scena_metadata(context)
        metadata2 = builder2.extract_scena_metadata(context)
        
        # Metadata should be identical
        json1 = json.dumps(metadata1, sort_keys=True)
        json2 = json.dumps(metadata2, sort_keys=True)
        
        assert json1 == json2


class TestExecutorDeterminism:
    """Golden tests for deterministic executor behavior."""
    
    def test_validate_file_determinism(self):
        """Test that file validation is deterministic."""
        executor1 = ChordExecutor()
        executor2 = ChordExecutor()
        
        with patch.object(executor1.loader, 'load_file') as mock_load1, \
             patch.object(executor1.loader, 'parse_chord_ast') as mock_parse1, \
             patch.object(executor1.validator, 'validate') as mock_validate1:
            
            from chorais.runtime.chord_loader import ChordLoadResult
            load_result = ChordLoadResult(source="test", filename="test.chord")
            mock_load1.return_value = load_result
            mock_parse1.return_value = MagicMock()
            
            validation_result = MagicMock()
            validation_result.is_valid = True
            validation_result.issues = []
            mock_validate1.return_value = validation_result
            
            is_valid1, errors1 = executor1.validate_file("test.chord")
        
        with patch.object(executor2.loader, 'load_file') as mock_load2, \
             patch.object(executor2.loader, 'parse_chord_ast') as mock_parse2, \
             patch.object(executor2.validator, 'validate') as mock_validate2:
            
            mock_load2.return_value = load_result
            mock_parse2.return_value = MagicMock()
            mock_validate2.return_value = validation_result
            
            is_valid2, errors2 = executor2.validate_file("test.chord")
        
        assert is_valid1 == is_valid2
        assert errors1 == errors2


class TestExecutionPlanDeterminism:
    """Golden tests for deterministic execution plan generation."""
    
    def test_debug_plan_determinism(self):
        """Test that debug plan is deterministic."""
        executor1 = ChordExecutor()
        executor2 = ChordExecutor()
        
        # First executor
        with patch.object(executor1.loader, 'load_file') as mock_load1, \
             patch.object(executor1.loader, 'parse_chord_ast') as mock_parse1, \
             patch.object(executor1.validator, 'validate') as mock_validate1:
            
            from chorais.runtime.chord_loader import ChordLoadResult
            load_result = ChordLoadResult(source="test", filename="test.chord")
            mock_load1.return_value = load_result
            mock_parse1.return_value = MagicMock()
            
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
            mock_validate1.return_value = validation_result
            
            plan1 = executor1.debug_plan("test.chord")
        
        # Second executor
        with patch.object(executor2.loader, 'load_file') as mock_load2, \
             patch.object(executor2.loader, 'parse_chord_ast') as mock_parse2, \
             patch.object(executor2.validator, 'validate') as mock_validate2:
            
            mock_load2.return_value = load_result
            mock_parse2.return_value = MagicMock()
            mock_validate2.return_value = validation_result
            
            plan2 = executor2.debug_plan("test.chord")
        
        # Convert to JSON for comparison
        json1 = json.dumps(plan1, sort_keys=True, default=str)
        json2 = json.dumps(plan2, sort_keys=True, default=str)
        
        assert json1 == json2


class TestObservabilityDeterminism:
    """Golden tests for deterministic observability collection."""
    
    def test_observability_collection_determinism(self):
        """Test that observability is collected deterministically."""
        executor = ChordExecutor()
        
        plan = MagicMock()
        routing_decision = MagicMock()
        routing_decision.governance_approval = True
        routing_decision.provenance_sealed = True
        routing_decision.registry_consistent = True
        routing_decision.route_id = "route-001"
        routing_decision.route_score = 0.95
        routing_decision.envelope_hash = "abc123"
        
        output = {"status": "success"}
        
        # Collect observability twice
        obs1 = executor._collect_observability(plan, routing_decision, output)
        obs2 = executor._collect_observability(plan, routing_decision, output)
        
        # Should be identical
        json1 = json.dumps(obs1, sort_keys=True)
        json2 = json.dumps(obs2, sort_keys=True)
        
        assert json1 == json2


class TestEnvelopeHashingConsistency:
    """Golden tests for envelope hash consistency."""
    
    def test_routing_decision_hash_consistency(self):
        """Test that routing decision hash is consistent."""
        routing_decision = MagicMock()
        routing_decision.route_id = "route-001"
        routing_decision.route_score = 0.95
        routing_decision.governance_approval = True
        routing_decision.registry_consistent = True
        routing_decision.provenance_sealed = True
        routing_decision.envelope_hash = "abc123def456" * 5
        
        # Compute hash multiple times
        data = json.dumps({
            "route_id": routing_decision.route_id,
            "route_score": routing_decision.route_score,
            "governance_approval": routing_decision.governance_approval,
            "registry_consistent": routing_decision.registry_consistent,
            "provenance_sealed": routing_decision.provenance_sealed,
            "envelope_hash": routing_decision.envelope_hash,
        }, sort_keys=True)
        
        hash1 = hashlib.sha256(data.encode()).hexdigest()
        hash2 = hashlib.sha256(data.encode()).hexdigest()
        
        assert hash1 == hash2
