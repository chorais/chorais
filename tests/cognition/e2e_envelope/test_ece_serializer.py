"""Test suite for ece_serializer.py - ECE 1.0 serializer."""

import pytest
import json
from cognition.e2e_envelope.ece_schema import ECESchema
from cognition.e2e_envelope.ece_builder import ECEBuilder
from cognition.e2e_envelope.ece_serializer import (
    ECESerializer, ReplayStabilityValidator, CanonicalFieldOrdering
)


class TestECESerializer:
    """Test ECE serializer."""
    
    def test_serialize_to_json(self):
        schema = ECESchema(ece_id="ece_001")
        schema.contracts["cic"] = {"version": "1.0"}
        
        json_str = ECESerializer.serialize_to_json(schema)
        
        assert isinstance(json_str, str)
        assert "ece_001" in json_str
    
    def test_serialize_valid_json(self):
        schema = ECESchema(ece_id="ece_001")
        
        json_str = ECESerializer.serialize_to_json(schema)
        
        # Should be valid JSON
        data = json.loads(json_str)
        assert data["ece_id"] == "ece_001"
    
    def test_serialize_to_bytes(self):
        schema = ECESchema(ece_id="ece_001")
        
        json_bytes = ECESerializer.serialize_to_bytes(schema)
        
        assert isinstance(json_bytes, bytes)
        assert b"ece_001" in json_bytes
    
    def test_serialize_with_signature(self):
        schema = ECESchema(ece_id="ece_001")
        schema.compute_hash()
        
        result = ECESerializer.serialize_with_signature(schema)
        
        assert "signature" in result
        assert result["signature"] is not None
        assert len(result["signature"]) == 64  # SHA-256 hex
    
    def test_deserialize_from_json(self):
        original = ECESchema(ece_id="ece_001")
        original.contracts["cic"] = {"version": "1.0"}
        
        json_str = ECESerializer.serialize_to_json(original)
        deserialized = ECESerializer.deserialize_from_json(json_str)
        
        assert deserialized is not None
        assert deserialized.ece_id == "ece_001"
    
    def test_deserialize_invalid_json(self):
        result = ECESerializer.deserialize_from_json("invalid json")
        
        assert result is None
    
    def test_serialize_complex_schema(self):
        schema = (ECEBuilder()
                  .with_cic_contract({"v": "1"})
                  .with_crc_contract({"v": "2"})
                  .with_cec_contract({"v": "3"})
                  .with_invariants({"inv_001": {"verified": True}})
                  .with_stress({"stress_001": {"score": 0.95}})
                  .build())
        
        json_str = ECESerializer.serialize_to_json(schema)
        deserialized = ECESerializer.deserialize_from_json(json_str)
        
        assert deserialized is not None
        assert len(deserialized.contracts) >= 3


class TestReplayStability:
    """Test replay stability validator."""
    
    def test_serialization_deterministic_pass(self):
        schema = ECESchema(ece_id="ece_001")
        schema.contracts["cic"] = {"version": "1.0"}
        
        json_str = ECESerializer.serialize_to_json(schema)
        
        passed, error = ReplayStabilityValidator.validate_serialization_determinism(schema, json_str)
        
        assert passed is True
        assert error is None
    
    def test_serialization_deterministic_twice(self):
        schema = ECESchema(ece_id="ece_001")
        
        json1 = ECESerializer.serialize_to_json(schema)
        json2 = ECESerializer.serialize_to_json(schema)
        
        # Same schema should produce same JSON
        assert json1 == json2
    
    def test_replay_consistency_same_schema(self):
        schema1 = ECESchema(ece_id="ece_001", timestamp="2026-07-13T00:00:00Z")
        schema2 = ECESchema(ece_id="ece_001", timestamp="2026-07-13T00:00:00Z")
        
        passed, error = ReplayStabilityValidator.validate_replay_consistency(schema1, schema2)
        
        assert passed is True
    
    def test_replay_consistency_different_schemas(self):
        schema1 = ECESchema(ece_id="ece_001")
        schema2 = ECESchema(ece_id="ece_002")
        
        passed, error = ReplayStabilityValidator.validate_replay_consistency(schema1, schema2)
        
        assert passed is False
    
    def test_hash_stability(self):
        schema = ECESchema(ece_id="ece_001")
        hash1 = schema.compute_hash()
        
        passed, error = ReplayStabilityValidator.validate_hash_stability(schema)
        
        assert passed is True
    
    def test_byte_order_stability(self):
        schema = ECESchema(ece_id="ece_001")
        
        passed, error = ReplayStabilityValidator.validate_byte_order_stability(schema)
        
        assert passed is True


