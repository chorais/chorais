from __future__ import annotations

import unittest

from chorais.cli.exec_scena import execute_scena_transport
from chorais.lsp.scena_handlers import ScenaLSPHandlers
from tests.fastlane.x1011._helpers import build_registered_hub, normalized_payload


class TestFastlaneX11Lsp(unittest.TestCase):
    def test_lsp_execute_matches_direct_executor_payload_shape(self) -> None:
        hub = build_registered_hub("run-fastlane-lsp")
        spec = {"run_id": "run-fastlane-lsp", "steps": [{"id": "n1", "kind": "provider", "prompt": "hi", "output_name": "out"}]}
        lsp_payload = ScenaLSPHandlers(hub=hub).handle_request("scena/execute", {"scena_spec": spec, "initial_context": {"variables": {}}})
        direct_payload = execute_scena_transport(spec, hub=build_registered_hub("run-fastlane-lsp"), initial_context={"variables": {}})
        self.assertEqual(normalized_payload(lsp_payload), normalized_payload(direct_payload))

    def test_lsp_provenance_diagnostics_and_snapshot_are_readable(self) -> None:
        hub = build_registered_hub("run-fastlane-lsp-read")
        handlers = ScenaLSPHandlers(hub=hub)
        execute_payload = handlers.handle_request(
            "scena/execute",
            {"scena_spec": {"run_id": "run-fastlane-lsp-read", "steps": [{"id": "n1", "kind": "provider", "prompt": "ok", "output_name": "out"}]}, "initial_context": {}},
        )
        run_id = execute_payload["scena_result"]["run_id"]
        chain = handlers.handle_request("scena/provenance", {"run_id": run_id})
        diag = handlers.handle_request("scena/diagnostics", {"run_id": run_id})
        snap = handlers.handle_request("scena/snapshot", {"snapshot_id": execute_payload["snapshot_ids"][0]})
        self.assertIn("provenance_chain", chain)
        self.assertIn("diagnostics", diag)
        self.assertIn("snapshot", snap)


if __name__ == "__main__":
    unittest.main()
