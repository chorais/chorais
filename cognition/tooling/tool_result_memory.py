"""
Tool Result Memory Extraction
Extract memory items from tool results.

Implements memory extraction rules for tool results with proper
safety tagging and visibility constraints.

Date: 2026-07-13
Version: 1.0
Status: IMPLEMENTATION
"""

from dataclasses import dataclass
from typing import List, Optional, Dict, Any
from datetime import datetime
import uuid
from .tool_result_envelope import ToolResultEnvelope, ToolResultStatus


@dataclass
class MemoryItem:
    """Memory item extracted from tool result"""
    id: str
    source_trace: str  # tool_call_id
    persona: str
    timestamp: str
    type: str  # "fact", "preference", "constraint", "observation", "tool_result"
    content: str
    confidence: float
    visibility: str  # "public", "persona_private", "critical_only"
    extraction_safety_level: str
    ttl_seconds: Optional[int] = None
    tool_result_source: bool = True
    tool_id: Optional[str] = None
    execution_time_ms: Optional[int] = None
    compliance_flags: Optional[Dict[str, bool]] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        result = {
            "id": self.id,
            "source_trace": self.source_trace,
            "persona": self.persona,
            "timestamp": self.timestamp,
            "type": self.type,
            "content": self.content,
            "confidence": self.confidence,
            "visibility": self.visibility,
            "extraction_safety_level": self.extraction_safety_level,
            "tool_result_source": self.tool_result_source,
        }
        
        if self.tool_id:
            result["tool_id"] = self.tool_id
        if self.execution_time_ms is not None:
            result["execution_time_ms"] = self.execution_time_ms
        if self.ttl_seconds:
            result["ttl_seconds"] = self.ttl_seconds
        if self.compliance_flags:
            result["compliance_flags"] = self.compliance_flags
        
        return result


class ToolResultMemoryExtractor:
    """Extract memory items from tool results"""
    
    # Memory type constraints for tool results
    ALLOWED_TYPES = ["fact", "observation", "constraint"]
    
    # Default confidence for extracted tool results
    DEFAULT_CONFIDENCE = 0.85
    
    # Memory limit for tool results (per persona per session)
    DEFAULT_LIMIT = 50
    
    @staticmethod
    def can_extract_memory(envelope: ToolResultEnvelope) -> bool:
        """Check if memory can be extracted from envelope"""
        # Only extract from successful results
        return envelope.status == ToolResultStatus.SUCCESS and envelope.output is not None
    
    @staticmethod
    def extract_memory(
        envelope: ToolResultEnvelope,
        persona_id: str,
        current_safety_level: str,
        confidence_threshold: float = 0.5
    ) -> List[MemoryItem]:
        """Extract memory items from tool result"""
        if not ToolResultMemoryExtractor.can_extract_memory(envelope):
            return []
        
        memories = []
        
        # Extract main output as fact
        if envelope.output:
            memory = MemoryItem(
                id=str(uuid.uuid4()),
                source_trace=envelope.tool_call_id,
                persona=persona_id,
                timestamp=envelope.metadata.timestamp if envelope.metadata else datetime.utcnow().isoformat() + "Z",
                type="fact",
                content=str(envelope.output)[:2000],  # Limit content length
                confidence=ToolResultMemoryExtractor.DEFAULT_CONFIDENCE,
                visibility=ToolResultMemoryExtractor._determine_visibility(current_safety_level),
                extraction_safety_level=current_safety_level,
                tool_id=envelope.intent_name,
                execution_time_ms=envelope.execution_time_ms,
                compliance_flags={"processed": True}
            )
            
            if memory.confidence >= confidence_threshold:
                memories.append(memory)
        
        # Extract metadata as observation
        if envelope.metadata:
            metadata_content = f"Tool {envelope.intent_name} executed in {envelope.execution_time_ms}ms"
            
            memory = MemoryItem(
                id=str(uuid.uuid4()),
                source_trace=envelope.tool_call_id,
                persona=persona_id,
                timestamp=envelope.metadata.timestamp,
                type="observation",
                content=metadata_content,
                confidence=0.9,
                visibility=ToolResultMemoryExtractor._determine_visibility(current_safety_level),
                extraction_safety_level=current_safety_level,
                tool_id=envelope.intent_name,
                execution_time_ms=envelope.execution_time_ms
            )
            
            if memory.confidence >= confidence_threshold:
                memories.append(memory)
        
        return memories
    
    @staticmethod
    def _determine_visibility(safety_level: str) -> str:
        """Determine memory visibility based on safety level"""
        if safety_level == "Critical":
            return "critical_only"
        elif safety_level == "High":
            return "persona_private"
        else:
            return "public"
    
    @staticmethod
    def extract_with_visibility_check(
        envelope: ToolResultEnvelope,
        persona_id: str,
        current_safety_level: str,
        query_safety_level: str
    ) -> tuple:
        """
        Extract memory with visibility constraint check.
        Returns (memories, accessible, reason)
        """
        memories = ToolResultMemoryExtractor.extract_memory(
            envelope, persona_id, current_safety_level
        )
        
        # Check if query safety level can access extracted memories
        from .tool_result_safety import SafetyLevel
        
        accessible = True
        reason = None
        
        for memory in memories:
            if memory.visibility == "critical_only":
                if query_safety_level != SafetyLevel.CRITICAL:
                    accessible = False
                    reason = "Query safety level too low for critical_only memories"
                    break
            elif memory.visibility == "persona_private":
                # Only checking same persona access (simplified)
                pass
        
        return memories, accessible, reason


