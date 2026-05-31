"""X.8.2.J — Evaluator diagnostic domain and error model tests."""

from __future__ import annotations

from datetime import datetime, timezone

import pytest

from chorais.execution.evaluators.contract import (
    DiagnosticProvenance,
    EVALUATOR_DIAGNOSTIC_DOMAIN_BY_EVALUATOR,
    EvaluatorContext,
    EvaluatorDiagnostic,
    EvaluatorMetadata,
    EvaluatorResult,
    EvaluatorSeverity,
)
from chorais.execution.evaluators.pipeline import (
    EvaluatorInvocationContext,
    run_evaluator_pipeline,
)


class _PassEval:
    def __init__(self, name: str, diag: EvaluatorDiagnostic | None = None) -> None:
        self.evaluator_name = name
        self._diag = diag

    def evaluate(self, *, subject, metadata, context):
        del subject
        del metadata
        del context
        if self._diag is None:
            return EvaluatorResult(allowed=True)
        return EvaluatorResult(allowed=True, diagnostics=(self._diag,))


def _ctx() -> EvaluatorContext:
    return EvaluatorContext(
        workspace_id="ws-1",
        posture="production",
        security_level="trusted",
        timestamp=datetime(2026, 4, 15, 22, 0, tzinfo=timezone.utc),
    )


def _meta() -> EvaluatorMetadata:
    return EvaluatorMetadata(metadata_extensions={"k": "v"})


def test_namespace_mapping_exists_for_all_evaluators() -> None:
    assert EVALUATOR_DIAGNOSTIC_DOMAIN_BY_EVALUATOR == {
        "governance": EVALUATOR_DIAGNOSTIC_DOMAIN_BY_EVALUATOR["governance"],
        "security": EVALUATOR_DIAGNOSTIC_DOMAIN_BY_EVALUATOR["security"],
        "precedence": EVALUATOR_DIAGNOSTIC_DOMAIN_BY_EVALUATOR["precedence"],
        "federation": EVALUATOR_DIAGNOSTIC_DOMAIN_BY_EVALUATOR["federation"],
        "compatibility": EVALUATOR_DIAGNOSTIC_DOMAIN_BY_EVALUATOR["compatibility"],
        "replay_sealing": EVALUATOR_DIAGNOSTIC_DOMAIN_BY_EVALUATOR["replay_sealing"],
    }


def test_domain_prefix_validated_per_evaluator() -> None:
    with pytest.raises(ValueError, match="namespace"):
        EvaluatorDiagnostic(
            code="X7S01",
            severity=EvaluatorSeverity.ERROR,
            evaluator_name="governance",
            message="wrong-prefix",
            boundary="x82j",
            category="scenas",
            entry_id="run-1",
        )


def test_diagnostic_code_format_is_canonical() -> None:
    with pytest.raises(ValueError, match="pattern"):
        EvaluatorDiagnostic(
            code="BAD1",
            severity=EvaluatorSeverity.ERROR,
            evaluator_name="security",
            message="bad",
            boundary="x82j",
            category="scenas",
            entry_id="run-1",
        )


def test_compatibility_code_is_canonicalized_and_accepted_case_insensitive() -> None:
    diag = EvaluatorDiagnostic(
        code="x7cp11",
        severity=EvaluatorSeverity.BLOCK,
        evaluator_name="compatibility",
        message="missing cap",
        boundary="x82j",
        category="scenas",
        entry_id="run-1",
    )
    assert diag.code == "X7CP11"


def test_diagnostic_provenance_defaults_are_deterministic() -> None:
    diag = EvaluatorDiagnostic(
        code="X7F12",
        severity=EvaluatorSeverity.BLOCK,
        evaluator_name="federation",
        message="remote disallowed",
        boundary="x82j",
        category="scenas",
        entry_id="run-2",
        details={
            "workspace_id": "ws-9",
            "remote_node_id": "node-1",
            "posture": "production",
            "trust_level": "trusted",
        },
    )
    assert diag.provenance.workspace_id == "ws-9"
    assert diag.provenance.registry_entry_id == "run-2"
    assert diag.provenance.scena_id == "run-2"
    assert diag.provenance.federated_node_id == "node-1"
    assert diag.provenance.posture == "production"
    assert diag.provenance.trust_level == "trusted"


def test_explicit_provenance_is_preserved() -> None:
    prov = DiagnosticProvenance(
        workspace_id="ws-1",
        scena_id="run-1",
        registry_entry_id="entry-1",
        federated_node_id="node-a",
        posture="restricted",
        trust_level="authorized",
    )
    diag = EvaluatorDiagnostic(
        code="X7R10",
        severity=EvaluatorSeverity.BLOCK,
        evaluator_name="replay_sealing",
        message="hash mismatch",
        boundary="x82j",
        category="scenas",
        entry_id="run-1",
        provenance=prov,
    )
    assert diag.provenance == prov


def test_result_canonical_payload_includes_provenance_and_is_hash_stable() -> None:
    diag = EvaluatorDiagnostic(
        code="X7G10",
        severity=EvaluatorSeverity.BLOCK,
        evaluator_name="governance",
        message="blocked",
        boundary="x82j",
        category="scenas",
        entry_id="run-1",
    )
    result_a = EvaluatorResult(allowed=False, diagnostics=(diag,))
    result_b = EvaluatorResult(allowed=False, diagnostics=(diag,))

    payload = result_a.canonical_payload()
    assert payload["diagnostics"][0]["provenance"]["registry_entry_id"] == "run-1"
    assert result_a.canonical_hash() == result_b.canonical_hash()


def test_pipeline_propagates_diagnostics_in_emission_order() -> None:
    gov = EvaluatorDiagnostic(
        code="X7G91",
        severity=EvaluatorSeverity.INFO,
        evaluator_name="governance",
        message="governance-note",
        boundary="x82j",
        category="scenas",
        entry_id="run-1",
    )
    comp = EvaluatorDiagnostic(
        code="X7CP92",
        severity=EvaluatorSeverity.WARN,
        evaluator_name="compatibility",
        message="compat-note",
        boundary="x82j",
        category="scenas",
        entry_id="run-1",
    )

    result, trace = run_evaluator_pipeline(
        invocation_context=EvaluatorInvocationContext.SCENA_CREATION,
        evaluators=(
            _PassEval("governance", gov),
            _PassEval("security"),
            _PassEval("compatibility", comp),
            _PassEval("replay_sealing"),
        ),
        subject={"id": "run-1", "category": "scenas", "operation": "scena_creation"},
        metadata=_meta(),
        context=_ctx(),
    )

    assert result.allowed is True
    assert [d.code for d in result.diagnostics] == ["X7G91", "X7CP92"]
    assert trace.executed_evaluators == (
        "governance",
        "security",
        "compatibility",
        "replay_sealing",
    )
