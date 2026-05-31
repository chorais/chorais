from __future__ import annotations

import unittest
from pathlib import Path

from tests.examples._x142_harness import (
    assert_no_freeze_manifest_drift,
    assert_replay_shapes_and_metadata,
    execute_scena_via_frozen_entrypoint,
    load_pipeline_artifacts,
)


EXAMPLE_PATH = Path(__file__).resolve().parents[2] / "examples" / "chord" / "provider.chord"


class TestProviderScenaX142(unittest.TestCase):
    def test_provider_backed_pipeline_and_deterministic_envelopes(self) -> None:
        artifacts = load_pipeline_artifacts(EXAMPLE_PATH)
        self.assertFalse(artifacts.validated_scena.has_errors)

        first = execute_scena_via_frozen_entrypoint(artifacts.scena_ir)
        second = execute_scena_via_frozen_entrypoint(artifacts.scena_ir)

        assert_replay_shapes_and_metadata(first)
        self.assertEqual(first["replay_entries"], second["replay_entries"])

        tool_names = [entry["tool_name"] for entry in first["replay_entries"]]
        self.assertIn("llm_generate", tool_names)
        self.assertIn("http_fetch", tool_names)
        self.assertIn("embed", tool_names)

        mismatch_errors = [
            entry["replay_metadata"]["tool_error"]
            for entry in first["replay_entries"]
            if entry.get("execution_status") == "error"
        ]
        self.assertTrue(any(isinstance(err, dict) and err.get("code") == "runtime.binding.capability_mismatch" for err in mismatch_errors))

        assert_no_freeze_manifest_drift()


if __name__ == "__main__":
    unittest.main()
