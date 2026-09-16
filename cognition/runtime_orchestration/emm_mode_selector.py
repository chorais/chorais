"""EMM Mode Selector - Mode selection and conflict resolution."""

from dataclasses import dataclass, field
from typing import List, Optional, Dict, Any, Tuple
import uuid
from datetime import datetime
import json

from cognition.runtime_orchestration.emm_mode_model import (
    EMMMode, ExecutionMode, ConstraintType
)


@dataclass
class EMMSelectionResult:
    """Result of mode selection."""
    selection_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    selected_mode: Optional[EMMMode] = None
    candidate_modes: List[EMMMode] = field(default_factory=list)
    selection_method: str = ""  # "explicit", "implicit", "conflict_resolution"
    reason: str = ""
    success: bool = False
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "selection_id": self.selection_id,
            "selected_mode": self.selected_mode.to_dict() if self.selected_mode else None,
            "candidate_count": len(self.candidate_modes),
            "selection_method": self.selection_method,
            "reason": self.reason,
            "success": self.success,
            "timestamp": self.timestamp,
        }


@dataclass
class EMMContext:
    """Context for mode selection."""
    persona_type: str = ""
    safety_level: int = 0
    provider_certified: bool = False
    replay_enabled: bool = False
    determinism_score: float = 0.0
    memory_retention_enabled: bool = False
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "persona_type": self.persona_type,
            "safety_level": self.safety_level,
            "provider_certified": self.provider_certified,
            "replay_enabled": self.replay_enabled,
            "determinism_score": self.determinism_score,
            "memory_retention_enabled": self.memory_retention_enabled,
            "metadata": self.metadata,
        }


