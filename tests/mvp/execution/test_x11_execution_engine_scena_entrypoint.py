from __future__ import annotations

import unittest

from chorais.runtime.execution_engine import ExecutionEngine


class _ScenaExecutorStub:
    def __init__(self) -> None:
        self.calls: list[tuple[str, object, object]] = []

    def execute_run_id(self, run_id: str, initial_context: object) -> dict[str, object]:
        self.calls.append(("run_id", run_id, initial_context))
        return {"status": "success", "mode": "run_id", "run_id": run_id}

    def execute_spec(self, scena_spec: dict[str, object], initial_context: object) -> dict[str, object]:
        self.calls.append(("spec", scena_spec, initial_context))
        return {"status": "success", "mode": "spec", "run_id": scena_spec.get("run_id", "")}


class _HubStub:
    providers = {}


class _ExecutorStub:
    def execute(self, *args, **kwargs):
        del args, kwargs
        return {"status": "ok"}


class TestX11ExecutionEngineScenaEntrypoint(unittest.TestCase):
    def test_execute_scena_delegates_to_run_id_path(self) -> None:
        stub = _ScenaExecutorStub()
        engine = ExecutionEngine(
            provider_registry=_HubStub(),
            registry_hub=_HubStub(),
            scena_executor=stub,
            persona_executor=_ExecutorStub(),
            cluster_executor=_ExecutorStub(),
            assembly_executor=_ExecutorStub(),
        )

        result = engine.execute_scena(run_id="run-100", initial_context={"x": 1})

        self.assertEqual(result["mode"], "run_id")
        self.assertEqual(stub.calls[0][0], "run_id")
        self.assertEqual(stub.calls[0][1], "run-100")

    def test_execute_scena_delegates_to_spec_path(self) -> None:
        stub = _ScenaExecutorStub()
        engine = ExecutionEngine(
            provider_registry=_HubStub(),
            registry_hub=_HubStub(),
            scena_executor=stub,
            persona_executor=_ExecutorStub(),
            cluster_executor=_ExecutorStub(),
            assembly_executor=_ExecutorStub(),
        )

        result = engine.execute_scena(scena_spec={"run_id": "run-200", "steps": []}, initial_context={"y": 2})

        self.assertEqual(result["mode"], "spec")
        self.assertEqual(stub.calls[0][0], "spec")

    def test_execute_scena_requires_run_id_or_spec(self) -> None:
        stub = _ScenaExecutorStub()
        engine = ExecutionEngine(
            provider_registry=_HubStub(),
            registry_hub=_HubStub(),
            scena_executor=stub,
            persona_executor=_ExecutorStub(),
            cluster_executor=_ExecutorStub(),
            assembly_executor=_ExecutorStub(),
        )

        with self.assertRaises(Exception):
            engine.execute_scena(initial_context={})


if __name__ == "__main__":
    unittest.main()
