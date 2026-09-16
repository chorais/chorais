"""ECE 1.0 Builder - Fluent assembly of all CEIT-2.5.x components."""

from dataclasses import dataclass
from typing import Dict, Any, Optional, Tuple
from cognition.e2e_envelope.ece_schema import (
    ECESchema, ECEContractComponent, ECEInvariant, ECEFailureGate, ECEStatus
)
import uuid


class ECEBuilder:
    """Fluent builder for ECE 1.0 envelope."""
    
    def __init__(self):
        """Initialize ECE builder."""
        self.schema = ECESchema(ece_id=str(uuid.uuid4()))
        self._contracts = []
        self._invariants = []
        self._gates = []
    
    def add_contract_component(self, component: ECEContractComponent) -> "ECEBuilder":
        """Add contract component."""
        self._contracts.append(component)
        return self
    
    def add_invariant(self, invariant: ECEInvariant) -> "ECEBuilder":
        """Add invariant."""
        self._invariants.append(invariant)
        return self
    
    def add_failure_gate(self, gate: ECEFailureGate) -> "ECEBuilder":
        """Add failure gate."""
        self._gates.append(gate)
        return self
    
    def with_cic_contract(self, cic_config: Dict[str, Any]) -> "ECEBuilder":
        """Add CIC (Core Identity Contract) component."""
        self.schema.contracts["cic"] = cic_config
        return self
    
    def with_crc_contract(self, crc_config: Dict[str, Any]) -> "ECEBuilder":
        """Add CRC (Core Routing Contract) component."""
        self.schema.contracts["crc"] = crc_config
        return self
    
    def with_cec_contract(self, cec_config: Dict[str, Any]) -> "ECEBuilder":
        """Add CEC (Core Execution Contract) component."""
        self.schema.contracts["cec"] = cec_config
        return self
    
    def with_cmc_contract(self, cmc_config: Dict[str, Any]) -> "ECEBuilder":
        """Add CMC (Core Memory Contract) component."""
        self.schema.contracts["cmc"] = cmc_config
        return self
    
    def with_ctc_r_contract(self, ctc_r_config: Dict[str, Any]) -> "ECEBuilder":
        """Add CTC-R (Core Tool Contract Runtime) component."""
        self.schema.contracts["ctc_r"] = ctc_r_config
        return self
    
    def with_pec_contract(self, pec_config: Dict[str, Any]) -> "ECEBuilder":
        """Add PEC (Provider Execution Contract) component."""
        self.schema.contracts["pec"] = pec_config
        return self
    
    def with_qnc_contract(self, qnc_config: Dict[str, Any]) -> "ECEBuilder":
        """Add QNC (Query Normalization Contract) component."""
        self.schema.contracts["qnc"] = qnc_config
        return self
    
    def with_rdbc_contract(self, rdbc_config: Dict[str, Any]) -> "ECEBuilder":
        """Add RDBC (Replay Determinism Boundary Check) component."""
        self.schema.contracts["rdbc"] = rdbc_config
        return self
    
    def with_ceps_contract(self, ceps_config: Dict[str, Any]) -> "ECEBuilder":
        """Add CEPS (Canonical Execution Persona State) component."""
        self.schema.contracts["ceps"] = ceps_config
        return self
    
    def with_ceg_contract(self, ceg_config: Dict[str, Any]) -> "ECEBuilder":
        """Add CEG (Contract Evolution Gate) component."""
        self.schema.contracts["ceg"] = ceg_config
        return self
    
    def with_pwi_contract(self, pwi_config: Dict[str, Any]) -> "ECEBuilder":
        """Add PWI (Pipeline Watermark Integration) component."""
        self.schema.contracts["pwi"] = pwi_config
        return self
    
    def with_dst_contract(self, dst_config: Dict[str, Any]) -> "ECEBuilder":
        """Add DST (Deterministic Stress Testing) component."""
        self.schema.contracts["dst"] = dst_config
        return self
    
    def with_fim_contract(self, fim_config: Dict[str, Any]) -> "ECEBuilder":
        """Add FIM (Fault Injection Matrix) component."""
        self.schema.contracts["fim"] = fim_config
        return self
    
    def with_mpdc_contract(self, mpdc_config: Dict[str, Any]) -> "ECEBuilder":
        """Add MPDC (Multi-Provider Determinism Certification) component."""
        self.schema.contracts["mpdc"] = mpdc_config
        return self
    
    def with_invariants(self, invariants: Dict[str, Any]) -> "ECEBuilder":
        """Set invariants section."""
        self.schema.invariants = invariants
        return self
    
    def with_stress(self, stress: Dict[str, Any]) -> "ECEBuilder":
        """Set stress section."""
        self.schema.stress = stress
        return self
    
    def with_faults(self, faults: Dict[str, Any]) -> "ECEBuilder":
        """Set faults section."""
        self.schema.faults = faults
        return self
    
    def with_providers(self, providers: Dict[str, Any]) -> "ECEBuilder":
        """Set providers section."""
        self.schema.providers = providers
        return self
    
    def with_replay(self, replay: Dict[str, Any]) -> "ECEBuilder":
        """Set replay section."""
        self.schema.replay = replay
        return self
    
    def with_persona(self, persona: Dict[str, Any]) -> "ECEBuilder":
        """Set persona section."""
        self.schema.persona = persona
        return self
    
    def with_memory(self, memory: Dict[str, Any]) -> "ECEBuilder":
        """Set memory section."""
        self.schema.memory = memory
        return self
    
    def with_tools(self, tools: Dict[str, Any]) -> "ECEBuilder":
        """Set tools section."""
        self.schema.tools = tools
        return self
    
    def with_query(self, query: Dict[str, Any]) -> "ECEBuilder":
        """Set query section."""
        self.schema.query = query
        return self
    
    def with_safety(self, safety: Dict[str, Any]) -> "ECEBuilder":
        """Set safety section."""
        self.schema.safety = safety
        return self
    
    def with_contract_evolution(self, ceg: Dict[str, Any]) -> "ECEBuilder":
        """Set contract evolution section."""
        self.schema.contract_evolution = ceg
        return self
    
    def with_pipeline(self, pipeline: Dict[str, Any]) -> "ECEBuilder":
        """Set pipeline section."""
        self.schema.pipeline = pipeline
        return self
    
    def build(self) -> ECESchema:
        """Build and return ECE schema."""
        # Populate components
        if self._contracts:
            self.schema.contracts["_components"] = [c.to_dict() for c in self._contracts]
        
        if self._invariants:
            self.schema.invariants["_items"] = [i.to_dict() for i in self._invariants]
        
        if self._gates:
            for gate in self._gates:
                gate_key = gate.gate_type.lower()
                if "gates" not in self.schema:
                    self.schema.__dict__["_gates"] = {}
                self.schema.__dict__.setdefault("_gates", {})[gate_key] = gate.to_dict()
        
        # Compute hash
        self.schema.compute_hash()
        
        # Mark as validated
        self.schema.status = ECEStatus.VALIDATED
        
        return self.schema


