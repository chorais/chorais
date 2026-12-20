"""WS-7 M2 canonical error taxonomy acceptance fixtures (W7-M2-F01..F36).

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS7-M2-CANONICAL-ERROR-TAXONOMY-
IMPLEMENTATION-AND-ACCEPTANCE-COMMISSION-01 (§16, §17): 36 individually
evidenced executable fixtures across six groups, plus the 14 mandatory
negative-path demonstrations of §17 (embedded in the fixtures and marked
``NEG`` in assertion comments):

A. Canonical taxonomy (F01..F06)
B. Severity (F07..F12)
C. CanonicalError conversion (F13..F18)
D. X5 and SCENA identity (F19..F24)
E. MCP raw identity (F25..F30)
F. Governance, replay and compatibility (F31..F36)

Where a fixture covers several codes, each code is asserted individually
(commission §16). Negative-path tests fail with explicit machine-readable
classifications; no fixture passes through silent fallback. Fixtures F19..F24
run the real canonicalisation pass and serialisation surfaces; component-only
evidence is never substituted where a canonical surface is required.
"""

from __future__ import annotations

import unittest
from typing import Any

from chorais.providers.models import ProviderErrorType  # noqa: F401  (vocabulary existence)
from chorais.runtime.accepted_output_journal import (
    AcceptedOutputJournal,
    JournalConflictError,
    build_accepted_output_record,
    output_digest,
)
from chorais.runtime.error_registry import (
    CANONICAL_ERROR_TAXONOMY,
    CanonicalErrorFamily,
    TaxonomyEntry,
    WS7_CANONICAL_ERROR_ALIASES,
    WS7_CANONICAL_ERROR_FAMILIES,
    WS7_DIAGNOSTIC_VOCABULARIES,
    WS7_ERROR_TAXONOMY_SCHEMA_VERSION,
    WS7_GOVERNANCE_FATAL_CODES,
    WS7_MCP_RAW_ALIASES,
    WS7_ORCHESTRATION_CLASSIFICATION_CODES,
    WS7_PASS_SCOPED_MULTI_OWNER_ALIASES,
    WS7_RUNTIME_ERROR_CODES,
    WS7_SCENA_PASS_ALIASES,
    WS7_SEVERITY_V5_VOCABULARY,
    WS7_TYPED_ERROR_CLASS_ALIASES,
    WS7_X5_TAXONOMY_CODES,
    canonical_family_for_code,
    classify_recoverability,
    describe_canonical_error,
    taxonomy_entry_for_code,
    validate_taxonomy,
    validate_taxonomy_entries,
)
from chorais.runtime.errors import GovernanceBlockedError
from chorais.runtime.mcp.errors import MCPIntegrationError, build_mcp_error, map_mcp_error
from chorais.runtime.mcp.unified_error_mapping import (
    MCPErrorCodeMapping,
    UnifiedMCPError,
    UnifiedMCPErrorBuilder,
    _compute_trace_hash as trace_hash,
)
from chorais.runtime.replay_contract import ReplayFailureType
from chorais.runtime.runtime_classes import CanonicalError as RuntimeCanonicalError
from chorais.scena.canonical import (
    CanonicalError as ScenaCanonicalError,
    runtime_canonical_error_to_scena,
    scena_canonical_error_to_runtime,
)
from chorais.scena.canonicalisation.api import canonicalise
from chorais.scena.canonicalisation.context import CanonicalisationContext

from chorais.scena.canonicalisation.passes.error_normalisation import (
    ErrorNormalisationPass,
    WS7_IDENTITY_CLASSIFICATION_SIDECAR_KEY,
    WS7_ORIGINAL_CODE_SIDECAR_KEY,
    WS7_ORIGINAL_SEVERITY_SIDECAR_KEY,
    WS7_X5_KNOWN_CODES,
)
from chorais.scena.canonicalisation.passes.metadata_normalisation import MetadataNormalisationPass
from chorais.scena.canonicalisation.passes.stage_normalisation import StageNormalisationPass
from chorais.scena.canonicalisation.passes.trace_normalisation import TraceNormalisationPass
from chorais.scena.canonicalisation.passes.transition_normalisation import TransitionNormalisationPass
from chorais.scena.canonicalisation.serialisation import deserialise, serialise
from chorais.scena.errors import (
    SEVERITY_V4_TO_V5,
    SEVERITY_V5_TO_V4,
    severity_v4_to_v5,
    severity_v5_to_v4,
)
from chorais.scena.expansion.errors import ExpansionError
from chorais.scena.expansion.model import ExpandedScena, ExpandedStage



# ---------------------------------------------------------------------------
# Shared helpers
# ---------------------------------------------------------------------------


def _normalise_expected(value: Any) -> Any:
    """Mirror the canonical carrier's deterministic value normalisation."""
    from chorais.scena.canonical import _normalize_value

    return _normalize_value(value)


def _expanded_with_errors(errors: tuple[ExpansionError, ...]) -> ExpandedScena:
    return ExpandedScena(
        name="errors_demo",
        stages=(ExpandedStage(name="extract", type="python"),),
        transitions=(),
        errors=errors,
    )


def _canonicalise_errors(errors: tuple[ExpansionError, ...]) -> list[ScenaCanonicalError]:
    expanded = _expanded_with_errors(errors)
    ctx = CanonicalisationContext(expanded=expanded)
    StageNormalisationPass().run(ctx)
    TransitionNormalisationPass().run(ctx)
    MetadataNormalisationPass().run(ctx)
    TraceNormalisationPass().run(ctx)
    ErrorNormalisationPass().run(ctx)
    return list(ctx.canon_errors)


class _DuplicateOwnerMapping:
    """Mapping shim that yields a duplicate canonical owner (fixture F06)."""

    def __init__(self, pairs: list[tuple[str, Any]]) -> None:
        self._pairs = pairs

    def items(self):  # noqa: ANN201
        return iter(self._pairs)


