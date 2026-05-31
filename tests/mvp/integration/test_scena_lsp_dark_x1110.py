from __future__ import annotations

import unittest

from chorais.lsp.scena_handlers import ScenaIntegrationNotFoundError, ScenaLSPHandlers


class TestScenaLspDarkX1110(unittest.TestCase):
    def test_unknown_run_id_raises_typed_not_found(self) -> None:
        handlers = ScenaLSPHandlers()
        with self.assertRaises(ScenaIntegrationNotFoundError):
            handlers.handle_request("scena/execute", {"run_id": "missing-run"})

    def test_unknown_snapshot_id_raises_typed_not_found(self) -> None:
        handlers = ScenaLSPHandlers()
        with self.assertRaises(ScenaIntegrationNotFoundError):
            handlers.handle_request("scena/snapshot", {"snapshot_id": "snapshot:runtime:99999999"})

    def test_lsp_payloads_are_json_serializable(self) -> None:
        handlers = ScenaLSPHandlers()
        payload = handlers.handle_request(
            "scena/execute",
            {
                "scena_spec": {
                    "run_id": "run-x1110-dark",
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
            },
        )
        import json

        json.dumps(payload, sort_keys=True)


if __name__ == "__main__":
    unittest.main()
