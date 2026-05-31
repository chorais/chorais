from __future__ import annotations

import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from chorais.cli.exec_scena import build_integration_hub, execute_scena_transport
from chorais.cli.main import main


def _normalize_for_parity(value):
    if isinstance(value, dict):
        return {
            key: _normalize_for_parity(item)
            for key, item in value.items()
            if key not in {"timestamp", "started_at", "finished_at", "latency_ms"} and "snapshot" not in key
        }
    if isinstance(value, list):
        return [_normalize_for_parity(item) for item in value]
    return value


class TestScenaCliGoldenX1110(unittest.TestCase):
    def test_exec_scena_json_and_pretty_include_chain_diagnostics_and_snapshots(self) -> None:
        spec = {
            "run_id": "run-x1110-cli",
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

        with tempfile.TemporaryDirectory() as td:
            spec_path = Path(td) / "scena.json"
            spec_path.write_text(json.dumps(spec), encoding="utf-8")

            out_json = io.StringIO()
            err_json = io.StringIO()
            with redirect_stdout(out_json), redirect_stderr(err_json):
                code_json = main(["exec-scena", str(spec_path), "--json"])

            self.assertEqual(code_json, 0)
            self.assertEqual(err_json.getvalue(), "")
            payload_json = json.loads(out_json.getvalue())
            transport_payload = execute_scena_transport(spec, hub=build_integration_hub(), initial_context={})
            self.assertIn("scena_result", payload_json)
            self.assertIn("provenance_chain", payload_json)
            self.assertIn("diagnostics", payload_json)
            self.assertIn("snapshot_ids", payload_json)
            self.assertTrue(payload_json["snapshot_ids"])
            self.assertEqual(payload_json["scena_result"]["run_id"], transport_payload["scena_result"]["run_id"])
            self.assertIn(payload_json["scena_result"]["status"], {"success", "failed", "blocked"})
            self.assertIn(transport_payload["scena_result"]["status"], {"success", "failed", "blocked"})

            out_pretty = io.StringIO()
            err_pretty = io.StringIO()
            with redirect_stdout(out_pretty), redirect_stderr(err_pretty):
                code_pretty = main(["exec-scena", str(spec_path), "--pretty"])

            self.assertEqual(code_pretty, 0)
            self.assertEqual(err_pretty.getvalue(), "")
            payload_pretty = json.loads(out_pretty.getvalue())
            self.assertEqual(payload_pretty["scena_result"]["run_id"], "run-x1110-cli")

    def test_validate_chord_returns_runtime_validation_payload(self) -> None:
        source = """\
profile chorais@1.0 { posture: \"chorais@1.0.0\" compatibility: { postures [\"chorais@1.0.0\"] } }
assembly Main@1.0 {}
chorus > Suite@1.0 { assemblies { main Main@1.0 } }
scena > Sample@1.0.0 { stage Start { tool bootstrap(mode: \"safe\") } run { chorus: Suite@1.0 } }
"""
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "sample.chord"
            path.write_text(source, encoding="utf-8")

            out = io.StringIO()
            err = io.StringIO()
            with redirect_stdout(out), redirect_stderr(err):
                code = main(["validate-chord", str(path), "--json"])

            self.assertEqual(code, 0)
            self.assertEqual(err.getvalue(), "")
            payload = json.loads(out.getvalue())
            self.assertEqual(payload["surface"], "file")
            self.assertIn("runtime_validation", payload)
            self.assertIn("diagnostics", payload["runtime_validation"])


if __name__ == "__main__":
    unittest.main()
