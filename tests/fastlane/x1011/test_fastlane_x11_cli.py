from __future__ import annotations

import unittest

from chorais.cli.exec_scena import execute_scena_transport
from tests.fastlane.x1011._helpers import build_registered_hub


class TestFastlaneX11Cli(unittest.TestCase):
    def test_cli_transport_returns_required_execution_surfaces(self) -> None:
        hub = build_registered_hub("run-fastlane-cli")
        payload = execute_scena_transport(
            {"run_id": "run-fastlane-cli", "steps": [{"id": "n1", "kind": "provider", "prompt": "hello", "output_name": "out"}]},
            hub=hub,
            initial_context={"variables": {}},
        )
        self.assertIn("scena_result", payload)
        self.assertIn("provenance_chain", payload)
        self.assertIn("diagnostics", payload)
        self.assertIn("snapshot_ids", payload)
        self.assertEqual(payload["scena_result"]["run_id"], "run-fastlane-cli")


if __name__ == "__main__":
    unittest.main()
