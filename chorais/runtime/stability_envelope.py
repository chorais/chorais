"""Stability Envelope — Mesh-wide behavioral constraints for Chorais runtime.

This module implements the Stability Envelope Specification V1.0.0, which defines
the minimum, target, maximum, and tolerance values for all critical runtime metrics.

Stability envelopes ensure:
- deterministic routing
- safe certification
- consistent schema validation
- reliable provenance replay
- coherent distributed behaviour
- predictable chaos recovery
- enforceable performance SLOs

Architecture:
- EnvelopeValue: Single metric with bounds and tolerance
- PerformanceProfile: Named profile (Baseline, Optimized, Enterprise, Mission-Critical)
- SubsystemEnvelope: Envelope for one subsystem (routing, schema, cert, etc.)
- StabilityEnvelope: Complete envelope for entire runtime
- EnvelopeBreachSeverity: Classification of breach severity
- EnvelopeContext: Evaluation context with metrics and thresholds
"""

from dataclasses import dataclass, field, asdict
from enum import Enum, auto
from typing import Dict, List, Optional, Tuple
import hashlib
import json
from datetime import datetime, timezone
from uuid import uuid4


# ============================================================================
# ENUMS & SEVERITY CLASSIFICATIONS
# ============================================================================

class EnvelopeBreachSeverity(Enum):
    """Classification of stability envelope breach severity."""
    OK = "OK"  # Within tolerance
    INFO = "INFO"  # Below tolerance (informational)
    WARN = "WARN"  # Outside tolerance but below max
    ERROR = "ERROR"  # Above max
    CRITICAL = "CRITICAL"  # Above max + governance escalation required


class PerformanceProfileType(Enum):
    """Performance profile types mapping to CEIT-2.8.10 certification levels."""
    BASELINE = "baseline"  # Minimum certified performance
    OPTIMIZED = "optimized"  # Optimized for throughput
    ENTERPRISE = "enterprise"  # High-availability profile
    MISSION_CRITICAL = "mission_critical"  # Extreme performance/reliability


class MetricCategory(Enum):
    """Metric categories for envelope classification."""
    LATENCY = "latency"
    THROUGHPUT = "throughput"
    ERROR_RATE = "error_rate"
    CACHE_BEHAVIOUR = "cache_behaviour"
    CONSISTENCY_RECOVERY = "consistency_recovery"


class SubsystemName(Enum):
    """All subsystems covered by stability envelopes."""
    ROUTING = "routing"
    SCHEMA = "schema"
    CERTIFICATION = "certification"
    PROVENANCE = "provenance"
    FASTLANE = "fastlane"
    CHAOS = "chaos"
    PERFORMANCE = "performance"
    OBSERVABILITY = "observability"
    GOVERNANCE = "governance"
    SAFETY = "safety"
    DISTRIBUTED_CONSISTENCY = "distributed_consistency"


# ============================================================================
# ENVELOPE VALUE — SINGLE METRIC BOUNDS
# ============================================================================