class TestCanonicalFieldOrdering:
    """Test canonical field ordering."""
    
    def test_order_dict_basic(self):
        data = {
            "timestamp": "2026-07-13",
            "ece_id": "ece_001",
            "ece_hash": "hash123"
        }
        
        ordered = CanonicalFieldOrdering.order_dict(data)
        
        # Should have ece_id before timestamp
        keys = list(ordered.keys())
        assert keys.index("ece_id") < keys.index("timestamp")
    
    def test_order_dict_all_fields(self):
        data = {
            "pipeline": {"stages": []},
            "ece_id": "ece_001",
            "contracts": {},
            "ece_hash": "hash123",
            "timestamp": "2026-07-13",
            "invariants": {},
            "stress": {},
            "faults": {},
            "providers": {}
        }
        
        ordered = CanonicalFieldOrdering.order_dict(data)
        
        keys = list(ordered.keys())
        # ece_id should come before ece_hash
        assert keys.index("ece_id") < keys.index("ece_hash")
    
    def test_validate_field_order_valid(self):
        data = CanonicalFieldOrdering.order_dict({
            "ece_id": "ece_001",
            "ece_hash": "hash123",
            "timestamp": "2026-07-13"
        })
        
        passed, error = CanonicalFieldOrdering.validate_field_order(data)
        
        assert passed is True
    
    def test_canonical_order_list(self):
        order = CanonicalFieldOrdering.CANONICAL_ORDER
        
        assert order[0] == "ece_id"
        assert order[1] == "ece_hash"
        assert "contracts" in order
        assert "pipeline" in order


@pytest.mark.slow
class TestSerializerIntegration:
    """Integration tests for serializer."""
    
    def test_round_trip_serialization(self):
        """Test serialize -> deserialize -> serialize consistency."""
        from cognition.e2e_envelope.ece_builder import ECEBuilder
        original = (ECEBuilder()
                    .with_cic_contract({"v": "1"})
                    .with_crc_contract({"v": "2"})
                    .with_invariants({"inv_001": {"verified": True}})
                    .build())
        
        # Use fixed timestamp for determinism
        original.timestamp = "2026-07-13T00:00:00Z"
        
        json1 = ECESerializer.serialize_to_json(original)
        deserialized = ECESerializer.deserialize_from_json(json1)
        deserialized.timestamp = "2026-07-13T00:00:00Z"
        json2 = ECESerializer.serialize_to_json(deserialized)
        
        assert json1 == json2
    
    def test_signature_consistency(self):
        """Test that signature is deterministic."""
        schema = ECESchema(ece_id="ece_001")
        
        sig1 = ECESerializer.serialize_with_signature(schema)
        sig2 = ECESerializer.serialize_with_signature(schema)
        
        assert sig1["signature"] == sig2["signature"]
    
    def test_large_envelope_serialization(self):
        """Test serialization of large envelope."""
        schema = ECESchema(ece_id="ece_001")
        
        # Add many contracts
        for i in range(14):
            schema.contracts[f"contract_{i}"] = {"version": f"{i}.0", "data": "x" * 100}
        
        # Add many invariants
        for i in range(20):
            schema.invariants[f"inv_{i}"] = {"verified": True, "type": f"type_{i}"}
        
        json_str = ECESerializer.serialize_to_json(schema)
        deserialized = ECESerializer.deserialize_from_json(json_str)
        
        assert len(deserialized.contracts) == 14
        assert len(deserialized.invariants) == 20
    
    def test_replay_stable_bytes(self):
        """Test that bytes are replay-stable."""
        schema = ECESchema(ece_id="ece_001")
        schema.contracts["cic"] = {"v": "1"}
        
        # Serialize multiple times
        bytes_list = [ECESerializer.serialize_to_bytes(schema) for _ in range(5)]
        
        # All should be identical
        for i in range(1, len(bytes_list)):
            assert bytes_list[0] == bytes_list[i]
    
    def test_json_sorted_keys(self):
        """Test that JSON has sorted keys."""
        schema = ECESchema(ece_id="ece_001")
        schema.contracts["zulu"] = {"v": "z"}
        schema.contracts["alpha"] = {"v": "a"}
        
        json_str = ECESerializer.serialize_to_json(schema)
        
        # Parse and re-serialize to check key order
        data = json.loads(json_str)
        contracts_keys = list(data["contracts"].keys())
        
        # Should be sorted
        assert contracts_keys == sorted(contracts_keys)
    
    def test_determinism_across_deserialization(self):
        """Test that deserialization preserves determinism."""
        original = (ECEBuilder()
                    .with_cic_contract({"v": "1"})
                    .build())
        
        hash1 = original.ece_hash
        
        json_str = ECESerializer.serialize_to_json(original)
        deserialized = ECESerializer.deserialize_from_json(json_str)
        hash2 = deserialized.ece_hash
        
        # Hashes should match (same content)
        assert hash1 == hash2
    
    def test_signature_includes_all_data(self):
        """Test that signature changes with content."""
        schema1 = ECESchema(ece_id="ece_001")
        schema1.contracts["cic"] = {"v": "1"}
        
        schema2 = ECESchema(ece_id="ece_001")
        schema2.contracts["cic"] = {"v": "2"}
        
        sig1 = ECESerializer.serialize_with_signature(schema1)
        sig2 = ECESerializer.serialize_with_signature(schema2)
        
        assert sig1["signature"] != sig2["signature"]
    
    def test_bytes_size_consistency(self):
        """Test that byte size is consistent."""
        schema = ECESchema(ece_id="ece_001")
        
        bytes1 = ECESerializer.serialize_to_bytes(schema)
        bytes2 = ECESerializer.serialize_to_bytes(schema)
        
        assert len(bytes1) == len(bytes2)