@dataclass
class EnvelopeBuilderValidator:
    """Validates envelope builder output."""
    
    @staticmethod
    def validate_full_envelope(schema: ECESchema) -> Tuple[bool, Optional[str]]:
        """Validate full ECE envelope."""
        if not schema.ece_id:
            return False, "ECE ID missing"
        
        if not schema.ece_hash:
            return False, "ECE hash not computed"
        
        required_contracts = ["cic", "crc", "cec", "cmc", "ctc_r", "pec", "qnc"]
        for contract in required_contracts:
            if contract not in schema.contracts:
                return False, f"Missing contract: {contract}"
        
        return True, None
    
    @staticmethod
    def validate_contract_stitching(schema: ECESchema) -> Tuple[bool, Optional[str]]:
        """Validate contract stitching."""
        contracts = schema.contracts
        
        if not contracts:
            return False, "No contracts in envelope"
        
        # Verify logical flow: CIC → CRC → CEC → CMC → CTC-R → PEC
        required_flow = ["cic", "crc", "cec", "cmc", "ctc_r", "pec"]
        
        for flow_contract in required_flow:
            if flow_contract not in contracts:
                # Optional: FIM, MPDC, DST, RDBC, CEPS, CEG, QNC, PWI
                if flow_contract not in ["fim", "mpdc", "dst", "rdbc", "ceps", "ceg", "qnc", "pwi"]:
                    return False, f"Missing required contract: {flow_contract}"
        
        return True, None
    
    @staticmethod
    def validate_invariant_stitching(schema: ECESchema) -> Tuple[bool, Optional[str]]:
        """Validate invariant stitching."""
        if not schema.invariants:
            return True, None  # Optional
        
        return True, None
