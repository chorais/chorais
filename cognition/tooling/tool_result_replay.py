"""
Tool Result Replay Semantics
Determinism and replay semantics for tool results.

Implements deterministic replay validation for tool results and
trace hash verification.

Date: 2026-07-13
Version: 1.0
Status: IMPLEMENTATION
"""

import hashlib
import json
from typing import Tuple, Optional, Dict, Any
from .tool_result_envelope import ToolResultEnvelope, ToolResultStatus


class ToolResultTraceHash:
    """Compute and verify trace hashes for tool results"""
    
    @staticmethod
    def compute_hash(
        tool_call_id: str,
        intent_name: str,
        output: Any,
        provider: str = "unknown"
    ) -> str:
        """Compute deterministic trace hash for tool result"""
        # Create canonical representation
        data = {
            "tool_call_id": tool_call_id,
            "intent_name": intent_name,
            "output": output,
            "provider": provider
        }
        
        # Serialize to canonical JSON
        canonical_json = json.dumps(data, sort_keys=True, default=str)
        
        # Compute SHA-256
        hash_obj = hashlib.sha256(canonical_json.encode('utf-8'))
        full_hash = hash_obj.hexdigest()
        
        # Return first 60 chars (matching CIC trace hash format)
        return full_hash[:60]
    
    @staticmethod
    def verify_hash_match(
        original_hash: str,
        replayed_hash: str
    ) -> Tuple[bool, Optional[str]]:
        """Verify trace hash matches between executions"""
        if original_hash == replayed_hash:
            return True, None
        else:
            return False, f"Trace hash mismatch: {original_hash} != {replayed_hash}"
    
    @staticmethod
    def validate_hash_format(hash_value: str) -> Tuple[bool, Optional[str]]:
        """Validate hash format"""
        if not hash_value or len(hash_value) != 60:
            return False, "Trace hash must be 60 characters"
        
        try:
            int(hash_value, 16)  # Check it's valid hex
            return True, None
        except ValueError:
            return False, "Trace hash must be valid hexadecimal"


class DeterministicProviderValidator:
    """Validate deterministic provider execution"""
    
    @staticmethod
    def is_deterministic_provider(
        temperature: Optional[float] = None,
        top_p: Optional[float] = None,
        seed: Optional[str] = None
    ) -> bool:
        """Check if provider configuration is deterministic"""
        # Explicit seed makes it deterministic
        if seed is not None:
            return True
        
        # Temperature 0.0 and top_p 1.0 makes it deterministic
        if temperature is not None and top_p is not None:
            return temperature == 0.0 and top_p == 1.0
        
        # If only temperature specified
        if temperature is not None and top_p is None:
            return temperature == 0.0
        
        return False
    
    @staticmethod
    def validate_deterministic_replay(
        original_envelope: ToolResultEnvelope,
        replayed_envelope: ToolResultEnvelope
    ) -> Tuple[bool, Optional[str]]:
        """
        Validate deterministic provider replay.
        For deterministic providers, output must be byte-identical.
        """
        if original_envelope.determinism_class != "deterministic":
            return True, None  # Not a deterministic provider
        
        # Outputs must match exactly
        if original_envelope.output != replayed_envelope.output:
            return False, f"Deterministic replay: output mismatch"
        
        # Error codes must match
        if original_envelope.error_code != replayed_envelope.error_code:
            return False, f"Deterministic replay: error_code mismatch"
        
        # Status must match
        if original_envelope.status != replayed_envelope.status:
            return False, f"Deterministic replay: status mismatch"
        
        return True, None


class NonDeterministicProviderValidator:
    """Validate non-deterministic provider execution"""
    
    @staticmethod
    def validate_nondeterministic_replay(
        original_envelope: ToolResultEnvelope,
        replayed_envelope: ToolResultEnvelope
    ) -> Tuple[bool, Optional[str]]:
        """
        Validate non-deterministic provider replay.
        For non-deterministic providers, only schema validity is required.
        """
        if original_envelope.determinism_class != "non_deterministic":
            return True, None  # Not a non-deterministic provider
        
        # Validate replayed envelope schema
        if not replayed_envelope.validate_schema():
            return False, "Replayed envelope schema invalid"
        
        # Output may differ, so no equality check
        # Status may differ (error on one execution, success on another)
        # Error code may differ (same error class, different code)
        
        return True, None


