"""WS3-D D5 OB CLI presentation probe (addendum WS3-D-OUTPUT-01).

Verifies the dedicated OUTPUTS presentation through BOTH canonical CLI
execution pathways, from actual Chord source:

- ``chord run``: --output text (human OUTPUTS block), default/json (additive
  structured field), --output yaml, no-outputs byte-shape preservation
  (OB-15), and failure integrity (OB-13).
- ``chorais run``: additive envelope ``outputs`` / ``outputs_failures`` with
  the frozen ``runtime_result`` sub-key untouched, and yaml format.

Values asserted are never hardcoded: the resolved expected values are taken
from a canonical JSON run first, then the text/yaml presentations are
checked against them. The CLI never re-resolves references (OB-G2).

Run:  .venv/bin/python <this file>
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

REPO_ROOT = Path("/Users/calum.shaw-mackay/dev/chorais")
PROBE_TARGET = Path("/tmp/ws3d-d5-probe.Vkxs/target")
VENV_PYTHON = REPO_ROOT / ".venv" / "bin" / "python"
PROBE_IDENTITY = "probe@0.1.0"
POLICY_RECORD = {
    "distribution": "chorais-probe",
    "version": "0.1.0",
    "basis": "WS3-D D5 output realisation; authorised by figurativelycthulhu",
    "environment": "test",
}

sys.path.insert(0, str(Path(__file__).parent))
from ws3d_p1p2_probe import _P1_SOURCE, _P2_SOURCE  # noqa: E402

_FAILURE_SOURCE = _P1_SOURCE.replace(
    '    example: "ws3d-d5-p1-memory-pairing"',
    '    example: "ws3d-d5-ob-failure-integrity"',
).replace(
    '    plain: "literal-value"',
    '    broken: "${stages.stage_Nope.x.output_text}"',
)

_NO_OUTPUTS_SOURCE = _P2_SOURCE.replace(
    '  outputs {\n    greeting: "${inputs.query | upper}"\n  }\n',
    "",
).replace(
    '    example: "ws3d-d5-p2-entry-terminal"',
    '    example: "ws3d-d5-ob-no-declared-outputs"',
)

_CHILD = (
    "from {module} import main\n"
    "import sys\n"
    "sys.exit(main())\n"
)

_FAILURES: list[str] = []


def check(name: str, ok: bool, detail: str = "") -> None:
    status = "PASS" if ok else "FAIL"
    print(f"[{status}] {name}" + (f" :: {detail}" if detail and not ok else ""))
    if not ok:
        _FAILURES.append(name)


def cli(module: str, args: list[str]) -> subprocess.CompletedProcess[str]:
    env = dict(os.environ)
    env["PYTHONPATH"] = str(PROBE_TARGET)
    env["CHORAIS_LOCAL_DEVELOPMENT_PLUGINS"] = json.dumps(
        {PROBE_IDENTITY: dict(POLICY_RECORD)}
    )
    return subprocess.run(
        [str(VENV_PYTHON), "-c", _CHILD.format(module=module), *args],
        capture_output=True,
        text=True,
        env=env,
        timeout=300,
        cwd=str(REPO_ROOT),
    )


def chord_run(path: Path, *extra: str) -> subprocess.CompletedProcess[str]:
    return cli("chord.cli", ["run", str(path), *extra])


def chorais_run(path: Path, *extra: str) -> subprocess.CompletedProcess[str]:
    # --output-format belongs to the chorais main parser, so it must precede
    # the subcommand token.
    return cli("chorais.cli.main", [*extra, "run", str(path)])


def main() -> None:
    tmp = Path(tempfile.mkdtemp(prefix="ws3d-ob-cli-"))
    p1 = tmp / "p1.chord"
    p1.write_text(_P1_SOURCE)
    p2 = tmp / "p2.chord"
    p2.write_text(_P2_SOURCE)
    failure = tmp / "failure.chord"
    failure.write_text(_FAILURE_SOURCE)
    no_outputs = tmp / "no_outputs.chord"
    no_outputs.write_text(_NO_OUTPUTS_SOURCE)

    print(f"workdir: {tmp}")

    # ---------------------------------------------------------------- chord run
    print("=" * 30, "chord run: default JSON presentation (P1)", "=" * 30)
    proc = chord_run(p1)
    check("chord run P1 exit 0", proc.returncode == 0, proc.stderr[-800:])
    try:
        payload = json.loads(proc.stdout)
        ok = True
    except Exception as exc:  # noqa: BLE001
        check("chord run P1 stdout parses as JSON", False, f"{exc}")
        return
    check("chord run P1 stdout parses as JSON", ok)
    check(
        "chord run P1 additive outputs == {captured, plain}",
        payload.get("outputs") == {
            "captured": payload["outputs"].get("captured"),
            "plain": "literal-value",
        }
        and isinstance(payload["outputs"].get("captured"), str)
        and payload["outputs"]["captured"] != "",
        json.dumps(payload.get("outputs"), default=str)[:400],
    )
    captured_value = payload["outputs"]["captured"]
    check(
        "chord run P1 no outputs_failures",
        "outputs_failures" not in payload,
    )
    if "runtime_result" in payload:
        check(
            "chord run P1 runtime_result sub-key untouched (no outputs key)",
            "outputs" not in payload["runtime_result"]
            and "outputs_failures" not in payload["runtime_result"],
        )
    else:
        print("[info] chord run payload is the canonical result directly")

    print("=" * 30, "chord run: --output yaml (P1)", "=" * 30)
    proc = chord_run(p1, "--output", "yaml")
    check("chord run P1 yaml exit 0", proc.returncode == 0, proc.stderr[-800:])
    try:
        import yaml

        ydoc = yaml.safe_load(proc.stdout)
        check(
            "chord run P1 yaml parses with additive outputs",
            isinstance(ydoc, dict) and ydoc.get("outputs", {}).get("plain")
            == "literal-value"
            and ydoc["outputs"]["captured"] == captured_value,
        )
    except ImportError:
        print("[info] pyyaml unavailable; skipping yaml parse assertion")
    except Exception as exc:  # noqa: BLE001
        check("chord run P1 yaml parses with additive outputs", False, str(exc))

    print("=" * 30, "chord run: --output text (P1)", "=" * 30)
    proc = chord_run(p1, "--output", "text")
    check("chord run P1 text exit 0", proc.returncode == 0, proc.stderr[-800:])
    text = proc.stdout
    check("chord run P1 text has OUTPUTS header", "OUTPUTS" in text)
    check("chord run P1 text has captured entry", "captured:" in text)
    check(
        "chord run P1 text shows resolved captured value",
        f"  {captured_value}" in text,
        text[:600],
    )
    check(
        "chord run P1 text shows plain literal",
        "plain:" in text and "  literal-value" in text,
        text[:600],
    )

    print("=" * 30, "chord run: P2 entry-terminal, missing input (OUT-08)", "=" * 30)
    # The CLI supplies no composition inputs in this invocation, so the
    # declared inputs.* output must fail explicitly — never silently empty.
    # (The P2 happy path with inputs supplied is proven by ws3d_p1p2_probe.)
    proc = chord_run(p2)
    check("chord run P2 exit 0", proc.returncode == 0, proc.stderr[-800:])
    p2payload = json.loads(proc.stdout)
    check(
        "chord run P2 missing input fails loud (no false success)",
        "greeting" not in (p2payload.get("outputs") or {})
        and isinstance(p2payload.get("outputs_failures"), dict)
        and bool(p2payload["outputs_failures"]["greeting"].get("last_error_code")),
        json.dumps(
            {
                "outputs": p2payload.get("outputs"),
                "outputs_failures": p2payload.get("outputs_failures"),
            },
            default=str,
        )[:400],
    )

    print("=" * 30, "chord run: no declared outputs (OB-15)", "=" * 30)
    proc = chord_run(no_outputs)
    check("chord run no-outputs exit 0", proc.returncode == 0, proc.stderr[-800:])
    nop = json.loads(proc.stdout)
    check(
        "chord run no-outputs has no outputs key (OB-15)",
        "outputs" not in nop and "outputs_failures" not in nop,
        str([k for k in nop if "output" in k.lower()]),
    )

    print("=" * 30, "chord run: failure integrity (OB-13)", "=" * 30)
    proc = chord_run(failure)
    fpayload = json.loads(proc.stdout)
    check(
        "chord run failure has outputs_failures with declared name",
        isinstance(fpayload.get("outputs_failures"), dict)
        and "broken" in fpayload["outputs_failures"],
        json.dumps(fpayload.get("outputs_failures"), default=str)[:400],
    )
    check(
        "chord run failure outputs_failures carries last_error code",
        bool(fpayload["outputs_failures"]["broken"].get("last_error_code")),
        json.dumps(fpayload["outputs_failures"], default=str)[:400],
    )
    check(
        "chord run failure does not resolve the broken output",
        "broken" not in (fpayload.get("outputs") or {}),
    )
    proc = chord_run(failure, "--output", "text")
    ftext = proc.stdout
    check(
        "chord run failure text marks [not resolved] with last_error",
        "[not resolved]" in ftext and "last_error:" in ftext,
        ftext[:600],
    )

    # -------------------------------------------------------------- chorais run
    print("=" * 30, "chorais run: default JSON envelope (P1)", "=" * 30)
    proc = chorais_run(p1)
    check("chorais run P1 exit 0", proc.returncode == 0, proc.stderr[-800:])
    envelope = json.loads(proc.stdout)
    check(
        "chorais run P1 envelope has additive outputs",
        envelope.get("outputs", {}).get("captured") == captured_value
        and envelope["outputs"].get("plain") == "literal-value",
        json.dumps(envelope.get("outputs"), default=str)[:400],
    )
    check(
        "chorais run P1 envelope no outputs_failures",
        "outputs_failures" not in envelope,
    )
    rr = envelope.get("runtime_result")
    check(
        "chorais run P1 runtime_result sub-key untouched",
        isinstance(rr, dict) and "outputs" not in rr and "outputs_failures" not in rr,
        str(type(rr)),
    )
    check(
        "chorais run P1 envelope preserves canonical envelope keys",
        "envelope_version" in envelope or "envelope_type" in envelope,
        str([k for k in envelope][:12]),
    )

    print("=" * 30, "chorais run: --output-format yaml (P1)", "=" * 30)
    proc = chorais_run(p1, "--output-format", "yaml")
    check("chorais run P1 yaml exit 0", proc.returncode == 0, proc.stderr[-800:])
    try:
        import yaml

        ydoc = yaml.safe_load(proc.stdout)
        check(
            "chorais run P1 yaml parses with additive outputs",
            isinstance(ydoc, dict) and ydoc["outputs"]["captured"] == captured_value,
        )
    except Exception as exc:  # noqa: BLE001
        check("chorais run P1 yaml parses with additive outputs", False, str(exc))

    print("=" * 30, "chorais run: failure integrity", "=" * 30)
    proc = chorais_run(failure)
    fenvelope = json.loads(proc.stdout)
    check(
        "chorais run failure has outputs_failures",
        isinstance(fenvelope.get("outputs_failures"), dict)
        and "broken" in fenvelope["outputs_failures"],
        json.dumps(fenvelope.get("outputs_failures"), default=str)[:400],
    )
    check(
        "chorais run failure runtime_result untouched",
        "outputs" not in (fenvelope.get("runtime_result") or {}),
    )
    check(
        "chorais run failure does not disclose the broken value",
        "broken" not in (fenvelope.get("outputs") or {}),
    )

    print("=" * 30, "chorais run: no declared outputs (OB-15)", "=" * 30)
    proc = chorais_run(no_outputs)
    check("chorais run no-outputs exit 0", proc.returncode == 0, proc.stderr[-800:])
    nopenv = json.loads(proc.stdout)
    check(
        "chorais run no-outputs envelope unchanged shape (no outputs key)",
        "outputs" not in nopenv and "outputs_failures" not in nopenv,
        str([k for k in nopenv if "output" in k.lower()]),
    )

    print()
    if _FAILURES:
        print(f"PROBE RESULT: FAIL ({len(_FAILURES)}): {_FAILURES}")
        raise SystemExit(1)
    print("PROBE RESULT: ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