def _valid_entry(code: str) -> TaxonomyEntry:
    return {
        "canonical_code": code,
        "original_code": None,
        "family": "validation_authoring",
        "category": "test",
        "origin_subsystem": "test",
        "severity": "error",
        "recoverability": "undetermined",
        "terminality": "undetermined",
        "governance_effect": "none",
        "handler_eligibility": "undetermined",
        "legacy_aliases": (),
        "evidence_source": "fixture",
        "schema_version": WS7_ERROR_TAXONOMY_SCHEMA_VERSION,
    }


def _mcp_builder_error(raw: str | None) -> UnifiedMCPError:
    return UnifiedMCPErrorBuilder.build(
        raw_error_code=raw if raw is not None else "timeout",
        message="m",
        provider_id="p",
        model_id="model",
        stage_id="stage_1",
        tool_id="tool",
        metadata={},
    )


# ---------------------------------------------------------------------------
# Group A — canonical taxonomy (F01..F06)
# ---------------------------------------------------------------------------


class TestM2CanonicalTaxonomy(unittest.TestCase):
    def test_f01_existing_runtime_canonical_code_identity_preserved(self) -> None:
        # Every extracted runtime-family code is a recorded canonical owner.
        missing = sorted(WS7_RUNTIME_ERROR_CODES - set(CANONICAL_ERROR_TAXONOMY))
        self.assertEqual(missing, [])
        spot_checks = [
            "runtime.provider.unreachable",
            "runtime.stage.persona_execution_failed",
            "runtime.policy.provider_disallowed",
            "runtime_admissibility.governance_block",
            "runtime_ceilings.recursion_depth_exceeded",
            "runtime_failure.identity_propagation_failed",
            "runtime_provider_capabilities.model_family_not_allowed",
        ]
        for code in spot_checks:
            described = describe_canonical_error(code)
            self.assertEqual(described["identity_classification"], "canonical", code)
            self.assertIsNotNone(described["taxonomy_entry"], code)
            entry = described["taxonomy_entry"]
            self.assertEqual(entry["canonical_code"], code)
            self.assertIn(entry["family"], WS7_CANONICAL_ERROR_FAMILIES)
            self.assertEqual(entry["schema_version"], WS7_ERROR_TAXONOMY_SCHEMA_VERSION)
        # Identity is preserved verbatim (no rewriting, no aliasing).
        self.assertEqual(
            taxonomy_entry_for_code("runtime.provider.unreachable")["canonical_code"],
            "runtime.provider.unreachable",
        )

    def test_f02_legacy_diagnostic_code_mapped(self) -> None:
        # X5 diagnostics resolve as Layer B identities, and the SCENA alias
        # targets carry the original diagnostic code explicitly.
        for code in sorted(WS7_X5_TAXONOMY_CODES):
            entry = taxonomy_entry_for_code(code)
            self.assertIsNotNone(entry, code)
            self.assertEqual(entry["canonical_code"], code)
        entry = taxonomy_entry_for_code("SCENA_METADATA_TYPE_MISMATCH")
        self.assertEqual(entry["original_code"], "X5-VAL-002")
        described = describe_canonical_error("SCENA_STAGE_CONFIG_MISSING_REQUIRED")
        self.assertEqual(described["identity_classification"], "canonical")
        self.assertEqual(described["taxonomy_entry"]["original_code"], "X5-VAL-001")

    def test_f03_two_aliases_for_one_canonical_code(self) -> None:
        # One canonical owner, multiple legacy diagnostic aliases (MCP raws).
        self.assertEqual(
            taxonomy_entry_for_code("runtime.schema.invalid_envelope")["legacy_aliases"],
            ("invalid_envelope", "malformed_envelope"),
        )
        # The alias record is grounded in the live MCP mapping table.
        self.assertEqual(
            MCPErrorCodeMapping.MAPPINGS["invalid_envelope"][0],
            "runtime.schema.invalid_envelope",
        )
        self.assertEqual(
            MCPErrorCodeMapping.MAPPINGS["malformed_envelope"][0],
            "runtime.schema.invalid_envelope",
        )
        # And the lexicon records exactly one owner for the canonical code.
        owners = [c for c in CANONICAL_ERROR_TAXONOMY if c == "runtime.schema.invalid_envelope"]
        self.assertEqual(len(owners), 1)
        self.assertEqual(validate_taxonomy(), ())

    def test_f04_unknown_canonical_code_explicit_unknown(self) -> None:
        # NEG-02: unknown codes are classified explicitly; nothing is fabricated.
        described = describe_canonical_error("runtime.does.not.exist.anywhere")
        self.assertEqual(described["identity_classification"], "unknown_unmapped")
        self.assertIsNone(described["taxonomy_entry"])
        self.assertIsNone(described["family"])
        self.assertIsNone(taxonomy_entry_for_code("runtime.does.not.exist.anywhere"))
        self.assertIsNone(canonical_family_for_code("runtime.does.not.exist.anywhere"))

    def test_f05_error_registry_recoverability_lookup_metadata_only(self) -> None:
        # The Registry remains the recoverability/classification source; a
        # lookup returns metadata only and triggers no recovery action.
        self.assertEqual(classify_recoverability("E-REPLAY-VAL-SCENA-STRUCTURE"), "FAIL_STOP")
        self.assertEqual(classify_recoverability("E-PROVIDER-TIMEOUT"), "RECOVERABLE_FALLBACK")
        self.assertEqual(classify_recoverability("E-DIST-X"), "COMPENSATING_ACTION_REQUIRED")
        entry = taxonomy_entry_for_code("E-REPLAY-VAL-SCENA-STRUCTURE")
        self.assertEqual(entry["recoverability"], "FAIL_STOP")
        self.assertEqual(entry["terminality"], "terminal")
        self.assertEqual(entry["evidence_source"], "chorais/runtime/replay_validation.py")
        # The classification is a string value, not an executable policy.
        self.assertIsInstance(entry["recoverability"], str)

    def test_f06_duplicate_conflicting_taxonomy_entry_explicit_failure(self) -> None:
        # NEG-04: conflicting populations fail explicit machine-readable
        # validation; the live lexicon remains clean.
        duplicate = _DuplicateOwnerMapping(
            [("runtime.a", _valid_entry("runtime.a")), ("runtime.a", _valid_entry("runtime.a"))]
        )
        violations = validate_taxonomy_entries(duplicate)
        self.assertTrue(violations)
        self.assertIn("duplicate canonical owner", violations[0])
        conflicting: dict[str, TaxonomyEntry] = {
            "runtime.b": {**_valid_entry("runtime.b"), "family": "not_a_family"},
            "runtime.c": {**_valid_entry("runtime.c"), "severity": "bogus"},
            "runtime.d": {**_valid_entry("runtime.d"), "schema_version": "other:1.0"},
        }
        violations = validate_taxonomy_entries(conflicting)
        self.assertEqual(len(violations), 3)
        self.assertIn("invalid family for 'runtime.b'", violations)
        self.assertIn("invalid severity for 'runtime.c'", violations)
        self.assertIn("invalid schema_version for 'runtime.d'", violations)
        # Live lexicon still validates clean.
        self.assertEqual(validate_taxonomy(), ())


