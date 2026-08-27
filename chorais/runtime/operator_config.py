"""
Operator Configuration for Phase 7 — Distributed Substrate Hardening.

Provides operator-configurable parameters for determinism, governance, registry,
provenance, replay, and envelope sealing. Configuration can be loaded from dict/env.

All thresholds are fail-closed: defaults to strict validation.
"""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from typing import Any, Literal


@dataclass(frozen=True, slots=True)
class DeterminismOperatorConfig:
    """Determinism threshold and drift sensitivity configuration."""

    confidence_threshold: float = 0.95
    """Minimum confidence score (0.0-1.0) for determinism gates to pass. Default: 0.95 (fail-closed)."""

    drift_sensitivity: Literal["strict", "moderate", "relaxed"] = "strict"
    """Drift detection sensitivity: strict (any change fails), moderate (< 5% fails), relaxed (< 10% fails)."""

    drift_tolerance_percent: float = 0.0
    """Max allowed drift percentage for moderate/relaxed modes. Default: 0.0 (strict)."""

    enable_drift_detection: bool = True
    """Enable/disable distributed drift detection across partitions."""

    replay_confidence_threshold: float = 0.95
    """Minimum confidence for replay equivalence to pass."""

    determinism_timeout_seconds: float = 30.0
    """Max time for determinism gate evaluation before fail-closed."""

    def validate(self) -> tuple[bool, list[str]]:
        """Validate configuration parameters. Returns (is_valid, error_list)."""
        errors: list[str] = []

        if not 0.0 <= self.confidence_threshold <= 1.0:
            errors.append(f"confidence_threshold must be 0.0-1.0, got {self.confidence_threshold}")

        if not 0.0 <= self.replay_confidence_threshold <= 1.0:
            errors.append(f"replay_confidence_threshold must be 0.0-1.0, got {self.replay_confidence_threshold}")

        if not 0.0 <= self.drift_tolerance_percent <= 100.0:
            errors.append(f"drift_tolerance_percent must be 0.0-100.0, got {self.drift_tolerance_percent}")

        if self.determinism_timeout_seconds <= 0:
            errors.append(f"determinism_timeout_seconds must be > 0, got {self.determinism_timeout_seconds}")

        if self.drift_sensitivity not in ("strict", "moderate", "relaxed"):
            errors.append(f"drift_sensitivity must be strict|moderate|relaxed, got {self.drift_sensitivity}")

        return len(errors) == 0, errors


@dataclass(frozen=True, slots=True)
class GovernanceOperatorConfig:
    """Governance decision and chain validation configuration."""

    governance_posture: Literal["strict", "permissive", "audit-only"] = "strict"
    """Governance enforcement: strict (reject unauthorized), permissive (allow with log), audit-only (log only)."""

    require_governance_consistency: bool = True
    """Require all partitions to have identical governance decision chains."""

    governance_chain_hash_validation: bool = True
    """Enable governance chain hash validation for tamper-proofing."""

    decision_ordering_strict: bool = True
    """Enforce strict chronological ordering of governance decisions."""

    allow_governance_drift: bool = False
    """Allow minor governance drift across partitions (false = fail-closed)."""

    governance_audit_retention: int = 1000
    """Max governance decisions to retain in audit trail."""

    def validate(self) -> tuple[bool, list[str]]:
        """Validate configuration parameters."""
        errors: list[str] = []

        if self.governance_posture not in ("strict", "permissive", "audit-only"):
            errors.append(f"governance_posture must be strict|permissive|audit-only, got {self.governance_posture}")

        if self.governance_audit_retention <= 0:
            errors.append(f"governance_audit_retention must be > 0, got {self.governance_audit_retention}")

        return len(errors) == 0, errors


