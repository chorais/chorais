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

    # WU-8 (I-2/I-3): the canonical scena diagnostic dump carries the
    # provenance evidence block (merge evidence + C1 hashed projection
    # records); the governed canonical form (to_dict/serialise/hash) is
    # unchanged — golden_ingestion/x5004 pin that. Only this diagnostic
    # fingerprint moved: 761d0865… -> 3b1782e0… (sanctioned under AD-10,
    # "Expected Pin Drift"; reconciliation deferred to programme-close per
    # E3), and subsequently 3b1782e0…/4d87a0c3…/97b47cb2… -> d40faff6…/
    # f89c1746…/ac9e1534… (WS6-D D2 verification, 2026-12-18).
    #
    # Attribution for the second movement (verified, not assumed): the
    # digests are byte-identical at the clean preservation-commit worktree
    # (1919440) and at the WS6-D D2-L1 working tree, so the drift is NOT
    # caused by the D2-L1 grammar/parser regeneration; it reflects accepted
    # diagnostic-dump carriage evolution accumulated since the pin was last
    # set (commit 91636a6f, 2025-10-21). A transient full-suite-only value
    # (775f5db5…, scena) observed in one regression run was order-dependent
    # cross-test residue eliminated by the ADR-0151/0152/0153 test-fake
    # identity corrections; the full-suite digest now converges with the
    # isolated deterministic digest. Accumulated diagnostic-fingerprint
    # reconciliation remains deferred to programme-close per AD-10/E3.
    # WS6-D D2-L3 movement (2026-12-18, verified not assumed): the additive
    # StageIR.binding_decls carriage (COMMISSION-02 §8) serialises as
    # "binding_decls: []" on every stage, moving the ir and effective-ir
    # diagnostic fingerprints. Attribution proven by digest inversion:
    # stripping ONLY binding_decls from the payloads reproduces the previous
    # pins exactly (f89c1746… / ac9e1534…). No other payload content moved.
    # Reconciliation remains deferred to programme-close per AD-10/E3.
    # WS6-D D2-L4 movement (2026-12-18, verified not assumed): the additive
    # ConditionalIR carriage (COMMISSION-02 §9) serialises "if_statements: []"
    # on every stage, moving the ir and effective-ir diagnostic fingerprints.
    # Attribution proven by digest inversion: stripping ONLY if_statements
    # from the payloads reproduces the previous pins exactly (7e71aea0… /
    # dda8e22a…). No other payload content moved; the scena diagnostic dump
    # is unchanged (d40faff6…). Reconciliation remains deferred to
    # programme-close per AD-10/E3.
    assert _digest(scena_payload) == "d40faff61b8d3b78966b7ac5d23b7f5782b32b768568be279d03b6da69c8197b"
    assert _digest(ir_payload) == "946b8a40cc4c2213500d724959aa0456ea2245987d229552951dcfab919e570c"
    assert _digest(eff_payload) == "e397671b8a40ddfe0fc3725bd215e7b096794f805d9469030ef5708fb0c6a78b"
