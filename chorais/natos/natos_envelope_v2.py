"""Complete NatosEnvelope V2 Schema — Phase 8B.10 Final Implementation.

The complete, finalized envelope schema with all required fields:
- natos_version, envelope_version, envelope_type
- execution_id, trace_id, namespace, created_at
- engine_id (replaces provider_id)
- llm_providers (replaces model_id)
- metadata (runtime, engine_id, deterministic, execution_mode, cli_version, mesh, system)
- fragment_versions (scena, ir, effective_ir, runtime, governance)
- abyss_refs (array of all versioned objects)
- governance (compliance, drift, slo, deprecation)
- runtime_result
- source_file

This is the canonical envelope structure for Phase 8B.10+
"""

from dataclasses import dataclass, field, asdict
from typing import Any, Dict, Optional, List
from datetime import datetime, timezone
from enum import Enum
import json
import hashlib
import os
import platform


# ============================================================================
# ENUMS
# ============================================================================

class NatosEnvelopeType(str, Enum):
    """Complete envelope type taxonomy."""
    RUNTIME_SUCCESS = "runtime.success"
    RUNTIME_ERROR = "runtime.error"
    RUNTIME_REPLAY = "runtime.replay"
    LANGUAGE_EXPLAIN = "language.explain"
    LANGUAGE_TRACE = "language.trace"
    GOVERNANCE_REPORT = "governance.report"
    ABYSS_STORE = "abyss.store"
    ABYSS_GET = "abyss.get"
    ABYSS_LIST = "abyss.list"


# ============================================================================
# LLMPROVIDER
# ============================================================================

@dataclass(frozen=True)
class LLMProvider:
    """LLM provider information."""
    provider: str  # e.g., "openai", "anthropic", "local"
    model: str     # e.g., "gpt-4", "claude-3-sonnet"
    
    def to_dict(self) -> Dict[str, str]:
        return {"provider": self.provider, "model": self.model}


# ============================================================================
# MESH METADATA
# ============================================================================

@dataclass
class MeshMetadata:
    """Mesh execution context."""
    node_id: Optional[str] = None
    mesh_id: Optional[str] = None
    mode: str = "standalone"  # "standalone" | "distributed" | "mesh"
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "node_id": self.node_id,
            "mesh_id": self.mesh_id,
            "mode": self.mode,
        }


# ============================================================================
# SYSTEM METADATA
# ============================================================================

@dataclass
class SystemMetadata:
    """System environment information."""
    os: str = ""
    os_version: str = ""
    python_version: str = ""
    hostname: str = ""
    ip_address: str = ""
    
    @classmethod
    def from_current_environment(cls) -> "SystemMetadata":
        """Capture current system info."""
        return cls(
            os=platform.system(),
            os_version=platform.release(),
            python_version=platform.python_version(),
            hostname=os.uname().nodename,
            ip_address=os.environ.get("HOSTNAME", "unknown"),
        )
    
    def to_dict(self) -> Dict[str, str]:
        return {
            "os": self.os,
            "os_version": self.os_version,
            "python_version": self.python_version,
            "hostname": self.hostname,
            "ip_address": self.ip_address,
        }


# ============================================================================
# GOVERNANCE METADATA
# ============================================================================

@dataclass
class GovernanceMetadata:
    """Governance and compliance status."""
    compliance: str = "pass"      # "pass" | "fail" | "warning"
    drift: str = "none"            # "none" | "low" | "medium" | "high"
    slo: str = "ok"                # "ok" | "degraded" | "violated"
    deprecation: str = "none"      # "none" | "warning" | "critical"
    
    def to_dict(self) -> Dict[str, str]:
        return {
            "compliance": self.compliance,
            "drift": self.drift,
            "slo": self.slo,
            "deprecation": self.deprecation,
        }


# ============================================================================
# COMPLETE NATOS ENVELOPE V2
# ============================================================================