@dataclass(frozen=True, slots=True)
class RegistryOperatorConfig:
    """Registry consistency and conflict resolution configuration."""

    conflict_strategy: Literal["first-write-wins", "last-write-wins", "consensus-required", "abort"] = "consensus-required"
    """Registry conflict resolution: first-write-wins, last-write-wins, consensus-required, abort."""

    consistency_level: Literal["strong", "eventual", "weak"] = "strong"
    """Registry consistency level: strong (synchronous), eventual (async), weak (ignore conflicts)."""

    require_registry_consensus: bool = True
    """Require unanimous registry state agreement across partitions."""

    registry_divergence_timeout_seconds: float = 5.0
    """Max time to wait for registry consensus before applying conflict_strategy."""

    cache_ttl_seconds: float = 60.0
    """Registry cache TTL for discovery results."""

    enable_registry_divergence_detection: bool = True
    """Enable detection and reporting of registry divergence."""

    def validate(self) -> tuple[bool, list[str]]:
        """Validate configuration parameters."""
        errors: list[str] = []

        if self.conflict_strategy not in ("first-write-wins", "last-write-wins", "consensus-required", "abort"):
            errors.append(f"conflict_strategy invalid: {self.conflict_strategy}")

        if self.consistency_level not in ("strong", "eventual", "weak"):
            errors.append(f"consistency_level must be strong|eventual|weak, got {self.consistency_level}")

        if self.registry_divergence_timeout_seconds <= 0:
            errors.append(f"registry_divergence_timeout_seconds must be > 0, got {self.registry_divergence_timeout_seconds}")

        if self.cache_ttl_seconds < 0:
            errors.append(f"cache_ttl_seconds must be >= 0, got {self.cache_ttl_seconds}")

        return len(errors) == 0, errors


@dataclass(frozen=True, slots=True)
class ProvenanceOperatorConfig:
    """Provenance lineage and bundle configuration."""

    provenance_strictness: Literal["strict", "moderate", "relaxed"] = "strict"
    """Provenance validation: strict (all chains match), moderate (tolerate minor drift), relaxed (accept major drift)."""

    require_lineage_consistency: bool = True
    """Require all partitions to have identical provenance lineage."""

    bundle_hash_validation: bool = True
    """Enable provenance bundle hash validation for integrity checking."""

    capture_restart_events: bool = True
    """Capture restart/recovery events in provenance chain."""

    capture_lowering_events: bool = True
    """Capture lowering/delegation events in provenance chain."""

    lineage_chain_max_depth: int = 10000
    """Maximum depth of lineage chains before truncation."""

    enable_lineage_compression: bool = False
    """Enable provenance lineage compression for large chains."""

    def validate(self) -> tuple[bool, list[str]]:
        """Validate configuration parameters."""
        errors: list[str] = []

        if self.provenance_strictness not in ("strict", "moderate", "relaxed"):
            errors.append(f"provenance_strictness must be strict|moderate|relaxed, got {self.provenance_strictness}")

        if self.lineage_chain_max_depth <= 0:
            errors.append(f"lineage_chain_max_depth must be > 0, got {self.lineage_chain_max_depth}")

        return len(errors) == 0, errors


@dataclass(frozen=True, slots=True)
class EnvelopeOperatorConfig:
    """Envelope sealing and format configuration."""

    envelope_sealing_strictness: Literal["strict", "moderate", "relaxed"] = "strict"
    """Envelope sealing validation: strict (verify all signatures), moderate (sample verify), relaxed (skip verify)."""

    require_governance_metadata: bool = True
    """Require governance metadata in sealed envelopes."""

    require_provenance_metadata: bool = True
    """Require provenance metadata in sealed envelopes."""

    envelope_signature_algorithm: Literal["sha256", "sha512", "blake3"] = "sha256"
    """Hash algorithm for envelope signatures."""

    enable_envelope_compression: bool = False
    """Enable envelope compression for storage/transport."""

    max_envelope_size_bytes: int = 100 * 1024 * 1024
    """Maximum size of serialized envelope (100MB default)."""

    def validate(self) -> tuple[bool, list[str]]:
        """Validate configuration parameters."""
        errors: list[str] = []

        if self.envelope_sealing_strictness not in ("strict", "moderate", "relaxed"):
            errors.append(f"envelope_sealing_strictness must be strict|moderate|relaxed, got {self.envelope_sealing_strictness}")

        if self.envelope_signature_algorithm not in ("sha256", "sha512", "blake3"):
            errors.append(f"envelope_signature_algorithm must be sha256|sha512|blake3, got {self.envelope_signature_algorithm}")

        if self.max_envelope_size_bytes <= 0:
            errors.append(f"max_envelope_size_bytes must be > 0, got {self.max_envelope_size_bytes}")

        return len(errors) == 0, errors


