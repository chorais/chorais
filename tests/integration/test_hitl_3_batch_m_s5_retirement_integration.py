"""HITL-3 Batch M — M.4.4 S5 integration validation: retirement coexistence.

Integration area of the S5 validation mandate. Proves that after the
pseudo-envelope retirement the system still works as a whole:

- the standard CLI drives the real ADR-0092 bridge end-to-end
  (``main([...cognition run...])`` → shared core → ONE bridge → real
  delegation response envelope) — re-proven post-retirement;
- the trimmed Phase 8B.9 integration test file imports cleanly post-excision
  (no stale imports, no ``NameError`` residue) and exposes only its live
  component test classes;
- the live Phase 8B.9 surfaces (Abyss / Governance / Mesh / Provider) remain
  importable and functional from their authoritative modules.
"""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Any
from unittest.mock import patch

import pytest
from cognition.engine.contracts import PersonaModel as EnginePersonaModel
from cognition.engine.runtime import CognitionEngineRuntime
from chorais.cli.main import main
from chorais.natos.abyss import AbyssObjectKind
from chorais.natos.abyss_backend_file import AbyssFileStore

REPO_ROOT = Path(__file__).resolve().parents[2]

ACTOR = "DelegatedAnalyst@1.0.0"
QUERY = "Summarise the incident"


# ---------------------------------------------------------------------------
# Harness (mirrors the S7 integration harness)
# ---------------------------------------------------------------------------


class _PersonaEntry:
    def __init__(self, adapter: Any) -> None:
        self.adapter = adapter


class _PersonasRegistryStub:
    def __init__(self) -> None:
        self._entries: dict[str, Any] = {}

    def register(self, key: str, adapter: Any) -> None:
        self._entries[key] = _PersonaEntry(adapter)

    def get(self, key: str) -> Any:
        return self._entries.get(key)


class _DelegationHub:
    def __init__(self) -> None:
        self.personas = _PersonasRegistryStub()

    def get_registry(self, name: str) -> Any:
        if name == "personas":
            return self.personas
        raise KeyError(name)


def _engine_persona_model() -> EnginePersonaModel:
    return EnginePersonaModel(
        persona_id=ACTOR,
        version="1.0.0",
        cognition={"role": "analyst"},
        config={"temperature": 0.2},
    )


def _hub() -> _DelegationHub:
    hub = _DelegationHub()
    hub.personas.register(ACTOR, _engine_persona_model())
    return hub


# ---------------------------------------------------------------------------
# Standard CLI bridge e2e — post-retirement
# ---------------------------------------------------------------------------


class TestBridgeEndToEndPostRetirement:
    def test_main_cognition_run_still_drives_the_bridge(self, capsys: Any) -> None:
        hub = _hub()
        with patch(
            "chorais.cli.cognition_integration.build_runtime_hub", lambda: hub
        ):
            exit_code = main(
                ["--no-color", "cognition", "run", QUERY, "--persona", ACTOR]
            )

        assert exit_code == 0
        envelope = json.loads(capsys.readouterr().out)
        assert envelope["envelope_kind"] == "delegation"
        assert envelope["envelope_type"] == "delegation.response"
        payload = envelope["payload"]
        assert payload["actor_reference"] == ACTOR
        assert payload["outputs"]["selected_persona_id"] == ACTOR
        assert payload["replay_metadata"]["delegation_counter"] == 1

    def test_response_originates_from_the_one_bridge(
        self, capsys: Any, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        hub = _hub()

        calls: list[str] = []
        original = CognitionEngineRuntime.execute_delegation

        def _capture(self_facade: Any, envelope: Any, **kwargs: Any) -> Any:
            calls.append("bridge")
            return original(self_facade, envelope, **kwargs)

        monkeypatch.setattr(
            "cognition.engine.runtime.CognitionEngineRuntime.execute_delegation",
            _capture,
        )
        monkeypatch.setattr(
            "chorais.cli.cognition_integration.build_runtime_hub", lambda: hub
        )

        exit_code = main(
            ["--no-color", "cognition", "run", QUERY, "--persona", ACTOR]
        )
        assert exit_code == 0
        capsys.readouterr()
        assert calls == ["bridge"]


# ---------------------------------------------------------------------------
# Trimmed Phase 8B.9 file: imports cleanly, live classes only
# ---------------------------------------------------------------------------


class TestTrimmedPhase8B9Module:
    @pytest.fixture(scope="class")
    def trimmed_module(self) -> Any:
        spec = importlib.util.spec_from_file_location(
            "phase8b9_integration_tests_s5",
            REPO_ROOT / "tests" / "phase8b9_integration_tests.py",
        )
        assert spec is not None and spec.loader is not None
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module

    def test_imports_cleanly_post_excision(self, trimmed_module: Any) -> None:
        assert trimmed_module is not None

    def test_retired_class_is_absent(self, trimmed_module: Any) -> None:
        assert not hasattr(trimmed_module, "TestCognitionIntegration")
        assert not hasattr(trimmed_module, "CognitionSemanticPipeline")
        assert not hasattr(trimmed_module, "CognitionTraceHandler")
        assert not hasattr(trimmed_module, "get_cognition_registry")

    def test_live_component_classes_present(self, trimmed_module: Any) -> None:
        for name in (
            "TestAbyssFileStore",
            "TestGovernanceAnalytics",
            "TestMeshPropagation",
            "TestProviderIntegration",
            "TestPhase8B9Integration",
        ):
            assert hasattr(trimmed_module, name), name


# ---------------------------------------------------------------------------
# Live Phase 8B.9 surfaces remain functional
# ---------------------------------------------------------------------------


class TestLive8B9SurfacesFunctional:
    def test_abyss_store_round_trip(self) -> None:
        with TemporaryDirectory() as tmpdir:
            store = AbyssFileStore(tmpdir)
            ref = store.put(
                execution_id="exec_s5_integration",
                object_id="obj_s5_integration",
                data=b"s5 retirement coexistence",
                kind=AbyssObjectKind.JSON,
            )
            assert ref.execution_id == "exec_s5_integration"
            obj = store.get(ref)
            assert obj.data == b"s5 retirement coexistence"

    def test_governance_and_mesh_modules_importable(self) -> None:
        from chorais.execution.mesh_propagation import MeshPropagationTracker
        from chorais.governance.analytics_engine import (
            ComplianceAuditor,
            ComplianceLevel,
        )

        auditor = ComplianceAuditor()
        context = {
            "cli_info": {
                "flags": ["envelope_version", "namespace", "output_format", "no_color"]
            },
            "output": {
                "envelope_version": 1,
                "execution_id": "exec_s5_integration",
                "runtime_result": {"status": "success"},
            },
        }
        report = auditor.audit(context)
        assert "overall_level" in report
        assert ComplianceLevel is not None

        tracker = MeshPropagationTracker()
        assert tracker.nodes == {}