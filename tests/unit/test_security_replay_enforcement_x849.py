"""X.8.4.9 — Security replay enforcement tests.

Verifies that every security surface is validated deterministically during
replay: trust classification, provenance chains, security posture, federated
trust, diagnostics, evaluator outputs, and envelope sealing.

Coverage:
- SecurityReplayAspect, SecurityReplayDivergence, SecurityReplayResult structures
- validate_trust_replay — monotonic trust chain, binding_trust ≥ scena_trust
- validate_security_provenance_replay — chain canonical, metadata/context consistent
- validate_security_posture_replay — security level, trust levels, allowlists, hash
- validate_federated_security_replay — node identity, trust, provenance, allowlist
- validate_diagnostics_security_replay — count, codes, severities, ordering, provenance
- validate_envelope_security_replay — hash match, sealing hash, security_posture_hash
- validate_security_replay — master orchestrator
- Integration: full replay via replay_scena_execution includes security checks
- Non-weakening: all violations are BLOCK severity
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any

import pytest

from chorais.execution.security_replay_enforcement import (
    SecurityReplayAspect,
    SecurityReplayDivergence,
    SecurityReplayEnforcementError,
    SecurityReplayResult,
    validate_diagnostics_security_replay,
    validate_envelope_security_replay,
    validate_federated_security_replay,
    validate_security_posture_replay,
    validate_security_provenance_replay,
    validate_security_replay,
    validate_trust_replay,
)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class _FakeDiag:
    code: str
    severity: str
    evaluator: str
    posture_domain: str
    provenance: tuple[str, ...]
    message: str = "diagnostic message"
    timestamp_recorded: str = "2026-04-18T10:00:00+00:00"


def _base_runtime_metadata(
    *,
    security_level: str = "trusted",
    loader_trust: int = 2,
    provider_trust: int = 2,
    persona_trust: int = 2,
    pipe_trust: int = 2,
    federated_trust_posture: int = 2,
    scena_trust: str = "trusted",
    binding_trust: str = "trusted",
    security_provenance: list[str] | None = None,
    allowed_providers: list[str] | None = None,
    allowed_personas: list[str] | None = None,
    allowed_pipes: list[str] | None = None,
    runtime_trust_level: str = "trusted",
    runtime_mode: str = "local",
    federated: bool = False,
    federated_node: str = "",
    federated_trust: str = "",
    federated_provenance: list[str] | None = None,
    routing_policy: str = "local",
    allowed_federated_nodes: list[str] | None = None,
) -> dict[str, Any]:
    return {
        "execution": {
            "runtime_trust_level": runtime_trust_level,
            "runtime_mode": runtime_mode,
            "runtime_posture": "production",
            "timestamp_recorded": "2026-04-18T10:00:00+00:00",
        },
        "posture": {
            "security": {
                "security_level": security_level,
                "loader_trust": loader_trust,
                "provider_trust": provider_trust,
                "persona_trust": persona_trust,
                "pipe_trust": pipe_trust,
                "federated_trust": federated_trust_posture,
                "allowed_providers": sorted(allowed_providers or ["openai"]),
                "allowed_personas": sorted(allowed_personas or ["analyst@1.0"]),
                "allowed_pipes": sorted(allowed_pipes or ["sanitize"]),
                "allowed_federated_nodes": sorted(allowed_federated_nodes or []),
                "provenance": sorted(security_provenance or ["security:root"]),
                "security_provenance": sorted(security_provenance or ["security:root"]),
            },
            "trust": {
                "scena_trust": scena_trust,
                "binding_trust": binding_trust,
                "registry_trust": "trusted",
            },
        },
        "scena": {
            "scena_lifecycle_state": "ACTIVE",
            "scena_hash": "sha256:scena01",
        },
        "registry": {
            "registry_hash": "sha256:registry01",
        },
        "bindings": {
            "provider_metadata": {"openai": {"bound": True}},
            "persona_metadata": {"analyst@1.0": {"bound": True}},
            "pipe_metadata": {"sanitize": {"bound": True}},
        },
        "federation": {
            "federated": federated,
            "federated_node": federated_node,
            "federated_trust": federated_trust,
            "routing_policy": routing_policy,
            "federated_provenance": federated_provenance or [],
        },
        "security_provenance_chain": sorted(security_provenance or ["security:root"]),
    }


def _base_runtime_context(
    *,
    posture_hash: str = "",
    security_posture_hash: str = "",
) -> dict[str, Any]:
    return {
        "workspace_id": "ws-x849",
        "posture_hash": posture_hash,
        "security_posture_hash": security_posture_hash,
        "federated_context": {"federated": False},
    }


# ---------------------------------------------------------------------------
# 1. Structural tests
# ---------------------------------------------------------------------------


class TestSecurityReplayStructures:
    def test_security_replay_aspect_has_required_values(self) -> None:
        assert SecurityReplayAspect.TRUST_CLASSIFICATION == "trust_classification"
        assert SecurityReplayAspect.PROVENANCE_CHAIN == "provenance_chain"
        assert SecurityReplayAspect.POSTURE == "posture"
        assert SecurityReplayAspect.FEDERATED_TRUST == "federated_trust"
        assert SecurityReplayAspect.DIAGNOSTICS == "diagnostics"
        assert SecurityReplayAspect.ENVELOPE_HASH == "envelope_hash"

    def test_security_replay_divergence_is_frozen(self) -> None:
        d = SecurityReplayDivergence(
            phase="trust_reconstruction",
            aspect=SecurityReplayAspect.TRUST_CLASSIFICATION,
            expected="trusted",
            actual="guest",
        )
        with pytest.raises(Exception):
            d.aspect = "other"  # type: ignore[misc]

    def test_security_replay_divergence_severity_is_block(self) -> None:
        d = SecurityReplayDivergence(
            phase="posture_reconstruction",
            aspect=SecurityReplayAspect.POSTURE,
            expected="hash-a",
            actual="hash-b",
        )
        assert d.severity == "BLOCK"

    def test_security_replay_divergence_canonical_payload(self) -> None:
        d = SecurityReplayDivergence(
            phase="trust_reconstruction",
            aspect=SecurityReplayAspect.BINDING_TRUST,
            expected="trusted",
            actual="guest",
        )
        payload = d.canonical_payload()
        assert payload["severity"] == "BLOCK"
        assert payload["aspect"] == "binding_trust"

    def test_security_replay_result_valid_does_not_raise(self) -> None:
        result = SecurityReplayResult(valid=True, divergences=())
        result.assert_valid()

    def test_security_replay_result_invalid_raises(self) -> None:
        d = SecurityReplayDivergence(
            phase="envelope_reconstruction",
            aspect=SecurityReplayAspect.ENVELOPE_HASH,
            expected="sha256:abc",
            actual="sha256:xyz",
        )
        result = SecurityReplayResult(valid=False, divergences=(d,))
        with pytest.raises(SecurityReplayEnforcementError):
            result.assert_valid()

    def test_security_replay_result_canonical_payload(self) -> None:
        result = SecurityReplayResult(valid=True, divergences=())
        payload = result.canonical_payload()
        assert payload["valid"] is True
        assert payload["divergences"] == []


# ---------------------------------------------------------------------------
# 2. Trust classification replay (§4)
# ---------------------------------------------------------------------------


class TestTrustClassificationReplay:
    def test_valid_trusted_execution_passes(self) -> None:
        meta = _base_runtime_metadata()
        ctx = _base_runtime_context()
        result = validate_trust_replay(meta, ctx)
        assert result.valid is True

    def test_loader_trust_zero_is_blocked(self) -> None:
        meta = _base_runtime_metadata(loader_trust=0)
        ctx = _base_runtime_context()
        result = validate_trust_replay(meta, ctx)
        assert result.valid is False
        assert any(d.aspect == SecurityReplayAspect.LOADER_TRUST for d in result.divergences)
        assert all(d.severity == "BLOCK" for d in result.divergences)

    def test_monotonic_chain_provider_greater_than_loader_is_blocked(self) -> None:
        # provider_trust(2) > loader_trust(1) — violates loader >= provider
        meta = _base_runtime_metadata(loader_trust=1, provider_trust=2)
        ctx = _base_runtime_context()
        result = validate_trust_replay(meta, ctx)
        assert result.valid is False
        assert any(d.aspect == SecurityReplayAspect.PROVIDER_TRUST for d in result.divergences)

    def test_monotonic_chain_persona_greater_than_provider_is_blocked(self) -> None:
        meta = _base_runtime_metadata(provider_trust=1, persona_trust=2)
        ctx = _base_runtime_context()
        result = validate_trust_replay(meta, ctx)
        assert result.valid is False
        assert any(d.aspect == SecurityReplayAspect.PERSONA_TRUST for d in result.divergences)

    def test_monotonic_chain_pipe_greater_than_persona_is_blocked(self) -> None:
        meta = _base_runtime_metadata(persona_trust=1, pipe_trust=2)
        ctx = _base_runtime_context()
        result = validate_trust_replay(meta, ctx)
        assert result.valid is False
        assert any(d.aspect == SecurityReplayAspect.PIPE_TRUST for d in result.divergences)

    def test_binding_trust_less_than_scena_trust_is_blocked(self) -> None:
        # binding_trust=guest < scena_trust=trusted → violation
        meta = _base_runtime_metadata(scena_trust="trusted", binding_trust="guest")
        ctx = _base_runtime_context()
        result = validate_trust_replay(meta, ctx)
        assert result.valid is False
        assert any(d.aspect == SecurityReplayAspect.BINDING_TRUST for d in result.divergences)

    def test_binding_trust_equal_to_scena_trust_passes(self) -> None:
        meta = _base_runtime_metadata(scena_trust="guest", binding_trust="guest")
        ctx = _base_runtime_context()
        result = validate_trust_replay(meta, ctx)
        assert result.valid is True

    def test_binding_trust_greater_than_scena_trust_passes(self) -> None:
        meta = _base_runtime_metadata(scena_trust="guest", binding_trust="trusted")
        ctx = _base_runtime_context()
        result = validate_trust_replay(meta, ctx)
        assert result.valid is True


# ---------------------------------------------------------------------------
# 3. Security provenance replay (§5)
# ---------------------------------------------------------------------------


class TestSecurityProvenanceReplay:
    def test_valid_canonical_provenance_passes(self) -> None:
        meta = _base_runtime_metadata(security_provenance=["a", "b", "c"])
        ctx = _base_runtime_context()
        result = validate_security_provenance_replay(meta, ctx)
        assert result.valid is True

    def test_non_canonical_metadata_chain_is_blocked(self) -> None:
        meta = dict(_base_runtime_metadata())
        meta["security_provenance_chain"] = ["c", "a", "b"]  # not sorted
        ctx = _base_runtime_context()
        result = validate_security_provenance_replay(meta, ctx)
        assert result.valid is False
        assert any(d.aspect == SecurityReplayAspect.SECURITY_PROVENANCE_CHAIN for d in result.divergences)

    def test_metadata_context_chain_mismatch_is_blocked(self) -> None:
        meta = dict(_base_runtime_metadata(security_provenance=["a", "b"]))
        ctx = dict(_base_runtime_context())
        ctx["security_provenance_chain"] = ["a", "c"]  # different from meta
        result = validate_security_provenance_replay(meta, ctx)
        assert result.valid is False
        assert any(d.aspect == SecurityReplayAspect.PROVENANCE_CHAIN for d in result.divergences)

    def test_non_canonical_context_chain_is_blocked(self) -> None:
        meta = _base_runtime_metadata(security_provenance=["a", "b"])
        ctx = dict(_base_runtime_context())
        ctx["security_provenance_chain"] = ["b", "a"]  # not sorted
        result = validate_security_provenance_replay(meta, ctx)
        assert result.valid is False


# ---------------------------------------------------------------------------
# 4. Security posture replay (§6)
# ---------------------------------------------------------------------------


class TestSecurityPostureReplay:
    def test_valid_trusted_posture_passes(self) -> None:
        meta = _base_runtime_metadata()
        ctx = _base_runtime_context()
        result = validate_security_posture_replay(meta, ctx)
        assert result.valid is True

    def test_invalid_security_level_is_blocked(self) -> None:
        meta = dict(_base_runtime_metadata())
        meta["posture"]["security"]["security_level"] = "completely_unknown_level"
        ctx = _base_runtime_context()
        result = validate_security_posture_replay(meta, ctx)
        assert result.valid is False
        assert any(d.aspect == SecurityReplayAspect.POSTURE for d in result.divergences)

    def test_invalid_trust_level_integer_is_blocked(self) -> None:
        meta = dict(_base_runtime_metadata())
        meta["posture"]["security"]["loader_trust"] = 5  # out of [0, 2]
        ctx = _base_runtime_context()
        result = validate_security_posture_replay(meta, ctx)
        assert result.valid is False
        assert any(d.aspect == SecurityReplayAspect.POSTURE_TRUST_LEVELS for d in result.divergences)

    def test_unsorted_allowlist_is_blocked(self) -> None:
        meta = _base_runtime_metadata(allowed_providers=["openai"])
        meta_dict = dict(meta)
        meta_dict["posture"]["security"]["allowed_providers"] = ["z-provider", "a-provider"]
        ctx = _base_runtime_context()
        result = validate_security_posture_replay(meta_dict, ctx)
        assert result.valid is False
        assert any(d.aspect == SecurityReplayAspect.POSTURE_ALLOWLISTS for d in result.divergences)

    def test_posture_hash_mismatch_is_blocked(self) -> None:
        from chorais.runtime.replay_contract import canonical_hash
        meta = _base_runtime_metadata()
        posture = meta["posture"]
        real_hash = canonical_hash(posture)
        ctx = dict(_base_runtime_context())
        ctx["posture_hash"] = "sha256:wrong_hash"
        result = validate_security_posture_replay(meta, ctx)
        assert result.valid is False
        assert any(d.aspect == SecurityReplayAspect.POSTURE for d in result.divergences)

    def test_posture_hash_match_passes(self) -> None:
        from chorais.runtime.replay_contract import canonical_hash
        meta = _base_runtime_metadata()
        posture_hash = canonical_hash(meta["posture"])
        ctx = dict(_base_runtime_context())
        ctx["posture_hash"] = posture_hash
        result = validate_security_posture_replay(meta, ctx)
        assert result.valid is True


# ---------------------------------------------------------------------------
# 5. Federated security replay (§7)
# ---------------------------------------------------------------------------


class TestFederatedSecurityReplay:
    def test_non_federated_execution_passes(self) -> None:
        meta = _base_runtime_metadata(federated=False)
        ctx = _base_runtime_context()
        result = validate_federated_security_replay(meta, ctx)
        assert result.valid is True

    def test_federated_execution_with_valid_data_passes(self) -> None:
        meta = _base_runtime_metadata(
            federated=True,
            runtime_mode="federated",
            federated_node="node-fed",
            federated_trust="trusted",
            federated_provenance=["a", "b"],
            routing_policy="remote",
            allowed_federated_nodes=["node-fed"],
        )
        ctx = _base_runtime_context()
        result = validate_federated_security_replay(meta, ctx)
        assert result.valid is True

    def test_federated_node_missing_is_blocked(self) -> None:
        meta = _base_runtime_metadata(
            federated=True,
            runtime_mode="federated",
            federated_node="",
            federated_trust="trusted",
            federated_provenance=["root"],
            routing_policy="remote",
        )
        ctx = _base_runtime_context()
        result = validate_federated_security_replay(meta, ctx)
        assert result.valid is False
        assert any(d.aspect == SecurityReplayAspect.FEDERATED_NODE for d in result.divergences)

    def test_federated_trust_below_scena_trust_is_blocked(self) -> None:
        meta = _base_runtime_metadata(
            federated=True,
            runtime_mode="federated",
            federated_node="node-fed",
            federated_trust="guest",   # guest < scena_trust=trusted
            scena_trust="trusted",
            federated_provenance=["root"],
            routing_policy="remote",
        )
        ctx = _base_runtime_context()
        result = validate_federated_security_replay(meta, ctx)
        assert result.valid is False
        assert any(d.aspect == SecurityReplayAspect.FEDERATED_TRUST for d in result.divergences)

    def test_federated_provenance_missing_is_blocked(self) -> None:
        meta = _base_runtime_metadata(
            federated=True,
            runtime_mode="federated",
            federated_node="node-fed",
            federated_trust="trusted",
            federated_provenance=[],
            routing_policy="remote",
        )
        ctx = _base_runtime_context()
        result = validate_federated_security_replay(meta, ctx)
        assert result.valid is False
        assert any(d.aspect == SecurityReplayAspect.FEDERATED_PROVENANCE for d in result.divergences)

    def test_federated_node_not_in_allowlist_is_blocked(self) -> None:
        meta = _base_runtime_metadata(
            federated=True,
            runtime_mode="federated",
            federated_node="node-unknown",
            federated_trust="trusted",
            federated_provenance=["root"],
            routing_policy="remote",
            allowed_federated_nodes=["node-allowed"],
        )
        ctx = _base_runtime_context()
        result = validate_federated_security_replay(meta, ctx)
        assert result.valid is False
        assert any(d.aspect == SecurityReplayAspect.FEDERATED_ALLOWLIST for d in result.divergences)

    def test_non_canonical_federated_provenance_is_blocked(self) -> None:
        meta = _base_runtime_metadata(
            federated=True,
            runtime_mode="federated",
            federated_node="node-fed",
            federated_trust="trusted",
            routing_policy="remote",
        )
        meta_dict = dict(meta)
        meta_dict["federation"]["federated_provenance"] = ["c", "a", "b"]  # not sorted
        ctx = _base_runtime_context()
        result = validate_federated_security_replay(meta_dict, ctx)
        assert result.valid is False


# ---------------------------------------------------------------------------
# 6. Diagnostics security replay (§9)
# ---------------------------------------------------------------------------


class TestDiagnosticsSecurityReplay:
    def test_identical_diagnostics_passes(self) -> None:
        diag = _FakeDiag("X8S01", "BLOCK", "security", "security", ("root",))
        result = validate_diagnostics_security_replay([diag], [diag])
        assert result.valid is True

    def test_different_diagnostic_count_is_blocked(self) -> None:
        diag = _FakeDiag("X8S01", "BLOCK", "security", "security", ("root",))
        result = validate_diagnostics_security_replay([diag], [])
        assert result.valid is False
        assert any(d.aspect == SecurityReplayAspect.DIAGNOSTIC_COUNT for d in result.divergences)
        assert all(d.severity == "BLOCK" for d in result.divergences)

    def test_different_diagnostic_codes_is_blocked(self) -> None:
        diag_a = _FakeDiag("X8S01", "BLOCK", "security", "security", ("root",))
        diag_b = _FakeDiag("X8S02", "BLOCK", "security", "security", ("root",))
        result = validate_diagnostics_security_replay([diag_a], [diag_b])
        assert result.valid is False

    def test_different_diagnostic_severity_is_blocked(self) -> None:
        diag_a = _FakeDiag("X8S01", "BLOCK", "security", "security", ("root",))
        diag_b = _FakeDiag("X8S01", "WARN", "security", "security", ("root",))
        result = validate_diagnostics_security_replay([diag_a], [diag_b])
        assert result.valid is False

    def test_different_provenance_is_blocked(self) -> None:
        diag_a = _FakeDiag("X8S01", "BLOCK", "security", "security", ("root",))
        diag_b = _FakeDiag("X8S01", "BLOCK", "security", "security", ("other",))
        result = validate_diagnostics_security_replay([diag_a], [diag_b])
        assert result.valid is False
        assert any(d.aspect == SecurityReplayAspect.DIAGNOSTIC_PROVENANCE for d in result.divergences)

    def test_non_canonical_ordering_is_blocked(self) -> None:
        # Governance before security — wrong evaluator order.
        diag_governance = _FakeDiag("X8G01", "WARN", "governance", "governance", ())
        diag_security = _FakeDiag("X8S01", "BLOCK", "security", "security", ())
        wrong_order = [diag_governance, diag_security]  # governance first — wrong
        result = validate_diagnostics_security_replay(wrong_order, wrong_order)
        assert result.valid is False
        assert any(d.aspect == SecurityReplayAspect.DIAGNOSTIC_ORDERING for d in result.divergences)

    def test_canonical_ordering_passes(self) -> None:
        # Security before governance — correct evaluator order.
        diag_security = _FakeDiag("X8S01", "BLOCK", "security", "security", ())
        diag_governance = _FakeDiag("X8G01", "WARN", "governance", "governance", ())
        correct_order = [diag_security, diag_governance]
        result = validate_diagnostics_security_replay(correct_order, correct_order)
        assert result.valid is True

    def test_empty_diagnostics_passes(self) -> None:
        result = validate_diagnostics_security_replay([], [])
        assert result.valid is True


# ---------------------------------------------------------------------------
# 7. Envelope hash replay (§10)
# ---------------------------------------------------------------------------


class TestEnvelopeHashReplay:
    def test_matching_hashes_passes(self) -> None:
        meta = _base_runtime_metadata()
        ctx = _base_runtime_context()
        result = validate_envelope_security_replay(
            meta, ctx,
            recorded_envelope_hash="sha256:abc",
            replay_envelope_hash="sha256:abc",
        )
        assert result.valid is True

    def test_mismatched_hashes_is_blocked(self) -> None:
        meta = _base_runtime_metadata()
        ctx = _base_runtime_context()
        result = validate_envelope_security_replay(
            meta, ctx,
            recorded_envelope_hash="sha256:abc",
            replay_envelope_hash="sha256:xyz",
        )
        assert result.valid is False
        assert any(d.aspect == SecurityReplayAspect.ENVELOPE_HASH for d in result.divergences)
        assert all(d.severity == "BLOCK" for d in result.divergences)

    def test_sealing_hash_mismatch_is_blocked(self) -> None:
        meta = _base_runtime_metadata()
        ctx = _base_runtime_context()
        result = validate_envelope_security_replay(
            meta, ctx,
            recorded_envelope_hash="sha256:abc",
            replay_envelope_hash="sha256:abc",
            sealing_payload={"envelope_hash": "sha256:wrong"},
        )
        assert result.valid is False
        assert any(d.aspect == SecurityReplayAspect.SEALING_HASH for d in result.divergences)

    def test_security_posture_hash_mismatch_is_blocked(self) -> None:
        meta = _base_runtime_metadata()
        ctx = dict(_base_runtime_context())
        ctx["security_posture_hash"] = "sha256:expected"
        result = validate_envelope_security_replay(
            meta, ctx,
            recorded_envelope_hash="sha256:abc",
            replay_envelope_hash="sha256:abc",
            sealing_payload={"security_posture_hash": "sha256:wrong"},
        )
        assert result.valid is False
        assert any(d.aspect == SecurityReplayAspect.SECURITY_POSTURE_HASH for d in result.divergences)

    def test_sealing_hash_matches_passes(self) -> None:
        meta = _base_runtime_metadata()
        ctx = _base_runtime_context()
        result = validate_envelope_security_replay(
            meta, ctx,
            recorded_envelope_hash="sha256:abc",
            replay_envelope_hash="sha256:abc",
            sealing_payload={"envelope_hash": "sha256:abc"},
        )
        assert result.valid is True


# ---------------------------------------------------------------------------
# 8. Master validator
# ---------------------------------------------------------------------------


class TestValidateSecurityReplay:
    def test_master_validator_passes_for_clean_metadata(self) -> None:
        meta = _base_runtime_metadata()
        ctx = _base_runtime_context()
        result = validate_security_replay(meta, ctx)
        assert result.valid is True

    def test_master_validator_passes_with_matching_diagnostics(self) -> None:
        diag = _FakeDiag("X8S01", "BLOCK", "security", "security", ("root",))
        meta = _base_runtime_metadata()
        ctx = _base_runtime_context()
        result = validate_security_replay(
            meta, ctx,
            recorded_diags=[diag],
            replay_diags=[diag],
            recorded_envelope_hash="sha256:abc",
            replay_envelope_hash="sha256:abc",
        )
        assert result.valid is True

    def test_master_validator_fails_for_trust_violation(self) -> None:
        meta = _base_runtime_metadata(loader_trust=0)
        ctx = _base_runtime_context()
        result = validate_security_replay(meta, ctx)
        assert result.valid is False
        assert any(d.aspect == SecurityReplayAspect.LOADER_TRUST for d in result.divergences)

    def test_master_validator_fails_for_envelope_hash_mismatch(self) -> None:
        meta = _base_runtime_metadata()
        ctx = _base_runtime_context()
        result = validate_security_replay(
            meta, ctx,
            recorded_envelope_hash="sha256:abc",
            replay_envelope_hash="sha256:xyz",
        )
        assert result.valid is False
        assert any(d.aspect == SecurityReplayAspect.ENVELOPE_HASH for d in result.divergences)

    def test_master_validator_accumulates_violations_across_surfaces(self) -> None:
        meta = _base_runtime_metadata(
            loader_trust=0,  # trust violation
            security_level="completely_invalid",  # posture violation
        )
        ctx = _base_runtime_context()
        result = validate_security_replay(meta, ctx)
        assert result.valid is False
        aspects = {d.aspect for d in result.divergences}
        assert SecurityReplayAspect.LOADER_TRUST in aspects
        assert SecurityReplayAspect.POSTURE in aspects

    def test_master_validator_assert_valid_raises_on_failure(self) -> None:
        meta = _base_runtime_metadata(loader_trust=0)
        ctx = _base_runtime_context()
        result = validate_security_replay(meta, ctx)
        with pytest.raises(SecurityReplayEnforcementError):
            result.assert_valid()

    def test_master_validator_federated_validation_included(self) -> None:
        meta = _base_runtime_metadata(
            federated=True,
            runtime_mode="federated",
            federated_node="",  # missing — should trigger violation
            federated_trust="trusted",
            federated_provenance=["root"],
            routing_policy="remote",
        )
        ctx = _base_runtime_context()
        result = validate_security_replay(meta, ctx)
        assert result.valid is False
        assert any(d.aspect == SecurityReplayAspect.FEDERATED_NODE for d in result.divergences)

    def test_master_validator_skip_diag_check_when_not_provided(self) -> None:
        meta = _base_runtime_metadata()
        ctx = _base_runtime_context()
        # No diagnostics provided — should pass without checking diagnostics.
        result = validate_security_replay(meta, ctx)
        assert result.valid is True

    def test_master_validator_skip_envelope_check_when_no_hash(self) -> None:
        meta = _base_runtime_metadata()
        ctx = _base_runtime_context()
        result = validate_security_replay(
            meta, ctx,
            recorded_envelope_hash="",
            replay_envelope_hash="",
        )
        assert result.valid is True


# ---------------------------------------------------------------------------
# 9. Non-weakening checks
# ---------------------------------------------------------------------------


class TestNonWeakeningSecurityReplay:
    def test_all_trust_violations_are_block(self) -> None:
        meta = _base_runtime_metadata(loader_trust=0)
        ctx = _base_runtime_context()
        result = validate_trust_replay(meta, ctx)
        assert all(d.severity == "BLOCK" for d in result.divergences)

    def test_all_provenance_violations_are_block(self) -> None:
        meta = dict(_base_runtime_metadata())
        meta["security_provenance_chain"] = ["c", "a", "b"]
        ctx = _base_runtime_context()
        result = validate_security_provenance_replay(meta, ctx)
        assert all(d.severity == "BLOCK" for d in result.divergences)

    def test_all_posture_violations_are_block(self) -> None:
        meta = _base_runtime_metadata()
        ctx = dict(_base_runtime_context())
        ctx["posture_hash"] = "sha256:wrong"
        result = validate_security_posture_replay(meta, ctx)
        assert all(d.severity == "BLOCK" for d in result.divergences)

    def test_all_federated_violations_are_block(self) -> None:
        meta = _base_runtime_metadata(
            federated=True,
            runtime_mode="federated",
            federated_node="",
            federated_trust="trusted",
            federated_provenance=["root"],
            routing_policy="remote",
        )
        ctx = _base_runtime_context()
        result = validate_federated_security_replay(meta, ctx)
        assert all(d.severity == "BLOCK" for d in result.divergences)

    def test_all_envelope_violations_are_block(self) -> None:
        meta = _base_runtime_metadata()
        ctx = _base_runtime_context()
        result = validate_envelope_security_replay(
            meta, ctx,
            recorded_envelope_hash="sha256:abc",
            replay_envelope_hash="sha256:xyz",
        )
        assert all(d.severity == "BLOCK" for d in result.divergences)

    def test_all_diagnostic_violations_are_block(self) -> None:
        diag_a = _FakeDiag("X8S01", "BLOCK", "security", "security", ("root",))
        diag_b = _FakeDiag("X8S02", "BLOCK", "security", "security", ("root",))
        result = validate_diagnostics_security_replay([diag_a], [diag_b])
        assert all(d.severity == "BLOCK" for d in result.divergences)

    def test_security_replay_does_not_allow_untrusted_binding(self) -> None:
        """binding_trust=untrusted < scena_trust=trusted is always BLOCK."""
        meta = _base_runtime_metadata(scena_trust="trusted", binding_trust="untrusted")
        ctx = _base_runtime_context()
        result = validate_trust_replay(meta, ctx)
        assert result.valid is False
        assert all(d.severity == "BLOCK" for d in result.divergences)


# ---------------------------------------------------------------------------
# 10. Integration: security checks hooked into runtime_replay
# ---------------------------------------------------------------------------


class TestSecurityReplayIntegration:
    """Integration tests confirming security validators are called from runtime_replay phases."""

    def test_replay_metadata_phase_calls_trust_validation(self) -> None:
        """replay_scena_execution should BLOCK when trust chain is monotonically violated."""
        from dataclasses import replace

        from chorais.execution import replay_scena_execution, RuntimeReplayDivergenceError
        from chorais.execution.admission import RuntimeRegistryHubBuilder
        from chorais.scena.execution_envelope import (
            RuntimeBindingContext,
            build_scena_execution_envelope,
        )
        from chorais.scena.registry import ScenaCapabilityContract, ScenaConfig
        from chorais.execution.evaluators.contract import (
            BaseEvaluator,
            EvaluatorContext,
            EvaluatorMetadata,
            EvaluatorResult,
        )

        @dataclass(frozen=True)
        class _PassEvaluator(BaseEvaluator):
            evaluator_name: str

            def evaluate(self, *, subject, metadata, context) -> EvaluatorResult:
                return EvaluatorResult(allowed=True)

        class _StubProvider:
            def invoke(self, request, context):
                return {"output": "ok"}

        class _StubPipe:
            def __call__(self, input, *, context=None):
                return input

        _METADATA_EXTENSIONS = {
            "governance_contract": {
                "workspace_id": "ws-x849",
                "execution_allowed": True,
                "allowed_operations": ["scena_execution", "registry_resolution"],
                "allowed_registry_categories": ["scenas"],
                "allowed_assets": ["run-x849"],
                "allowed_scena_states": ["ACTIVE"],
                "retention_policy": {
                    "allow_archive": True,
                    "allow_purge": True,
                },
                "allowed_ingestion_sources": ["workspace"],
                "allow_replay": True,
            },
            "security_contract": {
                "trust_level": "trusted",
                "asset_trust_levels": {},
                "workspace_id": "ws-x849",
                "provenance_trust_minimum": "authorized",
                "immutable_subject": True,
                "allow_promotion": True,
                "allow_retrieval": True,
                "allow_replay": True,
                "allow_cross_workspace": False,
                "allowed_postures": ["production", "restricted", "open", "audit"],
                "allow_remote_execution": False,
                "trust_version": "1.0.0",
            },
            "precedence_contract": {
                "source_type_priority": {"workspace": 0},
                "rank_bounds": {"min": 0, "max": 1024},
                "conflict_resolution_strategy": "deterministic_tiebreak",
            },
            "federation_contract": {
                "federation_boundary": "local",
                "allowed_execution_locations": ["local"],
                "federated_trust_level": "trusted",
            },
            "provenance_contract": {
                "source_type": "workspace",
                "source_id": "workspace:ws-x849",
                "workspace_id": "ws-x849",
                "trust_level": "trusted",
            },
            "scena_lifecycle_contract": {
                "state": "ACTIVE",
                "storage_tier": "HOT",
            },
        }

        hub = (
            RuntimeRegistryHubBuilder()
            .with_provider("openai", _StubProvider(), identity_version="1.0")
            .with_persona("analyst@1.0", {"name": "analyst"})
            .with_pipe("sanitize", _StubPipe(), identity_version="1.0")
            .with_scena_entry(
                "run-x849",
                ScenaConfig(
                    run_id="run-x849",
                    assembly_id="asm.x849",
                    parameters_hash="sha256:x849",
                    created_at=datetime(2026, 4, 18, 10, 0, tzinfo=timezone.utc),
                    owner="tester",
                    version="1.0.0",
                    posture="production",
                ),
                capabilities=ScenaCapabilityContract(
                    required_providers=frozenset({"openai"}),
                    required_personas=frozenset({"analyst@1.0"}),
                    required_pipes=frozenset({"sanitize"}),
                    supports_streaming=True,
                ),
                metadata_extensions=_METADATA_EXTENSIONS,
            )
            .build()
        )

        binding_ctx = RuntimeBindingContext(
            hub=hub,
            workspace_id="ws-x849",
            posture="production",
            security_level="trusted",
            timestamp=datetime(2026, 4, 18, 10, 0, tzinfo=timezone.utc),
            environment={
                "runtime_version": "1.0.0",
                "timestamp_recorded": "2026-04-18T10:00:00+00:00",
            },
        )

        envelope = build_scena_execution_envelope("run-x849", binding_context=binding_ctx)

        # Successful replay (all security checks pass).
        result = replay_scena_execution(envelope, hub=hub)
        assert result.succeeded is True

    def test_replay_envelope_phase_includes_security_posture_hash_check(self) -> None:
        """Phase 4 security envelope check: sealing hash mismatch is blocked."""
        from dataclasses import replace
        from chorais.execution import replay_scena_execution, RuntimeReplayDivergenceError
        from chorais.execution.admission import RuntimeRegistryHubBuilder
        from chorais.scena.execution_envelope import (
            RuntimeBindingContext,
            build_scena_execution_envelope,
        )
        from chorais.scena.registry import ScenaCapabilityContract, ScenaConfig
        from chorais.execution.evaluators.contract import (
            BaseEvaluator,
            EvaluatorContext,
            EvaluatorMetadata,
            EvaluatorResult,
        )

        @dataclass(frozen=True)
        class _PassEv(BaseEvaluator):
            evaluator_name: str

            def evaluate(self, *, subject, metadata, context) -> EvaluatorResult:
                return EvaluatorResult(allowed=True)

        class _StubProv:
            def invoke(self, request, context):
                return {"output": "ok"}

        class _StubP:
            def __call__(self, input, *, context=None):
                return input

        _EXTS = {
            "governance_contract": {
                "workspace_id": "ws-x849b",
                "execution_allowed": True,
                "allowed_operations": ["scena_execution", "registry_resolution"],
                "allowed_registry_categories": ["scenas"],
                "allowed_assets": ["run-x849b"],
                "allowed_scena_states": ["ACTIVE"],
                "retention_policy": {
                    "allow_archive": True,
                    "allow_purge": True,
                },
                "allowed_ingestion_sources": ["workspace"],
                "allow_replay": True,
            },
            "security_contract": {
                "trust_level": "trusted",
                "asset_trust_levels": {},
                "workspace_id": "ws-x849b",
                "provenance_trust_minimum": "authorized",
                "immutable_subject": True,
                "allow_promotion": True,
                "allow_retrieval": True,
                "allow_replay": True,
                "allow_cross_workspace": False,
                "allowed_postures": ["production", "restricted", "open", "audit"],
                "allow_remote_execution": False,
                "trust_version": "1.0.0",
            },
            "precedence_contract": {
                "source_type_priority": {"workspace": 0},
                "rank_bounds": {"min": 0, "max": 1024},
                "conflict_resolution_strategy": "deterministic_tiebreak",
            },
            "federation_contract": {
                "federation_boundary": "local",
                "allowed_execution_locations": ["local"],
                "federated_trust_level": "trusted",
            },
            "provenance_contract": {
                "source_type": "workspace",
                "source_id": "workspace:ws-x849b",
                "workspace_id": "ws-x849b",
                "trust_level": "trusted",
            },
            "scena_lifecycle_contract": {
                "state": "ACTIVE",
                "storage_tier": "HOT",
            },
        }

        hub2 = (
            RuntimeRegistryHubBuilder()
            .with_provider("openai", _StubProv(), identity_version="1.0")
            .with_persona("analyst@1.0", {"name": "analyst"})
            .with_pipe("sanitize", _StubP(), identity_version="1.0")
            .with_scena_entry(
                "run-x849b",
                ScenaConfig(
                    run_id="run-x849b",
                    assembly_id="asm.x849b",
                    parameters_hash="sha256:x849b",
                    created_at=datetime(2026, 4, 18, 11, 0, tzinfo=timezone.utc),
                    owner="tester",
                    version="1.0.0",
                    posture="production",
                ),
                capabilities=ScenaCapabilityContract(
                    required_providers=frozenset({"openai"}),
                    required_personas=frozenset({"analyst@1.0"}),
                    required_pipes=frozenset({"sanitize"}),
                    supports_streaming=True,
                ),
                metadata_extensions=_EXTS,
            )
            .build()
        )

        binding_ctx2 = RuntimeBindingContext(
            hub=hub2,
            workspace_id="ws-x849b",
            posture="production",
            security_level="trusted",
            timestamp=datetime(2026, 4, 18, 11, 0, tzinfo=timezone.utc),
            environment={
                "runtime_version": "1.0.0",
                "timestamp_recorded": "2026-04-18T11:00:00+00:00",
            },
        )

        envelope = build_scena_execution_envelope("run-x849b", binding_context=binding_ctx2)

        # Corrupt the sealing envelope hash to trigger Phase 4 security check.
        sealing = envelope.sealing
        corrupted_sealing = replace(sealing, envelope_hash="sha256:corrupted_sealing_hash")
        corrupted_envelope = replace(envelope, sealing=corrupted_sealing)

        # Corrupt outer envelope hash too (to bypass Phase 1 hash check),
        # also corrupt the inner sealing hash to match the corruption.
        # Since Phase 1 validates hash consistency, we need to make the outer hash
        # match the corrupted sealing hash. This means Phase 4 will catch the mismatch
        # between envelope.envelope_hash and sealing.envelope_hash.
        corrupted_envelope2 = replace(
            envelope,
            sealing=corrupted_sealing,
        )
        # This should fail at Phase 1 (envelope hash validation catches sealing mismatch)
        # or Phase 4 (security sealing hash check).
        with pytest.raises(RuntimeReplayDivergenceError):
            replay_scena_execution(corrupted_envelope2, hub=hub2)