@dataclass(frozen=True, slots=True)
class DistributedExecutionOperatorConfig:
    """Distributed execution mode and partition configuration."""

    execution_mode: Literal["single-node", "distributed", "hybrid"] = "distributed"
    """Execution mode: single-node (no distribution), distributed (full), hybrid (adaptive)."""

    partition_count: int = 4
    """Number of execution partitions for distributed mode."""

    partition_rebalance_enabled: bool = False
    """Enable partition rebalancing during execution (experimental)."""

    node_dropout_simulation: bool = False
    """Simulate node dropouts for chaos testing (production: disable)."""

    node_dropout_probability: float = 0.0
    """Probability (0.0-1.0) that a node drops during execution."""

    registry_divergence_simulation: bool = False
    """Simulate registry divergence for chaos testing (production: disable)."""

    determinism_drift_simulation: bool = False
    """Simulate determinism drift for chaos testing (production: disable)."""

    def validate(self) -> tuple[bool, list[str]]:
        """Validate configuration parameters."""
        errors: list[str] = []

        if self.execution_mode not in ("single-node", "distributed", "hybrid"):
            errors.append(f"execution_mode must be single-node|distributed|hybrid, got {self.execution_mode}")

        if self.partition_count < 1 or self.partition_count > 1024:
            errors.append(f"partition_count must be 1-1024, got {self.partition_count}")

        if not 0.0 <= self.node_dropout_probability <= 1.0:
            errors.append(f"node_dropout_probability must be 0.0-1.0, got {self.node_dropout_probability}")

        return len(errors) == 0, errors


