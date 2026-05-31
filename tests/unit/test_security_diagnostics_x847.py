"""X.8.4.7 — Security diagnostics model tests."""

from __future__ import annotations

from dataclasses import dataclass

from chorais.execution import (
    SecurityDiagnostic,
    canonicalize_security_diagnostics,
    diagnostics_are_canonically_sorted,
    normalize_security_severity,
    project_to_security_diagnostics,
    security_severity_for_violation,
)


@dataclass(frozen=True)
class _Diag:
    code: str
    severity: str
    message: str
    evaluator: str
    posture_domain: str
    provenance: tuple[str, ...]
    timestamp_recorded: str


def test_security_diagnostic_is_immutable_and_canonicalizes_fields() -> None:
    diag = SecurityDiagnostic(
        code=" X8S01 ",
        severity="block",
        message="blocked",
        evaluator="Security",
        posture_domain="Security",
        provenance=("b", "a", "a"),
        timestamp_recorded="2026-04-18T10:00:00+00:00",
    )
    assert diag.code == "X8S01"
    assert diag.severity == "BLOCK"
    assert diag.evaluator == "security"
    assert diag.posture_domain == "security"
    assert diag.provenance == ("a", "b")


def test_normalize_security_severity_maps_canonical_values() -> None:
    assert normalize_security_severity("info") == "INFO"
    assert normalize_security_severity("warn") == "WARN"
    assert normalize_security_severity("error") == "ERROR"
    assert normalize_security_severity("block") == "BLOCK"
    assert normalize_security_severity("fail_closed") == "BLOCK"


def test_security_severity_for_violation_mapping() -> None:
    assert security_severity_for_violation(violation_type="trusted_authority") == "INFO"
    assert security_severity_for_violation(violation_type="guest_trust") == "WARN"
    assert security_severity_for_violation(violation_type="invalid_metadata") == "ERROR"
    assert security_severity_for_violation(violation_type="replay_divergence") == "BLOCK"


def test_canonicalize_security_diagnostics_orders_by_evaluator_then_severity() -> None:
    diagnostics = (
        SecurityDiagnostic(
            code="X8S20",
            severity="WARN",
            message="governance warn",
            evaluator="governance",
            posture_domain="governance",
            provenance=("g",),
            timestamp_recorded="2026-04-18T10:00:00+00:00",
        ),
        SecurityDiagnostic(
            code="X8S10",
            severity="INFO",
            message="security info",
            evaluator="security",
            posture_domain="security",
            provenance=("s",),
            timestamp_recorded="2026-04-18T10:00:00+00:00",
        ),
        SecurityDiagnostic(
            code="X8S05",
            severity="BLOCK",
            message="security block",
            evaluator="security",
            posture_domain="security",
            provenance=("s",),
            timestamp_recorded="2026-04-18T10:00:00+00:00",
        ),
    )

    ordered = canonicalize_security_diagnostics(diagnostics)
    assert [d.code for d in ordered] == ["X8S05", "X8S10", "X8S20"]
    assert diagnostics_are_canonically_sorted(ordered)


def test_project_to_security_diagnostics_is_deterministic() -> None:
    source = (
        _Diag(
            code="X8S99",
            severity="warn",
            message="guest",
            evaluator="security",
            posture_domain="security",
            provenance=("scena:abc", "workspace:ws"),
            timestamp_recorded="2026-04-18T10:00:00+00:00",
        ),
    )

    first = project_to_security_diagnostics(source)
    second = project_to_security_diagnostics(source)
    assert first == second
    assert first[0].canonical_payload() == second[0].canonical_payload()