# ---------------------------------------------------------------------------
# Group B — severity (F07..F12)
# ---------------------------------------------------------------------------


class TestM2Severity(unittest.TestCase):
    def test_f07_v5_info_round_trip(self) -> None:
        self.assertEqual(severity_v4_to_v5(severity_v5_to_v4("info")), "info")
        self.assertEqual(SEVERITY_V5_TO_V4["info"], "info")

    def test_f08_v5_warning_round_trip(self) -> None:
        self.assertEqual(severity_v4_to_v5(severity_v5_to_v4("warning")), "warning")
        self.assertEqual(SEVERITY_V5_TO_V4["warning"], "warning")

    def test_f09_v5_error_round_trip(self) -> None:
        self.assertEqual(severity_v4_to_v5(severity_v5_to_v4("error")), "error")
        self.assertEqual(SEVERITY_V5_TO_V4["error"], "error")

    def test_f10_v5_critical_round_trip(self) -> None:
        # fatal/critical are the explicitly mapped top-tier pair, not
        # unrelated values (AD-2).
        self.assertEqual(SEVERITY_V5_TO_V4["critical"], "fatal")
        self.assertEqual(SEVERITY_V4_TO_V5["fatal"], "critical")
        self.assertEqual(severity_v5_to_v4(severity_v4_to_v5("fatal")), "fatal")

    def test_f11_v4_fatal_round_trip(self) -> None:
        self.assertEqual(severity_v4_to_v5("fatal"), "critical")
        self.assertEqual(severity_v5_to_v4("critical"), "fatal")
        # Round-trips hold for all supported V5 values (both directions).
        for severity in WS7_SEVERITY_V5_VOCABULARY:
            self.assertEqual(severity_v4_to_v5(severity_v5_to_v4(severity)), severity)
        for v4 in ("info", "warning", "error", "fatal"):
            self.assertEqual(severity_v5_to_v4(severity_v4_to_v5(v4)), v4)

    def test_f12_unsupported_severity_typed_failure(self) -> None:
        # NEG-01: unsupported severities fail explicitly; no silent downgrade
        # to ``error`` and no implicit escalation.
        for bogus in ("mystery", "fatal_error", "", "FATAL", "verbose"):
            with self.assertRaises(ValueError) as ctx:
                severity_v5_to_v4(bogus)
            self.assertIn("severity", str(ctx.exception))
            with self.assertRaises(ValueError):
                severity_v4_to_v5(bogus)


# ---------------------------------------------------------------------------
# Group C — CanonicalError conversion (F13..F18)
# ---------------------------------------------------------------------------