@dataclass(frozen=True, slots=True)
class OperatorConfig:
    """
    Master operator configuration for Phase 7 — all runtime controls.

    All configs are frozen and immutable. Load via from_dict() or from_env().
    All validation is fail-closed: defaults to strict enforcement.
    """

    determinism: DeterminismOperatorConfig = field(default_factory=DeterminismOperatorConfig)
    governance: GovernanceOperatorConfig = field(default_factory=GovernanceOperatorConfig)
    registry: RegistryOperatorConfig = field(default_factory=RegistryOperatorConfig)
    provenance: ProvenanceOperatorConfig = field(default_factory=ProvenanceOperatorConfig)
    envelope: EnvelopeOperatorConfig = field(default_factory=EnvelopeOperatorConfig)
    distributed_execution: DistributedExecutionOperatorConfig = field(default_factory=DistributedExecutionOperatorConfig)

    def validate(self) -> tuple[bool, list[str]]:
        """Validate all sub-configs. Returns (is_valid, error_list)."""
        all_errors: list[str] = []

        for config_obj in [
            self.determinism,
            self.governance,
            self.registry,
            self.provenance,
            self.envelope,
            self.distributed_execution,
        ]:
            is_valid, errors = config_obj.validate()
            if not is_valid:
                all_errors.extend(errors)

        return len(all_errors) == 0, all_errors

    @classmethod
    def from_dict(cls, config_dict: dict[str, Any]) -> OperatorConfig:
        """Load configuration from dictionary."""
        determinism_dict = config_dict.get("determinism", {})
        governance_dict = config_dict.get("governance", {})
        registry_dict = config_dict.get("registry", {})
        provenance_dict = config_dict.get("provenance", {})
        envelope_dict = config_dict.get("envelope", {})
        distributed_execution_dict = config_dict.get("distributed_execution", {})

        return cls(
            determinism=DeterminismOperatorConfig(**determinism_dict),
            governance=GovernanceOperatorConfig(**governance_dict),
            registry=RegistryOperatorConfig(**registry_dict),
            provenance=ProvenanceOperatorConfig(**provenance_dict),
            envelope=EnvelopeOperatorConfig(**envelope_dict),
            distributed_execution=DistributedExecutionOperatorConfig(**distributed_execution_dict),
        )

    @classmethod
    def from_env(cls, prefix: str = "CHORAIS_OPERATOR_") -> OperatorConfig:
        """Load configuration from environment variables. Prefix example: CHORAIS_OPERATOR_DETERMINISM_CONFIDENCE_THRESHOLD=0.95"""
        determinism_dict: dict[str, Any] = {}
        governance_dict: dict[str, Any] = {}
        registry_dict: dict[str, Any] = {}
        provenance_dict: dict[str, Any] = {}
        envelope_dict: dict[str, Any] = {}
        distributed_execution_dict: dict[str, Any] = {}

        for env_key, env_val in os.environ.items():
            if not env_key.startswith(prefix):
                continue

            suffix = env_key[len(prefix) :].lower()

            if suffix.startswith("determinism_"):
                param = suffix.replace("determinism_", "", 1)
                determinism_dict[param] = cls._parse_env_value(env_val, param)
            elif suffix.startswith("governance_"):
                param = suffix.replace("governance_", "", 1)
                governance_dict[param] = cls._parse_env_value(env_val, param)
            elif suffix.startswith("registry_"):
                param = suffix.replace("registry_", "", 1)
                registry_dict[param] = cls._parse_env_value(env_val, param)
            elif suffix.startswith("provenance_"):
                param = suffix.replace("provenance_", "", 1)
                provenance_dict[param] = cls._parse_env_value(env_val, param)
            elif suffix.startswith("envelope_"):
                param = suffix.replace("envelope_", "", 1)
                envelope_dict[param] = cls._parse_env_value(env_val, param)
            elif suffix.startswith("distributed_execution_"):
                param = suffix.replace("distributed_execution_", "", 1)
                distributed_execution_dict[param] = cls._parse_env_value(env_val, param)

        return cls.from_dict(
            {
                "determinism": determinism_dict,
                "governance": governance_dict,
                "registry": registry_dict,
                "provenance": provenance_dict,
                "envelope": envelope_dict,
                "distributed_execution": distributed_execution_dict,
            }
        )

    @classmethod
    def _parse_env_value(cls, value: str, param: str) -> Any:
        """Parse environment variable value based on parameter name."""
        if param.endswith("_threshold") or param.endswith("_tolerance_percent"):
            return float(value)
        elif param.endswith("_timeout_seconds") or param.endswith("_ttl_seconds") or param.endswith("_probability"):
            return float(value)
        elif param.endswith("_enabled") or param.endswith("_enable") or param.startswith("require_") or param.startswith("enable_"):
            return value.lower() in ("true", "1", "yes")
        elif param.endswith("_count") or param.endswith("_max_depth") or param.endswith("_max_size_bytes") or param.endswith("_retention"):
            return int(value)
        else:
            return value

    @staticmethod
    def default() -> OperatorConfig:
        """Return default configuration (all fail-closed strict values)."""
        return OperatorConfig()

    @staticmethod
    def permissive() -> OperatorConfig:
        """Return permissive configuration (relaxed thresholds for testing)."""
        return OperatorConfig(
            determinism=DeterminismOperatorConfig(
                confidence_threshold=0.80,
                drift_sensitivity="moderate",
                drift_tolerance_percent=5.0,
            ),
            governance=GovernanceOperatorConfig(governance_posture="permissive"),
            registry=RegistryOperatorConfig(consistency_level="eventual"),
            provenance=ProvenanceOperatorConfig(provenance_strictness="moderate"),
            envelope=EnvelopeOperatorConfig(envelope_sealing_strictness="moderate"),
        )

    @staticmethod
    def stress_test() -> OperatorConfig:
        """Return configuration for stress testing with chaos injection."""
        return OperatorConfig(
            distributed_execution=DistributedExecutionOperatorConfig(
                partition_count=32,
                node_dropout_simulation=True,
                node_dropout_probability=0.1,
                registry_divergence_simulation=True,
                determinism_drift_simulation=True,
            ),
        )