@dataclass(frozen=True)
class EnvelopeValue:
    """Single metric envelope with bounds and tolerance.
    
    Represents: E_{S,M} = ⟨min, target, max, tolerance, severity⟩
    """
    metric_name: str
    unit: str  # "ms", "ops/sec", "%", "events/sec", etc.
    category: MetricCategory
    
    # Envelope bounds
    min_bound: float
    target_value: float
    max_bound: float
    tolerance: float  # Allowed deviation from target
    
    # Severity classification
    breach_severity: EnvelopeBreachSeverity = EnvelopeBreachSeverity.OK
    
    # Governance flags
    is_global_invariant: bool = False  # Cannot be overridden
    is_configurable: bool = True  # Administrator can modify within governance ranges
    
    def __post_init__(self):
        """Validate envelope bounds."""
        if not (self.min_bound <= self.target_value <= self.max_bound):
            raise ValueError(
                f"Invalid envelope for {self.metric_name}: "
                f"min={self.min_bound}, target={self.target_value}, max={self.max_bound}"
            )
        if self.tolerance < 0:
            raise ValueError(f"Tolerance must be non-negative, got {self.tolerance}")
    
    def evaluate(self, measured_value: float) -> Tuple[EnvelopeBreachSeverity, str]:
        """Evaluate if measured value violates envelope.
        
        Returns:
            (severity, explanation)
        """
        if self.min_bound <= measured_value <= self.max_bound:
            if abs(measured_value - self.target_value) <= self.tolerance:
                return (EnvelopeBreachSeverity.OK, "within tolerance")
            else:
                return (EnvelopeBreachSeverity.WARN, f"outside tolerance [{self.target_value}±{self.tolerance}]")
        else:
            if measured_value < self.min_bound:
                return (EnvelopeBreachSeverity.INFO, f"below min {self.min_bound}")
            else:
                return (EnvelopeBreachSeverity.CRITICAL, f"exceeds max {self.max_bound}")
    
    def to_dict(self) -> dict:
        """Return deterministic dict for hashing and serialization."""
        return {
            "metric_name": self.metric_name,
            "unit": self.unit,
            "category": self.category.value,
            "min_bound": self.min_bound,
            "target_value": self.target_value,
            "max_bound": self.max_bound,
            "tolerance": self.tolerance,
            "breach_severity": self.breach_severity.value,
            "is_global_invariant": self.is_global_invariant,
            "is_configurable": self.is_configurable,
        }


# ============================================================================
# PERFORMANCE PROFILE — NAMED PRESET ENVELOPES
# ============================================================================

@dataclass(frozen=True)
class PerformanceProfile:
    """Named performance profile with preset envelope values.
    
    Maps to CEIT-2.8.10 certification levels.
    """
    name: PerformanceProfileType
    description: str
    version: str  # semver
    
    # Profile-level settings
    latency_multiplier: float = 1.0  # Scale latency envelopes
    throughput_multiplier: float = 1.0  # Scale throughput envelopes
    error_rate_multiplier: float = 1.0  # Scale error rate tolerances
    
    # Envelope overrides per subsystem
    routing_overrides: Dict[str, float] = field(default_factory=dict)
    schema_overrides: Dict[str, float] = field(default_factory=dict)
    certification_overrides: Dict[str, float] = field(default_factory=dict)
    provenance_overrides: Dict[str, float] = field(default_factory=dict)
    fastlane_overrides: Dict[str, float] = field(default_factory=dict)
    chaos_overrides: Dict[str, float] = field(default_factory=dict)
    performance_overrides: Dict[str, float] = field(default_factory=dict)
    
    def to_dict(self) -> dict:
        """Return deterministic dict."""
        return {
            "name": self.name.value,
            "description": self.description,
            "version": self.version,
            "latency_multiplier": self.latency_multiplier,
            "throughput_multiplier": self.throughput_multiplier,
            "error_rate_multiplier": self.error_rate_multiplier,
            "routing_overrides": self.routing_overrides,
            "schema_overrides": self.schema_overrides,
            "certification_overrides": self.certification_overrides,
            "provenance_overrides": self.provenance_overrides,
            "fastlane_overrides": self.fastlane_overrides,
            "chaos_overrides": self.chaos_overrides,
            "performance_overrides": self.performance_overrides,
        }


# ============================================================================
# SUBSYSTEM ENVELOPE — ENVELOPE FOR ONE SUBSYSTEM
# ============================================================================

@dataclass(frozen=True)
class SubsystemEnvelope:
    """Envelope for a single subsystem (routing, schema, certification, etc.)."""
    subsystem: SubsystemName
    profile: PerformanceProfileType
    
    # Envelope values keyed by metric_name
    metrics: Dict[str, EnvelopeValue] = field(default_factory=dict)
    
    # Metadata
    version: str = "1.0.0"  # semver
    created_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    
    def get_metric(self, metric_name: str) -> Optional[EnvelopeValue]:
        """Get envelope for specific metric."""
        return self.metrics.get(metric_name)
    
    def to_dict(self) -> dict:
        """Return deterministic dict."""
        return {
            "subsystem": self.subsystem.value,
            "profile": self.profile.value,
            "metrics": {k: v.to_dict() for k, v in sorted(self.metrics.items())},
            "version": self.version,
            "created_at": self.created_at,
        }
    
    def canonical_hash(self) -> str:
        """Compute deterministic SHA-256 hash."""
        payload = json.dumps(self.to_dict(), sort_keys=True, separators=(',', ':'))
        return hashlib.sha256(payload.encode()).hexdigest()


