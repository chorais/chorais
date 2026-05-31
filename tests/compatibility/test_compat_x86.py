from __future__ import annotations


def test_compat_required_tranche_artifacts_exist(tranche_root, decor_root) -> None:
    documentation_root = tranche_root.parents[1] / "testing" / "tranche-X.8.6"
    required = (
        tranche_root / "ticket-map.md",
        tranche_root / "X.8.6.3-fill.md",
        tranche_root / "X.8.6.4-fill.md",
        tranche_root / "implementation-log-X.8.6.1.md",
        tranche_root / "implementation-log-X.8.6.2.md",
        tranche_root / "implementation-log-X.8.6.5.md",
        tranche_root / "implementation-log-X.8.6.6.md",
        tranche_root / "implementation-log-X.8.6.7.md",
        tranche_root / "implementation-log-X.8.6.8.md",
        tranche_root / "implementation-log-X.8.6.9.md",
        tranche_root / "implementation-log-X.8.6.10.md",
        documentation_root / "test-file-index.md",
        documentation_root / "behavioural-coverage-summary.md",
        documentation_root / "anomalies-or-deviations.md",
        documentation_root / "execution-log.md",
        decor_root / "day-0-decor.md",
        decor_root / "update-01.md",
        decor_root / "conceptual-artefacts" / "X.8.6.3-precedence-surface-model.md",
        decor_root / "conceptual-artefacts" / "X.8.6.4-precedence-ordering-rules.md",
    )
    missing = [str(path) for path in required if not path.exists()]
    assert not missing, f"Missing required artifacts: {missing}"


def test_compat_decor_and_fill_alignment_tokens_present(tranche_root, decor_root) -> None:
    day0 = (decor_root / "day-0-decor.md").read_text(encoding="utf-8")
    fill3 = (tranche_root / "X.8.6.3-fill.md").read_text(encoding="utf-8")
    fill4 = (tranche_root / "X.8.6.4-fill.md").read_text(encoding="utf-8")
    conceptual3 = (decor_root / "conceptual-artefacts" / "X.8.6.3-precedence-surface-model.md").read_text(
        encoding="utf-8"
    )
    conceptual4 = (decor_root / "conceptual-artefacts" / "X.8.6.4-precedence-ordering-rules.md").read_text(
        encoding="utf-8"
    )

    assert "precedence" in day0.lower()
    assert "metadata" in (fill3 + conceptual3).lower()
    assert "ordering" in (fill4 + conceptual4).lower()
