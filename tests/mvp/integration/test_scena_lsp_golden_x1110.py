from __future__ import annotations

import unittest

from chorais.cli.exec_scena import build_integration_hub, execute_scena_transport
from chorais.lsp.scena_handlers import ScenaLSPHandlers


def _normalize_for_parity(value):
    if isinstance(value, dict):
        return {
            key: _normalize_for_parity(item)
            for key, item in value.items()
            if key not in {"timestamp", "started_at", "finished_at", "latency_ms"} and "snapshot" not in key
            # Timing-derived keys (e.g. duration_ms, total_duration_ms) are wall-clock
            # measurements that legitimately differ between the two execution paths
            # under load; parity is structural, not timing-based.
            and not str(key).endswith("_ms")
        }
    if isinstance(value, list):
        return [_normalize_for_parity(item) for item in value]
    return value
    if isinstance(value, list):
        return [_normalize_for_parity(item) for item in value]
    return value


def _valid_source() -> str:
    return """\
profile chorais@1.0 {
    posture: \"chorais@1.0.0\"
    compatibility: { postures [\"chorais@1.0.0\"] }
}

assembly Main@1.0 {}

chorus > Suite@1.0 {
    assemblies {
        main Main@1.0
    }
}

scena > Sample@1.0.0 {
    stage Start {
        tool bootstrap(mode: \"safe\")
    }

    run {
        chorus: Suite@1.0
    }
}
"""


class TestScenaLspGoldenX1110(unittest.TestCase):
    def test_scena_execute_and_followup_provenance_diagnostics_snapshot(self) -> None:
        hub = build_integration_hub()
        handlers = ScenaLSPHandlers(hub=hub)
        scena_spec = {
            "run_id": "run-x1110-lsp",
            "steps": [
                {
                    "id": "n1",
                    "kind": "provider",
                    "provider": "provider.integration",
                    "model": "model.integration",
                    "prompt": "hello",
                    "output_name": "out",
                }
            ],
        }
        execute_payload = handlers.handle_request(
            "scena/execute",
            {
                "scena_spec": scena_spec,
                "initial_context": {},
            },
        )

        self.assertIn("scena_result", execute_payload)
        self.assertIn("provenance_chain", execute_payload)
        self.assertIn("diagnostics", execute_payload)
        self.assertIn("snapshot_ids", execute_payload)
        transport_payload = execute_scena_transport(scena_spec, hub=build_integration_hub(), initial_context={})
        self.assertEqual(
            _normalize_for_parity(execute_payload),
            _normalize_for_parity(transport_payload),
        )

        run_id = execute_payload["scena_result"]["run_id"]
        provenance_payload = handlers.handle_request("scena/provenance", {"run_id": run_id})
        diagnostics_payload = handlers.handle_request("scena/diagnostics", {"run_id": run_id})

        self.assertEqual(provenance_payload["provenance_chain"], execute_payload["provenance_chain"])
        self.assertEqual(
            diagnostics_payload["diagnostics"],
            execute_payload["provenance_chain"].get("diagnostics", {}),
        )

        snapshot_id = execute_payload["snapshot_ids"][0]
        snapshot_payload = handlers.handle_request("scena/snapshot", {"snapshot_id": snapshot_id})
        self.assertEqual(snapshot_payload["snapshot_id"], snapshot_id)
        self.assertIn("snapshot", snapshot_payload)

    def test_chord_validate_handlers_forward_runtime_validation_payload(self) -> None:
        handlers = ScenaLSPHandlers()
        text = _valid_source()

        persona_payload = handlers.handle_request("chord/validatePersona", {"uri": "file:///workspace/sample.chord", "text": text})
        cluster_payload = handlers.handle_request("chord/validateCluster", {"uri": "file:///workspace/sample.chord", "text": text})
        assembly_payload = handlers.handle_request("chord/validateAssembly", {"uri": "file:///workspace/sample.chord", "text": text})
        chorus_payload = handlers.handle_request("chord/validateChorus", {"uri": "file:///workspace/sample.chord", "text": text})
        scena_payload = handlers.handle_request("chord/validateScena", {"uri": "file:///workspace/sample.chord", "text": text})
        file_payload = handlers.handle_request("chord/validateFile", {"uri": "file:///workspace/sample.chord", "text": text})

        for payload in [persona_payload, cluster_payload, assembly_payload, chorus_payload, scena_payload, file_payload]:
            self.assertIn("runtime_validation", payload)
            self.assertIn("diagnostics", payload["runtime_validation"])


if __name__ == "__main__":
    unittest.main()