class TestM2CanonicalErrorConversion(unittest.TestCase):
    def test_f13_runtime_to_scena_conversion(self) -> None:
        record: RuntimeCanonicalError = {
            "severity": "critical",
            "code": "runtime.provider.unreachable",
            "message": "provider unreachable",
            "origin": "provider_adapter",
            "metadata": {"attempt": 1},
        }
        scena = runtime_canonical_error_to_scena(record)
        self.assertIsInstance(scena, ScenaCanonicalError)
        self.assertEqual(scena.code, "runtime.provider.unreachable")
        self.assertEqual(scena.severity, "fatal")  # V5 critical -> V4 fatal
        self.assertEqual(scena.message, "provider unreachable")
        self.assertEqual(scena.details["origin"], "provider_adapter")
        self.assertEqual(scena.details["attempt"], 1)

    def test_f14_scena_to_runtime_conversion(self) -> None:
        scena = ScenaCanonicalError(
            severity="fatal",
            code="runtime.provider.unreachable",
            message="provider unreachable",
            details={"origin": "provider_adapter", "attempt": 2},
        )
        record = scena_canonical_error_to_runtime(scena)
        self.assertEqual(record["code"], "runtime.provider.unreachable")
        self.assertEqual(record["severity"], "critical")  # V4 fatal -> V5 critical
        self.assertEqual(record["message"], "provider unreachable")
        self.assertEqual(record["origin"], "provider_adapter")
        self.assertEqual(record["metadata"]["attempt"], 2)
        self.assertNotIn("origin", record["metadata"])

    def test_f15_missing_optional_origin_explicit_absence(self) -> None:
        record: RuntimeCanonicalError = {
            "severity": "error",
            "code": "runtime.tool.decode_error",
            "message": "decode failed",
            "origin": "tool_invoker",
            "metadata": {},
        }
        record_no_origin = {k: v for k, v in record.items() if k != "origin"}
        scena = runtime_canonical_error_to_scena(record_no_origin)
        self.assertNotIn("origin", scena.details)  # NEG: no fabricated origin
        back = scena_canonical_error_to_runtime(scena)
        self.assertNotIn("origin", back["metadata"])
        # Reverse direction: a Scena error with no origin anywhere fails
        # explicitly rather than fabricating one.
        bare = ScenaCanonicalError(
            severity="error", code="X", message="m", details={}
        )
        with self.assertRaises(ValueError) as ctx:
            scena_canonical_error_to_runtime(bare)
        self.assertIn("origin", str(ctx.exception))

    def test_f16_metadata_bearing_error_preserved(self) -> None:
        metadata = {"beta": 2, "alpha": {"nested": [1, 2]}, "flag": True, "nothing": None}
        record: RuntimeCanonicalError = {
            "severity": "warning",
            "code": "runtime.memory.read_failed",
            "message": "read failed",
            "origin": "memory_adapter",
            "metadata": dict(metadata),
        }
        scena = runtime_canonical_error_to_scena(record)
        for key, value in metadata.items():
            # The canonical carrier deterministically normalises container
            # values (lists become tuples); preservation is value-equivalent.
            self.assertEqual(scena.details[key], _normalise_expected(value))
        back = scena_canonical_error_to_runtime(scena)
        for key, value in metadata.items():
            self.assertEqual(back["metadata"][key], _normalise_expected(value))
        # Execution-scope sidecar survives conversion in both directions.
        record["metadata"] = {**metadata, "ws7_execution_scope": "stage-1/inv-0"}
        scena = runtime_canonical_error_to_scena(record)
        self.assertEqual(scena.details["ws7_execution_scope"], "stage-1/inv-0")

    def test_f17_unsupported_representation_typed_failure(self) -> None:
        # NEG-06: unsupported conversion inputs fail with explicit typed
        # errors; there is no lossy string-only fallback and no
        # SCENA_UNKNOWN_ERROR substitution.
        with self.assertRaises(ValueError):
            runtime_canonical_error_to_scena("runtime.provider.unreachable")  # type: ignore[arg-type]
        with self.assertRaises(ValueError):
            runtime_canonical_error_to_scena({"code": "", "message": "m", "severity": "error"})
        with self.assertRaises(ValueError):
            runtime_canonical_error_to_scena({"code": "X", "message": "", "severity": "error"})
        with self.assertRaises(ValueError):
            runtime_canonical_error_to_scena({"code": "X", "message": "m", "severity": "bogus"})
        with self.assertRaises(ValueError):
            runtime_canonical_error_to_scena(None)  # type: ignore[arg-type]

    def test_f18_conversion_round_trip_no_identity_loss(self) -> None:
        record: RuntimeCanonicalError = {
            "severity": "info",
            "code": "runtime.stage.predicate_missing",
            "message": "predicate missing",
            "origin": "predicate_evaluator",
            "metadata": {"stage": "s1"},
        }
        back = scena_canonical_error_to_runtime(runtime_canonical_error_to_scena(record))
        self.assertEqual(back["code"], record["code"])
        self.assertEqual(back["severity"], record["severity"])
        self.assertEqual(back["message"], record["message"])
        self.assertEqual(back["origin"], record["origin"])
        self.assertEqual(back["metadata"], record["metadata"])
        # Every V5/V4 severity round-trips through the full conversion path.
        for severity in WS7_SEVERITY_V5_VOCABULARY:
            probe = {**record, "severity": severity}
            back = scena_canonical_error_to_runtime(runtime_canonical_error_to_scena(probe))
            self.assertEqual(back["severity"], severity)


# ---------------------------------------------------------------------------
# Group D — X5 and SCENA identity (F19..F24)
# ---------------------------------------------------------------------------


class TestM2X5ScenaIdentity(unittest.TestCase):
    def _sidecar(self, raw_code: str, raw_severity: str = "error") -> dict[str, Any]:
        errors = _canonicalise_errors((ExpansionError(code=raw_code, message="m", severity=raw_severity),))
        self.assertEqual(len(errors), 1)
        err = errors[0]
        self.assertEqual(err.code, "SCENA_UNKNOWN_ERROR")
        return err.details

    def test_f19_x5_val_001_to_004_identities_preserved(self) -> None:
        # Each code asserted individually (commission §16).
        for raw in ("X5-VAL-001", "X5-VAL-002", "X5-VAL-003", "X5-VAL-004"):
            details = self._sidecar(raw)
            self.assertEqual(details[WS7_ORIGINAL_CODE_SIDECAR_KEY], raw, raw)
            self.assertEqual(details[WS7_IDENTITY_CLASSIFICATION_SIDECAR_KEY], "preserved", raw)
            self.assertEqual(details[WS7_ORIGINAL_SEVERITY_SIDECAR_KEY], "error", raw)

    def test_f20_x5_val_010_identity_preserved(self) -> None:
        details = self._sidecar("X5-VAL-010")
        self.assertEqual(details[WS7_ORIGINAL_CODE_SIDECAR_KEY], "X5-VAL-010")
        self.assertEqual(details[WS7_IDENTITY_CLASSIFICATION_SIDECAR_KEY], "preserved")

    def test_f21_x5_ref_001_to_003_identities_preserved(self) -> None:
        for raw in ("X5-REF-001", "X5-REF-002", "X5-REF-003"):
            details = self._sidecar(raw)
            self.assertEqual(details[WS7_ORIGINAL_CODE_SIDECAR_KEY], raw, raw)
            self.assertEqual(details[WS7_IDENTITY_CLASSIFICATION_SIDECAR_KEY], "preserved", raw)

    def test_f22_known_x5_canonicalisation_no_silent_collapse(self) -> None:
        # NEG-07: a known X5 code passing through canonicalisation never
        # produces a bare SCENA_UNKNOWN_ERROR without attribution. The live
        # runtime gate and the taxonomy agree on the eight-code population.
        self.assertEqual(WS7_X5_KNOWN_CODES, frozenset(WS7_X5_TAXONOMY_CODES))
        for raw in sorted(WS7_X5_TAXONOMY_CODES):
            errors = _canonicalise_errors((ExpansionError(code=raw, message="m", severity="error"),))
            err = errors[0]
            self.assertEqual(err.code, "SCENA_UNKNOWN_ERROR")
            self.assertEqual(
                err.details[WS7_IDENTITY_CLASSIFICATION_SIDECAR_KEY], "preserved", raw
            )
            self.assertIn(WS7_ORIGINAL_CODE_SIDECAR_KEY, err.details)
            # Alias route (validation-pass mapping) keeps identity too: the
            # metadata pass maps X5-VAL-001/002 to explicit SCENA codes.
        # Alias-target entries record the authoritative pass maps.
        self.assertEqual(WS7_SCENA_PASS_ALIASES["SCENA_METADATA_TYPE_MISMATCH"], ("X5-VAL-002",))
        self.assertEqual(WS7_SCENA_PASS_ALIASES["SCENA_STAGE_CONFIG_INVALID_FIELD"], ("X5-VAL-003",))

    def test_f23_genuinely_unknown_code_original_identifier_retained(self) -> None:
        # NEG-08: unknown-but-shaped codes keep their raw identifier and are
        # classified unknown_unmapped (never misrepresented as known X5).
        details = self._sidecar("my_pipeline_broke_badly")
        self.assertEqual(details[WS7_ORIGINAL_CODE_SIDECAR_KEY], "my_pipeline_broke_badly")
        self.assertEqual(details[WS7_IDENTITY_CLASSIFICATION_SIDECAR_KEY], "unknown_unmapped")
        # An unknown X5-shaped code is likewise not "preserved".
        details = self._sidecar("X5-VAL-999")
        self.assertEqual(details[WS7_ORIGINAL_CODE_SIDECAR_KEY], "X5-VAL-999")
        self.assertEqual(details[WS7_IDENTITY_CLASSIFICATION_SIDECAR_KEY], "unknown_unmapped")
        # Lower-case X5 spellings still resolve to the known population.
        details = self._sidecar("x5-val-001")
        self.assertEqual(details[WS7_IDENTITY_CLASSIFICATION_SIDECAR_KEY], "preserved")

    def test_f24_scena_serialisation_compatible_output_plus_attribution(self) -> None:
        # Code-present payloads round-trip byte-compatibly with no sidecar
        # injected (NEG-14: legacy records without the new fields pass).
        expanded = _expanded_with_errors(
            (ExpansionError(code="SCENA_VALIDATION_FAILED", message="bad", severity="error"),)
        )
        canonical = canonicalise(expanded)
        payload_bytes = serialise(canonical)
        assert payload_bytes is not None
        restored = deserialise(payload_bytes)
        self.assertEqual([e.code for e in restored.errors], ["SCENA_VALIDATION_FAILED"])
        self.assertNotIn(WS7_IDENTITY_CLASSIFICATION_SIDECAR_KEY, restored.errors[0].details)
        # Second round-trip is stable (no drift between passes).
        payload_bytes_2 = serialise(restored)
        assert payload_bytes_2 is not None
        self.assertEqual(payload_bytes, payload_bytes_2)
        # Missing-code payloads gain explicit classification at the
        # reconstruction site (second collapse site, serialisation.py).
        classified = deserialise(
            '{"name": "x", "errors": [{"severity": "error", "message": "unknown"}]}'
        )
        self.assertEqual([e.code for e in classified.errors], ["SCENA_UNKNOWN_ERROR"])
        self.assertEqual(
            classified.errors[0].details[WS7_IDENTITY_CLASSIFICATION_SIDECAR_KEY],
            "unknown_no_code",
        )