class ToolResultMemoryValidator:
    """Validate extracted memory items"""
    
    @staticmethod
    def validate_memory_item(item: MemoryItem) -> tuple:
        """Validate memory item schema"""
        # Check required fields
        if not item.id or not item.source_trace or not item.persona:
            return False, "Missing required fields"
        
        # Validate UUID
        try:
            uuid.UUID(item.id)
        except ValueError:
            return False, "Invalid memory ID (not UUID)"
        
        # Validate type
        if item.type not in ToolResultMemoryExtractor.ALLOWED_TYPES:
            return False, f"Invalid memory type: {item.type}"
        
        # Validate confidence range
        if not (0.0 <= item.confidence <= 1.0):
            return False, "Confidence out of range"
        
        # Validate visibility
        if item.visibility not in ["public", "persona_private", "critical_only"]:
            return False, "Invalid visibility"
        
        # Validate extraction_safety_level
        from .tool_result_safety import SafetyLevel
        if not SafetyLevel.is_valid(item.extraction_safety_level):
            return False, "Invalid extraction_safety_level"
        
        # Validate content not empty
        if not item.content or len(item.content) == 0:
            return False, "Memory content cannot be empty"
        
        return True, None
    
    @staticmethod
    def validate_extraction_limit(
        memories: List[MemoryItem],
        persona_id: str,
        max_items: int = ToolResultMemoryExtractor.DEFAULT_LIMIT
    ) -> tuple:
        """Validate extraction doesn't exceed limit"""
        if len(memories) > max_items:
            return False, f"Extraction exceeds limit: {len(memories)} > {max_items}"
        return True, None


class ToolResultMemoryContext:
    """Context for memory extraction from tool results"""
    
    def __init__(
        self,
        envelope: ToolResultEnvelope,
        persona_id: str,
        current_safety_level: str,
        query_safety_level: str = "Low"
    ):
        self.envelope = envelope
        self.persona_id = persona_id
        self.current_safety_level = current_safety_level
        self.query_safety_level = query_safety_level
        self.extracted_memories: List[MemoryItem] = []
        self.extraction_log: Dict = {}
    
    def extract_and_validate(
        self,
        confidence_threshold: float = 0.5,
        max_items: int = ToolResultMemoryExtractor.DEFAULT_LIMIT
    ) -> tuple:
        """
        Extract memory and validate.
        Returns (memories, valid, error_message)
        """
        # Extract memory
        self.extracted_memories = ToolResultMemoryExtractor.extract_memory(
            self.envelope,
            self.persona_id,
            self.current_safety_level,
            confidence_threshold
        )
        
        # Validate each item
        for memory in self.extracted_memories:
            valid, error = ToolResultMemoryValidator.validate_memory_item(memory)
            if not valid:
                return [], False, f"Memory validation failed: {error}"
        
        # Validate limit
        valid, error = ToolResultMemoryValidator.validate_extraction_limit(
            self.extracted_memories,
            self.persona_id,
            max_items
        )
        if not valid:
            return [], False, error
        
        # Check visibility constraints
        for memory in self.extracted_memories:
            accessible = self._check_visibility_access(memory)
            if not accessible:
                return [], False, f"Memory not accessible due to visibility constraints"
        
        # Log extraction
        self.extraction_log = {
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "tool_call_id": self.envelope.tool_call_id,
            "personas_id": self.persona_id,
            "extraction_count": len(self.extracted_memories),
            "safety_level": self.current_safety_level
        }
        
        return self.extracted_memories, True, None
    
    def _check_visibility_access(self, memory: MemoryItem) -> bool:
        """Check if memory is accessible based on query safety level"""
        from .tool_result_safety import SafetyLevel
        
        if memory.visibility == "public":
            return True
        elif memory.visibility == "persona_private":
            return self.query_safety_level in [SafetyLevel.HIGH, SafetyLevel.CRITICAL]
        elif memory.visibility == "critical_only":
            return self.query_safety_level == SafetyLevel.CRITICAL
        
        return False