# ============================================================================
# STABILITY ENVELOPE — COMPLETE RUNTIME ENVELOPE
# ============================================================================

@dataclass(frozen=True)
class StabilityEnvelope:
    """Complete stability envelope for entire runtime.
    
    This is the authoritative registry object stored at:
        runtime.stability_envelope.v1
    
    Properties:
    - deterministic JSON (sort_keys=True)
    - signed (HMAC-SHA256)
    - versioned (semver)
    - provenance-attached
    - cluster-wide scope
    """
    envelope_id: str = field(default_factory=lambda: str(uuid4()))
    
    # Versioning & governance
    version: str = "1.0.0"  # semver
    profile: PerformanceProfileType = PerformanceProfileType.BASELINE
    
    # Per-subsystem envelopes
    subsystem_envelopes: Dict[str, SubsystemEnvelope] = field(default_factory=dict)
    
    # Governance & certification
    issuer: str = ""  # Governance issuer (e.g., "governance/admin")
    issued_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    expires_at: Optional[str] = None  # Expiration timestamp (optional)
    
    # Provenance & audit
    provenance_chain_id: str = ""  # Link to provenance chain
    previous_envelope_hash: str = ""  # Hash of previous version (for replay)
    
    # Signature (HMAC-SHA256)
    signature: str = ""  # Set by sign() method
    signature_timestamp: str = ""  # Timestamp of signature
    
    def get_subsystem_envelope(self, subsystem: SubsystemName) -> Optional[SubsystemEnvelope]:
        """Get envelope for specific subsystem."""
        return self.subsystem_envelopes.get(subsystem.value)
    
    def to_dict(self, include_signature: bool = False) -> dict:
        """Return deterministic dict for hashing/serialization."""
        data = {
            "envelope_id": self.envelope_id,
            "version": self.version,
            "profile": self.profile.value,
            "subsystem_envelopes": {
                k: v.to_dict() for k, v in sorted(self.subsystem_envelopes.items())
            },
            "issuer": self.issuer,
            "issued_at": self.issued_at,
            "expires_at": self.expires_at,
            "provenance_chain_id": self.provenance_chain_id,
            "previous_envelope_hash": self.previous_envelope_hash,
        }
        
        if include_signature:
            data["signature"] = self.signature
            data["signature_timestamp"] = self.signature_timestamp
        
        return data
    
    def canonical_hash(self) -> str:
        """Compute deterministic SHA-256 hash (excluding signature)."""
        payload = json.dumps(self.to_dict(include_signature=False), sort_keys=True, separators=(',', ':'))
        return hashlib.sha256(payload.encode()).hexdigest()
    
    def sign(self, signing_key: str) -> 'StabilityEnvelope':
        """Create signed copy of envelope.
        
        Args:
            signing_key: HMAC signing key (typically from governance)
        
        Returns:
            New envelope with signature set
        """
        canonical = self.canonical_hash()
        signature = hashlib.sha256(
            (canonical + signing_key).encode()
        ).hexdigest()
        
        # Create new instance with signature
        return StabilityEnvelope(
            envelope_id=self.envelope_id,
            version=self.version,
            profile=self.profile,
            subsystem_envelopes=self.subsystem_envelopes,
            issuer=self.issuer,
            issued_at=self.issued_at,
            expires_at=self.expires_at,
            provenance_chain_id=self.provenance_chain_id,
            previous_envelope_hash=self.previous_envelope_hash,
            signature=signature,
            signature_timestamp=datetime.now(timezone.utc).isoformat(),
        )
    
    def verify_signature(self, signing_key: str) -> bool:
        """Verify envelope signature.
        
        Args:
            signing_key: HMAC signing key
        
        Returns:
            True if signature is valid
        """
        if not self.signature:
            return False
        
        canonical = self.canonical_hash()
        expected_signature = hashlib.sha256(
            (canonical + signing_key).encode()
        ).hexdigest()
        
        return self.signature == expected_signature
    
    def is_expired(self) -> bool:
        """Check if envelope has expired."""
        if not self.expires_at:
            return False
        
        expires = datetime.fromisoformat(self.expires_at)
        now = datetime.now(timezone.utc)
        return now > expires