# ---------------------------------------------------------------------------
# Group E — MCP raw identity (F25..F30)
# ---------------------------------------------------------------------------


class TestM2MCPRawIdentity(unittest.TestCase):
    def test_f25_mcp_timeout_raw_identity_preserved(self) -> None:
        err = build_mcp_error(code="timeout", message="timed out")
        self.assertEqual(err.error_code, "runtime.provider.unreachable")
        self.assertEqual(err.raw_error_code, "timeout")
        canonical = err.to_canonical_error(provider_id="p")
        self.assertEqual(canonical["metadata"]["raw_error_code"], "timeout")

    def test_f26_mcp_connection_error_raw_identity_preserved(self) -> None:
        err = build_mcp_error(code="connection_error", message="conn")
        self.assertEqual(err.error_code, "runtime.provider.unreachable")
        self.assertEqual(err.raw_error_code, "connection_error")

    def test_f27_mcp_unreachable_raw_identity_preserved(self) -> None:
        err = build_mcp_error(code="server_unreachable", message="down")
        self.assertEqual(err.error_code, "runtime.provider.unreachable")
        self.assertEqual(err.raw_error_code, "server_unreachable")
        # Distinct raw identities under one canonical category.
        self.assertNotEqual(err.raw_error_code, build_mcp_error(code="timeout", message="t").raw_error_code)

    def test_f28_unknown_mcp_error_explicit_canonical_fallback_and_raw_identity(self) -> None:
        mapped = map_mcp_error("weird_raw_code")
        self.assertEqual(mapped, ("runtime.execution.invocation_failed", "execution_error"))
        err = build_mcp_error(code="weird_raw_code", message="m")
        self.assertEqual(err.error_code, "runtime.execution.invocation_failed")
        self.assertEqual(err.raw_error_code, "weird_raw_code")

    def test_f29_mcp_mapping_digest_deterministic_and_attributable(self) -> None:
        first = _mcp_builder_error("timeout")
        second = _mcp_builder_error("timeout")
        self.assertEqual(first.trace_hash, second.trace_hash)
        # Frozen-hash contract (commission §10): the raw code is excluded
        # from trace_data, so the same trace payloads hash identically
        # whether or not a raw identity is carried.
        without_raw = _mcp_builder_error(None)
        self.assertEqual(first.trace_hash, without_raw.trace_hash)
        # The trace hash binds the declared trace payload deterministically.
        trace_data = {
            "error_code": first.error_code,
            "error_type": first.error_type,
            "message": first.message,
            "provider_id": first.provider_id,
            "model_id": first.model_id,
            "stage_id": first.stage_id,
            "tool_id": first.tool_id,
            "metadata": first.metadata,
        }
        self.assertEqual(first.trace_hash, trace_hash(trace_data))
        # NEG-12: metadata tampering breaks the hash binding.
        tampered = dict(trace_data)
        tampered["metadata"] = {**first.metadata, "injected": "x"}
        self.assertNotEqual(first.trace_hash, trace_hash(tampered))

    def test_f30_mcp_error_without_raw_identifier_explicit_absence(self) -> None:
        err = MCPIntegrationError(
            error_code="runtime.provider.unreachable",
            error_message="legacy construction",
            error_type="provider_error",
        )
        self.assertIsNone(err.raw_error_code)
        canonical = err.to_canonical_error(provider_id="p")
        # NEG-11: absence is explicit — the key is omitted entirely so
        # legacy/envelope construction sites stay byte-identical.
        self.assertNotIn("raw_error_code", canonical["metadata"])
        # While a raw-carrying error does expose it.
        with_raw = build_mcp_error(code="timeout", message="m").to_canonical_error(provider_id="p")
        self.assertEqual(with_raw["metadata"]["raw_error_code"], "timeout")


