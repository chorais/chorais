"""ECE 1.0 Serializer - Deterministic, replay-stable serialization."""

import json
from typing import Dict, Any, Tuple, Optional
from cognition.e2e_envelope.ece_schema import ECESchema
import hashlib


class ECESerializer:
    """Serializes ECE envelopes with deterministic ordering."""
    
    @staticmethod
    def serialize_to_json(schema: ECESchema) -> str:
        """Serialize ECE schema to canonical JSON."""
        # Convert to dict with consistent ordering
        schema_dict = schema.to_dict()
        
        # Sort keys for deterministic output
        canonical_json = json.dumps(schema_dict, sort_keys=True, separators=(',', ':'))
        
        return canonical_json
    
    @staticmethod
    def serialize_to_bytes(schema: ECESchema) -> bytes:
        """Serialize ECE schema to canonical bytes."""
        json_str = ECESerializer.serialize_to_json(schema)
        return json_str.encode('utf-8')
    
    @staticmethod
    def serialize_with_signature(schema: ECESchema) -> Dict[str, Any]:
        """Serialize ECE with cryptographic signature."""
        json_bytes = ECESerializer.serialize_to_bytes(schema)
        
        # Compute SHA-256 signature
        signature = hashlib.sha256(json_bytes).hexdigest()
        
        return {
            "ece_id": schema.ece_id,
            "ece_hash": schema.ece_hash,
            "signature": signature,
            "size_bytes": len(json_bytes),
            "canonical_json": json.loads(json_bytes.decode('utf-8'))
        }
    
    @staticmethod
    def deserialize_from_json(json_str: str) -> Optional[ECESchema]:
        """Deserialize ECE schema from JSON."""
        try:
            from cognition.e2e_envelope.ece_schema import ECEStatus
            
            data = json.loads(json_str)
            
            # Reconstruct status enum from string value
            status_str = data.get("status", "created")
            status_enum = ECEStatus(status_str)
            
            schema = ECESchema(
                ece_id=data.get("ece_id", ""),
                ece_hash=data.get("ece_hash", ""),
                contracts=data.get("contracts", {}),
                invariants=data.get("invariants", {}),
                stress=data.get("stress", {}),
                faults=data.get("faults", {}),
                providers=data.get("providers", {}),
                replay=data.get("replay", {}),
                persona=data.get("persona", {}),
                memory=data.get("memory", {}),
                tools=data.get("tools", {}),
                query=data.get("query", {}),
                safety=data.get("safety", {}),
                contract_evolution=data.get("contract_evolution", {}),
                pipeline=data.get("pipeline", {}),
                status=status_enum,
                timestamp=data.get("timestamp", "")
            )
            
            return schema
        except Exception:
            return None


class ReplayStabilityValidator:
    """Validates replay stability of serialized ECE."""
    
    @staticmethod
    def validate_serialization_determinism(schema: ECESchema, json_str: str) -> Tuple[bool, Optional[str]]:
        """Validate that serialization is deterministic."""
        # Deserialize and re-serialize
        deserialized = ECESerializer.deserialize_from_json(json_str)
        
        if deserialized is None:
            return False, "Deserialization failed"
        
        reserialized = ECESerializer.serialize_to_json(deserialized)
        
        if json_str.strip() != reserialized.strip():
            return False, "Serialization not deterministic"
        
        return True, None
    
    @staticmethod
    def validate_replay_consistency(schema1: ECESchema, schema2: ECESchema) -> Tuple[bool, Optional[str]]:
        """Validate that two schemas serialize identically."""
        json1 = ECESerializer.serialize_to_json(schema1)
        json2 = ECESerializer.serialize_to_json(schema2)
        
        if json1 != json2:
            # Parse and compare for detailed diff
            dict1 = json.loads(json1)
            dict2 = json.loads(json2)
            
            if dict1 != dict2:
                return False, "Schemas not identical when serialized"
        
        return True, None
    
    @staticmethod
    def validate_hash_stability(schema: ECESchema) -> Tuple[bool, Optional[str]]:
        """Validate that hash computation is stable."""
        original_hash = schema.ece_hash
        
        # Recompute hash
        new_hash = schema.compute_hash()
        
        if original_hash != new_hash:
            return False, "Hash computation not stable"
        
        return True, None
    
    @staticmethod
    def validate_byte_order_stability(schema: ECESchema) -> Tuple[bool, Optional[str]]:
        """Validate that byte serialization is stable."""
        bytes1 = ECESerializer.serialize_to_bytes(schema)
        bytes2 = ECESerializer.serialize_to_bytes(schema)
        
        if bytes1 != bytes2:
            return False, "Byte serialization not stable"
        
        return True, None


class CanonicalFieldOrdering:
    """Defines canonical field ordering for ECE serialization."""
    
    CANONICAL_ORDER = [
        "ece_id",
        "ece_hash",
        "contracts",
        "invariants",
        "stress",
        "faults",
        "providers",
        "replay",
        "persona",
        "memory",
        "tools",
        "query",
        "safety",
        "contract_evolution",
        "pipeline",
        "status",
        "timestamp",
        "validation_errors"
    ]
    
    @staticmethod
    def order_dict(data: Dict[str, Any]) -> Dict[str, Any]:
        """Order dictionary fields canonically."""
        ordered = {}
        
        for field in CanonicalFieldOrdering.CANONICAL_ORDER:
            if field in data:
                ordered[field] = data[field]
        
        # Add any remaining fields not in canonical order
        for key in sorted(data.keys()):
            if key not in ordered:
                ordered[key] = data[key]
        
        return ordered
    
    @staticmethod
    def validate_field_order(data: Dict[str, Any]) -> Tuple[bool, Optional[str]]:
        """Validate that fields are in canonical order."""
        ordered = CanonicalFieldOrdering.order_dict(data)
        
        current_keys = list(data.keys())
        ordered_keys = list(ordered.keys())
        
        if current_keys[:len(ordered_keys)] != ordered_keys:
            return False, "Fields not in canonical order"
        
        return True, None
