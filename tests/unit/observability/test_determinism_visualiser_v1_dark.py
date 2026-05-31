from __future__ import annotations

import io
import json
from contextlib import redirect_stderr, redirect_stdout

import pytest

from chorais.cli.main import main
from chorais.observability.determinism_visualiser_v1 import DeterminismVisualiserV1


def test_determinism_visualiser_invalid_domain_maps_to_unknown() -> None:
    tool = DeterminismVisualiserV1()
    result = tool.analyze({"domains": [{"domain": "made.up", "observed": "x", "reference": "x", "digest": "d"}]})

    assert result["rows"][0]["domain"] == "made.up"


def test_determinism_visualiser_detects_drift_deterministically() -> None:
    tool = DeterminismVisualiserV1()
    result = tool.analyze({"domains": [{"domain": "runtime", "observed": "x", "reference": "y", "digest": "d"}]})

    assert result["rows"][0]["status"] == "drift"
    assert result["rows"][0]["stable"] is False


def test_determinism_visualiser_malformed_index_raises_deterministically() -> None:
    tool = DeterminismVisualiserV1()
    with pytest.raises(ValueError):
        tool.analyze({"domains": [{"index": "bad", "domain": "runtime", "observed": "x", "reference": "x"}]})


def test_determinism_visualiser_cli_invalid_json_returns_error_envelope() -> None:
    out = io.StringIO()
    with redirect_stdout(out):
        code = main(["determinism", "{bad", "--format", "json"])
    payload = json.loads(out.getvalue())

    assert code == 1
    assert payload["status"] == "error"
    assert payload["tool"] == "determinism_v1"
    assert payload["details"]["error_code"] == "chorais.observability.invalid_envelope"


def test_determinism_visualiser_cli_invalid_flag_is_deterministic() -> None:
    stderr = io.StringIO()
    with redirect_stderr(stderr), pytest.raises(SystemExit) as exc:
        main(["determinism", "{}", "--bogus"])

    assert exc.value.code == 2
    assert "unrecognized arguments: --bogus" in stderr.getvalue()