# ---------------------------------------------------------------------------
# Group F — governance, replay and compatibility (F31..F36)
# ---------------------------------------------------------------------------

_WS7_POLICY_REFUSAL_CODES = sorted(
    code for code in WS7_RUNTIME_ERROR_CODES if code.startswith("runtime.policy.")
)
assert len(_WS7_POLICY_REFUSAL_CODES) == 13


class TestM2GovernanceReplayCompatibility(unittest.TestCase):
    def test_f31_governance_refusal_conversion_remains_handler_ineligible(self) -> None:
        # Every policy refusal code (individually) is handler-ineligible, and
        # the classification survives conversion across representations.
        self.assertEqual(len(_WS7_POLICY_REFUSAL_CODES), 13)
        for code in _WS7_POLICY_REFUSAL_CODES:
            entry = taxonomy_entry_for_code(code)
            self.assertEqual(entry["handler_eligibility"], "ineligible", code)
            self.assertEqual(entry["governance_effect"], "admission_refusal", code)
            # NEG-09: converting a refusal record across representations
            # keeps the same ineligible classification (lookup by converted
            # code — conversion never reclassifies eligibility).
            scena = runtime_canonical_error_to_scena(
                {
                    "severity": "error",
                    "code": code,
                    "message": "refused",
                    "origin": "stage_executor",
                    "metadata": {},
                }
            )
            back = scena_canonical_error_to_runtime(scena)
            self.assertEqual(back["code"], code)
            self.assertEqual(
                taxonomy_entry_for_code(back["code"])["handler_eligibility"], "ineligible", code
            )
        # GovernanceBlockedError is the typed refusal class of
        # runtime.governance.blocked and is recorded as such.
        blocked = GovernanceBlockedError("blocked")
        self.assertEqual(blocked.error_code, "runtime.governance.blocked")
        self.assertEqual(
            WS7_TYPED_ERROR_CLASS_ALIASES, frozenset({"GovernanceBlockedError"})
        )
        self.assertEqual(
            taxonomy_entry_for_code("runtime.governance.blocked")["legacy_aliases"],
            ("GovernanceBlockedError",),
        )
        self.assertEqual(
            taxonomy_entry_for_code("runtime.governance.blocked")["handler_eligibility"],
            "ineligible",
        )

    def test_f32_governance_refusal_remains_non_retryable(self) -> None:
        # NEG-10: taxonomy mapping never marks a refusal retryable, never
        # downgrades governance-fatal severity, and the Registry's existing
        # recoverability contract is untouched.
        for code in _WS7_POLICY_REFUSAL_CODES:
            entry = taxonomy_entry_for_code(code)
            self.assertNotEqual(entry["recoverability"], "RETRYABLE_DETERMINISTIC", code)
        for code in sorted(WS7_GOVERNANCE_FATAL_CODES):
            entry = taxonomy_entry_for_code(code)
            self.assertEqual(entry["severity"], "critical", code)
            self.assertEqual(entry["governance_effect"], "governance_fatal", code)
            self.assertEqual(entry["handler_eligibility"], "ineligible", code)
            self.assertEqual(entry["terminality"], "terminal", code)
            # critical converts to fatal (top-tier) — never downgraded to error.
            self.assertEqual(severity_v5_to_v4(entry["severity"]), "fatal")
        # Existing recoverability classes unchanged for the E-* population.
        self.assertEqual(classify_recoverability("E-REPLAY-ANYTHING"), "FAIL_STOP")
        self.assertEqual(classify_recoverability("E-PERSONA-X"), "FAIL_STOP")
        self.assertEqual(classify_recoverability("E-DETERMINISM-X"), "FAIL_STOP")
        # Diagnostic vocabularies are recorded without fabricated code
        # equivalence (no ReplayFailureType -> code mapping exists in-repo).
        vocab = WS7_DIAGNOSTIC_VOCABULARIES["ReplayFailureType"]
        self.assertEqual(
            set(vocab["values"]),
            {member.value for member in ReplayFailureType},
        )
        provider_vocab = WS7_DIAGNOSTIC_VOCABULARIES["ProviderErrorType"]
        self.assertEqual(
            set(provider_vocab["values"]),
            {"rate_limit", "timeout", "invalid_request", "backend_error", "unknown"},
        )

    def test_f33_w7_m1_governance_evidence_byte_compatible(self) -> None:
        # The M1 governance-evidence contract is untouched: schema version,
        # record vocabulary and journal round-trip behave exactly as accepted
        # at the M1 checkpoint (M1 F11 pattern re-executed here).
        from chorais.runtime.runtime_classes import (
            GOVERNANCE_EVIDENCE_SCHEMA_VERSION,
            GovernanceEvidenceRecord,
            governance_evidence_record,
            governance_policy_attribution,
        )
        from chorais.runtime.accepted_output_journal import (
            GovernanceEvidenceRecord as JournalledGovernanceEvidence,
        )

        self.assertEqual(GOVERNANCE_EVIDENCE_SCHEMA_VERSION, "ws7-governance-evidence:1.0")
        payload = governance_evidence_record(
            decision_id="governance:trace:M2F33::runtime_admission:0",
            execution_id="trace:M2F33",
            enforcement_point="runtime_admission",
            decision="admitted",
            execution_disposition="reference_resolved",
            policy=governance_policy_attribution(
                identity="gov-m2", version="1.0", evidence_source="authored_governance_map"
            ),
            subject_id="Persona@Test",
        )
        journal = AcceptedOutputJournal("trace:M2F33")
        journal.record_governance_evidence(
            JournalledGovernanceEvidence(
                execution_id="trace:M2F33",
                stage_id="",
                invocation_id="",
                subject_id="Persona@Test",
                enforcement_point="runtime_admission",
                decision_sequence=0,
                evidence_digest=output_digest(dict(payload)),
                evidence=payload,
            )
        )
        stored = journal.governance_evidence_records()[0]
        self.assertTrue(journal.verify_governance_evidence_integrity(stored))
        # Accepted M1 evidence fields are byte-compatible (same digest both
        # times; idempotent duplicate).
        duplicate = journal.record_governance_evidence(
            JournalledGovernanceEvidence(
                execution_id="trace:M2F33",
                stage_id="",
                invocation_id="",
                subject_id="Persona@Test",
                enforcement_point="runtime_admission",
                decision_sequence=0,
                evidence_digest=output_digest(dict(payload)),
                evidence=payload,
            )
        )
        self.assertTrue(journal.verify_governance_evidence_integrity(duplicate))
        self.assertEqual(len(journal.governance_evidence_records()), 1)

    def test_f34_recorded_error_replay_identity_preserved(self) -> None:
        # An error-classified accepted output record journalls and verifies
        # with its original identity intact (EMR journal round-trip).
        journal = AcceptedOutputJournal("trace:M2F34")
        record = build_accepted_output_record(
            execution_id="trace:M2F34",
            stage_id="stage_1",
            invocation_index=0,
            persona_name="Analyst",
            persona_version="1.0.0",
            arguments={"question": "hi"},
            schema_plan={"rules": {}, "type_tokens": {"summary": "string"}},
            value={"summary": "failed", "error_code": "E-REPLAY-VAL-SCENA-STRUCTURE"},
            materialisation="structured",
            provider="mock-llm",
            model="mock-model",
            governance="ungoverned",
            governance_schema_version=None,
        )
        stored = journal.record(record)
        self.assertTrue(journal.verify_integrity(stored))
        replayed = journal.records()[0]
        self.assertEqual(
            replayed.value["error_code"], "E-REPLAY-VAL-SCENA-STRUCTURE"
        )
        self.assertEqual(replayed.execution_id, "trace:M2F34")
        # NEG-13: replay identity mismatch is an explicit isolation failure —
        # a record for another execution id does not verify here.
        foreign = build_accepted_output_record(
            execution_id="trace:M2F34-OTHER",
            stage_id="stage_1",
            invocation_index=0,
            persona_name="Analyst",
            persona_version="1.0.0",
            arguments={"question": "hi"},
            schema_plan={"rules": {}, "type_tokens": {"summary": "string"}},
            value={"summary": "failed"},
            materialisation="structured",
            provider="mock-llm",
            model="mock-model",
            governance="ungoverned",
            governance_schema_version=None,
        )
        self.assertFalse(journal.verify_integrity(foreign))

    def test_f35_legacy_scena_chord_diagnostics_pass(self) -> None:
        # Legacy Scena validation, Chord ingestion and canonicalisation
        # diagnostics behave compatibly (in-process unittest populations).
        # The x5340 module uses pytest-style (non-TestCase) classes, so it is
        # executed via the pytest runner with the single intentionally
        # ratified AC08 behaviour change (unknown severity now fails
        # explicitly) deselected; every other test in the module passes
        # unchanged.
        run, failures = self._run_pytest_module(
            "tests/scena/canonicalisation/test_error_normalisation_x5340.py",
            deselect=(
                "tests/scena/canonicalisation/test_error_normalisation_x5340.py"
                "::TestSeverityNormalisation::test_unknown_defaults_to_error"
            ),
        )
        self.assertEqual(failures, 0)
        self.assertGreaterEqual(run, 14)
        for module in (
            "tests/scena/test_scena_errors_x5006.py",
            "tests/scena/validation/test_validation_engine_x5100.py",
            "tests/scena/validation/test_metadata_validation_x5103.py",
            "tests/scena/validation/test_stage_validation_x5101.py",
            "tests/unit/test_chord_to_scena_x5410a.py",
        ):
            run, failures = self._run_pytest_module(module)
            self.assertEqual(failures, 0, module)
            self.assertGreater(run, 0, module)

    def test_f36_ws6c_ws6d_emr_regression_no_new_functional_regression(self) -> None:
        from tests.unit import test_ws6c_emr_collective_replay
        from tests.unit import test_ws6c_governed_agreement

        total = 0
        for module_cls in (
            test_ws6c_governed_agreement.TestWs6cAgreementComponentMatrix,
            test_ws6c_governed_agreement.TestWs6cAgreementValidationE2E,
            test_ws6c_governed_agreement.TestWs6cUnanimousAgreementE2E,
            test_ws6c_governed_agreement.TestWs6cMajorityAgreementE2E,
            test_ws6c_governed_agreement.TestWs6cDissentAndRefusalE2E,
            test_ws6c_governed_agreement.TestWs6cR28AgreementInterplay,
            test_ws6c_governed_agreement.TestWs6cAgreementJournalE2E,
            test_ws6c_emr_collective_replay.TestWs6cMemberIdentityJournal,
            test_ws6c_emr_collective_replay.TestWs6cCollectiveResultJournal,
            test_ws6c_emr_collective_replay.TestWs6cCollectiveReplay,
        ):
            run, failures = self._run_suite(module_cls)
            self.assertEqual(failures, 0, module_cls.__name__)
            total += run
        self.assertGreaterEqual(total, 57)

    # -- harness ------------------------------------------------------------

    @staticmethod
    def _run_pytest_module(path: str, *, deselect: str | None = None) -> tuple[int, int]:
        """Run one pytest-style module in a subprocess; return (passed, failures)."""
        import re
        import subprocess
        import sys as _sys

        cmd = [
            _sys.executable, "-m", "pytest", "-q", "--no-header",
            "-p", "no:cacheprovider",
        ]
        if deselect:
            cmd += ["--deselect", deselect]
        cmd.append(path)
        proc = subprocess.run(cmd, capture_output=True, text=True)
        if proc.returncode != 0:
            raise AssertionError(f"pytest failed for {path}:\n{proc.stdout[-2000:]}")
        match = re.search(r"(\d+) passed", proc.stdout)
        passed = int(match.group(1)) if match else 0
        return passed, 0

    @staticmethod
    def _run_suite(testcase_cls) -> tuple[int, int]:
        loader = unittest.TestLoader()
        names = loader.getTestCaseNames(testcase_cls)
        suite = unittest.TestSuite(testcase_cls(name) for name in names)
        runner = unittest.TextTestRunner(verbosity=0, stream=open("/dev/null", "w"))
        result = runner.run(suite)
        return result.testsRun, len(result.failures) + len(result.errors)




