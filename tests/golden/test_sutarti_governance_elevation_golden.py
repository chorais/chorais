from __future__ import annotations

from sutarti.engine.runtime.engine import SutartiEngine


def test_governance_elevation_bootstrap_wires_chorais_authority() -> None:
    engine = SutartiEngine()
    state = engine.bootstrap()

    assert state.chorais_runtime_hub is not None
    assert state.chorais_execution_engine is not None
    assert state.registry_hub is not None
    assert state.execution_runtime is not None
