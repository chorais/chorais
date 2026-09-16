"""OVC Orchestration Verification Matrix - ROL × MES × DRE alignment."""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple
from enum import Enum
import uuid
from datetime import datetime
import json


class VerificationLayer(str, Enum):
    """Orchestration layers."""
    ROL = "rol"
    MES = "mes"
    DRE = "dre"


class SubsystemName(str, Enum):
    """14 canonical subsystems."""
    CIC = "cic"
    CRC = "crc"
    CEC = "cec"
    CMC = "cmc"
    CTC_R = "ctc_r"
    PEC = "pec"
    QNC = "qnc"
    RDBC = "rdbc"
    CEPS = "ceps"
    CEG = "ceg"
    PWI = "pwi"
    DST = "dst"
    FIM = "fim"
    MPDC = "mpdc"


@dataclass
class MatrixCell:
    """Single verification matrix cell (layer × subsystem)."""
    layer: VerificationLayer
    subsystem: SubsystemName
    graph_aligned: bool = False
    determinism_verified: bool = False
    failure_gate_propagated: bool = False
    envelope_consistent: bool = False
    replay_stable: bool = False
    routing_consistent: bool = False
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    notes: Optional[str] = None
    
    def to_dict(self) -> Dict:
        """Convert to dictionary."""
        return {
            "layer": self.layer.value,
            "subsystem": self.subsystem.value,
            "graph_aligned": self.graph_aligned,
            "determinism_verified": self.determinism_verified,
            "failure_gate_propagated": self.failure_gate_propagated,
            "envelope_consistent": self.envelope_consistent,
            "replay_stable": self.replay_stable,
            "routing_consistent": self.routing_consistent,
            "timestamp": self.timestamp,
            "notes": self.notes,
        }
    
    def is_verified(self) -> bool:
        """Check if all verification flags are true."""
        return (
            self.graph_aligned and
            self.determinism_verified and
            self.failure_gate_propagated and
            self.envelope_consistent and
            self.replay_stable and
            self.routing_consistent
        )
    
    def get_verification_state(self) -> str:
        """Get verification state as string."""
        if self.is_verified():
            return "verified"
        flags_true = sum([
            self.graph_aligned,
            self.determinism_verified,
            self.failure_gate_propagated,
            self.envelope_consistent,
            self.replay_stable,
            self.routing_consistent,
        ])
        return f"partial ({flags_true}/6)"


@dataclass
class OVCMatrix:
    """Orchestration Verification & Certification Matrix."""
    matrix_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    created_at: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    cells: Dict[Tuple[VerificationLayer, SubsystemName], MatrixCell] = field(default_factory=dict)
    
    def __post_init__(self):
        """Initialize matrix with all cells."""
        if not self.cells:
            for layer in VerificationLayer:
                for subsystem in SubsystemName:
                    key = (layer, subsystem)
                    self.cells[key] = MatrixCell(layer=layer, subsystem=subsystem)
    
    def get_cell(self, layer: VerificationLayer, subsystem: SubsystemName) -> MatrixCell:
        """Get matrix cell."""
        key = (layer, subsystem)
        if key not in self.cells:
            self.cells[key] = MatrixCell(layer=layer, subsystem=subsystem)
        return self.cells[key]
    
    def set_cell_verified(
        self,
        layer: VerificationLayer,
        subsystem: SubsystemName,
        graph_aligned: bool = False,
        determinism_verified: bool = False,
        failure_gate_propagated: bool = False,
        envelope_consistent: bool = False,
        replay_stable: bool = False,
        routing_consistent: bool = False,
    ) -> None:
        """Set cell verification state."""
        cell = self.get_cell(layer, subsystem)
        cell.graph_aligned = graph_aligned
        cell.determinism_verified = determinism_verified
        cell.failure_gate_propagated = failure_gate_propagated
        cell.envelope_consistent = envelope_consistent
        cell.replay_stable = replay_stable
        cell.routing_consistent = routing_consistent
        cell.timestamp = datetime.utcnow().isoformat() + "Z"
    
    def get_verified_cells(self) -> List[MatrixCell]:
        """Get all fully verified cells."""
        return [cell for cell in self.cells.values() if cell.is_verified()]
    
    def get_verification_summary(self) -> Dict:
        """Get matrix verification summary."""
        total_cells = len(self.cells)
        verified = len(self.get_verified_cells())
        
        per_layer = {}
        for layer in VerificationLayer:
            layer_cells = [c for c in self.cells.values() if c.layer == layer]
            layer_verified = len([c for c in layer_cells if c.is_verified()])
            per_layer[layer.value] = {
                "total": len(layer_cells),
                "verified": layer_verified,
                "pass_rate": f"{100 * layer_verified / len(layer_cells):.1f}%" if layer_cells else "0%",
            }
        
        return {
            "matrix_id": self.matrix_id,
            "created_at": self.created_at,
            "total_cells": total_cells,
            "verified_cells": verified,
            "pass_rate": f"{100 * verified / total_cells:.1f}%" if total_cells > 0 else "0%",
            "per_layer": per_layer,
        }
    
    def to_dict(self) -> Dict:
        """Convert matrix to dictionary."""
        cells_dict = {}
        for (layer, subsystem), cell in self.cells.items():
            key = f"{layer.value}_{subsystem.value}"
            cells_dict[key] = cell.to_dict()
        
        return {
            "matrix_id": self.matrix_id,
            "created_at": self.created_at,
            "cells": cells_dict,
            "summary": self.get_verification_summary(),
        }
    
    def to_json(self) -> str:
        """Convert matrix to JSON."""
        return json.dumps(self.to_dict(), sort_keys=True, separators=(',', ':'))
    
    def get_matrix_hash(self) -> str:
        """Get deterministic hash of matrix."""
        import hashlib
        data = self.to_json()
        return hashlib.sha256(data.encode()).hexdigest()