# ---------------------------------------------------------------------------
# Negative-path demonstrations without dedicated fixtures (§17 remainder)
# ---------------------------------------------------------------------------


class TestM2NegativePaths(unittest.TestCase):
    def test_neg_ambiguous_alias_mapping_fails_validation(self) -> None:
        # NEG-03: an alias claimed by two owners outside the pass-scoped
        # allowlist is an explicit validation violation.
        conflicting: dict[str, TaxonomyEntry] = {
            "runtime.p": {**_valid_entry("runtime.p"), "legacy_aliases": ("shared_alias",)},
            "runtime.q": {**_valid_entry("runtime.q"), "legacy_aliases": ("shared_alias",)},
        }
        violations = validate_taxonomy_entries(conflicting)
        self.assertTrue(any("multiple owners" in v for v in violations))
        # The pass-scoped multi-owner allowance is bounded to X5-VAL-001..003.
        self.assertEqual(
            WS7_PASS_SCOPED_MULTI_OWNER_ALIASES,
            frozenset({"X5-VAL-001", "X5-VAL-002", "X5-VAL-003"}),
        )
        # And the live lexicon's pass-scoped duplicates are exactly the
        # authoritative validation-pass maps.
        for alias, owners in (
            ("X5-VAL-001", ["SCENA_METADATA_REQUIRED_FIELD_MISSING", "SCENA_STAGE_CONFIG_MISSING_REQUIRED"]),
            ("X5-VAL-002", [
                "SCENA_METADATA_TYPE_MISMATCH",
                "SCENA_STAGE_CONFIG_TYPE_MISMATCH",
                "SCENA_STAGE_METADATA_TYPE_MISMATCH",
                "SCENA_OVERLAY_TYPE_MISMATCH",
            ]),
            ("X5-VAL-003", ["SCENA_STAGE_CONFIG_INVALID_FIELD"]),
        ):
            claiming = sorted(
                c for c, e in CANONICAL_ERROR_TAXONOMY.items() if alias in e["legacy_aliases"]
            )
            self.assertEqual(claiming, sorted(owners), alias)

    def test_neg_missing_original_diagnostic_code_not_fabricated(self) -> None:
        # NEG-05: fallback alias targets whose originating X5 code is
        # pass-dependent record NO original_code (absence, not fabrication).
        for fallback in (
            "SCENA_METADATA_INVALID_STRUCTURE",
            "SCENA_STAGE_METADATA_INVALID",
            "SCENA_OVERLAY_INVALID_PATCH",
        ):
            entry = taxonomy_entry_for_code(fallback)
            self.assertIsNotNone(entry, fallback)
            self.assertIsNone(entry["original_code"], fallback)
            self.assertEqual(entry["legacy_aliases"], (), fallback)

    def test_neg_governance_fatal_severity_downgrade_attempt_fails(self) -> None:
        # NEG-10b: there is no conversion path that maps governance-fatal
        # critical to error; the only V5->V4 target of critical is fatal.
        self.assertEqual(SEVERITY_V5_TO_V4["critical"], "fatal")
        self.assertNotIn("critical", [v for v in SEVERITY_V5_TO_V4.values() if v == "error"])
        # And the canonicalisation normaliser maps critical to fatal (V4).
        from chorais.scena.canonicalisation.passes.error_normalisation import _normalise_severity

        self.assertEqual(_normalise_severity("critical"), "fatal")
        # While any unsupported value fails explicitly (no silent error).
        with self.assertRaises(ValueError):
            _normalise_severity("mystery")

    def test_neg_orchestration_catalog_and_live_catalog_agree(self) -> None:
        # The recorded orchestration classification population equals the
        # live _ERROR_CLASSIFICATION_CATALOG (asserted, not imported, to
        # avoid an import cycle).
        from chorais.runtime.orchestration_surface import _ERROR_CLASSIFICATION_CATALOG

        self.assertEqual(set(WS7_ORCHESTRATION_CLASSIFICATION_CODES), set(_ERROR_CLASSIFICATION_CATALOG))
        for classification, codes in _ERROR_CLASSIFICATION_CATALOG.items():
            self.assertEqual(
                sorted(WS7_ORCHESTRATION_CLASSIFICATION_CODES[classification]),
                sorted(codes),
                classification,
            )
            for code in codes:
                entry = taxonomy_entry_for_code(code)
                self.assertIsNotNone(entry, code)
                self.assertEqual(entry["origin_subsystem"], "orchestration_surface", code)

    def test_neg_taxonomy_alias_tables_match_authoritative_sources(self) -> None:
        # Alias tables remain grounded: MCP aliases equal the live MAPPINGS
        # reverse index; every taxonomy alias is resolvable.
        reverse: dict[str, set[str]] = {}
        for raw, (canonical, _type) in MCPErrorCodeMapping.MAPPINGS.items():
            reverse.setdefault(canonical, set()).add(raw)
        for canonical, aliases in WS7_MCP_RAW_ALIASES.items():
            self.assertEqual(set(aliases), reverse[canonical], canonical)
        self.assertEqual(validate_taxonomy(), ())
        # Canonicalisation known-X5 gate and the taxonomy agree (AD-4).
        self.assertEqual(frozenset(WS7_X5_KNOWN_CODES), frozenset(WS7_X5_TAXONOMY_CODES))


if __name__ == "__main__":
    unittest.main()
