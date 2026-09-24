from __future__ import annotations

import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from chorais.cli.main import main


_CANONICAL_MCP_ERROR_FIELDS = {
    "error_code",
    "error_type",
    "message",
    "metadata",
    "model_id",
    "provider_id",
    "severity",
    "stage_id",
    "tool_id",
    "trace_hash",
}


class TestScenaCliDarkX1110(unittest.TestCase):
    """Dark-surface pin for the Batch E CLI error contract.

    CLI errors are normalized to canonical MCP error JSON on **stdout**
    (pinned by tests/test_hitl_3_batch_e_cli_errors.py); stderr stays clean
    and no raw exception text leaks.
    """

    def _assert_canonical_mcp_error_on_stdout(self, out, err) -> dict:
        self.assertEqual(err.getvalue(), "", "stderr must stay clean under the Batch E contract")
        raw = out.getvalue()
        try:
            parsed = json.loads(raw)
        except json.JSONDecodeError as exc:
            self.fail(f"stdout is not canonical MCP error JSON: {exc}: {raw[:200]!r}")
        self.assertTrue(_CANONICAL_MCP_ERROR_FIELDS.issubset(parsed.keys()))
        self.assertEqual(parsed["provider_id"], "cli")
        self.assertEqual(parsed["model_id"], "chorais")
        self.assertEqual(parsed["severity"], "error")
        self.assertTrue(parsed["trace_hash"])
        return parsed

    def test_exec_scena_unknown_run_id_returns_typed_not_found_error(self) -> None:
        out = io.StringIO()
        err = io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = main(["exec-scena", "missing-run-id", "--json"])

        self.assertEqual(code, 1)
        parsed = self._assert_canonical_mcp_error_on_stdout(out, err)
        self.assertEqual(parsed["stage_id"], "cli.scena_validation")
        self.assertIn("unknown run_id", parsed["message"])
        self.assertEqual(parsed["metadata"]["exception_type"], "ScenaIntegrationNotFoundError")

    def test_validate_chord_missing_file_returns_transport_error(self) -> None:
        out = io.StringIO()
        err = io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = main(["validate-chord", "missing-file.chord", "--json"])

        self.assertEqual(code, 1)
        parsed = self._assert_canonical_mcp_error_on_stdout(out, err)
        # ChordValidationTransportError subclasses ScenaIntegrationError
        # (chorais/cli/exec_scena.py:33), so the CLI stage branch labels both
        # cli.scena_validation — pinning the canonical actual value.
        self.assertEqual(parsed["stage_id"], "cli.scena_validation")
        self.assertIn("unable to read chord source", parsed["message"])

    def test_validate_chord_malformed_uri_returns_transport_error(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            _ = Path(td) / "ignored.chord"
            out = io.StringIO()
            err = io.StringIO()
            with redirect_stdout(out), redirect_stderr(err):
                code = main(["validate-chord", "http://example.com/file.chord", "--json"])

        self.assertEqual(code, 1)
        parsed = self._assert_canonical_mcp_error_on_stdout(out, err)
        self.assertEqual(parsed["stage_id"], "cli.scena_validation")
        self.assertIn("unable to read chord source", parsed["message"])


if __name__ == "__main__":
    unittest.main()