class OVCMatrixBuilder:
    """Builder for OVC matrix."""
    
    def __init__(self):
        """Initialize builder."""
        self.matrix = OVCMatrix()
    
    def verify_cell(
        self,
        layer: VerificationLayer,
        subsystem: SubsystemName,
        graph_aligned: bool = False,
        determinism_verified: bool = False,
        failure_gate_propagated: bool = False,
        envelope_consistent: bool = False,
        replay_stable: bool = False,
        routing_consistent: bool = False,
    ) -> "OVCMatrixBuilder":
        """Verify a single cell."""
        self.matrix.set_cell_verified(
            layer,
            subsystem,
            graph_aligned=graph_aligned,
            determinism_verified=determinism_verified,
            failure_gate_propagated=failure_gate_propagated,
            envelope_consistent=envelope_consistent,
            replay_stable=replay_stable,
            routing_consistent=routing_consistent,
        )
        return self
    
    def verify_all_cells(
        self,
        graph_aligned: bool = False,
        determinism_verified: bool = False,
        failure_gate_propagated: bool = False,
        envelope_consistent: bool = False,
        replay_stable: bool = False,
        routing_consistent: bool = False,
    ) -> "OVCMatrixBuilder":
        """Verify all cells with same flags."""
        for layer in VerificationLayer:
            for subsystem in SubsystemName:
                self.verify_cell(
                    layer,
                    subsystem,
                    graph_aligned=graph_aligned,
                    determinism_verified=determinism_verified,
                    failure_gate_propagated=failure_gate_propagated,
                    envelope_consistent=envelope_consistent,
                    replay_stable=replay_stable,
                    routing_consistent=routing_consistent,
                )
        return self
    
    def build(self) -> OVCMatrix:
        """Build the matrix."""
        return self.matrix


class OVCMatrixValidator:
    """Validator for OVC matrix."""
    
    @staticmethod
    def validate_matrix_completeness(matrix: OVCMatrix) -> Tuple[bool, Optional[str]]:
        """Validate matrix has all cells."""
        expected_count = len(VerificationLayer) * len(SubsystemName)
        if len(matrix.cells) != expected_count:
            return False, f"Expected {expected_count} cells, got {len(matrix.cells)}"
        return True, None
    
    @staticmethod
    def validate_all_cells_present(matrix: OVCMatrix) -> Tuple[bool, Optional[str]]:
        """Validate all layer/subsystem combinations present."""
        for layer in VerificationLayer:
            for subsystem in SubsystemName:
                key = (layer, subsystem)
                if key not in matrix.cells:
                    return False, f"Missing cell: {layer.value}/{subsystem.value}"
        return True, None
    
    @staticmethod
    def validate_verified_cells(matrix: OVCMatrix) -> Tuple[bool, Optional[str]]:
        """Validate verified cells have all flags set."""
        for cell in matrix.get_verified_cells():
            if not cell.is_verified():
                return False, f"Cell marked verified but not fully verified: {cell.layer.value}/{cell.subsystem.value}"
        return True, None
    
    @staticmethod
    def validate_matrix_hash(matrix: OVCMatrix) -> Tuple[bool, Optional[str]]:
        """Validate matrix hash is deterministic."""
        hash1 = matrix.get_matrix_hash()
        hash2 = matrix.get_matrix_hash()
        if hash1 != hash2:
            return False, "Matrix hash is not deterministic"
        return True, None
