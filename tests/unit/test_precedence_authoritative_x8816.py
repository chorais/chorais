"""X.8.8.16 precedence fallback-removal regressions.

This suite enforces authoritative-only precedence arbitration across runtime
surfaces and ensures compatibility/shadow precedence helpers are not used.
"""

from __future__ import annotations

import inspect


def _source(mod: object) -> str:
    return inspect.getsource(mod)


def test_effective_builder_uses_authoritative_precedence_only() -> None:
    import chord.ir.effective_builder as mod

    src = _source(mod)
    assert "PrecedenceArbitrationEngine" in src
    assert "EvaluatorSignal(" in src
    assert "posture=\"authoritative\"" in src
    assert "RegistryPrecedenceRule" not in src
    assert "build_precedence_metadata(" not in src
    assert "evaluate_compatibility_for_resolution(" not in src


def test_stdlib_loader_uses_authoritative_precedence_only() -> None:
    import chord.stdlib.loader as mod

    src = _source(mod)
    assert "PrecedenceArbitrationEngine" in src
    assert "EvaluatorSignal(" in src
    assert "posture=\"bootstrap\"" in src or "posture=\"authoritative\"" in src
    assert "RegistryPrecedenceRule" not in src


def test_bootstrap_router_uses_authoritative_precedence_only() -> None:
    import chord.bootstrap.run_chord as mod

    src = _source(mod)
    assert "PrecedenceArbitrationEngine" in src
    assert "result.terminal_state != PrecedenceResultState.DOMINANT" in src
    assert "precedence_conflict" in src


def test_compat_registry_shim_no_legacy_precedence_helpers() -> None:
    import chorais.execution.compat.provider_registry_shim as mod

    src = _source(mod)
    assert "PrecedenceArbitrationEngine" in src
    assert "EvaluatorSignal(" in src
    assert "posture=\"authoritative\"" in src
    assert "RegistryPrecedenceRule" not in src
    assert "build_precedence_metadata(" not in src
    assert "x7_shadow_mode" not in src


def test_admission_no_legacy_precedence_helpers() -> None:
    import chorais.execution.admission as mod

    src = _source(mod)
    assert "PrecedenceArbitrationEngine" in src
    assert "EvaluatorSignal(" in src
    assert "posture=\"authoritative\"" in src
    assert "RegistryPrecedenceRule" not in src
    assert "build_precedence_metadata(" not in src


def test_runtime_hub_no_legacy_precedence_helpers() -> None:
    import chorais.execution.hub as mod

    src = _source(mod)
    assert "PrecedenceArbitrationEngine" in src
    assert "EvaluatorSignal(" in src
    assert "posture=\"authoritative\"" in src
    assert "RegistryPrecedenceRule" not in src


def test_authoritative_precedence_conflicts_include_diagnostics_payload() -> None:
    import chord.ir.effective_builder as effective_builder
    import chorais.execution.compat.provider_registry_shim as compat_shim
    import chorais.execution.admission as admission
    import chorais.execution.hub as hub

    assert "Diagnostics:" in _source(effective_builder)
    assert "Diagnostics:" in _source(compat_shim)
    assert "Diagnostics:" in _source(admission)
    assert "Diagnostics:" in _source(hub)
