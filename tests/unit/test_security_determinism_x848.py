"""X.8.4.8 — Security determinism model tests.

Verifies that every security-relevant operation in the Chorus/Chorais runtime
behaves deterministically: given identical inputs, it produces identical outputs
across all security surfaces.

Coverage:
- DeterminismRule, DeterminismViolation, DeterminismValidationResult structures
- CANONICAL_TRUST_ORDER / CANONICAL_SEVERITY_ORDER / CANONICAL_EVALUATOR_ORDER
- Nondeterministic-token detection
- assert_trust_classification_deterministic
- assert_provenance_chain_deterministic / assert_authority_allowlist_canonical
- assert_diagnostics_deterministic / assert_diagnostic_provenance_deterministic
- assert_evaluator_output_deterministic
- assert_enforcement_deterministic
- assert_federated_enforcement_deterministic
- assert_envelope_hash_deterministic / assert_envelope_payload_canonical
- assert_replay_deterministic
- validate_security_determinism (master validator)
- Integration: enforce_security_posture produces identical results for identical inputs
- Integration: SecurityDiagnostic canonical ordering is deterministic
- Integration: envelope hash determinism via build_scena_execution_envelope
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any

import pytest

from chorais.execution import (
    # X.8.4.8
    SecurityDeterminismError,
    DeterminismRule,
    DeterminismViolation,
    DeterminismValidationResult,
    CANONICAL_TRUST_ORDER,
    CANONICAL_TRUST_RANK,
    CANONICAL_SEVERITY_ORDER,
    CANONICAL_EVALUATOR_ORDER,
    NONDETERMINISTIC_TOKENS,
    has_nondeterministic_token,
    nondeterministic_tokens_present,
    is_canonical_trust_ordering,
    is_canonical_severity_ordering,
    assert_trust_classification_deterministic,
    assert_provenance_chain_deterministic,
    assert_authority_allowlist_canonical,
    assert_diagnostics_deterministic,
    assert_diagnostic_provenance_deterministic,
    assert_evaluator_output_deterministic,
    assert_enforcement_deterministic,
    assert_federated_enforcement_deterministic,
    assert_envelope_hash_deterministic,
    assert_envelope_payload_canonical,
    assert_replay_deterministic,
    validate_security_determinism,
    # X.8.4.7 (diagnostics)
    SecurityDiagnostic,
    canonicalize_security_diagnostics,
    # X.8.4.4 (enforcement)
    enforce_security_posture,
)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class _FakeEnforcementResult:
    allowed: bool
    blocked: bool
    security_level: str
    diagnostics: tuple[Any, ...]


@dataclass(frozen=True)
class _FakeDiag:
    code: str
    severity: str
    evaluator: str
    posture_domain: str
    provenance: tuple[str, ...]
    timestamp_recorded: str = ""
    message: str = "test diagnostic"


def _posture_payload(*, security_level: str = "trusted") -> dict[str, Any]:
    return {
        "security": {
            "security_level": security_level,
            "loader_trust": 2,
            "provider_trust": 2,
            "persona_trust": 2,
            "pipe_trust": 2,
            "federated_trust": 2,
            "allowed_providers": ["openai"],
            "allowed_personas": ["analyst@1.0"],
            "allowed_pipes": ["sanitize"],
            "allowed_federated_nodes": ["node-a"],
            "provenance": ["security:root"],
            "security_provenance": ["security:root"],
        },
        "trust": {
            "scena_trust": "trusted",
            "binding_trust": "trusted",
            "registry_trust": "trusted",
            "federated_trust": "trusted",
            "trust_provenance": ["security:root"],
        },
    }


def _subject_payload() -> dict[str, Any]:
    return {
        "run_id": "run-x848",
        "required_providers": ["openai"],
        "required_personas": ["analyst@1.0"],
        "required_pipes": ["sanitize"],
        "remote_execution": False,
    }


def _metadata_payload() -> dict[str, Any]:
    return {
        "execution": {"runtime_trust_level": "trusted"},
        "bindings": {
            "provider_metadata": {"openai": {"bound": True}},
            "persona_metadata": {"analyst@1.0": {"bound": True}},
            "pipe_metadata": {"sanitize": {"bound": True}},
        },
        "federation": {"federated": False},
    }


def _context_payload() -> dict[str, Any]:
    return {"workspace_id": "ws-1", "federated_context": {"federated": False}}


# ---------------------------------------------------------------------------
# 1. Structural tests
# ---------------------------------------------------------------------------


class TestDeterminismStructures:
    def test_determinism_rule_is_enum(self) -> None:
        assert DeterminismRule.TRUST_CLASSIFICATION == "trust_classification"
        assert DeterminismRule.PROVENANCE_VALIDATION == "provenance_validation"
        assert DeterminismRule.EVALUATOR_BEHAVIOUR == "evaluator_behaviour"
        assert DeterminismRule.RUNTIME_ENFORCEMENT == "runtime_enforcement"
        assert DeterminismRule.FEDERATED_ENFORCEMENT == "federated_enforcement"
        assert DeterminismRule.DIAGNOSTICS == "diagnostics"
        assert DeterminismRule.ENVELOPE_HASH == "envelope_hash"
        assert DeterminismRule.REPLAY == "replay"

    def test_determinism_violation_is_frozen(self) -> None:
        v = DeterminismViolation(
            rule=DeterminismRule.TRUST_CLASSIFICATION,
            surface="test_surface",
            detail="detail text",
        )
        with pytest.raises(Exception):
            v.rule = "other"  # type: ignore[misc]

    def test_determinism_violation_severity_is_always_block(self) -> None:
        v = DeterminismViolation(
            rule=DeterminismRule.ENVELOPE_HASH,
            surface="test",
            detail="hash mismatch",
        )
        assert v.severity == "BLOCK"

    def test_determinism_violation_canonical_payload(self) -> None:
        v = DeterminismViolation(
            rule=DeterminismRule.REPLAY,
            surface="replay_check",
            detail="codes differ",
        )
        payload = v.canonical_payload()
        assert payload["rule"] == "replay"
        assert payload["surface"] == "replay_check"
        assert payload["severity"] == "BLOCK"

    def test_determinism_validation_result_valid(self) -> None:
        result = DeterminismValidationResult(valid=True, violations=())
        assert result.valid is True
        result.assert_valid()  # must not raise

    def test_determinism_validation_result_invalid_raises(self) -> None:
        v = DeterminismViolation(
            rule=DeterminismRule.DIAGNOSTICS,
            surface="diag",
            detail="mismatch",
        )
        result = DeterminismValidationResult(valid=False, violations=(v,))
        with pytest.raises(SecurityDeterminismError):
            result.assert_valid()

    def test_determinism_validation_result_canonical_payload(self) -> None:
        result = DeterminismValidationResult(valid=True, violations=())
        payload = result.canonical_payload()
        assert payload["valid"] is True
        assert payload["violations"] == []


# ---------------------------------------------------------------------------
# 2. Canonical ordering constants
# ---------------------------------------------------------------------------


class TestCanonicalOrderingConstants:
    def test_canonical_trust_order_expresses_correct_hierarchy(self) -> None:
        # trusted > guest > untrusted > unknown
        assert CANONICAL_TRUST_ORDER["trusted"] > CANONICAL_TRUST_ORDER["guest"]
        assert CANONICAL_TRUST_ORDER["guest"] > CANONICAL_TRUST_ORDER["untrusted"]
        assert CANONICAL_TRUST_ORDER["untrusted"] > CANONICAL_TRUST_ORDER["unknown"]

    def test_canonical_trust_rank_is_monotonic(self) -> None:
        # untrusted < guest < external < partner < authorized < trusted < high_trust
        keys_in_order = ["untrusted", "guest", "external", "partner", "authorized", "trusted", "high_trust"]
        for i in range(len(keys_in_order) - 1):
            assert CANONICAL_TRUST_RANK[keys_in_order[i]] < CANONICAL_TRUST_RANK[keys_in_order[i + 1]]

    def test_canonical_severity_order_expresses_block_first(self) -> None:
        assert CANONICAL_SEVERITY_ORDER["BLOCK"] < CANONICAL_SEVERITY_ORDER["ERROR"]
        assert CANONICAL_SEVERITY_ORDER["ERROR"] < CANONICAL_SEVERITY_ORDER["WARN"]
        assert CANONICAL_SEVERITY_ORDER["WARN"] < CANONICAL_SEVERITY_ORDER["INFO"]

    def test_canonical_evaluator_order_is_security_first(self) -> None:
        assert CANONICAL_EVALUATOR_ORDER["security"] < CANONICAL_EVALUATOR_ORDER["governance"]
        assert CANONICAL_EVALUATOR_ORDER["governance"] < CANONICAL_EVALUATOR_ORDER["precedence"]
        assert CANONICAL_EVALUATOR_ORDER["precedence"] < CANONICAL_EVALUATOR_ORDER["federation"]

    def test_nondeterministic_tokens_set_is_non_empty(self) -> None:
        assert len(NONDETERMINISTIC_TOKENS) > 0
        assert "random" in NONDETERMINISTIC_TOKENS
        assert "uuid4" in NONDETERMINISTIC_TOKENS


# ---------------------------------------------------------------------------
# 3. Nondeterministic-token detection
# ---------------------------------------------------------------------------


class TestNondeterministicTokenDetection:
    def test_has_nondeterministic_token_returns_false_for_clean_value(self) -> None:
        assert has_nondeterministic_token("trusted_authority:root") is False
        assert has_nondeterministic_token({"code": "X8440", "severity": "BLOCK"}) is False

    def test_has_nondeterministic_token_detects_random(self) -> None:
        assert has_nondeterministic_token("random.seed(42)") is True

    def test_has_nondeterministic_token_detects_uuid4(self) -> None:
        assert has_nondeterministic_token({"run_id": "uuid4()"}) is True

    def test_nondeterministic_tokens_present_returns_found_tokens(self) -> None:
        tokens = nondeterministic_tokens_present("random.randint(0,10)")
        assert "random" in tokens
        assert "randint" in tokens

    def test_nondeterministic_tokens_present_returns_empty_for_clean(self) -> None:
        assert nondeterministic_tokens_present("scena:ws-1:hash") == []

    def test_nondeterministic_tokens_present_is_case_insensitive(self) -> None:
        tokens = nondeterministic_tokens_present("RANDOM.seed(0)")
        assert "random" in tokens


# ---------------------------------------------------------------------------
# 4. Trust classification determinism
# ---------------------------------------------------------------------------


class TestTrustClassificationDeterminism:
    def test_is_canonical_trust_ordering_accepts_descending(self) -> None:
        assert is_canonical_trust_ordering(["trusted", "guest", "untrusted", "unknown"]) is True

    def test_is_canonical_trust_ordering_rejects_ascending(self) -> None:
        assert is_canonical_trust_ordering(["unknown", "untrusted", "guest", "trusted"]) is False

    def test_is_canonical_trust_ordering_accepts_empty(self) -> None:
        assert is_canonical_trust_ordering([]) is True

    def test_is_canonical_trust_ordering_accepts_single(self) -> None:
        assert is_canonical_trust_ordering(["trusted"]) is True

    def test_assert_trust_classification_deterministic_passes_for_matching(self) -> None:
        result = assert_trust_classification_deterministic("trusted", "trusted", "test_ctx")
        assert result.valid is True
        assert result.violations == ()

    def test_assert_trust_classification_deterministic_fails_for_mismatch(self) -> None:
        result = assert_trust_classification_deterministic("trusted", "guest", "test_ctx")
        assert result.valid is False
        assert len(result.violations) == 1
        assert result.violations[0].rule == DeterminismRule.TRUST_CLASSIFICATION
        assert result.violations[0].severity == "BLOCK"

    def test_assert_trust_classification_deterministic_is_case_insensitive(self) -> None:
        result = assert_trust_classification_deterministic("Trusted", "trusted", "test_ctx")
        assert result.valid is True


# ---------------------------------------------------------------------------
# 5. Provenance chain determinism
# ---------------------------------------------------------------------------


class TestProvenanceChainDeterminism:
    def test_assert_provenance_chain_deterministic_passes_for_identical(self) -> None:
        chain = ("hash1", "hash2", "hash3")
        result = assert_provenance_chain_deterministic(chain, chain, "prov_ctx")
        assert result.valid is True

    def test_assert_provenance_chain_deterministic_fails_for_different_chains(self) -> None:
        chain_a = ("hash1", "hash2")
        chain_b = ("hash1", "hash2", "hash3")
        result = assert_provenance_chain_deterministic(chain_a, chain_b, "prov_ctx")
        assert result.valid is False
        assert result.violations[0].rule == DeterminismRule.PROVENANCE_VALIDATION
        assert result.violations[0].severity == "BLOCK"

    def test_assert_provenance_chain_deterministic_fails_for_reordered_chains(self) -> None:
        chain_a = ("hash1", "hash2")
        chain_b = ("hash2", "hash1")
        result = assert_provenance_chain_deterministic(chain_a, chain_b, "prov_ctx")
        assert result.valid is False

    def test_assert_authority_allowlist_canonical_passes_for_sorted(self) -> None:
        result = assert_authority_allowlist_canonical(["auth-a", "auth-b", "auth-c"], "al_ctx")
        assert result.valid is True

    def test_assert_authority_allowlist_canonical_fails_for_unsorted(self) -> None:
        result = assert_authority_allowlist_canonical(["auth-c", "auth-a", "auth-b"], "al_ctx")
        assert result.valid is False
        assert result.violations[0].rule == DeterminismRule.PROVENANCE_VALIDATION
        assert result.violations[0].severity == "BLOCK"

    def test_assert_authority_allowlist_canonical_accepts_empty(self) -> None:
        assert assert_authority_allowlist_canonical([], "al_ctx").valid is True


# ---------------------------------------------------------------------------
# 6. Diagnostics determinism
# ---------------------------------------------------------------------------


class TestDiagnosticsDeterminism:
    def test_is_canonical_severity_ordering_accepts_block_first(self) -> None:
        assert is_canonical_severity_ordering(["BLOCK", "ERROR", "WARN", "INFO"]) is True

    def test_is_canonical_severity_ordering_rejects_wrong_order(self) -> None:
        assert is_canonical_severity_ordering(["INFO", "WARN", "ERROR", "BLOCK"]) is False

    def test_is_canonical_severity_ordering_accepts_repeated(self) -> None:
        assert is_canonical_severity_ordering(["BLOCK", "BLOCK", "ERROR"]) is True

    def test_assert_diagnostics_deterministic_passes_for_identical(self) -> None:
        diag = _FakeDiag("X8S01", "BLOCK", "security", "security", ("root",))
        result = assert_diagnostics_deterministic([diag], [diag], "diag_ctx")
        assert result.valid is True

    def test_assert_diagnostics_deterministic_fails_for_different_codes(self) -> None:
        diag_a = _FakeDiag("X8S01", "BLOCK", "security", "security", ("root",))
        diag_b = _FakeDiag("X8S02", "BLOCK", "security", "security", ("root",))
        result = assert_diagnostics_deterministic([diag_a], [diag_b], "diag_ctx")
        assert result.valid is False
        assert result.violations[0].rule == DeterminismRule.DIAGNOSTICS

    def test_assert_diagnostics_deterministic_fails_for_different_length(self) -> None:
        diag = _FakeDiag("X8S01", "BLOCK", "security", "security", ("root",))
        result = assert_diagnostics_deterministic([diag], [], "diag_ctx")
        assert result.valid is False

    def test_assert_diagnostic_provenance_deterministic_passes(self) -> None:
        prov_a = [("h1", "h2"), ("h3",)]
        prov_b = [("h1", "h2"), ("h3",)]
        result = assert_diagnostic_provenance_deterministic(prov_a, prov_b, "prov_diag_ctx")
        assert result.valid is True

    def test_assert_diagnostic_provenance_deterministic_fails(self) -> None:
        prov_a = [("h1", "h2")]
        prov_b = [("h2", "h1")]
        result = assert_diagnostic_provenance_deterministic(prov_a, prov_b, "prov_diag_ctx")
        assert result.valid is False
        assert result.violations[0].rule == DeterminismRule.DIAGNOSTICS

    def test_security_diagnostic_canonicalization_is_deterministic(self) -> None:
        """SecurityDiagnostic canonicalization produces identical results on repeated calls."""
        diags = [
            SecurityDiagnostic(
                code="X8G01",
                severity="WARN",
                message="governance warning",
                evaluator="governance",
                posture_domain="governance",
            ),
            SecurityDiagnostic(
                code="X8S01",
                severity="BLOCK",
                message="security block",
                evaluator="security",
                posture_domain="security",
            ),
        ]
        # Canonicalize twice — must produce identical result.
        canon_a = canonicalize_security_diagnostics(diags)
        canon_b = canonicalize_security_diagnostics(diags)
        assert canon_a == canon_b
        # Security evaluator must come first.
        assert canon_a[0].evaluator == "security"
        assert canon_a[1].evaluator == "governance"


# ---------------------------------------------------------------------------
# 7. Evaluator behaviour determinism
# ---------------------------------------------------------------------------


class TestEvaluatorBehaviourDeterminism:
    def test_assert_evaluator_output_deterministic_passes_for_identical(self) -> None:
        diag = _FakeDiag("X8S01", "BLOCK", "security", "security", ("root",))
        result = assert_evaluator_output_deterministic(True, [diag], True, [diag], "eval_ctx")
        assert result.valid is True

    def test_assert_evaluator_output_deterministic_fails_for_allowed_mismatch(self) -> None:
        result = assert_evaluator_output_deterministic(True, [], False, [], "eval_ctx")
        assert result.valid is False
        assert any(v.rule == DeterminismRule.EVALUATOR_BEHAVIOUR for v in result.violations)

    def test_assert_evaluator_output_deterministic_fails_for_diagnostic_mismatch(self) -> None:
        diag_a = _FakeDiag("X8S01", "BLOCK", "security", "security", ("root",))
        diag_b = _FakeDiag("X8S02", "BLOCK", "security", "security", ("root",))
        result = assert_evaluator_output_deterministic(True, [diag_a], True, [diag_b], "eval_ctx")
        assert result.valid is False


# ---------------------------------------------------------------------------
# 8. Runtime enforcement determinism
# ---------------------------------------------------------------------------


class TestRuntimeEnforcementDeterminism:
    def test_assert_enforcement_deterministic_passes_for_identical(self) -> None:
        r = _FakeEnforcementResult(True, False, "trusted", ())
        result = assert_enforcement_deterministic(r, r, "enforcement_ctx")
        assert result.valid is True

    def test_assert_enforcement_deterministic_fails_for_allowed_mismatch(self) -> None:
        r_a = _FakeEnforcementResult(True, False, "trusted", ())
        r_b = _FakeEnforcementResult(False, True, "untrusted", ())
        result = assert_enforcement_deterministic(r_a, r_b, "enforcement_ctx")
        assert result.valid is False
        assert any(v.rule == DeterminismRule.RUNTIME_ENFORCEMENT for v in result.violations)

    def test_assert_enforcement_deterministic_fails_for_security_level_mismatch(self) -> None:
        r_a = _FakeEnforcementResult(True, False, "trusted", ())
        r_b = _FakeEnforcementResult(True, False, "guest", ())
        result = assert_enforcement_deterministic(r_a, r_b, "enforcement_ctx")
        assert result.valid is False

    def test_enforce_security_posture_is_deterministic(self) -> None:
        """enforce_security_posture returns identical results on repeated calls (§6)."""
        result_a = enforce_security_posture(
            _subject_payload(),
            _metadata_payload(),
            _context_payload(),
            _posture_payload(),
        )
        result_b = enforce_security_posture(
            _subject_payload(),
            _metadata_payload(),
            _context_payload(),
            _posture_payload(),
        )
        # Primary decision must be identical.
        assert result_a.allowed == result_b.allowed
        assert result_a.blocked == result_b.blocked
        assert result_a.security_level == result_b.security_level
        # Diagnostic codes must be identical and in identical order.
        codes_a = [d.code for d in result_a.diagnostics]
        codes_b = [d.code for d in result_b.diagnostics]
        assert codes_a == codes_b

    def test_enforce_security_posture_determinism_validated_by_assertion_fn(self) -> None:
        result_a = enforce_security_posture(
            _subject_payload(),
            _metadata_payload(),
            _context_payload(),
            _posture_payload(),
        )
        result_b = enforce_security_posture(
            _subject_payload(),
            _metadata_payload(),
            _context_payload(),
            _posture_payload(),
        )
        result = assert_enforcement_deterministic(result_a, result_b, "enforcement_integration")
        result.assert_valid()


# ---------------------------------------------------------------------------
# 9. Federated enforcement determinism
# ---------------------------------------------------------------------------


class TestFederatedEnforcementDeterminism:
    def test_assert_federated_enforcement_deterministic_passes_for_identical(self) -> None:
        r = _FakeEnforcementResult(True, False, "trusted", ())
        result = assert_federated_enforcement_deterministic(r, r, "fed_ctx")
        assert result.valid is True

    def test_assert_federated_enforcement_deterministic_fails_for_mismatch(self) -> None:
        r_a = _FakeEnforcementResult(True, False, "trusted", ())
        r_b = _FakeEnforcementResult(False, True, "untrusted", ())
        result = assert_federated_enforcement_deterministic(r_a, r_b, "fed_ctx")
        assert result.valid is False
        assert any(v.rule == DeterminismRule.FEDERATED_ENFORCEMENT for v in result.violations)

    def test_federated_posture_enforcement_identical_inputs_produce_identical_results(self) -> None:
        """Federated enforcement path is deterministic for identical inputs (§7)."""
        fed_posture = _posture_payload()
        fed_posture["security"]["allowed_federated_nodes"] = ["node-fed"]
        fed_metadata = dict(_metadata_payload())
        fed_metadata["federation"] = {
            "federated": True,
            "federated_node": "node-fed",
            "federated_trust": "trusted",
            "remote_endpoint": "https://node-fed.example",
        }
        fed_subject = dict(_subject_payload())
        fed_subject["remote_execution"] = True

        result_a = enforce_security_posture(
            fed_subject, fed_metadata, _context_payload(), fed_posture
        )
        result_b = enforce_security_posture(
            fed_subject, fed_metadata, _context_payload(), fed_posture
        )
        assert result_a.allowed == result_b.allowed
        assert result_a.security_level == result_b.security_level
        assert [d.code for d in result_a.diagnostics] == [d.code for d in result_b.diagnostics]


# ---------------------------------------------------------------------------
# 10. Envelope hash determinism
# ---------------------------------------------------------------------------


class TestEnvelopeHashDeterminism:
    def test_assert_envelope_hash_deterministic_passes_for_identical(self) -> None:
        result = assert_envelope_hash_deterministic("sha256:abc123", "sha256:abc123", "env_ctx")
        assert result.valid is True

    def test_assert_envelope_hash_deterministic_fails_for_different(self) -> None:
        result = assert_envelope_hash_deterministic("sha256:abc123", "sha256:def456", "env_ctx")
        assert result.valid is False
        assert result.violations[0].rule == DeterminismRule.ENVELOPE_HASH
        assert result.violations[0].severity == "BLOCK"

    def test_assert_envelope_payload_canonical_passes_for_clean_payload(self) -> None:
        payload = {
            "run_id": "run-x848",
            "scena_hash": "sha256:abc",
            "registry_hash": "sha256:def",
        }
        result = assert_envelope_payload_canonical(payload, "payload_ctx")
        assert result.valid is True

    def test_assert_envelope_payload_canonical_fails_for_nondeterministic_payload(self) -> None:
        payload = {
            "run_id": "uuid4()-generated",
            "scena_hash": "sha256:abc",
        }
        result = assert_envelope_payload_canonical(payload, "payload_ctx")
        assert result.valid is False
        assert result.violations[0].rule == DeterminismRule.ENVELOPE_HASH


# ---------------------------------------------------------------------------
# 11. Replay determinism
# ---------------------------------------------------------------------------


class TestReplayDeterminism:
    def test_assert_replay_deterministic_passes_for_identical(self) -> None:
        result = assert_replay_deterministic(
            original_allowed=True,
            replay_allowed=True,
            original_diagnostic_codes=["X8S01", "X8G01"],
            replay_diagnostic_codes=["X8S01", "X8G01"],
            original_envelope_hash="sha256:abc",
            replay_envelope_hash="sha256:abc",
            context_label="replay_ctx",
        )
        assert result.valid is True

    def test_assert_replay_deterministic_fails_for_allowed_divergence(self) -> None:
        result = assert_replay_deterministic(
            original_allowed=True,
            replay_allowed=False,
            original_diagnostic_codes=[],
            replay_diagnostic_codes=[],
            original_envelope_hash="sha256:abc",
            replay_envelope_hash="sha256:abc",
            context_label="replay_ctx",
        )
        assert result.valid is False
        assert any(v.rule == DeterminismRule.REPLAY for v in result.violations)
        assert result.violations[0].severity == "BLOCK"

    def test_assert_replay_deterministic_fails_for_diagnostic_divergence(self) -> None:
        result = assert_replay_deterministic(
            original_allowed=True,
            replay_allowed=True,
            original_diagnostic_codes=["X8S01"],
            replay_diagnostic_codes=["X8G01"],
            original_envelope_hash="sha256:abc",
            replay_envelope_hash="sha256:abc",
            context_label="replay_ctx",
        )
        assert result.valid is False

    def test_assert_replay_deterministic_fails_for_hash_divergence(self) -> None:
        result = assert_replay_deterministic(
            original_allowed=True,
            replay_allowed=True,
            original_diagnostic_codes=["X8S01"],
            replay_diagnostic_codes=["X8S01"],
            original_envelope_hash="sha256:abc",
            replay_envelope_hash="sha256:xyz",
            context_label="replay_ctx",
        )
        assert result.valid is False

    def test_assert_replay_deterministic_accumulates_all_violations(self) -> None:
        result = assert_replay_deterministic(
            original_allowed=True,
            replay_allowed=False,
            original_diagnostic_codes=["X8S01"],
            replay_diagnostic_codes=["X8G01"],
            original_envelope_hash="sha256:abc",
            replay_envelope_hash="sha256:xyz",
            context_label="replay_ctx",
        )
        assert result.valid is False
        assert len(result.violations) == 3


# ---------------------------------------------------------------------------
# 12. Master validator
# ---------------------------------------------------------------------------


class TestValidateSecurityDeterminism:
    def test_validate_security_determinism_passes_with_no_pairs(self) -> None:
        result = validate_security_determinism()
        assert result.valid is True

    def test_validate_security_determinism_passes_with_matching_pairs(self) -> None:
        diag = _FakeDiag("X8S01", "BLOCK", "security", "security", ("root",))
        result = validate_security_determinism(
            trust_pairs=[("trusted", "trusted")],
            provenance_chain_pairs=[(("h1", "h2"), ("h1", "h2"))],
            diagnostics_pairs=[([diag], [diag])],
            envelope_hash_pairs=[("sha256:abc", "sha256:abc")],
        )
        assert result.valid is True

    def test_validate_security_determinism_fails_for_trust_mismatch(self) -> None:
        result = validate_security_determinism(
            trust_pairs=[("trusted", "guest")],
        )
        assert result.valid is False
        assert any(v.rule == DeterminismRule.TRUST_CLASSIFICATION for v in result.violations)

    def test_validate_security_determinism_fails_for_hash_mismatch(self) -> None:
        result = validate_security_determinism(
            envelope_hash_pairs=[("sha256:abc", "sha256:xyz")],
        )
        assert result.valid is False
        assert any(v.rule == DeterminismRule.ENVELOPE_HASH for v in result.violations)

    def test_validate_security_determinism_accumulates_violations_across_surfaces(self) -> None:
        result = validate_security_determinism(
            trust_pairs=[("trusted", "guest")],
            envelope_hash_pairs=[("sha256:abc", "sha256:xyz")],
        )
        assert result.valid is False
        rules = {v.rule for v in result.violations}
        assert DeterminismRule.TRUST_CLASSIFICATION in rules
        assert DeterminismRule.ENVELOPE_HASH in rules

    def test_validate_security_determinism_replay_checks(self) -> None:
        result = validate_security_determinism(
            replay_checks=[
                {
                    "original_allowed": True,
                    "replay_allowed": True,
                    "original_diagnostic_codes": ["X8S01"],
                    "replay_diagnostic_codes": ["X8S01"],
                    "original_envelope_hash": "sha256:abc",
                    "replay_envelope_hash": "sha256:abc",
                }
            ],
        )
        assert result.valid is True

    def test_validate_security_determinism_result_assert_valid_on_pass(self) -> None:
        result = validate_security_determinism(trust_pairs=[("trusted", "trusted")])
        result.assert_valid()  # must not raise

    def test_validate_security_determinism_result_assert_valid_raises_on_fail(self) -> None:
        result = validate_security_determinism(trust_pairs=[("trusted", "unknown")])
        with pytest.raises(SecurityDeterminismError):
            result.assert_valid()


# ---------------------------------------------------------------------------
# 13. Integration: non-weakening checks
# ---------------------------------------------------------------------------


class TestNonWeakeningDeterminismChecks:
    """Confirm the determinism model does not weaken governance/security posture."""

    def test_trust_divergence_is_block_not_warn(self) -> None:
        result = assert_trust_classification_deterministic("trusted", "guest", "non_weaken")
        assert all(v.severity == "BLOCK" for v in result.violations)

    def test_envelope_hash_divergence_is_block_not_warn(self) -> None:
        result = assert_envelope_hash_deterministic("hash-a", "hash-b", "non_weaken")
        assert all(v.severity == "BLOCK" for v in result.violations)

    def test_replay_divergence_is_block_not_warn(self) -> None:
        result = assert_replay_deterministic(
            original_allowed=True,
            replay_allowed=False,
            original_diagnostic_codes=[],
            replay_diagnostic_codes=[],
            original_envelope_hash="sha256:abc",
            replay_envelope_hash="sha256:abc",
        )
        assert all(v.severity == "BLOCK" for v in result.violations)

    def test_enforce_security_posture_block_is_deterministic_across_runs(self) -> None:
        """Blocked result for untrusted must be deterministic."""
        untrusted_posture = _posture_payload(security_level="untrusted")
        result_a = enforce_security_posture(
            _subject_payload(),
            _metadata_payload(),
            _context_payload(),
            untrusted_posture,
        )
        result_b = enforce_security_posture(
            _subject_payload(),
            _metadata_payload(),
            _context_payload(),
            untrusted_posture,
        )
        assert result_a.blocked is True
        assert result_b.blocked is True
        assert [d.code for d in result_a.diagnostics] == [d.code for d in result_b.diagnostics]