# ============================================================================
# ENVELOPE CONTEXT — EVALUATION CONTEXT WITH METRICS
# ============================================================================

@dataclass
class EnvelopeContext:
    """Context for evaluating metrics against envelope.
    
    Contains measured values and evaluation results.
    """
    subsystem: SubsystemName
    metrics: Dict[str, float]  # metric_name -> measured_value
    timestamp: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    
    # Evaluation results
    breaches: Dict[str, EnvelopeBreachSeverity] = field(default_factory=dict)
    explanations: Dict[str, str] = field(default_factory=dict)
    has_critical_breach: bool = False
    has_error_breach: bool = False
    
    def to_dict(self) -> dict:
        """Return dict for logging/telemetry."""
        return {
            "subsystem": self.subsystem.value,
            "timestamp": self.timestamp,
            "metrics": self.metrics,
            "breaches": {k: v.value for k, v in self.breaches.items()},
            "explanations": self.explanations,
            "has_critical_breach": self.has_critical_breach,
            "has_error_breach": self.has_error_breach,
        }


# ============================================================================
# DEFAULT ENVELOPES FOR ALL SUBSYSTEMS
# ============================================================================

def _resolve_created_at(created_at: Optional[str]) -> str:
    """Resolve the envelope mint timestamp.

    created_at participates in canonical identity (it is part of the
    canonical_hash payload), so deterministic construction requires an
    explicit timestamp. Defaults to wall-clock UTC when not injected.

    Batch K session log section 17.5, ruling K-STAB-1 option (b):
    injectability + test retrofit; canonical_hash semantics unchanged.
    """
    return (
        created_at
        if created_at is not None
        else datetime.now(timezone.utc).isoformat()
    )


def create_baseline_routing_envelope(created_at: Optional[str] = None) -> SubsystemEnvelope:
    """Create baseline performance envelope for routing subsystem."""
    return SubsystemEnvelope(
        subsystem=SubsystemName.ROUTING,
        profile=PerformanceProfileType.BASELINE,
        metrics={
            "routing_latency_p50": EnvelopeValue(
                metric_name="routing_latency_p50",
                unit="ms",
                category=MetricCategory.LATENCY,
                min_bound=5.0,
                target_value=20.0,
                max_bound=100.0,
                tolerance=10.0,
            ),
            "routing_latency_p99": EnvelopeValue(
                metric_name="routing_latency_p99",
                unit="ms",
                category=MetricCategory.LATENCY,
                min_bound=20.0,
                target_value=80.0,
                max_bound=500.0,
                tolerance=50.0,
            ),
            "routing_throughput": EnvelopeValue(
                metric_name="routing_throughput",
                unit="ops/sec",
                category=MetricCategory.THROUGHPUT,
                min_bound=100.0,
                target_value=1000.0,
                max_bound=10000.0,
                tolerance=200.0,
            ),
            "routing_failure_rate": EnvelopeValue(
                metric_name="routing_failure_rate",
                unit="%",
                category=MetricCategory.ERROR_RATE,
                min_bound=0.0,
                target_value=0.1,
                max_bound=1.0,
                tolerance=0.05,
            ),
        },
        version="1.0.0",
        created_at=_resolve_created_at(created_at),
    )


def create_baseline_schema_envelope(created_at: Optional[str] = None) -> SubsystemEnvelope:
    """Create baseline envelope for schema subsystem."""
    return SubsystemEnvelope(
        subsystem=SubsystemName.SCHEMA,
        profile=PerformanceProfileType.BASELINE,
        metrics={
            "schema_validation_latency": EnvelopeValue(
                metric_name="schema_validation_latency",
                unit="ms",
                category=MetricCategory.LATENCY,
                min_bound=1.0,
                target_value=10.0,
                max_bound=50.0,
                tolerance=5.0,
            ),
            "schema_validation_failure_rate": EnvelopeValue(
                metric_name="schema_validation_failure_rate",
                unit="%",
                category=MetricCategory.ERROR_RATE,
                min_bound=0.0,
                target_value=0.05,
                max_bound=0.5,
                tolerance=0.02,
                is_global_invariant=True,  # Schema correctness is non-negotiable
            ),
        },
        version="1.0.0",
        created_at=_resolve_created_at(created_at),
    )


