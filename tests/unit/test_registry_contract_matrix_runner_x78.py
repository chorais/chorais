"""Unit tests for X.7.8 registry contract matrix runner."""

from __future__ import annotations

from chorais.execution.registry_contract_matrix_runner import (
    collect_matrix_bindings,
    compute_conformance_hash,
    generate_conformance_summary,
    run_contract_matrix,
)


def test_collect_matrix_bindings_covers_x60_to_x69() -> None:
    bindings = collect_matrix_bindings()
    assert list(bindings.keys()) == [
        "X.6.0",
        "X.6.1",
        "X.6.2",
        "X.6.3",
        "X.6.4",
        "X.6.5",
        "X.6.6",
        "X.6.7",
        "X.6.8",
        "X.6.9",
    ]
    assert all(bindings[contract] for contract in bindings)


def test_run_contract_matrix_returns_summary_and_hash() -> None:
    result = run_contract_matrix()
    assert "contracts" in result
    assert "summary" in result
    summary = result["summary"]
    assert "hash" in summary
    assert len(summary["hash"]) == 64
    assert "canonical_conformance_hash" in summary
    assert summary["canonical_conformance_hash_status"] in {"pass", "fail"}
    assert isinstance(summary["canonical_conformance_hash_present"], bool)


def test_generate_summary_is_deterministic() -> None:
    a = run_contract_matrix()
    b = run_contract_matrix()

    sa = generate_conformance_summary(a)
    sb = generate_conformance_summary(b)

    assert sa == sb


def test_compute_conformance_hash_is_stable() -> None:
    result = run_contract_matrix()
    summary = generate_conformance_summary(result)
    h1 = compute_conformance_hash(summary)
    h2 = compute_conformance_hash(summary)
    assert h1 == h2


def test_hash_changes_when_contract_status_changes() -> None:
    result = run_contract_matrix()
    summary = generate_conformance_summary(result)
    before = compute_conformance_hash(summary)

    summary["contracts"]["X.6.1"]["status"] = "fail"
    after = compute_conformance_hash(summary)
    assert before != after
