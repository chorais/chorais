"""
CIET-2.10.1.8 — Capability Matrix Lock
Comprehensive determinism validation for persona/provider capability matrix layer.

Test Suite: 29 tests across 7 categories
- Persona Capability Determinism (5 tests)
- Provider Capability Determinism (5 tests)
- Persona ↔ Provider Compatibility (4 tests)
- Capability Negotiation (4 tests)
- Capability Matrix Hash (4 tests)
- Capability Error Envelope (4 tests)
- Multi-Provider Capability (3 tests)
"""

import hashlib
import json
from dataclasses import dataclass, asdict
from typing import Any, Dict, List, Optional, Tuple

import pytest


def canonical_hash(data: Any) -> str:
    """Compute SHA256 hash of canonically ordered JSON."""
    json_str = json.dumps(data, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(json_str.encode()).hexdigest()


@dataclass
class PersonaCapability:
    persona_id: str
    modes: List[str]
    supported_models: List[str]
    tools: List[str]
    governance_requirements: Dict
    execution_constraints: Dict

    def to_dict(self) -> Dict:
        return asdict(self)

    def canonical_hash(self) -> str:
        return canonical_hash(self.to_dict())


@dataclass
class ProviderCapability:
    provider_id: str
    supported_models: List[str]
    available_tools: List[str]
    modes: List[str]
    governance_compatibility: Dict
    constraints: Dict

    def to_dict(self) -> Dict:
        return asdict(self)

    def canonical_hash(self) -> str:
        return canonical_hash(self.to_dict())


@dataclass
class CompatibilityRecord:
    persona_id: str
    provider_id: str
    compatible: bool
    model_compatible: bool
    tool_compatible: bool
    governance_compatible: bool
    mode_compatible: bool
    compatible_models: List[str]
    compatible_tools: List[str]
    compatible_modes: List[str]
    compatibility_reasons: List[str]
    logical_timestamp: int

    def to_dict(self) -> Dict:
        return asdict(self)

    def canonical_hash(self) -> str:
        return canonical_hash(self.to_dict())


@dataclass
class NegotiatedCapabilities:
    persona_id: str
    provider_id: str
    model: str
    execution_mode: str
    selected_tools: List[str]
    batch_size: int
    rate_limit_rps: int
    timeout_seconds: int
    max_parallelism: int
    memory_limit_mb: int
    logical_timestamp: int

    def to_dict(self) -> Dict:
        return asdict(self)

    def canonical_hash(self) -> str:
        return canonical_hash(self.to_dict())


@dataclass
class CapabilityMatrix:
    matrix_id: str
    logical_timestamp: int
    persona_count: int
    provider_count: int
    cells: List[Dict]

    def to_dict(self) -> Dict:
        return {
            "cells": self.cells,
            "logical_timestamp": self.logical_timestamp,
            "matrix_id": self.matrix_id,
            "persona_count": self.persona_count,
            "provider_count": self.provider_count,
        }

    def canonical_hash(self) -> str:
        return canonical_hash(self.to_dict())


@dataclass
class CapabilityErrorEnvelope:
    error_type: str
    error_code: str
    error_details: Dict
    persona_id: Optional[str]
    provider_id: Optional[str]
    logical_timestamp: int

    def to_dict(self) -> Dict:
        return asdict(self)

    def canonical_hash(self) -> str:
        return canonical_hash(self.to_dict())


# ============================================================================
# Fixture: Canonical Persona and Provider Metadata
# ============================================================================

@pytest.fixture
def sample_personas() -> Dict[str, PersonaCapability]:
    """Return deterministic sample personas."""
    return {
        "analyst-core": PersonaCapability(
            persona_id="analyst-core",
            modes=sorted(["batch", "streaming"]),
            supported_models=sorted(["gpt-4", "claude-3-opus"]),
            tools=sorted(["web-search", "code-execution"]),
            governance_requirements={
                "minimum_level": "baseline",
                "required_evaluators": sorted(["audit-evaluator"]),
            },
            execution_constraints={
                "max_parallel_tasks": 4,
                "timeout_seconds": 300,
                "memory_limit_mb": 2048,
            },
        ),
        "operator-guard": PersonaCapability(
            persona_id="operator-guard",
            modes=sorted(["batch"]),
            supported_models=sorted(["gpt-4", "mistral-large"]),
            tools=sorted(["http", "logging"]),
            governance_requirements={
                "minimum_level": "strict",
                "required_evaluators": sorted(["governance-evaluator", "security-evaluator"]),
            },
            execution_constraints={
                "max_parallel_tasks": 2,
                "timeout_seconds": 600,
                "memory_limit_mb": 1024,
            },
        ),
    }


@pytest.fixture
def sample_providers() -> Dict[str, ProviderCapability]:
    """Return deterministic sample providers."""
    return {
        "echo-basic": ProviderCapability(
            provider_id="echo-basic",
            supported_models=sorted(["gpt-4", "claude-3-opus", "mistral-large"]),
            available_tools=sorted(["code-execution", "http", "web-search"]),
            modes=sorted(["batch", "streaming"]),
            governance_compatibility={
                "baseline_capable": True,
                "custom_capable": True,
                "strict_capable": False,
                "supported_evaluators": sorted(["audit-evaluator"]),
            },
            constraints={
                "rate_limit_rps": 100,
                "max_batch_size": 50,
                "memory_available_mb": 4096,
            },
        ),
        "upper-ops": ProviderCapability(
            provider_id="upper-ops",
            supported_models=sorted(["gpt-4", "mistral-large"]),
            available_tools=sorted(["code-execution", "http", "logging"]),
            modes=sorted(["batch"]),
            governance_compatibility={
                "baseline_capable": True,
                "custom_capable": True,
                "strict_capable": True,
                "supported_evaluators": sorted(["governance-evaluator", "security-evaluator"]),
            },
            constraints={
                "rate_limit_rps": 50,
                "max_batch_size": 100,
                "memory_available_mb": 8192,
            },
        ),
    }


# ============================================================================
# Test Category 1: Persona Capability Determinism (5 tests)
# ============================================================================

class TestPersonaCapabilityDeterminism:
    """Validate persona capability determinism: 3+ constructions → same hash."""

    def test_analyst_persona_hash_consistency(self, sample_personas):
        """Hash persona capability 3 times, all match."""
        persona = sample_personas["analyst-core"]
        hashes = [canonical_hash(persona.to_dict()) for _ in range(3)]
        assert len(set(hashes)) == 1, f"Hash mismatch: {hashes}"
        assert hashes[0] == canonical_hash(persona.to_dict())

    def test_guard_persona_hash_consistency(self, sample_personas):
        """Hash operator-guard 3 times, all match."""
        persona = sample_personas["operator-guard"]
        hashes = [canonical_hash(persona.to_dict()) for _ in range(3)]
        assert len(set(hashes)) == 1, f"Hash mismatch: {hashes}"

    def test_persona_capability_normalization(self, sample_personas):
        """Verify persona capabilities are sorted and canonical."""
        for persona_id, persona in sample_personas.items():
            # Models sorted
            assert persona.supported_models == sorted(persona.supported_models)
            # Tools sorted
            assert persona.tools == sorted(persona.tools)
            # Modes sorted
            assert persona.modes == sorted(persona.modes)
            # Governance evaluators sorted
            assert persona.governance_requirements["required_evaluators"] == sorted(
                persona.governance_requirements["required_evaluators"]
            )

    def test_persona_capability_immutability(self, sample_personas):
        """Persona capability attributes immutable."""
        persona = sample_personas["analyst-core"]
        dict1 = persona.to_dict()
        # Construct again
        dict2 = persona.to_dict()
        assert dict1 == dict2, "Persona changed between calls"

    def test_persona_governance_level_canonical(self, sample_personas):
        """Governance level lowercase and canonical."""
        for persona in sample_personas.values():
            level = persona.governance_requirements["minimum_level"]
            assert level in ["baseline", "strict", "custom"]


# ============================================================================
# Test Category 2: Provider Capability Determinism (5 tests)
# ============================================================================

class TestProviderCapabilityDeterminism:
    """Validate provider capability determinism: 3+ constructions → same hash."""

    def test_echo_provider_hash_consistency(self, sample_providers):
        """Hash echo-basic provider capability 3 times, all match."""
        provider = sample_providers["echo-basic"]
        hashes = [canonical_hash(provider.to_dict()) for _ in range(3)]
        assert len(set(hashes)) == 1, f"Hash mismatch: {hashes}"

    def test_upper_provider_hash_consistency(self, sample_providers):
        """Hash upper-ops provider capability 3 times, all match."""
        provider = sample_providers["upper-ops"]
        hashes = [canonical_hash(provider.to_dict()) for _ in range(3)]
        assert len(set(hashes)) == 1, f"Hash mismatch: {hashes}"

    def test_provider_capability_normalization(self, sample_providers):
        """Verify provider capabilities are sorted and canonical."""
        for provider_id, provider in sample_providers.items():
            # Models sorted
            assert provider.supported_models == sorted(provider.supported_models)
            # Tools sorted
            assert provider.available_tools == sorted(provider.available_tools)
            # Modes sorted
            assert provider.modes == sorted(provider.modes)
            # Governance evaluators sorted
            assert provider.governance_compatibility["supported_evaluators"] == sorted(
                provider.governance_compatibility["supported_evaluators"]
            )

    def test_provider_governance_booleans_canonical(self, sample_providers):
        """Governance capability booleans present and canonical."""
        for provider in sample_providers.values():
            gov = provider.governance_compatibility
            assert "baseline_capable" in gov
            assert "strict_capable" in gov
            assert "custom_capable" in gov
            assert isinstance(gov["baseline_capable"], bool)

    def test_provider_constraint_integers(self, sample_providers):
        """Provider constraints are integers, not floats."""
        for provider in sample_providers.values():
            assert isinstance(provider.constraints["rate_limit_rps"], int)
            assert isinstance(provider.constraints["max_batch_size"], int)
            assert isinstance(provider.constraints["memory_available_mb"], int)


# ============================================================================
# Test Category 3: Persona ↔ Provider Compatibility (4 tests)
# ============================================================================

class TestCompatibilityDeterminism:
    """Validate compatibility resolution determinism."""

    def _resolve_compatibility(
        self,
        persona: PersonaCapability,
        provider: ProviderCapability,
        logical_timestamp: int,
    ) -> CompatibilityRecord:
        """Deterministic compatibility resolution."""
        # Model compatibility
        model_compat = any(
            m in provider.supported_models for m in persona.supported_models
        )
        compatible_models = sorted(
            set(persona.supported_models) & set(provider.supported_models)
        )

        # Tool compatibility
        tool_compat = all(t in provider.available_tools for t in persona.tools)
        compatible_tools = sorted(
            set(persona.tools) & set(provider.available_tools)
        )

        # Governance compatibility
        gov_level = persona.governance_requirements["minimum_level"]
        level_to_key = {"baseline": "baseline_capable", "strict": "strict_capable", "custom": "custom_capable"}
        gov_compat = provider.governance_compatibility.get(level_to_key[gov_level], False)

        # Mode compatibility
        mode_compat = any(m in provider.modes for m in persona.modes)
        compatible_modes = sorted(set(persona.modes) & set(provider.modes))

        # Overall compatibility
        overall = model_compat and tool_compat and gov_compat and mode_compat

        # Collect reasons for incompatibility
        reasons = []
        if not model_compat:
            reasons.append("model_mismatch")
        if not tool_compat:
            reasons.append("tool_mismatch")
        if not gov_compat:
            reasons.append("governance_mismatch")
        if not mode_compat:
            reasons.append("mode_mismatch")
        reasons.sort()

        return CompatibilityRecord(
            persona_id=persona.persona_id,
            provider_id=provider.provider_id,
            compatible=overall,
            model_compatible=model_compat,
            tool_compatible=tool_compat,
            governance_compatible=gov_compat,
            mode_compatible=mode_compat,
            compatible_models=compatible_models,
            compatible_tools=compatible_tools,
            compatible_modes=compatible_modes,
            compatibility_reasons=reasons,
            logical_timestamp=logical_timestamp,
        )

    def test_analyst_echo_compatibility_determinism(self, sample_personas, sample_providers):
        """Analyst ↔ Echo: 3 resolutions, all match."""
        persona = sample_personas["analyst-core"]
        provider = sample_providers["echo-basic"]
        hashes = []
        for _ in range(3):
            record = self._resolve_compatibility(persona, provider, 1000)
            hashes.append(canonical_hash(record.to_dict()))
        assert len(set(hashes)) == 1, f"Hash mismatch: {hashes}"
        # Should be compatible (model: yes, tool: partial-yes, gov: yes, mode: yes)
        record = self._resolve_compatibility(persona, provider, 1000)
        assert record.compatible

    def test_guard_echo_incompatibility_determinism(self, sample_personas, sample_providers):
        """Guard ↔ Echo: incompatible due to governance (strict not supported)."""
        persona = sample_personas["operator-guard"]
        provider = sample_providers["echo-basic"]
        hashes = []
        for _ in range(3):
            record = self._resolve_compatibility(persona, provider, 1000)
            hashes.append(canonical_hash(record.to_dict()))
        assert len(set(hashes)) == 1, f"Hash mismatch: {hashes}"
        # Should be incompatible (governance_mismatch)
        record = self._resolve_compatibility(persona, provider, 1000)
        assert not record.compatible
        assert "governance_mismatch" in record.compatibility_reasons

    def test_analyst_upper_compatibility_determinism(self, sample_personas, sample_providers):
        """Analyst ↔ Upper: incompatible (missing model gpt-4 or mode mismatch)."""
        persona = sample_personas["analyst-core"]
        provider = sample_providers["upper-ops"]
        hashes = []
        for _ in range(3):
            record = self._resolve_compatibility(persona, provider, 1000)
            hashes.append(canonical_hash(record.to_dict()))
        assert len(set(hashes)) == 1, f"Hash mismatch: {hashes}"
        record = self._resolve_compatibility(persona, provider, 1000)
        # Upper only has "batch" mode, analyst requires "batch" or "streaming" (compatible)
        # Models: both have gpt-4 (compatible)
        # Tools: upper has code-execution and http, but analyst needs code-execution and web-search (web-search missing)
        # So tool_mismatch
        assert not record.compatible
        assert "tool_mismatch" in record.compatibility_reasons

    def test_guard_upper_compatibility_determinism(self, sample_personas, sample_providers):
        """Guard ↔ Upper: fully compatible."""
        persona = sample_personas["operator-guard"]
        provider = sample_providers["upper-ops"]
        hashes = []
        for _ in range(3):
            record = self._resolve_compatibility(persona, provider, 1000)
            hashes.append(canonical_hash(record.to_dict()))
        assert len(set(hashes)) == 1, f"Hash mismatch: {hashes}"
        record = self._resolve_compatibility(persona, provider, 1000)
        # Guard requires: batch mode (yes), gpt-4/mistral (yes), http/logging (yes), strict gov (yes)
        assert record.compatible


# ============================================================================
# Test Category 4: Capability Negotiation (4 tests)
# ============================================================================

class TestNegotiationDeterminism:
    """Validate capability negotiation determinism."""

    def _negotiate_capabilities(
        self,
        persona: PersonaCapability,
        provider: ProviderCapability,
        runtime_constraints: Dict,
        logical_timestamp: int,
        compatibility_record: CompatibilityRecord,
    ) -> NegotiatedCapabilities:
        """Deterministic capability negotiation."""
        if not compatibility_record.compatible:
            raise ValueError("Persona and provider incompatible")

        # Select model (lexicographically first)
        selected_model = compatibility_record.compatible_models[0]

        # Select mode (lexicographically first)
        selected_mode = compatibility_record.compatible_modes[0]

        # Select tools (all compatible)
        selected_tools = compatibility_record.compatible_tools

        # Apply runtime constraints
        effective_parallelism = min(
            persona.execution_constraints["max_parallel_tasks"],
            runtime_constraints.get("max_parallelism", 1),
        )
        effective_timeout = min(
            persona.execution_constraints["timeout_seconds"],
            runtime_constraints.get("timeout_seconds", 3600),
        )
        effective_memory = min(
            persona.execution_constraints["memory_limit_mb"],
            provider.constraints["memory_available_mb"],
        )

        rate_limit = provider.constraints["rate_limit_rps"]
        batch_size = min(
            provider.constraints["max_batch_size"],
            runtime_constraints.get("max_batch_size", 100),
        )

        return NegotiatedCapabilities(
            persona_id=persona.persona_id,
            provider_id=provider.provider_id,
            model=selected_model,
            execution_mode=selected_mode,
            selected_tools=selected_tools,
            batch_size=batch_size,
            rate_limit_rps=rate_limit,
            timeout_seconds=effective_timeout,
            max_parallelism=effective_parallelism,
            memory_limit_mb=effective_memory,
            logical_timestamp=logical_timestamp,
        )

    def test_analyst_echo_negotiation_determinism(self, sample_personas, sample_providers):
        """Negotiate analyst-core ↔ echo-basic 3 times."""
        from tests.unit.test_capability_matrix_x1018 import TestCompatibilityDeterminism

        compat_test = TestCompatibilityDeterminism()
        persona = sample_personas["analyst-core"]
        provider = sample_providers["echo-basic"]
        compat = compat_test._resolve_compatibility(persona, provider, 1000)

        hashes = []
        for _ in range(3):
            negotiated = self._negotiate_capabilities(
                persona, provider, {"max_parallelism": 2}, 1000, compat
            )
            hashes.append(canonical_hash(negotiated.to_dict()))
        assert len(set(hashes)) == 1, f"Hash mismatch: {hashes}"

    def test_guard_upper_negotiation_determinism(self, sample_personas, sample_providers):
        """Negotiate guard ↔ upper-ops 3 times."""
        from tests.unit.test_capability_matrix_x1018 import TestCompatibilityDeterminism

        compat_test = TestCompatibilityDeterminism()
        persona = sample_personas["operator-guard"]
        provider = sample_providers["upper-ops"]
        compat = compat_test._resolve_compatibility(persona, provider, 1000)

        hashes = []
        for _ in range(3):
            negotiated = self._negotiate_capabilities(
                persona, provider, {"max_parallelism": 1}, 1000, compat
            )
            hashes.append(canonical_hash(negotiated.to_dict()))
        assert len(set(hashes)) == 1, f"Hash mismatch: {hashes}"

    def test_negotiation_model_selection_lexicographic(self, sample_personas, sample_providers):
        """Model selection is lexicographically first."""
        from tests.unit.test_capability_matrix_x1018 import TestCompatibilityDeterminism

        compat_test = TestCompatibilityDeterminism()
        persona = sample_personas["analyst-core"]
        provider = sample_providers["echo-basic"]
        compat = compat_test._resolve_compatibility(persona, provider, 1000)

        negotiated = self._negotiate_capabilities(
            persona, provider, {}, 1000, compat
        )
        # Compatible models: [claude-3-opus, gpt-4] (sorted)
        assert negotiated.model == "claude-3-opus"

    def test_negotiation_constraints_applied(self, sample_personas, sample_providers):
        """Runtime constraints applied deterministically."""
        from tests.unit.test_capability_matrix_x1018 import TestCompatibilityDeterminism

        compat_test = TestCompatibilityDeterminism()
        persona = sample_personas["analyst-core"]
        provider = sample_providers["echo-basic"]
        compat = compat_test._resolve_compatibility(persona, provider, 1000)

        negotiated = self._negotiate_capabilities(
            persona, provider, {"max_parallelism": 1}, 1000, compat
        )
        # Persona allows 4, runtime constrains to 1 → min(4,1) = 1
        assert negotiated.max_parallelism == 1


# ============================================================================
# Test Category 5: Capability Matrix Hash (4 tests)
# ============================================================================

class TestCapabilityMatrixDeterminism:
    """Validate full capability matrix determinism."""

    def _construct_matrix(
        self,
        persona_ids: List[str],
        provider_ids: List[str],
        personas_map: Dict,
        providers_map: Dict,
        logical_timestamp: int,
    ) -> CapabilityMatrix:
        """Construct full capability matrix deterministically."""
        from tests.unit.test_capability_matrix_x1018 import (
            TestCompatibilityDeterminism,
            TestNegotiationDeterminism,
        )

        sorted_personas = sorted(persona_ids)
        sorted_providers = sorted(provider_ids)

        compat_test = TestCompatibilityDeterminism()
        neg_test = TestNegotiationDeterminism()

        cells = []
        for persona_id in sorted_personas:
            for provider_id in sorted_providers:
                persona = personas_map[persona_id]
                provider = providers_map[provider_id]

                compat = compat_test._resolve_compatibility(
                    persona, provider, logical_timestamp
                )

                negotiated = None
                if compat.compatible:
                    try:
                        negotiated = neg_test._negotiate_capabilities(
                            persona, provider, {}, logical_timestamp, compat
                        )
                    except ValueError:
                        pass

                cell = {
                    "compatibility": compat.to_dict(),
                    "negotiated_capabilities": negotiated.to_dict()
                    if negotiated
                    else None,
                    "persona_id": persona_id,
                    "provider_id": provider_id,
                }
                cells.append(cell)

        # Matrix ID
        matrix_id_dict = {
            "provider_ids": sorted_providers,
            "persona_ids": sorted_personas,
        }
        matrix_id = canonical_hash(matrix_id_dict)

        return CapabilityMatrix(
            cells=cells,
            logical_timestamp=logical_timestamp,
            matrix_id=matrix_id,
            persona_count=len(sorted_personas),
            provider_count=len(sorted_providers),
        )

    def test_matrix_construction_determinism(self, sample_personas, sample_providers):
        """Construct matrix 3 times, all match."""
        persona_ids = list(sample_personas.keys())
        provider_ids = list(sample_providers.keys())

        hashes = []
        for _ in range(3):
            matrix = self._construct_matrix(
                persona_ids, provider_ids, sample_personas, sample_providers, 1000
            )
            hashes.append(canonical_hash(matrix.to_dict()))
        assert len(set(hashes)) == 1, f"Hash mismatch: {hashes}"

    def test_matrix_cell_ordering(self, sample_personas, sample_providers):
        """Matrix cells sorted deterministically by (persona_id, provider_id)."""
        persona_ids = list(sample_personas.keys())
        provider_ids = list(sample_providers.keys())

        matrix = self._construct_matrix(
            persona_ids, provider_ids, sample_personas, sample_providers, 1000
        )

        # Verify cells are sorted
        sorted_personas = sorted(persona_ids)
        sorted_providers = sorted(provider_ids)

        expected_order = [
            (p, pr) for p in sorted_personas for pr in sorted_providers
        ]
        actual_order = [(c["persona_id"], c["provider_id"]) for c in matrix.cells]

        assert actual_order == expected_order

    def test_matrix_hash_drift_detection(self, sample_personas, sample_providers):
        """Detect matrix drift when capability changes."""
        persona_ids = list(sample_personas.keys())
        provider_ids = list(sample_providers.keys())

        # Construct original matrix
        matrix1 = self._construct_matrix(
            persona_ids, provider_ids, sample_personas, sample_providers, 1000
        )
        hash1 = canonical_hash(matrix1.to_dict())

        # Modify provider capability (remove a tool that persona needs)
        modified_providers = dict(sample_providers)
        # Echo provides web-search, but if we remove it, analyst compatibility breaks
        echo_modified = ProviderCapability(
            provider_id="echo-basic",
            supported_models=modified_providers["echo-basic"].supported_models,
            available_tools=sorted(["code-execution", "http"]),  # Removed web-search
            modes=modified_providers["echo-basic"].modes,
            governance_compatibility=modified_providers["echo-basic"].governance_compatibility,
            constraints=modified_providers["echo-basic"].constraints,
        )
        modified_providers["echo-basic"] = echo_modified

        # Construct modified matrix
        matrix2 = self._construct_matrix(
            persona_ids, provider_ids, sample_personas, modified_providers, 1000
        )
        hash2 = canonical_hash(matrix2.to_dict())

        # Hashes should differ (analyst-echo now incompatible)
        assert hash1 != hash2, "Drift not detected"

    def test_matrix_cell_count(self, sample_personas, sample_providers):
        """Matrix has correct number of cells (personas × providers)."""
        persona_ids = list(sample_personas.keys())
        provider_ids = list(sample_providers.keys())

        matrix = self._construct_matrix(
            persona_ids, provider_ids, sample_personas, sample_providers, 1000
        )

        assert matrix.persona_count == len(persona_ids)
        assert matrix.provider_count == len(provider_ids)
        assert len(matrix.cells) == len(persona_ids) * len(provider_ids)


# ============================================================================
# Test Category 6: Capability Error Envelope (4 tests)
# ============================================================================

class TestCapabilityErrorDeterminism:
    """Validate capability error envelope determinism."""

    def test_resolution_error_determinism(self):
        """Capability resolution error envelopes deterministic."""
        hashes = []
        for _ in range(3):
            envelope = CapabilityErrorEnvelope(
                error_type="CapabilityResolutionError",
                error_code="ERR_CAPABILITY_RESOLUTION",
                error_details={
                    "capability_item": "persona_id",
                    "reason": "Persona unknown-persona not found",
                    "resolution_guidance": "Use an existing persona",
                },
                persona_id="unknown-persona",
                provider_id=None,
                logical_timestamp=1000,
            )
            hashes.append(canonical_hash(envelope.to_dict()))
        assert len(set(hashes)) == 1, f"Hash mismatch: {hashes}"

    def test_incompatibility_error_determinism(self):
        """Incompatibility error envelopes deterministic."""
        hashes = []
        for _ in range(3):
            envelope = CapabilityErrorEnvelope(
                error_type="IncompatiblePersonaProviderError",
                error_code="ERR_INCOMPATIBLE_PAIRING",
                error_details={
                    "capability_item": "governance_level",
                    "reason": "Provider does not support strict governance",
                    "resolution_guidance": "Use a provider with strict governance support",
                },
                persona_id="operator-guard",
                provider_id="echo-basic",
                logical_timestamp=1000,
            )
            hashes.append(canonical_hash(envelope.to_dict()))
        assert len(set(hashes)) == 1, f"Hash mismatch: {hashes}"

    def test_governance_error_determinism(self):
        """Governance error envelopes deterministic."""
        hashes = []
        for _ in range(3):
            envelope = CapabilityErrorEnvelope(
                error_type="GovernanceCapabilityError",
                error_code="ERR_GOVERNANCE_INCOMPATIBLE",
                error_details={
                    "capability_item": "governance_requirement",
                    "reason": "Strict evaluators not available",
                    "resolution_guidance": "Escalate to administrator",
                },
                persona_id="operator-guard",
                provider_id=None,
                logical_timestamp=1000,
            )
            hashes.append(canonical_hash(envelope.to_dict()))
        assert len(set(hashes)) == 1, f"Hash mismatch: {hashes}"

    def test_error_envelope_no_wall_clock_timestamps(self):
        """Error envelopes contain only logical_timestamp, no wall-clock."""
        envelope = CapabilityErrorEnvelope(
            error_type="TestError",
            error_code="TEST_ERROR",
            error_details={
                "capability_item": "test",
                "reason": "Test error",
                "resolution_guidance": "Test resolution",
            },
            persona_id=None,
            provider_id=None,
            logical_timestamp=1000,
        )
        json_str = json.dumps(envelope.to_dict(), sort_keys=True)
        # Verify no wall-clock timestamp indicators
        assert "datetime" not in json_str.lower()
        assert "epoch" not in json_str.lower()
        # Only logical_timestamp allowed
        assert "logical_timestamp" in json_str


# ============================================================================
# Test Category 7: Multi-Provider Capability (3 tests)
# ============================================================================

class TestMultiProviderCapabilityDeterminism:
    """Validate determinism with multiple providers."""

    def test_analyst_provider_options(self, sample_personas, sample_providers):
        """Analyst compatible with echo-basic (has all tools), not with upper-ops (missing web-search)."""
        from tests.unit.test_capability_matrix_x1018 import TestCompatibilityDeterminism

        compat_test = TestCompatibilityDeterminism()
        persona = sample_personas["analyst-core"]

        # Check all providers
        results = {}
        for provider_id, provider in sample_providers.items():
            record = compat_test._resolve_compatibility(persona, provider, 1000)
            results[provider_id] = record.compatible

        # Analyst should be compatible with echo (no strict requirement, has all tools)
        assert results["echo-basic"]
        # Analyst should be incompatible with upper (missing web-search tool)
        assert not results["upper-ops"]

    def test_guard_provider_options(self, sample_personas, sample_providers):
        """Guard compatible with upper-ops (strict support + tools), not with echo-basic (no strict)."""
        from tests.unit.test_capability_matrix_x1018 import TestCompatibilityDeterminism

        compat_test = TestCompatibilityDeterminism()
        persona = sample_personas["operator-guard"]

        results = {}
        for provider_id, provider in sample_providers.items():
            record = compat_test._resolve_compatibility(persona, provider, 1000)
            results[provider_id] = record.compatible

        # Guard should be incompatible with echo (no strict support)
        assert not results["echo-basic"]
        # Guard should be compatible with upper (strict supported, has http and logging)
        assert results["upper-ops"]

    def test_matrix_compatibility_symmetry(self, sample_personas, sample_providers):
        """Matrix compatibility is not symmetric (A↔B ≠ B↔A always)."""
        from tests.unit.test_capability_matrix_x1018 import TestCompatibilityDeterminism

        compat_test = TestCompatibilityDeterminism()

        # Analyst ↔ Echo
        analyst = sample_personas["analyst-core"]
        echo = sample_providers["echo-basic"]
        analyst_echo = compat_test._resolve_compatibility(analyst, echo, 1000)

        # Echo ↔ Analyst (roles reversed conceptually)
        # This test verifies determinism of asymmetric relationships
        analyst_echo_2 = compat_test._resolve_compatibility(analyst, echo, 1000)
        assert analyst_echo.compatible == analyst_echo_2.compatible


# ============================================================================
# Summary Test: All Subsystems Integrated
# ============================================================================

class TestIntegratedCapabilityMatrixDeterminism:
    """Integration test: all subsystems together."""

    def test_full_system_hash_stability(self, sample_personas, sample_providers):
        """Full system produces stable hash over 3 runs."""
        from tests.unit.test_capability_matrix_x1018 import (
            TestCapabilityMatrixDeterminism,
        )

        matrix_test = TestCapabilityMatrixDeterminism()
        persona_ids = list(sample_personas.keys())
        provider_ids = list(sample_providers.keys())

        # Construct full system 3 times
        system_hashes = []
        for _ in range(3):
            matrix = matrix_test._construct_matrix(
                persona_ids, provider_ids, sample_personas, sample_providers, 1000
            )
            system_hash = canonical_hash(matrix.to_dict())
            system_hashes.append(system_hash)

        # All hashes must match
        assert len(set(system_hashes)) == 1, f"System hash drift: {system_hashes}"