def create_baseline_certification_envelope(created_at: Optional[str] = None) -> SubsystemEnvelope:
    """Create baseline envelope for certification subsystem."""
    return SubsystemEnvelope(
        subsystem=SubsystemName.CERTIFICATION,
        profile=PerformanceProfileType.BASELINE,
        metrics={
            "cert_validation_latency": EnvelopeValue(
                metric_name="cert_validation_latency",
                unit="ms",
                category=MetricCategory.LATENCY,
                min_bound=5.0,
                target_value=25.0,
                max_bound=100.0,
                tolerance=15.0,
            ),
            "cert_validation_failure_rate": EnvelopeValue(
                metric_name="cert_validation_failure_rate",
                unit="%",
                category=MetricCategory.ERROR_RATE,
                min_bound=0.0,
                target_value=0.1,
                max_bound=1.0,
                tolerance=0.05,
                is_global_invariant=True,  # Certification integrity is critical
            ),
            "cert_revocation_propagation_time": EnvelopeValue(
                metric_name="cert_revocation_propagation_time",
                unit="sec",
                category=MetricCategory.CONSISTENCY_RECOVERY,
                min_bound=1.0,
                target_value=3.0,
                max_bound=5.0,
                tolerance=1.0,
            ),
        },
        version="1.0.0",
        created_at=_resolve_created_at(created_at),
    )


def create_baseline_provenance_envelope(created_at: Optional[str] = None) -> SubsystemEnvelope:
    """Create baseline envelope for provenance subsystem."""
    return SubsystemEnvelope(
        subsystem=SubsystemName.PROVENANCE,
        profile=PerformanceProfileType.BASELINE,
        metrics={
            "provenance_replay_latency": EnvelopeValue(
                metric_name="provenance_replay_latency",
                unit="ms",
                category=MetricCategory.LATENCY,
                min_bound=10.0,
                target_value=50.0,
                max_bound=200.0,
                tolerance=30.0,
            ),
            "provenance_replay_failure_rate": EnvelopeValue(
                metric_name="provenance_replay_failure_rate",
                unit="%",
                category=MetricCategory.ERROR_RATE,
                min_bound=0.0,
                target_value=0.05,
                max_bound=0.5,
                tolerance=0.02,
                is_global_invariant=True,  # Provenance integrity is fundamental
            ),
        },
        version="1.0.0",
        created_at=_resolve_created_at(created_at),
    )


def create_baseline_fastlane_envelope(created_at: Optional[str] = None) -> SubsystemEnvelope:
    """Create baseline envelope for fastlane subsystem."""
    return SubsystemEnvelope(
        subsystem=SubsystemName.FASTLANE,
        profile=PerformanceProfileType.BASELINE,
        metrics={
            "fastlane_lookup_latency": EnvelopeValue(
                metric_name="fastlane_lookup_latency",
                unit="ms",
                category=MetricCategory.LATENCY,
                min_bound=0.1,
                target_value=1.0,
                max_bound=10.0,
                tolerance=2.0,
            ),
            "fastlane_hit_rate": EnvelopeValue(
                metric_name="fastlane_hit_rate",
                unit="%",
                category=MetricCategory.CACHE_BEHAVIOUR,
                min_bound=50.0,
                target_value=95.0,
                max_bound=100.0,
                tolerance=5.0,
            ),
            "fastlane_cache_coherence_drift": EnvelopeValue(
                metric_name="fastlane_cache_coherence_drift",
                unit="%",
                category=MetricCategory.CACHE_BEHAVIOUR,
                min_bound=0.0,
                target_value=0.0,
                max_bound=2.0,
                tolerance=0.5,
            ),
        },
        version="1.0.0",
        created_at=_resolve_created_at(created_at),
    )


