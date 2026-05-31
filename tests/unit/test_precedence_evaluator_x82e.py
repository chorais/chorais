"""X.8.2.E — Precedence evaluator canonicalization tests."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from chorais.execution.evaluators.contract import (
    EvaluatorContext,
    EvaluatorMetadata,
    EvaluatorResult,
)
from chorais.execution.evaluators.pipeline import (
    EvaluatorInvocationContext,
    run_evaluator_pipeline,
)
from chorais.execution.evaluators.precedence import PrecedenceEvaluator


def _precedence_contract(**overrides: Any) -> dict[str, Any]:
    base = {
        "source_type_priority": {
            "workspace": 0,
            "stdlib": 1,
            "plugin": 2,
            "remote": 3,
        },
        "rank_bounds": {"min": 0, "max": 1024},
        "federated_precedence_rules": {
            "allow_remote_override": False,
        },
        "conflict_resolution_strategy": "deterministic_tiebreak",
        "allow_cross_workspace": False,
    }
    base.update(overrides)
    return base


def _metadata(
    *,
    precedence: dict[str, Any] | None = None,
    provenance: dict[str, Any] | None = None,
) -> EvaluatorMetadata:
    return EvaluatorMetadata(
        metadata_extensions={"precedence_contract": precedence or _precedence_contract()},
        provenance_metadata=provenance or {"source_type": "workspace", "source_id": "ws", "trust_level": "trusted"},
    )


def _context(*, workspace_id: str = "ws-1") -> EvaluatorContext:
    return EvaluatorContext(
        workspace_id=workspace_id,
        posture="production",
        security_level="trusted",
        timestamp=datetime(2026, 4, 15, 15, 0, tzinfo=timezone.utc),
    )


def _candidate(
    *,
    name: str,
    rank: int,
    source: str,
    workspace: str,
    trust: str,
    version: str,
    provenance_id: str,
    federation_rank: int = 0,
    run_id: str | None = None,
) -> dict[str, Any]:
    return {
        "id": name,
        "name": name,
        "precedence_rank": rank,
        "source_type": source,
        "workspace_id": workspace,
        "provenance_chain": ["root", provenance_id],
        "provenance_id": provenance_id,
        "provenance_trust": trust,
        "version": version,
        "federation_rank": federation_rank,
        "run_id": run_id or name,
    }


def _subject(*, candidates: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "id": "resolution-1",
        "name": "resolution-1",
        "operation": "registry_resolution",
        "category": "providers",
        "candidates": candidates,
    }


class _PassthroughEvaluator:
    def __init__(self, name: str, calls: list[str]) -> None:
        self.evaluator_name = name
        self._calls = calls

    def evaluate(self, *, subject: Any, metadata: EvaluatorMetadata, context: EvaluatorContext) -> EvaluatorResult:
        del subject
        del metadata
        del context
        self._calls.append(self.evaluator_name)
        return EvaluatorResult(allowed=True)


def test_missing_precedence_contract_blocks() -> None:
    evaluator = PrecedenceEvaluator()
    result = evaluator.evaluate(subject=_subject(candidates=[]), metadata=EvaluatorMetadata(), context=_context())
    assert result.allowed is False
    assert any(d.code == "X7P01" for d in result.diagnostics)


def test_malformed_precedence_contract_blocks() -> None:
    evaluator = PrecedenceEvaluator()
    result = evaluator.evaluate(
        subject=_subject(candidates=[]),
        metadata=_metadata(precedence={"rank_bounds": {"min": 0, "max": 1}}),
        context=_context(),
    )
    assert result.allowed is False
    assert any(d.code == "X7P02" for d in result.diagnostics)


def test_candidate_missing_required_fields_blocks() -> None:
    evaluator = PrecedenceEvaluator()
    bad = {"name": "x"}
    result = evaluator.evaluate(subject=_subject(candidates=[bad]), metadata=_metadata(), context=_context())
    assert result.allowed is False
    assert any(d.code == "X7P10" for d in result.diagnostics)


def test_rank_out_of_range_blocks() -> None:
    evaluator = PrecedenceEvaluator()
    c = _candidate(
        name="a",
        rank=9999,
        source="workspace",
        workspace="ws-1",
        trust="trusted",
        version="1.0.0",
        provenance_id="p1",
    )
    result = evaluator.evaluate(subject=_subject(candidates=[c]), metadata=_metadata(), context=_context())
    assert result.allowed is False
    assert any(d.code == "X7P12" for d in result.diagnostics)


def test_precedence_rank_wins_before_other_factors() -> None:
    evaluator = PrecedenceEvaluator()
    c1 = _candidate(
        name="winner",
        rank=1,
        source="plugin",
        workspace="ws-other",
        trust="authorized",
        version="1.0.0",
        provenance_id="z",
    )
    c2 = _candidate(
        name="loser",
        rank=2,
        source="workspace",
        workspace="ws-1",
        trust="trusted",
        version="9.0.0",
        provenance_id="a",
    )
    result = evaluator.evaluate(
        subject=_subject(candidates=[c1, c2]),
        metadata=_metadata(precedence=_precedence_contract(allow_cross_workspace=True)),
        context=_context(),
    )
    assert result.allowed is True
    assert result.transformed_subject is not None
    assert result.transformed_subject["selected_candidate_name"] == "winner"


def test_source_priority_workspace_over_stdlib_plugin_remote() -> None:
    evaluator = PrecedenceEvaluator()
    common = {
        "rank": 5,
        "workspace": "ws-1",
        "trust": "trusted",
        "version": "1.0.0",
        "federation_rank": 0,
    }
    candidates = [
        _candidate(name="remote", source="remote", provenance_id="d", **common),
        _candidate(name="plugin", source="plugin", provenance_id="c", **common),
        _candidate(name="stdlib", source="stdlib", provenance_id="b", **common),
        _candidate(name="workspace", source="workspace", provenance_id="a", **common),
    ]
    result = evaluator.evaluate(subject=_subject(candidates=candidates), metadata=_metadata(), context=_context())
    assert result.allowed is True
    assert result.transformed_subject is not None
    assert result.transformed_subject["selected_candidate_name"] == "workspace"


def test_workspace_match_priority_over_non_matching() -> None:
    evaluator = PrecedenceEvaluator()
    c1 = _candidate(
        name="local",
        rank=5,
        source="stdlib",
        workspace="ws-1",
        trust="trusted",
        version="1.0.0",
        provenance_id="a",
    )
    c2 = _candidate(
        name="other",
        rank=5,
        source="stdlib",
        workspace="ws-2",
        trust="trusted",
        version="1.0.0",
        provenance_id="b",
    )
    result = evaluator.evaluate(subject=_subject(candidates=[c2, c1]), metadata=_metadata(), context=_context())
    assert result.allowed is True
    assert result.transformed_subject is not None
    assert result.transformed_subject["selected_candidate_name"] == "local"


def test_trust_priority_breaks_tie() -> None:
    evaluator = PrecedenceEvaluator()
    c1 = _candidate(
        name="trusted",
        rank=5,
        source="plugin",
        workspace="ws-1",
        trust="trusted",
        version="1.0.0",
        provenance_id="a",
    )
    c2 = _candidate(
        name="authorized",
        rank=5,
        source="plugin",
        workspace="ws-1",
        trust="authorized",
        version="1.0.0",
        provenance_id="b",
    )
    result = evaluator.evaluate(subject=_subject(candidates=[c2, c1]), metadata=_metadata(), context=_context())
    assert result.allowed is True
    assert result.transformed_subject is not None
    assert result.transformed_subject["selected_candidate_name"] == "trusted"


def test_highest_version_wins_after_trust() -> None:
    evaluator = PrecedenceEvaluator()
    c1 = _candidate(
        name="v2",
        rank=5,
        source="plugin",
        workspace="ws-1",
        trust="trusted",
        version="2.1.0",
        provenance_id="a",
    )
    c2 = _candidate(
        name="v1",
        rank=5,
        source="plugin",
        workspace="ws-1",
        trust="trusted",
        version="1.9.9",
        provenance_id="b",
    )
    result = evaluator.evaluate(subject=_subject(candidates=[c2, c1]), metadata=_metadata(), context=_context())
    assert result.allowed is True
    assert result.transformed_subject is not None
    assert result.transformed_subject["selected_candidate_name"] == "v2"


def test_deterministic_tiebreak_uses_name_then_provenance_then_run_id() -> None:
    evaluator = PrecedenceEvaluator()
    c1 = _candidate(
        name="alpha",
        rank=5,
        source="plugin",
        workspace="ws-1",
        trust="trusted",
        version="1.0.0",
        provenance_id="b",
        run_id="z",
    )
    c2 = _candidate(
        name="beta",
        rank=5,
        source="plugin",
        workspace="ws-1",
        trust="trusted",
        version="1.0.0",
        provenance_id="a",
        run_id="a",
    )
    result = evaluator.evaluate(subject=_subject(candidates=[c2, c1]), metadata=_metadata(), context=_context())
    assert result.allowed is True
    assert any(d.code == "X7P80" for d in result.diagnostics)
    assert result.transformed_subject is not None
    assert result.transformed_subject["selected_candidate_name"] == "alpha"


def test_remote_outrank_blocked_by_federated_rule() -> None:
    evaluator = PrecedenceEvaluator()
    c_remote = _candidate(
        name="remote",
        rank=1,
        source="remote",
        workspace="ws-2",
        trust="trusted",
        version="9.0.0",
        provenance_id="r",
    )
    c_local = _candidate(
        name="local",
        rank=2,
        source="workspace",
        workspace="ws-1",
        trust="trusted",
        version="1.0.0",
        provenance_id="l",
    )
    result = evaluator.evaluate(
        subject=_subject(candidates=[c_remote, c_local]),
        metadata=_metadata(precedence=_precedence_contract(allow_cross_workspace=True)),
        context=_context(),
    )
    assert result.allowed is False
    assert any(d.code == "X7P40" for d in result.diagnostics)


def test_cross_workspace_violation_blocks_when_local_candidate_exists() -> None:
    evaluator = PrecedenceEvaluator()
    c_other = _candidate(
        name="other",
        rank=1,
        source="workspace",
        workspace="ws-2",
        trust="trusted",
        version="1.0.0",
        provenance_id="x",
    )
    c_local = _candidate(
        name="local",
        rank=2,
        source="workspace",
        workspace="ws-1",
        trust="trusted",
        version="1.0.0",
        provenance_id="y",
    )
    result = evaluator.evaluate(subject=_subject(candidates=[c_other, c_local]), metadata=_metadata(), context=_context())
    assert result.allowed is False
    assert any(d.code == "X7P30" for d in result.diagnostics)


def test_determinism_same_inputs_same_hash() -> None:
    evaluator = PrecedenceEvaluator()
    candidates = [
        _candidate(name="a", rank=1, source="workspace", workspace="ws-1", trust="trusted", version="1.0.0", provenance_id="a"),
        _candidate(name="b", rank=2, source="plugin", workspace="ws-1", trust="trusted", version="2.0.0", provenance_id="b"),
    ]
    subject = _subject(candidates=candidates)
    metadata = _metadata()
    context = _context()
    r1 = evaluator.evaluate(subject=subject, metadata=metadata, context=context)
    r2 = evaluator.evaluate(subject=subject, metadata=metadata, context=context)
    assert r1.canonical_hash() == r2.canonical_hash()


def test_pipeline_integration_precedence_runs_third_and_transforms_subject() -> None:
    calls: list[str] = []

    class _GovernancePass:
        evaluator_name = "governance"

        def evaluate(self, *, subject: Any, metadata: EvaluatorMetadata, context: EvaluatorContext) -> EvaluatorResult:
            del subject
            del metadata
            del context
            calls.append("governance")
            return EvaluatorResult(allowed=True)

    class _SecurityPass:
        evaluator_name = "security"

        def evaluate(self, *, subject: Any, metadata: EvaluatorMetadata, context: EvaluatorContext) -> EvaluatorResult:
            del subject
            del metadata
            del context
            calls.append("security")
            return EvaluatorResult(allowed=True)

    prec = PrecedenceEvaluator()
    fed = _PassthroughEvaluator("federation", calls)
    comp = _PassthroughEvaluator("compatibility", calls)
    replay = _PassthroughEvaluator("replay_sealing", calls)

    candidates = [
        _candidate(name="loser", rank=2, source="plugin", workspace="ws-1", trust="trusted", version="9.0.0", provenance_id="a"),
        _candidate(name="winner", rank=1, source="workspace", workspace="ws-1", trust="trusted", version="1.0.0", provenance_id="b"),
    ]

    result, trace = run_evaluator_pipeline(
        invocation_context=EvaluatorInvocationContext.SCENA_EXECUTION_ENVELOPE,
        evaluators=(_GovernancePass(), _SecurityPass(), prec, fed, comp, replay),
        subject=_subject(candidates=candidates),
        metadata=_metadata(),
        context=_context(),
    )

    assert result.allowed is True
    assert trace.executed_evaluators == (
        "governance",
        "security",
        "precedence",
        "federation",
        "compatibility",
        "replay_sealing",
    )
    assert calls == ["governance", "security", "federation", "compatibility", "replay_sealing"]
    assert result.transformed_subject is not None
    assert result.transformed_subject["selected_candidate_name"] == "winner"