@dataclass
class NatosEnvelopeV2:
    """Complete NatosEnvelope with all Phase 8B.10 fields."""
    
    # Core identification
    natos_version: str = "2.0"
    envelope_version: int = 2
    envelope_type: NatosEnvelopeType = NatosEnvelopeType.RUNTIME_SUCCESS
    
    # Execution context
    execution_id: str = ""
    trace_id: str = ""
    namespace: str = "default"
    created_at: str = ""
    
    # Engine identification (replaces provider_id)
    engine_id: str = "chorais-runtime"
    
    # LLM providers (replaces model_id)
    llm_providers: List[LLMProvider] = field(default_factory=list)
    
    # Complete metadata structure
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    # Fragment versions
    fragment_versions: Dict[str, int] = field(default_factory=lambda: {
        "scena": 2,
        "ir": 2,
        "effective_ir": 2,
        "runtime": 2,
        "governance": 1,
    })
    
    # Abyss references (array)
    abyss_refs: List[str] = field(default_factory=list)
    
    # Governance metadata
    governance: GovernanceMetadata = field(default_factory=GovernanceMetadata)
    
    # Runtime result
    runtime_result: Dict[str, Any] = field(default_factory=dict)
    
    # Source information
    source_file: str = ""
    
    def __post_init__(self):
        """Initialize defaults after dataclass creation."""
        if not self.created_at:
            self.created_at = datetime.now(timezone.utc).isoformat()
        
        # Build metadata if not provided
        if not self.metadata:
            self.metadata = self._build_metadata()
    
    def _build_metadata(self) -> Dict[str, Any]:
        """Build complete metadata structure."""
        return {
            "runtime": "chorais-runtime",
            "engine_id": self.engine_id,
            "deterministic": True,
            "execution_mode": "local",
            "cli_version": self._get_cli_version(),
            "mesh": MeshMetadata().to_dict(),
            "system": SystemMetadata.from_current_environment().to_dict(),
        }
    
    @staticmethod
    def _get_cli_version() -> str:
        """Get CLI version from environment or default."""
        return os.environ.get("CHORAIS_VERSION", "8B.10")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert envelope to canonical dict with sorted keys."""
        result = {
            "natos_version": self.natos_version,
            "envelope_version": self.envelope_version,
            "envelope_type": self.envelope_type.value,
            "execution_id": self.execution_id,
            "trace_id": self.trace_id,
            "namespace": self.namespace,
            "created_at": self.created_at,
            "engine_id": self.engine_id,
        }
        
        # Add llm_providers if present
        if self.llm_providers:
            result["llm_providers"] = [p.to_dict() for p in self.llm_providers]
        
        # Add metadata (sorted)
        if self.metadata:
            result["metadata"] = self._sort_dict(self.metadata)
        
        # Add fragment_versions (sorted)
        if self.fragment_versions:
            result["fragment_versions"] = dict(sorted(self.fragment_versions.items()))
        
        # Add abyss_refs if present
        if self.abyss_refs:
            result["abyss_refs"] = sorted(self.abyss_refs)
        
        # Add governance
        result["governance"] = self.governance.to_dict()
        
        # Add runtime_result if present
        if self.runtime_result:
            result["runtime_result"] = self._sort_dict(self.runtime_result)
        
        # Add source_file if present
        if self.source_file:
            result["source_file"] = self.source_file
        
        return result
    
    def to_json(self, indent: Optional[int] = 2) -> str:
        """Convert envelope to JSON with sorted keys."""
        return json.dumps(
            self.to_dict(),
            sort_keys=True,
            indent=indent,
            separators=(",", ": "),
            default=str,
        )
    
    def to_yaml(self) -> str:
        """Convert envelope to YAML format."""
        try:
            import yaml
            return yaml.dump(self.to_dict(), default_flow_style=False, sort_keys=True)
        except ImportError:
            # Fallback to simple format if PyYAML not available
            return self._to_yaml_simple()
    
    def _to_yaml_simple(self) -> str:
        """Simple YAML formatting without PyYAML."""
        lines = []
        self._yaml_lines(self.to_dict(), lines, indent=0)
        return "\n".join(lines)
    
    @staticmethod
    def _yaml_lines(obj: Any, lines: List[str], indent: int = 0) -> None:
        """Recursively format as YAML."""
        prefix = "  " * indent
        if isinstance(obj, dict):
            for k, v in sorted(obj.items()):
                if isinstance(v, (dict, list)):
                    lines.append(f"{prefix}{k}:")
                    NatosEnvelopeV2._yaml_lines(v, lines, indent + 1)
                else:
                    lines.append(f"{prefix}{k}: {v}")
        elif isinstance(obj, list):
            for item in obj:
                if isinstance(item, (dict, list)):
                    NatosEnvelopeV2._yaml_lines(item, lines, indent)
                else:
                    lines.append(f"{prefix}- {item}")
    
    def to_canonical_hash(self) -> str:
        """Compute deterministic hash."""
        json_str = self.to_json(indent=None)
        return hashlib.sha256(json_str.encode()).hexdigest()
    
    @staticmethod
    def _sort_dict(d: Dict[str, Any]) -> Dict[str, Any]:
        """Recursively sort dict keys."""
        if not isinstance(d, dict):
            return d
        return {
            k: NatosEnvelopeV2._sort_dict(v) if isinstance(v, dict) else v
            for k, v in sorted(d.items())
        }
    
    def add_abyss_ref(self, ref: str) -> "NatosEnvelopeV2":
        """Add Abyss reference."""
        if ref not in self.abyss_refs:
            self.abyss_refs.append(ref)
        return self
    
    def add_llm_provider(self, provider: str, model: str) -> "NatosEnvelopeV2":
        """Add LLM provider."""
        self.llm_providers.append(LLMProvider(provider, model))
        return self
    
    def set_governance(self, compliance: str, drift: str, slo: str, 
                      deprecation: str = "none") -> "NatosEnvelopeV2":
        """Set governance status."""
        self.governance = GovernanceMetadata(
            compliance=compliance,
            drift=drift,
            slo=slo,
            deprecation=deprecation,
        )
        return self
    
    def set_mesh_context(self, node_id: str, mesh_id: str, mode: str) -> "NatosEnvelopeV2":
        """Set mesh context."""
        if not self.metadata:
            self.metadata = self._build_metadata()
        self.metadata["mesh"] = {
            "node_id": node_id,
            "mesh_id": mesh_id,
            "mode": mode,
        }
        return self
    
    @classmethod
    def create_success(
        cls,
        execution_id: str,
        namespace: str = "default",
        runtime_result: Optional[Dict[str, Any]] = None,
    ) -> "NatosEnvelopeV2":
        """Create a success envelope."""
        return cls(
            execution_id=execution_id,
            trace_id=f"{execution_id}-trace",
            namespace=namespace,
            envelope_type=NatosEnvelopeType.RUNTIME_SUCCESS,
            runtime_result=runtime_result or {},
        )
    
    @classmethod
    def create_error(
        cls,
        execution_id: str,
        error_message: str,
        namespace: str = "default",
    ) -> "NatosEnvelopeV2":
        """Create an error envelope."""
        return cls(
            execution_id=execution_id,
            trace_id=f"{execution_id}-trace",
            namespace=namespace,
            envelope_type=NatosEnvelopeType.RUNTIME_ERROR,
            runtime_result={"error": error_message},
        )


# Global factory function
def get_natos_envelope_v2(
    execution_id: str,
    namespace: str = "default",
    envelope_type: NatosEnvelopeType = NatosEnvelopeType.RUNTIME_SUCCESS,
) -> NatosEnvelopeV2:
    """Create a complete NatosEnvelopeV2."""
    return NatosEnvelopeV2(
        execution_id=execution_id,
        trace_id=f"{execution_id}-trace",
        namespace=namespace,
        envelope_type=envelope_type,
    )