def create_baseline_chaos_envelope(created_at: Optional[str] = None) -> SubsystemEnvelope:
    """Create baseline envelope for chaos subsystem."""
    return SubsystemEnvelope(
        subsystem=SubsystemName.CHAOS,
        profile=PerformanceProfileType.BASELINE,
        metrics={
            "chaos_recovery_time": EnvelopeValue(
                metric_name="chaos_recovery_time",
                unit="sec",
                category=MetricCategory.CONSISTENCY_RECOVERY,
                min_bound=1.0,
                target_value=5.0,
                max_bound=30.0,
                tolerance=5.0,
            ),
            "chaos_resilience_score": EnvelopeValue(
                metric_name="chaos_resilience_score",
                unit="%",
                category=MetricCategory.ERROR_RATE,
                min_bound=70.0,
                target_value=95.0,
                max_bound=100.0,
                tolerance=5.0,
            ),
        },
        version="1.0.0",
        created_at=_resolve_created_at(created_at),
    )


def create_baseline_performance_envelope(created_at: Optional[str] = None) -> SubsystemEnvelope:
    """Create baseline envelope for performance subsystem."""
    return SubsystemEnvelope(
        subsystem=SubsystemName.PERFORMANCE,
        profile=PerformanceProfileType.BASELINE,
        metrics={
            "distributed_latency_p99": EnvelopeValue(
                metric_name="distributed_latency_p99",
                unit="ms",
                category=MetricCategory.LATENCY,
                min_bound=50.0,
                target_value=150.0,
                max_bound=500.0,
                tolerance=100.0,
            ),
            "distributed_consistency_skew": EnvelopeValue(
                metric_name="distributed_consistency_skew",
                unit="ms",
                category=MetricCategory.CONSISTENCY_RECOVERY,
                min_bound=0.0,
                target_value=10.0,
                max_bound=100.0,
                tolerance=20.0,
            ),
        },
        version="1.0.0",
        created_at=_resolve_created_at(created_at),
    )


def create_baseline_distributed_consistency_envelope(created_at: Optional[str] = None) -> SubsystemEnvelope:
    """Create baseline envelope for distributed consistency."""
    return SubsystemEnvelope(
        subsystem=SubsystemName.DISTRIBUTED_CONSISTENCY,
        profile=PerformanceProfileType.BASELINE,
        metrics={
            "distributed_sync_latency": EnvelopeValue(
                metric_name="distributed_sync_latency",
                unit="ms",
                category=MetricCategory.LATENCY,
                min_bound=10.0,
                target_value=50.0,
                max_bound=200.0,
                tolerance=50.0,
            ),
            "distributed_consistency_error_rate": EnvelopeValue(
                metric_name="distributed_consistency_error_rate",
                unit="%",
                category=MetricCategory.ERROR_RATE,
                min_bound=0.0,
                target_value=0.05,
                max_bound=0.5,
                tolerance=0.1,
                is_global_invariant=True,
            ),
        },
        version="1.0.0",
        created_at=_resolve_created_at(created_at),
    )


def create_default_stability_envelope(
    profile: PerformanceProfileType = PerformanceProfileType.BASELINE,
) -> StabilityEnvelope:
    """Create default stability envelope with all subsystems.
    
    Args:
        profile: Performance profile to use
    
    Returns:
        Complete StabilityEnvelope
    """
    return StabilityEnvelope(
        version="1.0.0",
        profile=profile,
        subsystem_envelopes={
            "routing": create_baseline_routing_envelope(),
            "schema": create_baseline_schema_envelope(),
            "certification": create_baseline_certification_envelope(),
            "provenance": create_baseline_provenance_envelope(),
            "fastlane": create_baseline_fastlane_envelope(),
            "chaos": create_baseline_chaos_envelope(),
            "performance": create_baseline_performance_envelope(),
            "distributed_consistency": create_baseline_distributed_consistency_envelope(),
        },
        issuer="bootstrap/default",
        provenance_chain_id="",
        previous_envelope_hash="",
    )