class EMMSelector:
    """Execution Mode Manager selector."""
    
    def __init__(self):
        """Initialize selector."""
        self.available_modes: Dict[ExecutionMode, EMMMode] = {}
        self.selection_history: List[EMMSelectionResult] = []
    
    def register_mode(self, mode: EMMMode) -> None:
        """Register available mode."""
        self.available_modes[mode.mode_name] = mode
    
    def explicit_select(self, mode: EMMMode, context: EMMContext) -> EMMSelectionResult:
        """Explicitly select a mode."""
        result = EMMSelectionResult(
            selection_method="explicit",
            reason=f"Explicit selection of {mode.mode_name.value}",
        )
        
        # Validate mode is enabled
        if not mode.enabled:
            result.success = False
            result.reason = f"Mode {mode.mode_name.value} is disabled"
            self.selection_history.append(result)
            return result
        
        # Check constraints
        for constraint in mode.constraints.constraints:
            if not constraint.enabled:
                continue
            
            if constraint.constraint_type == ConstraintType.DETERMINISM_SCORE_MIN:
                if context.determinism_score < constraint.value:
                    result.success = False
                    result.reason = f"Determinism score {context.determinism_score} below required {constraint.value}"
                    self.selection_history.append(result)
                    return result
            
            elif constraint.constraint_type == ConstraintType.SAFETY_LEVEL_MIN:
                if context.safety_level < constraint.value:
                    result.success = False
                    result.reason = f"Safety level {context.safety_level} below required {constraint.value}"
                    self.selection_history.append(result)
                    return result
            
            elif constraint.constraint_type == ConstraintType.PROVIDER_CERTIFIED:
                if constraint.value and not context.provider_certified:
                    result.success = False
                    result.reason = "Provider certification required but not available"
                    self.selection_history.append(result)
                    return result
            
            elif constraint.constraint_type == ConstraintType.MEMORY_RETENTION_REQUIRED:
                if constraint.value and not context.memory_retention_enabled:
                    result.success = False
                    result.reason = "Memory retention required but not enabled"
                    self.selection_history.append(result)
                    return result
            
            elif constraint.constraint_type == ConstraintType.REPLAY_CYCLES_MIN:
                if context.replay_enabled:
                    # Would need replay cycle count in context
                    pass
        
        result.selected_mode = mode
        result.success = True
        result.reason = f"Successfully selected {mode.mode_name.value}"
        self.selection_history.append(result)
        return result
    
    def implicit_select(self, context: EMMContext) -> EMMSelectionResult:
        """Implicitly select mode based on context."""
        result = EMMSelectionResult(
            selection_method="implicit",
        )
        
        # Score available modes based on context
        candidates = []
        for mode in self.available_modes.values():
            if not mode.enabled:
                continue
            
            score = 0
            
            # Determinism score match
            for constraint in mode.constraints.constraints:
                if constraint.constraint_type == ConstraintType.DETERMINISM_SCORE_MIN:
                    if context.determinism_score >= constraint.value:
                        score += 10
            
            # Persona match
            if context.persona_type and "persona" in mode.metadata or {}:
                if mode.metadata.get("persona") == context.persona_type:
                    score += 5
            
            # Safety level match
            for constraint in mode.constraints.constraints:
                if constraint.constraint_type == ConstraintType.SAFETY_LEVEL_MIN:
                    if context.safety_level >= constraint.value:
                        score += 5
            
            # Provider certification
            for constraint in mode.constraints.constraints:
                if constraint.constraint_type == ConstraintType.PROVIDER_CERTIFIED:
                    if context.provider_certified:
                        score += 3
            
            candidates.append((mode, score))
        
        if not candidates:
            result.success = False
            result.reason = "No suitable mode found for context"
            self.selection_history.append(result)
            return result
        
        # Sort by score, then by priority
        candidates.sort(key=lambda x: (-x[1], -x[0].priority))
        selected_mode = candidates[0][0]
        
        result.selected_mode = selected_mode
        result.candidate_modes = [m for m, _ in candidates]
        result.success = True
        result.reason = f"Implicitly selected {selected_mode.mode_name.value} based on context"
        self.selection_history.append(result)
        return result
    
    def resolve_conflict(self, modes: List[EMMMode], context: EMMContext) -> EMMSelectionResult:
        """Resolve conflict between multiple candidate modes."""
        result = EMMSelectionResult(
            selection_method="conflict_resolution",
            candidate_modes=modes,
        )
        
        if not modes:
            result.success = False
            result.reason = "No modes to resolve"
            self.selection_history.append(result)
            return result
        
        # Sort by priority (highest first)
        sorted_modes = sorted(modes, key=lambda m: -m.priority)
        selected_mode = sorted_modes[0]
        
        # Verify selected mode constraints
        explicit_result = self.explicit_select(selected_mode, context)
        
        result.selected_mode = selected_mode if explicit_result.success else None
        result.success = explicit_result.success
        result.reason = f"Resolved conflict: selected {selected_mode.mode_name.value} with priority {selected_mode.priority}"
        
        self.selection_history.append(result)
        return result
    
    def get_selection_history(self) -> List[EMMSelectionResult]:
        """Get selection history."""
        return self.selection_history
    
    def get_current_mode(self) -> Optional[EMMMode]:
        """Get currently selected mode."""
        if self.selection_history:
            last_result = self.selection_history[-1]
            if last_result.success:
                return last_result.selected_mode
        return None


class EMMSelectorValidator:
    """Validator for mode selector."""
    
    @staticmethod
    def validate_selection_result(result: EMMSelectionResult) -> Tuple[bool, Optional[str]]:
        """Validate selection result."""
        if result.success and result.selected_mode is None:
            return False, "Success result must have selected_mode"
        if not result.success and result.selected_mode is not None:
            return False, "Failed result must not have selected_mode"
        if not result.selection_method:
            return False, "Selection method required"
        return True, None
    
    @staticmethod
    def validate_context(context: EMMContext) -> Tuple[bool, Optional[str]]:
        """Validate selection context."""
        if context.determinism_score < 0.0 or context.determinism_score > 1.0:
            return False, f"Invalid determinism score: {context.determinism_score}"
        if context.safety_level < 0:
            return False, f"Invalid safety level: {context.safety_level}"
        return True, None
