from __future__ import annotations

import hashlib
import io
import json
from contextlib import redirect_stdout

import chord.cli as chord_cli


def _run_cli(*argv: str) -> tuple[int, str]:
    buf = io.StringIO()
    with redirect_stdout(buf):
        code = chord_cli.main(list(argv))
    return code, buf.getvalue()


def _extract_json_payload(output: str) -> dict[str, object]:
    start = output.find("{")
    if start < 0:
        raise AssertionError("Expected JSON payload in output")
    return json.loads(output[start:])


def _digest(payload: dict[str, object]) -> str:
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def test_cli_smoke_explain_and_inspect_commands_execute() -> None:
    commands = [
        ("--no-color", "explain", "examples/chord/basic.chord"),
        ("--no-color", "inspect", "scena", "examples/chord/basic.chord"),
        ("--no-color", "inspect", "ir", "examples/chord/basic.chord"),
        ("--no-color", "inspect", "effective-ir", "examples/chord/basic.chord"),
    ]

    for command in commands:
        code, _ = _run_cli(*command)
        assert code == 0


def test_diagnostics_outputs_are_deterministic() -> None:
    commands = [
        ("--no-color", "explain", "examples/chord/basic.chord"),
        ("--no-color", "inspect", "scena", "examples/chord/basic.chord"),
        ("--no-color", "inspect", "ir", "examples/chord/basic.chord"),
        ("--no-color", "inspect", "effective-ir", "examples/chord/basic.chord"),
    ]

    for command in commands:
        first_code, first_output = _run_cli(*command)
        second_code, second_output = _run_cli(*command)
        assert first_code == 0
        assert second_code == 0
        assert first_output == second_output


def test_no_color_outputs_have_no_ansi_sequences() -> None:
    commands = [
        ("--no-color", "explain", "examples/chord/basic.chord"),
        ("--no-color", "inspect", "scena", "examples/chord/basic.chord"),
        ("--no-color", "inspect", "ir", "examples/chord/basic.chord"),
        ("--no-color", "inspect", "effective-ir", "examples/chord/basic.chord"),
    ]

    for command in commands:
        code, output = _run_cli(*command)
        assert code == 0
        assert "\x1b[" not in output


def test_structured_output_for_scena_ir_and_effective_ir() -> None:
    scena_code, scena_output = _run_cli("--no-color", "inspect", "scena", "examples/chord/basic.chord")
    ir_code, ir_output = _run_cli("--no-color", "inspect", "ir", "examples/chord/basic.chord")
    eff_code, eff_output = _run_cli("--no-color", "inspect", "effective-ir", "examples/chord/basic.chord")

    assert scena_code == 0
    assert ir_code == 0
    assert eff_code == 0

    scena_payload = _extract_json_payload(scena_output)
    ir_payload = _extract_json_payload(ir_output)
    eff_payload = _extract_json_payload(eff_output)

    assert scena_payload["target"] == "scena"
    assert ir_payload["target"] == "ir"
    assert eff_payload["target"] == "effective-ir"

    assert isinstance(scena_payload["artifact"], dict)
    assert isinstance(ir_payload["artifact"], dict)
    assert isinstance(eff_payload["artifact"], dict)


def test_snapshot_scena_ir_and_effective_ir_dumps_are_stable() -> None:
    scena_code, scena_output = _run_cli("--no-color", "inspect", "scena", "examples/chord/basic.chord")
    ir_code, ir_output = _run_cli("--no-color", "inspect", "ir", "examples/chord/basic.chord")
    eff_code, eff_output = _run_cli("--no-color", "inspect", "effective-ir", "examples/chord/basic.chord")

    assert scena_code == 0
    assert ir_code == 0
    assert eff_code == 0

    scena_payload = _extract_json_payload(scena_output)
    ir_payload = _extract_json_payload(ir_output)
    eff_payload = _extract_json_payload(eff_output)

    assert _digest(scena_payload) == "58e988055a99360e4e892da31f4fe957094cedb63806ee1539ce445065a5f822"
    assert _digest(ir_payload) == "fb01c3381292099efe6d22a9f18de5f66e8c321d1f59f68000a1bcfef4110edc"
    assert _digest(eff_payload) == "a18aa2b6a8e0ce20174b9bcf752590ddd80b7dff75c04636b19db598bb1f7674"