class ToolResultReplayValidator:
    """Comprehensive replay validation"""
    
    @staticmethod
    def validate_replay(
        original_envelope: ToolResultEnvelope,
        replayed_envelope: ToolResultEnvelope
    ) -> Tuple[bool, Optional[str], Dict[str, Any]]:
        """
        Validate replayed tool result against original.
        Returns (valid, error_message, validation_details)
        """
        details = {
            "tool_call_id_match": original_envelope.tool_call_id == replayed_envelope.tool_call_id,
            "intent_name_match": original_envelope.intent_name == replayed_envelope.intent_name,
            "version_match": original_envelope.version == replayed_envelope.version,
            "determinism_class_match": original_envelope.determinism_class == replayed_envelope.determinism_class,
            "schema_valid": replayed_envelope.validate_schema()
        }
        
        # Check basic fields match
        if not details["tool_call_id_match"]:
            return False, "tool_call_id mismatch", details
        
        if not details["intent_name_match"]:
            return False, "intent_name mismatch", details
        
        if not details["version_match"]:
            return False, "version mismatch", details
        
        if not details["schema_valid"]:
            return False, "replayed envelope schema invalid", details
        
        # Validate based on determinism class
        if original_envelope.determinism_class == "deterministic":
            valid, error = DeterministicProviderValidator.validate_deterministic_replay(
                original_envelope, replayed_envelope
            )
            details["byte_equality"] = valid
            if not valid:
                return False, error, details
        else:
            valid, error = NonDeterministicProviderValidator.validate_nondeterministic_replay(
                original_envelope, replayed_envelope
            )
            if not valid:
                return False, error, details
        
        return True, None, details


class ToolResultReplayContext:
    """Context for tool result replay processing"""
    
    def __init__(
        self,
        original_envelope: ToolResultEnvelope,
        original_trace_hash: str
    ):
        self.original_envelope = original_envelope
        self.original_trace_hash = original_trace_hash
        self.replayed_envelopes = []
        self.validation_results = []
    
    def add_replayed_envelope(
        self,
        replayed_envelope: ToolResultEnvelope,
        replayed_trace_hash: str
    ) -> Tuple[bool, Optional[str]]:
        """Add and validate replayed envelope"""
        # Verify trace hash consistency
        hash_valid, hash_error = ToolResultTraceHash.verify_hash_match(
            self.original_trace_hash,
            replayed_trace_hash
        )
        
        if not hash_valid:
            return False, hash_error
        
        # Validate replay
        valid, error, details = ToolResultReplayValidator.validate_replay(
            self.original_envelope,
            replayed_envelope
        )
        
        self.replayed_envelopes.append(replayed_envelope)
        self.validation_results.append({
            "timestamp": replayed_trace_hash,
            "valid": valid,
            "error": error,
            "details": details
        })
        
        return valid, error
    
    def all_replays_valid(self) -> bool:
        """Check if all replays are valid"""
        return all(result["valid"] for result in self.validation_results)
    
    def get_validation_summary(self) -> Dict[str, Any]:
        """Get summary of replay validation"""
        return {
            "total_replays": len(self.replayed_envelopes),
            "valid_replays": sum(1 for r in self.validation_results if r["valid"]),
            "all_valid": self.all_replays_valid(),
            "results": self.validation_results
        }


class ToolResultDeterminismClassifier:
    """Classify tool result determinism"""
    
    @staticmethod
    def classify(
        provider: str,
        temperature: Optional[float] = None,
        top_p: Optional[float] = None,
        seed: Optional[str] = None
    ) -> str:
        """Classify tool result as deterministic or non-deterministic"""
        # Explicit seed
        if seed is not None:
            return "deterministic"
        
        # Provider-specific defaults
        if provider == "openai":
            # OpenAI deterministic with temp=0.0, top_p=1.0
            if temperature == 0.0 and top_p == 1.0:
                return "deterministic"
            else:
                return "non_deterministic"
        elif provider == "ollama":
            # Ollama deterministic with temp=0.0
            if temperature == 0.0:
                return "deterministic"
            else:
                return "non_deterministic"
        else:
            # Default: temp=0.0 is deterministic
            if temperature is not None and temperature == 0.0:
                return "deterministic"
            else:
                return "non_deterministic"
    
    @staticmethod
    def classify_from_envelope(envelope: ToolResultEnvelope) -> str:
        """Classify from envelope metadata"""
        if envelope.metadata:
            provider = envelope.metadata.provider
            
            # If metadata has latency variance, likely non-deterministic
            if envelope.metadata.latency_ms is not None:
                # Single execution, can't determine from latency alone
                pass
        
        return envelope.determinism_class


class ToolResultReplaySemantics:
    """Document replay semantics for tool results"""
    
    DETERMINISTIC_SEMANTICS = {
        "description": "Deterministic provider - same input yields identical output",
        "requirements": [
            "Output must be byte-identical",
            "Status must be identical",
            "Error codes must be identical",
            "Trace hash must match",
        ],
        "timestamp_handling": "CRC.timestamp immutable, new timestamp only for error context",
        "latency": "Latency may vary, not included in determinism check",
        "token_usage": "Token usage may vary, not included in determinism check"
    }
    
    NON_DETERMINISTIC_SEMANTICS = {
        "description": "Non-deterministic provider - same input yields schema-valid output",
        "requirements": [
            "Output schema must be valid",
            "Status must be valid",
            "Trace hash must match (from input)",
        ],
        "timestamp_handling": "CRC.timestamp immutable, new timestamp only for error context",
        "latency": "Latency variance allowed",
        "token_usage": "Token usage variance allowed",
        "output_variance": "Output may differ between executions"
    }
