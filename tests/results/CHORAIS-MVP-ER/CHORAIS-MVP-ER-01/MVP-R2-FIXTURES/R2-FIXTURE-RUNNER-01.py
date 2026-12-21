"""R2 fixture runner (R2-F01..F16) for MVP-R2 anchored tool-stage production conformance.

Commission AUTHORITY-CHORAIS-MVP-ER-01-MVP-R2-ANCHORED-TOOL-STAGE-EXAMPLES-AND-
PRODUCTION-CONFORMANCE-COMMISSION-01 §19. Executes the sixteen mandatory
production fixtures against the production CLI (and, where zero-call evidence
is required, an in-process child runner with a process-boundary Popen observer
following the accepted WS-1 SP-08B pattern), capturing every output to this
evidence directory.

The positive fixtures use the authorised local-development plugin pathway
(``CHORAIS_LOCAL_DEVELOPMENT_PLUGINS`` + a freshly built ``chorais-probe``
wheel target built by this runner from the in-repo distribution
``distributions/chorais-probe``). No product source is modified. The probe
plugin declares exactly four operations: ``system_name``, ``greet``,
``read_fixture``, ``delayed_echo``.

Fixture routes:
  * F01..F06, F08..F11 — production CLI (fresh process) with plugin env.
  * F07 — production CLI refusal + in-process Popen-observer zero-call child.
  * F12 — production CLI envelope capture + recorded replay WITHOUT the
    plugin loaded (decisive zero-reinvocation evidence) + explicit C10
    limitation record.
  * F13 — shipped corrected onboarding example (recorded limitation) +
    plugin-resolvable variant of the same corrected authoring pattern.
  * F14 — legacy deterministic cluster fixture, digest equality across two
    fresh CLI runs.
  * F15 — production CLI refusal + in-process Popen-observer zero-call child.
  * F16 — full end-user flow: validate-chord then run, observable result.

No fixture simulates a result: failures are recorded as failures. F12 and
F13 carry explicit qualification dispositions; neither claims an
unimplemented capability (commission §19 F11/F12 limitation and §20
acceptance rule).

Usage:
    python R2-FIXTURE-RUNNER-01.py             # full run
    python R2-FIXTURE-RUNNER-01.py F01 F12     # subset
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

EVIDENCE = Path(__file__).resolve().parent
REPO = EVIDENCE.parents[4]
WORK = EVIDENCE / "work"
PROBE_DIST = REPO / "distributions" / "chorais-probe"
VENV_PYTHON = REPO / ".venv" / "bin" / "python"

CLI = [str(VENV_PYTHON), "-m", "chorais.cli.main"]
BRIDGE_ENV = "CHORAIS_LOCAL_DEVELOPMENT_PLUGINS"
PROBE_POLICY = {
    "distribution": "chorais-probe",
    "version": "0.1.0",
    "basis": "venv-site",
    "environment": {"PROBE": "r2"},
}
# The bridge variable carries the OUTER mapping keyed by plugin identity; the
# per-identity record is PROBE_POLICY (I-11 loader policy).
PROBE_POLICY_ENV = {"probe@0.1.0": PROBE_POLICY}
RESULTS: list[dict] = []

# ---------------------------------------------------------------------------
# evidence helpers
# ---------------------------------------------------------------------------


def record(
    fixture: str,
    scenario: str,
    expected: str,
    ok: bool,
    *,
    test_function: str,
    evidence_class: str,
    expected_actual: dict[str, Any],
    tool_identity: Any,
    provider_identity: Any,
    cli_command: Any,
    exit_status: Any,
    typed_result: Any,
    error_classification: Any,
    output_digest: Any = None,
    governance_disposition: str,
    conformance_classification: str,
    evidence_files: list[str] | None = None,
    notes: str = "",
) -> None:
    RESULTS.append(
        {
            "fixture": fixture,
            "scenario": scenario,
            "expected": expected,
            "result": "PASS" if ok else "FAIL",
            "test_function": test_function,
            "evidence_class": evidence_class,
            "expected_vs_actual": expected_actual,
            "tool_identity": tool_identity,
            "provider_identity": provider_identity,
            "cli_command": cli_command,
            "exit_status": exit_status,
            "typed_result": typed_result,
            "error_classification": error_classification,
            "output_digest": output_digest,
            "governance_disposition": governance_disposition,
            "production_conformance_classification": conformance_classification,
            "evidence_files": evidence_files or [],
            "notes": notes,
        }
    )
    print(f"[{'PASS' if ok else 'FAIL'}] {fixture}: {scenario}")
    if not ok:
        print(f"    expected_vs_actual: {json.dumps(expected_actual, default=str, indent=2)}")
        if notes:
            print(f"    notes: {notes}")


def digest_of(obj: Any) -> str:
    return hashlib.sha256(json.dumps(obj, sort_keys=True, default=str).encode()).hexdigest()


def save_json(label: str, obj: Any) -> str:
    path = EVIDENCE / f"{label}.json"
    path.write_text(json.dumps(obj, indent=2, sort_keys=True, default=str), encoding="utf-8")
    return path.name


def result_of(doc: dict) -> dict:
    """The executed runtime result: ``execution_result`` in envelopes, ``runtime_result`` in stdout docs."""
    rr = doc.get("execution_result")
    if isinstance(rr, dict):
        return rr
    rr = doc.get("runtime_result")
    return rr if isinstance(rr, dict) else {}


def last_error_code(doc: dict) -> str | None:
    rr = result_of(doc)
    err = (rr.get("accumulated_outputs") or {}).get("__last_error__") or {}
    code = err.get("code")
    if code:
        return code
    ce = rr.get("canonical_errors") or []
    if ce and isinstance(ce[0], dict):
        return ce[0].get("code")
    return None


def last_error_message(doc: dict) -> str | None:
    rr = result_of(doc)
    err = (rr.get("accumulated_outputs") or {}).get("__last_error__") or {}
    return err.get("message")


# ---------------------------------------------------------------------------
# plugin pathway (fresh wheel target built from the in-repo distribution)
# ---------------------------------------------------------------------------

_PROBE_TARGET = WORK / "probe-wheel-target"


def build_probe_target() -> dict:
    """Build the chorais-probe wheel from the in-repo distribution and unpack it to a target dir."""
    if _PROBE_TARGET.exists():
        shutil.rmtree(_PROBE_TARGET)
    _PROBE_TARGET.mkdir(parents=True, exist_ok=True)
    wheels = WORK / "probe-wheels"
    wheels.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        ["uv", "build", "--wheel", "--out-dir", str(wheels), str(PROBE_DIST)],
        capture_output=True,
        text=True,
        cwd=str(REPO),
        check=True,
        timeout=300,
    )
    wheel = sorted(wheels.glob("chorais_probe-*.whl"))[-1]
    subprocess.run(
        ["uv", "pip", "install", "--python", str(VENV_PYTHON), "--no-deps", "--target", str(_PROBE_TARGET), str(wheel)],
        capture_output=True,
        text=True,
        cwd=str(REPO),
        check=True,
        timeout=300,
    )
    src_init = (PROBE_DIST / "src" / "chorais_probe" / "__init__.py").read_bytes()
    return {
        "wheel": wheel.name,
        "wheel_sha256": hashlib.sha256(wheel.read_bytes()).hexdigest(),
        "source_init_sha256": hashlib.sha256(src_init).hexdigest(),
        "target": str(_PROBE_TARGET),
        "declared_operations": ["system_name", "greet", "read_fixture", "delayed_echo"],
    }


def plugin_env(base: dict | None = None) -> dict:
    env = dict(base if base is not None else os.environ)
    env[BRIDGE_ENV] = json.dumps(PROBE_POLICY_ENV)
    env["PYTHONPATH"] = str(_PROBE_TARGET)
    return env


def default_env_no_plugin() -> dict:
    env = dict(os.environ)
    env.pop(BRIDGE_ENV, None)
    env.pop("PYTHONPATH", None)
    return env


# ---------------------------------------------------------------------------
# CLI helper
# ---------------------------------------------------------------------------


def cli(args: list[str], *, label: str, env: dict | None = None) -> dict:
    proc = subprocess.Popen(
        CLI + args,
        cwd=REPO,
        env=env if env is not None else dict(os.environ),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    stdout, stderr = proc.communicate(timeout=600)
    out = EVIDENCE / f"{label}.json"
    err = EVIDENCE / f"{label}.err"
    out.write_text(stdout, encoding="utf-8")
    err.write_text(stderr, encoding="utf-8")
    stderr_clean = "\n".join(
        ln
        for ln in stderr.splitlines()
        if "RuntimeWarning" not in ln and "stdlib load skipped" not in ln and "loader.py" not in ln
    ).strip()
    doc: dict = {}
    try:
        doc = json.loads(stdout)
    except Exception:
        pass
    return {
        "label": label,
        "cmd": "chorais " + " ".join(args),
        "exit": proc.returncode,
        "stderr_clean": stderr_clean,
        "tracebacks": stderr.count("Traceback"),
        "doc": doc,
    }


# ---------------------------------------------------------------------------
# in-process child runner with process-boundary Popen observer (SP-08B pattern)
# ---------------------------------------------------------------------------

_CHILD_SCRIPT = r"""
import json
import sys

# Process-boundary observer installed BEFORE any Chorais import: counts every
# subprocess start at the Popen boundary (accepted WS-1 SP-08B pattern).
import subprocess

_OBSERVED_STARTS = []
_original_popen_init = subprocess.Popen.__init__


def _observing_popen_init(self, argv, *args, **kwargs):
    _OBSERVED_STARTS.append([str(a) for a in argv])
    _original_popen_init(self, argv, *args, **kwargs)


subprocess.Popen.__init__ = _observing_popen_init

import os

config = json.loads(sys.argv[1])
if config.get("plugin"):
    os.environ["CHORAIS_LOCAL_DEVELOPMENT_PLUGINS"] = config["plugin_env_json"]
    os.environ["PYTHONPATH"] = config["pythonpath"]
else:
    os.environ.pop("CHORAIS_LOCAL_DEVELOPMENT_PLUGINS", None)

from chord.bootstrap.run_chord import run_chord_source  # noqa: E402

try:
    result = run_chord_source(config["source"], filename="r2_fixture.chord")
    last_error = None
    for e in result.canonical_errors:
        if isinstance(e, dict):
            last_error = {"code": e.get("code"), "message": e.get("message")}
        else:
            last_error = {"code": e.code, "message": e.message}
    tool_trace = []
    for t in result.trace:
        kind = t.get("event_kind") if isinstance(t, dict) else t.event_kind
        md = (t.get("metadata") if isinstance(t, dict) else t.metadata) or {}
        if isinstance(md, dict) and "tool_id" in md:
            tool_trace.append({"kind": kind, "tool_id": md.get("tool_id")})
    payload = {
        "raised": False,
        "status": result.status,
        "final_stage": result.final_stage_id,
        "last_error": last_error,
        "outputs": {k: v for k, v in (result.accumulated_outputs or {}).items() if k != "__last_error__"},
        "tool_trace": tool_trace,
        "plugin_imported": "chorais_probe" in sys.modules,
        "observed_subprocess_starts": _OBSERVED_STARTS,
    }
except Exception as exc:  # noqa: BLE001
    payload = {
        "raised": True,
        "exception": f"{type(exc).__name__}: {exc}",
        "plugin_imported": "chorais_probe" in sys.modules,
        "observed_subprocess_starts": _OBSERVED_STARTS,
    }
print(json.dumps(payload, default=str))
"""


def child_observer_run(source: str, *, label: str, plugin: bool) -> dict:
    config = {
        "source": source,
        "plugin": plugin,
        "plugin_env_json": json.dumps(PROBE_POLICY_ENV),
        "pythonpath": str(_PROBE_TARGET),
    }
    env = dict(os.environ)
    env["PYTHONPATH"] = str(_PROBE_TARGET) if plugin else ""
    env.pop(BRIDGE_ENV, None)
    proc = subprocess.run(
        [str(VENV_PYTHON), "-c", _CHILD_SCRIPT, json.dumps(config)],
        capture_output=True,
        text=True,
        env=env,
        cwd=str(REPO),
        timeout=300,
        check=False,
    )
    path = EVIDENCE / f"{label}.json"
    payload: dict = {}
    try:
        payload = json.loads(proc.stdout)
    except Exception:
        payload = {"parse_error": proc.stdout[:2000], "stderr": proc.stderr[:2000]}
    path.write_text(json.dumps(payload, indent=2, sort_keys=True, default=str), encoding="utf-8")
    return {"label": label, "exit": proc.returncode, "payload": payload, "file": path.name}


# ---------------------------------------------------------------------------
# authored chord helper
# ---------------------------------------------------------------------------

_HEADER = """profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}

assembly Probe@1.0 {}

chorus > Suite@1.0 {
  assemblies {
    main Probe@1.0
  }
}

scena > Probe@1.0.0 {
"""

_FOOTER = """
  run {
    chorus: Suite@1.0
  }
}
"""


def write_chord(name: str, body: str, metadata: str = "") -> str:
    text = _HEADER + body + (metadata if metadata else "") + _FOOTER
    path = WORK / f"{name}.chord"
    path.write_text(text, encoding="utf-8")
    return str(path.relative_to(REPO))


# ===========================================================================
# fixtures
# ===========================================================================


def f01_anchored_tool_stage_success(provenance: dict) -> None:
    """F01: anchored tool stage executes through the production CLI."""
    path = write_chord(
        "r2_f01_success",
        """
  stage Hello: tool {
    tool greet(provider_id: "probe@0.1.0", value: "MVP-R2-F01")
    goto End
  }

  stage End {}
""",
    )
    run = cli(["run", path, "--output", "json"], label="R2-F01-success", env=plugin_env())
    doc = run["doc"]
    rr = result_of(doc)
    greet = ((rr.get("accumulated_outputs") or {}).get("stage_Hello") or {}).get("greet") or {}
    ok = (
        run["exit"] == 0
        and doc.get("envelope_type") == "runtime.success"
        and rr.get("status") == "terminated"
        and rr.get("final_stage_id") == "stage_End"
        and greet.get("output_text") == "Hello MVP-R2-F01"
        and run["tracebacks"] == 0
    )
    record(
        "R2-F01",
        "Anchored tool stage — production CLI execution succeeds",
        "Fresh-process CLI run exit 0; runtime.success envelope; final stage End; observable greet output",
        ok,
        test_function="f01_anchored_tool_stage_success",
        evidence_class="observed (production CLI, fresh process, authorised plugin pathway)",
        expected_actual={
            "expected": "exit 0; envelope runtime.success; status terminated; final_stage stage_End; output_text 'Hello MVP-R2-F01'",
            "actual": f"exit={run['exit']}, envelope={doc.get('envelope_type')}, status={rr.get('status')}, "
            f"final={rr.get('final_stage_id')}, output_text={greet.get('output_text')!r}",
        },
        tool_identity="greet",
        provider_identity="probe@0.1.0 (authorised local-development plugin)",
        cli_command=run["cmd"],
        exit_status=run["exit"],
        typed_result={"output_text": greet.get("output_text"), "raw_output": greet.get("raw_output")},
        error_classification=None,
        output_digest=digest_of(greet) if greet else None,
        governance_disposition="governed admission; plugin policy admitted via CHORAIS_LOCAL_DEVELOPMENT_PLUGINS",
        conformance_classification="PRODUCTION-REACHABLE (end-user CLI, authorised plugin posture)",
        evidence_files=["R2-F01-success.json", "R2-F01-success.err"],
        notes=f"probe plugin wheel built by runner: {provenance['wheel']}",
    )


def f02_resolved_typed_arguments(provenance: dict) -> None:
    """F02: resolved arguments carry correct typed values."""
    path = write_chord(
        "r2_f02_typed_args",
        """
  stage Typed: tool {
    tool greet(provider_id: "probe@0.1.0", value: "MVP-R2-F02")
    tool delayed_echo(provider_id: "probe@0.1.0", identifier: "typed-number-f02", delay: 0.1)
    goto End
  }

  stage End {}
""",
    )
    run = cli(["run", path, "--output", "json"], label="R2-F02-typed-args", env=plugin_env())
    doc = run["doc"]
    rr = result_of(doc)
    acc = (rr.get("accumulated_outputs") or {}).get("stage_Typed") or {}
    greet = acc.get("greet") or {}
    echo = acc.get("delayed_echo") or {}
    echo_input = ((echo.get("replay_metadata") or {}).get("tool_input")) or {}
    ok = (
        run["exit"] == 0
        and greet.get("output_text") == "Hello MVP-R2-F02"
        and echo.get("output_text") == "typed-number-f02"
        and echo_input.get("identifier") == "typed-number-f02"
        and float(echo_input.get("delay", -1)) == 0.1
    )
    record(
        "R2-F02",
        "Resolved arguments — correct typed values (string and number)",
        "String argument fidelity (SP-03) and number-typed delayed_echo argument accepted and echoed",
        ok,
        test_function="f02_resolved_typed_arguments",
        evidence_class="observed (production CLI)",
        expected_actual={
            "expected": "greet output_text 'Hello MVP-R2-F02'; delayed_echo output_text 'typed-number-f02'; tool_input delay 0.1",
            "actual": f"greet={greet.get('output_text')!r}, echo={echo.get('output_text')!r}, tool_input={echo_input}",
        },
        tool_identity="greet + delayed_echo",
        provider_identity="probe@0.1.0",
        cli_command=run["cmd"],
        exit_status=run["exit"],
        typed_result={"greet_output": greet.get("output_text"), "echo_output": echo.get("output_text"), "echo_tool_input": echo_input},
        error_classification=None,
        output_digest=digest_of(acc) if acc else None,
        governance_disposition="governed admission",
        conformance_classification="PRODUCTION-REACHABLE",
        evidence_files=["R2-F02-typed-args.json", "R2-F02-typed-args.err"],
    )


def f03_ws3_reference_argument(provenance: dict) -> None:
    """F03: WS-3 reference in a tool argument resolves correctly."""
    path = write_chord(
        "r2_f03_ws3_reference",
        """
  stage Hello: tool {
    tool greet(provider_id: "probe@0.1.0", value: "MVP-R2-F03")
    goto Echo
  }

  stage Echo: tool {
    tool greet(provider_id: "probe@0.1.0", value: "${stages.Hello.greet.output_text}")
    goto End
  }

  stage End {}
""",
    )
    run = cli(["run", path, "--output", "json"], label="R2-F03-ws3-reference", env=plugin_env())
    doc = run["doc"]
    rr = result_of(doc)
    acc = (rr.get("accumulated_outputs") or {}).get("stage_Echo") or {}
    echo_greet = acc.get("greet") or {}
    ok = run["exit"] == 0 and echo_greet.get("output_text") == "Hello Hello MVP-R2-F03"
    record(
        "R2-F03",
        "WS-3 reference in tool argument — correct binding",
        "Downstream stage tool argument referencing ${stages.Hello.greet.output_text} resolves to the prior tool output",
        ok,
        test_function="f03_ws3_reference_argument",
        evidence_class="observed (production CLI)",
        expected_actual={
            "expected": "Echo greet output_text == 'Hello Hello MVP-R2-F03' (reference resolved, not echoed literally)",
            "actual": f"exit={run['exit']}, echo_output={echo_greet.get('output_text')!r}",
        },
        tool_identity="greet (two anchored stages)",
        provider_identity="probe@0.1.0",
        cli_command=run["cmd"],
        exit_status=run["exit"],
        typed_result={"echo_output_text": echo_greet.get("output_text")},
        error_classification=None,
        output_digest=digest_of(echo_greet) if echo_greet else None,
        governance_disposition="governed admission",
        conformance_classification="PRODUCTION-REACHABLE",
        evidence_files=["R2-F03-ws3-reference.json", "R2-F03-ws3-reference.err"],
    )


def f04_typed_result_materialisation(provenance: dict) -> None:
    """F04: typed tool result materialises with the accepted record shape."""
    path = write_chord(
        "r2_f04_materialisation",
        """
  stage Hello: tool {
    tool greet(provider_id: "probe@0.1.0", value: "MVP-R2-F04")
    goto End
  }

  stage End {}
""",
    )
    run = cli(["run", path, "--output", "json"], label="R2-F04-materialisation", env=plugin_env())
    doc = run["doc"]
    rr = result_of(doc)
    greet = ((rr.get("accumulated_outputs") or {}).get("stage_Hello") or {}).get("greet") or {}
    raw = greet.get("raw_output") or {}
    praw = greet.get("provider_raw") or {}
    om = greet.get("output_metadata") or {}
    inv = greet.get("invocation_id") or ""
    ok = (
        run["exit"] == 0
        and isinstance(greet.get("output_text"), str)
        and greet.get("output_text") == "Hello MVP-R2-F04"
        and isinstance(raw, dict)
        and raw.get("exit_status") == 0
        and raw.get("operation") == "greet"
        and isinstance(praw, dict)
        and praw.get("bridge") == "chorais.runtime.plugin_invocation_bridge"
        and om.get("tool_name") == "greet"
        and re.fullmatch(r"[0-9a-f]{64}", inv) is not None
    )
    record(
        "R2-F04",
        "Typed tool result materialisation — accepted record shape",
        "output_text str; raw_output mapping with exit_status/operation; provider_raw bridge record; output_metadata.tool_name; 64-hex invocation_id",
        ok,
        test_function="f04_typed_result_materialisation",
        evidence_class="observed (production CLI)",
        expected_actual={
            "expected": "typed payload preserved: output_text str, raw_output{exit_status:0,operation:'greet'}, provider_raw.bridge plugin_invocation_bridge, output_metadata.tool_name 'greet', invocation_id 64-hex",
            "actual": f"exit={run['exit']}, output_text={greet.get('output_text')!r}, raw={json.dumps(raw, default=str)[:120]}, "
            f"bridge={praw.get('bridge')!r}, tool_name={om.get('tool_name')!r}, invocation_id={'64-hex' if re.fullmatch(r'[0-9a-f]{64}', inv) else inv!r}",
        },
        tool_identity="greet",
        provider_identity="probe@0.1.0",
        cli_command=run["cmd"],
        exit_status=run["exit"],
        typed_result={"output_text": greet.get("output_text"), "raw_output": raw, "invocation_id": inv},
        error_classification=None,
        output_digest=digest_of(greet) if greet else None,
        governance_disposition="governed admission",
        conformance_classification="PRODUCTION-REACHABLE",
        evidence_files=["R2-F04-materialisation.json", "R2-F04-materialisation.err"],
    )


def f05_downstream_ws3_consumption(provenance: dict) -> None:
    """F05: tool output consumed downstream — accepted WS-3 result through transitions."""
    path = write_chord(
        "r2_f05_downstream",
        """
  stage Hello: tool {
    tool greet(provider_id: "probe@0.1.0", value: "MVP-R2-F05")
    goto Echo
  }

  stage Echo: tool {
    tool greet(provider_id: "probe@0.1.0", value: "${stages.Hello.greet.output_text}")
    goto End
  }

  stage End {}
""",
    )
    run = cli(["run", path, "--output", "json"], label="R2-F05-downstream", env=plugin_env())
    doc = run["doc"]
    rr = result_of(doc)
    echo_greet = (((rr.get("accumulated_outputs") or {}).get("stage_Echo") or {}).get("greet")) or {}
    echo_input = ((echo_greet.get("replay_metadata") or {}).get("tool_input")) or {}
    ok = (
        run["exit"] == 0
        and doc.get("envelope_type") == "runtime.success"
        and rr.get("final_stage_id") == "stage_End"
        and echo_greet.get("output_text") == "Hello Hello MVP-R2-F05"
        and echo_input.get("value") == "Hello MVP-R2-F05"
    )
    record(
        "R2-F05",
        "Tool output consumed downstream — correct WS-3 result",
        "Run completes through accepted transitions to End; downstream tool receives the prior stage's output as its typed argument",
        ok,
        test_function="f05_downstream_ws3_consumption",
        evidence_class="observed (production CLI)",
        expected_actual={
            "expected": "exit 0; runtime.success; final_stage stage_End; Echo output 'Hello Hello MVP-R2-F05'; Echo tool_input.value 'Hello MVP-R2-F05'",
            "actual": f"exit={run['exit']}, envelope={doc.get('envelope_type')}, final={rr.get('final_stage_id')}, "
            f"output={echo_greet.get('output_text')!r}, tool_input={echo_input}",
        },
        tool_identity="greet (downstream consumer)",
        provider_identity="probe@0.1.0",
        cli_command=run["cmd"],
        exit_status=run["exit"],
        typed_result={"echo_output_text": echo_greet.get("output_text"), "echo_tool_input": echo_input},
        error_classification=None,
        output_digest=digest_of(echo_greet) if echo_greet else None,
        governance_disposition="governed admission",
        conformance_classification="PRODUCTION-REACHABLE",
        evidence_files=["R2-F05-downstream.json", "R2-F05-downstream.err"],
    )


def f06_multiple_invocations_ordering(provenance: dict) -> None:
    """F06: multiple declared tool rows execute in deterministic authored order."""
    path = write_chord(
        "r2_f06_ordering",
        """
  stage Ordered: tool {
    tool greet(provider_id: "probe@0.1.0", value: "first")
    tool system_name(provider_id: "probe@0.1.0")
    tool greet(provider_id: "probe@0.1.0", value: "second")
    goto End
  }

  stage End {}
""",
    )
    run = cli(["run", path, "--output", "json"], label="R2-F06-ordering", env=plugin_env())
    doc = run["doc"]
    rr = result_of(doc)
    trace = rr.get("trace") or []
    invocations: list[str] = []
    times: list[int] = []
    for t in trace:
        md = t.get("metadata") or {}
        if t.get("event_kind") == "tool_invocation" and md.get("tool_id"):
            invocations.append(md["tool_id"])
            times.append(int(t.get("logical_time", -1)))
    acc = (rr.get("accumulated_outputs") or {}).get("stage_Ordered") or {}
    greet_out = (acc.get("greet") or {}).get("output_text")
    system_out = (acc.get("system_name") or {}).get("output_text")
    ok = (
        run["exit"] == 0
        and invocations == ["greet", "system_name", "greet"]
        and times == sorted(times)
        and len(set(times)) == len(times)
        and greet_out == "Hello second"
        and isinstance(system_out, str)
        and len(system_out) > 0
    )
    record(
        "R2-F06",
        "Multiple declared invocations — deterministic authored ordering",
        "tool_invocation events in authored order [greet, system_name, greet] with strictly increasing logical_time",
        ok,
        test_function="f06_multiple_invocations_ordering",
        evidence_class="observed (production CLI)",
        expected_actual={
            "expected": "invocation order [greet, system_name, greet]; strictly increasing logical_time; greet accumulated output is the LAST row ('Hello second')",
            "actual": f"exit={run['exit']}, invocations={invocations}, logical_times={times}, greet_out={greet_out!r}, system_out={system_out!r}",
        },
        tool_identity="greet, system_name, greet (three rows, one anchored stage)",
        provider_identity="probe@0.1.0",
        cli_command=run["cmd"],
        exit_status=run["exit"],
        typed_result={"invocation_order": invocations, "logical_times": times, "greet_output": greet_out, "system_name_output": system_out},
        error_classification=None,
        output_digest=digest_of(acc) if acc else None,
        governance_disposition="governed admission",
        conformance_classification="PRODUCTION-REACHABLE",
        evidence_files=["R2-F06-ordering.json", "R2-F06-ordering.err"],
        notes="Accumulated outputs are keyed by tool name and keep only the LAST invocation per name (observed behaviour recorded); ordering evidence uses trace logical_time.",
    )


def _all_empty(node: Any) -> bool:
    """True when a structure carries no invocation content (empty mappings/None/empty strings)."""
    if isinstance(node, dict):
        return all(_all_empty(v) for v in node.values())
    if isinstance(node, list):
        return all(_all_empty(v) for v in node)
    return node is None or node == ""


def _strip_wallclock(obj: Any) -> Any:
    """Replace wall-clock latency values before stable-record digesting."""
    if isinstance(obj, dict):
        return {k: (_strip_wallclock(v) if k != "latency_ms" else "<wallclock>") for k, v in obj.items()}
    if isinstance(obj, list):
        return [_strip_wallclock(v) for v in obj]
    return obj


def f07_governance_refused_tool_zero_calls(provenance: dict) -> None:
    """F07: governance-denylisted tool refused with zero tool calls."""
    path = write_chord(
        "r2_f07_denylist",
        """
  stage Hello: tool {
    tool greet(provider_id: "probe@0.1.0", value: "MVP-R2-F07")
    goto End
  }

  stage End {}
""",
        metadata="""
  metadata {
    example: "mvp-r2-f07"
    governance {
      governanceId: "mvp-r2-f07"
      governance_schema_version: "chorais-governance:1.0.0"
      namespace: "chord.bootstrap"
      policySet: "mvp-r2-f07"
      tool_denylist: ["greet"]
    }
  }
""",
    )
    run = cli(["run", path, "--output", "json"], label="R2-F07-governance-refusal", env=plugin_env())
    doc = run["doc"]
    code = last_error_code(doc)
    child = child_observer_run((WORK / "r2_f07_denylist.chord").read_text(encoding="utf-8"), label="R2-F07-child", plugin=True)
    payload = child["payload"]
    outputs = payload.get("outputs") or {}
    ok = (
        run["exit"] == 1
        and code == "runtime.policy.tool_disallowed"
        and run["tracebacks"] == 0
        and payload.get("raised") is False
        and payload.get("last_error", {}).get("code") == "runtime.policy.tool_disallowed"
        and payload.get("observed_subprocess_starts") == []
        and payload.get("plugin_imported") is True
        and _all_empty(outputs)
    )
    record(
        "R2-F07",
        "Governance-refused tool — zero tool calls",
        "CLI: exit 1, canonical runtime.policy.tool_disallowed. In-process observer: zero observed subprocess starts (Popen boundary), no outputs",
        ok,
        test_function="f07_governance_refused_tool_zero_calls",
        evidence_class="observed (production CLI + in-process Popen-boundary observer, SP-08B pattern)",
        expected_actual={
            "expected": "exit 1; code runtime.policy.tool_disallowed; observed_subprocess_starts == []; no tool outputs",
            "actual": f"cli_exit={run['exit']}, code={code}, child_status={payload.get('status')}, "
            f"child_code={(payload.get('last_error') or {}).get('code')}, starts={payload.get('observed_subprocess_starts')}, "
            f"outputs={json.dumps(payload.get('outputs'), default=str)[:120]}",
        },
        tool_identity="greet (denylisted)",
        provider_identity="probe@0.1.0",
        cli_command=run["cmd"],
        exit_status=run["exit"],
        typed_result=None,
        error_classification={"code": code, "fail_closed": True},
        output_digest=None,
        governance_disposition="preflight governance refusal (metadata governance tool_denylist); fail-closed preserved",
        conformance_classification="GOVERNED REFUSAL — correct negative path",
        evidence_files=["R2-F07-governance-refusal.json", "R2-F07-governance-refusal.err", "R2-F07-child.json"],
    )


def f08_unknown_tool(provenance: dict) -> None:
    """F08: unknown tool — explicit typed failure."""
    path = write_chord(
        "r2_f08_unknown_tool",
        """
  stage Unknown: tool {
    tool nosuchtool(provider_id: "probe@0.1.0", value: "x")
    goto End
  }

  stage End {}
""",
    )
    run = cli(["run", path, "--output", "json"], label="R2-F08-unknown-tool", env=plugin_env())
    doc = run["doc"]
    code = last_error_code(doc)
    msg = last_error_message(doc) or ""
    ok = run["exit"] == 1 and code == "runtime.tool.unsupported_capability" and "unsupported tool 'nosuchtool'" in msg
    record(
        "R2-F08",
        "Unknown tool — explicit typed failure",
        "exit 1; runtime.tool.unsupported_capability naming the unknown tool and provider",
        ok,
        test_function="f08_unknown_tool",
        evidence_class="observed (production CLI)",
        expected_actual={
            "expected": "exit 1; runtime.tool.unsupported_capability; message names 'nosuchtool'",
            "actual": f"exit={run['exit']}, code={code}, message={msg[:120]!r}",
        },
        tool_identity="nosuchtool (unregistered)",
        provider_identity="probe@0.1.0",
        cli_command=run["cmd"],
        exit_status=run["exit"],
        typed_result=None,
        error_classification={"code": code, "fail_closed": True},
        output_digest=None,
        governance_disposition="fail-closed capability resolution refusal",
        conformance_classification="GOVERNED REFUSAL — correct negative path",
        evidence_files=["R2-F08-unknown-tool.json", "R2-F08-unknown-tool.err"],
    )


def f09_invalid_arguments(provenance: dict) -> None:
    """F09: invalid arguments — fail-closed typed validation failure."""
    path = write_chord(
        "r2_f09_invalid_args",
        """
  stage BadArgs: tool {
    tool greet(provider_id: "probe@0.1.0", value: 42)
    goto End
  }

  stage End {}
""",
    )
    run = cli(["run", path, "--output", "json"], label="R2-F09-invalid-args", env=plugin_env())
    doc = run["doc"]
    code = last_error_code(doc)
    msg = last_error_message(doc) or ""
    ok = run["exit"] == 1 and code == "runtime.tool.invocation_failed" and "greet requires exactly one string argument" in msg
    record(
        "R2-F09",
        "Invalid arguments — explicit validation failure",
        "exit 1; runtime.tool.invocation_failed; typed fail-closed argument validation message",
        ok,
        test_function="f09_invalid_arguments",
        evidence_class="observed (production CLI)",
        expected_actual={
            "expected": "exit 1; runtime.tool.invocation_failed; 'greet requires exactly one string argument' in message",
            "actual": f"exit={run['exit']}, code={code}, message={msg[:140]!r}",
        },
        tool_identity="greet",
        provider_identity="probe@0.1.0",
        cli_command=run["cmd"],
        exit_status=run["exit"],
        typed_result=None,
        error_classification={"code": code, "fail_closed": True, "validation": "typed argument validation"},
        output_digest=None,
        governance_disposition="fail-closed typed argument validation",
        conformance_classification="GOVERNED REFUSAL — correct negative path",
        evidence_files=["R2-F09-invalid-args.json", "R2-F09-invalid-args.err"],
    )


def f10_tool_execution_failure(provenance: dict) -> None:
    """F10: tool execution failure — canonical error and provenance."""
    path = write_chord(
        "r2_f10_tool_failure",
        """
  stage Delayed: tool {
    tool delayed_echo(provider_id: "probe@0.1.0", identifier: "f10", delay: 999)
    goto End
  }

  stage End {}
""",
    )
    run = cli(["run", path, "--output", "json"], label="R2-F10-tool-failure", env=plugin_env())
    doc = run["doc"]
    rr = result_of(doc)
    code = last_error_code(doc)
    msg = last_error_message(doc) or ""
    err = (rr.get("accumulated_outputs") or {}).get("__last_error__") or {}
    meta = err.get("metadata") or {}
    up = meta.get("upstream_metadata") or {}
    ok = (
        run["exit"] == 1
        and code == "runtime.tool.invocation_failed"
        and "outside the bounded range" in msg
        and (up.get("tool_id") == "delayed_echo" or meta.get("tool_id") == "delayed_echo")
    )
    record(
        "R2-F10",
        "Tool execution failure — canonical error and provenance",
        "exit 1; runtime.tool.invocation_failed; bounded-delay operation refusal at execution; tool provenance in error metadata",
        ok,
        test_function="f10_tool_execution_failure",
        evidence_class="observed (production CLI)",
        expected_actual={
            "expected": "exit 1; runtime.tool.invocation_failed; 'outside the bounded range' in message; tool_id provenance present",
            "actual": f"exit={run['exit']}, code={code}, message={msg[:140]!r}, meta_tool_id={meta.get('tool_id') or up.get('tool_id')}",
        },
        tool_identity="delayed_echo",
        provider_identity="probe@0.1.0",
        cli_command=run["cmd"],
        exit_status=run["exit"],
        typed_result=None,
        error_classification={"code": code, "fail_closed": True, "stage": "execution (bounded operation refusal)"},
        output_digest=None,
        governance_disposition="fail-closed operation-bounds refusal with provenance",
        conformance_classification="GOVERNED REFUSAL — correct negative path",
        evidence_files=["R2-F10-tool-failure.json", "R2-F10-tool-failure.err"],
    )


def f11_invocation_identity(provenance: dict) -> None:
    """F11: existing tool invocation identity and replay metadata preserved; two runs agree."""
    path = write_chord(
        "r2_f11_identity",
        """
  stage Hello: tool {
    tool greet(provider_id: "probe@0.1.0", value: "MVP-R2-F11")
    goto End
  }

  stage End {}
""",
    )
    a = cli(["run", path, "--output", "json"], label="R2-F11-identity-a", env=plugin_env())
    b = cli(["run", path, "--output", "json"], label="R2-F11-identity-b", env=plugin_env())
    ga = (((result_of(a["doc"]).get("accumulated_outputs") or {}).get("stage_Hello") or {}).get("greet")) or {}
    gb = (((result_of(b["doc"]).get("accumulated_outputs") or {}).get("stage_Hello") or {}).get("greet")) or {}
    inv_a = ga.get("invocation_id")
    inv_b = gb.get("invocation_id")
    rm_a = ga.get("replay_metadata") or {}
    om_a = ga.get("output_metadata") or {}
    stable_fields = ("invocation_id", "output_text", "raw_output", "replay_metadata", "replay_sealing_contract", "provider_name", "bridge")
    da = digest_of(_strip_wallclock({k: ga.get(k) for k in stable_fields}))
    db = digest_of(_strip_wallclock({k: gb.get(k) for k in stable_fields}))
    ok = (
        a["exit"] == 0
        and b["exit"] == 0
        and isinstance(inv_a, str)
        and re.fullmatch(r"[0-9a-f]{64}", inv_a) is not None
        and inv_a == inv_b
        and ((ga.get("metadata") or {}).get("invocation_id") == inv_a)
        and rm_a.get("tool_name") == "greet"
        and rm_a.get("tool_input") == {"value": "MVP-R2-F11"}
        and da == db
    )
    record(
        "R2-F11",
        "Tool invocation identity — existing metadata preserved, stable across runs",
        "64-hex invocation_id; metadata.invocation_id equality; replay_metadata.tool_name/tool_input preserved; stable-record digest equal across two fresh CLI runs",
        ok,
        test_function="f11_invocation_identity",
        evidence_class="observed (production CLI, two fresh processes)",
        expected_actual={
            "expected": "invocation_id stable 64-hex across runs; metadata.invocation_id equal; replay_metadata{tool_name:'greet', tool_input:{value:'MVP-R2-F11'}}; stable digest equal",
            "actual": f"a_exit={a['exit']}, b_exit={b['exit']}, inv_equal={inv_a == inv_b}, inv={'64-hex' if inv_a and len(inv_a) == 64 else inv_a!r}, "
            f"replay_metadata={json.dumps(rm_a, default=str)[:160]}, digest_equal={da == db}",
        },
        tool_identity="greet",
        provider_identity="probe@0.1.0",
        cli_command=a["cmd"],
        exit_status=[a["exit"], b["exit"]],
        typed_result={"invocation_id": inv_a, "replay_metadata": rm_a},
        error_classification=None,
        output_digest=da,
        governance_disposition="governed admission",
        conformance_classification="EXISTING IDENTITY VERIFIED",
        evidence_files=["R2-F11-identity-a.json", "R2-F11-identity-a.err", "R2-F11-identity-b.json", "R2-F11-identity-b.err"],
        notes="Recorded qualification: replay_metadata.provider_name is None for plugin tool stages (provider identity is carried by the plugin provenance record, not the replay sealing contract fields). Full tool-stage replay integrity remains successor-owned per PB-2 C10; see R2-F12.",
    )


def f12_replay_capability_boundary(provenance: dict) -> None:
    """F12: replay capability boundary — explicit qualification, no false replay claim."""
    path = write_chord(
        "r2_f12_replay",
        """
  stage Hello: tool {
    tool greet(provider_id: "probe@0.1.0", value: "MVP-R2-F12")
    goto End
  }

  stage End {}
""",
    )
    run = cli(["run", path, "--output", "json", "--envelope-out", str(WORK / "r2_f12_env.json")], label="R2-F12-envelope", env=plugin_env())
    env_doc = json.loads((WORK / "r2_f12_env.json").read_text(encoding="utf-8")) if (WORK / "r2_f12_env.json").exists() else {}
    prh = env_doc.get("provider_resolution_hash")
    empty_hash = hashlib.sha256(b"{}").hexdigest()
    # Decisive zero-reinvocation evidence: replay in a fresh CLI process WITHOUT the plugin loaded.
    replay = cli(
        ["run", path, "--mode", "replay", "--envelope-in", str(WORK / "r2_f12_env.json"), "--output", "json"],
        label="R2-F12-replay-noplugin",
        env=default_env_no_plugin(),
    )
    rdoc = replay["doc"]
    rr = result_of(rdoc)
    greet = (((rr.get("accumulated_outputs") or {}).get("stage_Hello") or {}).get("greet")) or {}
    orig = ((((result_of(run["doc"]).get("accumulated_outputs")) or {}).get("stage_Hello") or {}).get("greet")) or {}
    reconstructed = (
        greet.get("invocation_id") == orig.get("invocation_id")
        and greet.get("output_text") == orig.get("output_text")
        and greet.get("raw_output") == orig.get("raw_output")
    )
    rc = rdoc.get("replay_contract") or {}
    admissible = ((rc.get("replay_result") or {}).get("audit_record") or {}).get("admissibility") or {}
    ok = (
        run["exit"] == 0
        and replay["exit"] == 0
        and prh == empty_hash
        and reconstructed
        and replay["tracebacks"] == 0
    )
    record(
        "R2-F12",
        "Replay capability boundary — explicit qualification; no false replay claim",
        "C10 gaps recorded: tool-stage provider evidence ABSENT from provider_resolution_hash; accepted-output journalling absent. "
        "Observed: recorded replay of this single-tool-stage envelope reconstructs the tool record WITHOUT the plugin loaded (zero tool reinvocation). "
        "Full tool-stage replay integrity (tamper rejection, eligibility, multi-stage, journal) remains UNPROVEN and successor-owned.",
        ok,
        test_function="f12_replay_capability_boundary",
        evidence_class="observed (production CLI envelope capture + fresh-process replay with plugin deliberately absent)",
        expected_actual={
            "expected": "provider_resolution_hash == sha256('{}') (tool-stage provider evidence absent); replay without plugin exit 0; tool record reconstructed identically (invocation_id, output_text, raw_output)",
            "actual": f"run_exit={run['exit']}, prh_empty={prh == empty_hash}, replay_exit={replay['exit']}, plugin_loaded_during_replay=False, "
            f"reconstructed={reconstructed}, admissible={admissible.get('allowed')}",
        },
        tool_identity="greet",
        provider_identity="probe@0.1.0 (recorded); NOT reinvoked during replay (plugin absent)",
        cli_command=f"{run['cmd']} | {replay['cmd']}",
        exit_status=[run["exit"], replay["exit"]],
        typed_result={"reconstructed_output_text": greet.get("output_text"), "reconstructed_invocation_id": greet.get("invocation_id")},
        error_classification=None,
        output_digest=digest_of(orig) if orig else None,
        governance_disposition="replay admissibility evaluated by the recorded replay contract (observed allowed=true for this envelope)",
        conformance_classification="LIMITATION-RECORDED — PARTIAL OBSERVATION ONLY",
        evidence_files=["R2-F12-envelope.json", "R2-F12-envelope.err", "R2-F12-replay-noplugin.json", "R2-F12-replay-noplugin.err"],
        notes=(
            "PB-2 C10 limitations remain successor-owned: (1) tool-stage accepted-output journalling absent; "
            "(2) tool-stage provider evidence absent from the CLI envelope provider_resolution_hash (observed sha256-of-empty-object); "
            "(3) full tool-stage recorded replay (tamper rejection, eligibility gates, multi-tool-stage shapes, journal integration) remains unproven. "
            "This fixture records the observed boundary only: a single anchored tool stage recorded via --envelope-out replays in a fresh process "
            "with the plugin unavailable, reconstructing the identical tool record — i.e. zero tool reinvocation for this shape. "
            "No general tool-stage replay capability is claimed. Successor-owned per PB-2 assessment C10 and commission §19."
        ),
    )


def f13_corrected_onboarding_example(provenance: dict) -> None:
    """F13: corrected onboarding example through the production CLI (with recorded limitation)."""
    shipped = "ensemble/onboarding/examples/example1_basic/input.chord"
    run_shipped = cli(["run", shipped, "--output", "json"], label="R2-F13-shipped-example", env=default_env_no_plugin())
    sdoc = run_shipped["doc"]
    srr = result_of(sdoc)
    s_code = last_error_code(sdoc)
    s_trace = srr.get("trace") or []
    s_tool_events = [
        (t.get("metadata") or {}).get("tool_id")
        for t in s_trace
        if t.get("event_kind") == "tool_invocation"
    ]
    codes_all = [
        e.get("code") for e in (srr.get("canonical_errors") or []) if isinstance(e, dict)
    ]
    # Plugin-resolvable variant of the SAME corrected onboarding authoring pattern.
    variant_path = write_chord(
        "r2_f13_onboarding_variant",
        """
  stage Generate: tool {
    tool greet(provider_id: "probe@0.1.0", value: "hello corrected onboarding")
    goto Done
  }

  stage Done {}
""",
    )
    run_variant = cli(["run", variant_path, "--output", "json"], label="R2-F13-plugin-variant", env=plugin_env())
    vdoc = run_variant["doc"]
    vrr = result_of(vdoc)
    vg = (((vrr.get("accumulated_outputs") or {}).get("stage_Generate") or {}).get("greet")) or {}
    # Locate the shipped run's llm_generate record across stage keys.
    s_llm = {}
    for _stage_out in (srr.get("accumulated_outputs") or {}).values():
        if isinstance(_stage_out, dict) and isinstance(_stage_out.get("llm_generate"), dict):
            s_llm = _stage_out["llm_generate"]
            break
    # RC-WS5A Option C closure (2026-12-21): the shipped example now binds
    # provider.default (declared inner provider_id joined at the canonical
    # bootstrap seam) and executes successfully through the ordinary CLI.
    # The pre-Option C expected-failure assertion (exit 1,
    # runtime.binding.provider_not_found) is superseded by Authority
    # AUTHORITY-CHORAIS-MVP-ER-01-RC-WS5A-OPTION-C-PROVIDER-IDENTITY-BINDING-
    # IMPLEMENTATION-COMMISSION-01. The original expectation is preserved in
    # the notes below as historical record (Instrument 2 Phase C: corrected
    # examples graduate to ordinary positive conformance tests).
    ok = (
        run_shipped["exit"] == 0
        and sdoc.get("envelope_type") == "runtime.success"
        and s_code is None
        and "runtime.stage.invocations_unexecuted" not in codes_all
        and s_tool_events == ["llm_generate"]
        and s_llm.get("execution_status") == "success"
        and (s_llm.get("provider_binding") or {}).get("provider_name") == "Provider Default"
        and run_variant["exit"] == 0
        and vg.get("output_text") == "Hello hello corrected onboarding"
    )
    record(
        "R2-F13",
        "Corrected onboarding example — production CLI (POST OPTION-C POSITIVE CONFORMANCE)",
        "Shipped corrected example binds provider.default (declared inner provider_id joined at the canonical bootstrap seam per Option C) and executes "
        "successfully through the ordinary CLI. The identical corrected authoring pattern with a plugin-resolvable provider hint also succeeds.",
        ok,
        test_function="f13_corrected_onboarding_example",
        evidence_class="observed (production CLI, both postures)",
        expected_actual={
            "expected": "shipped: exit 0, runtime.success envelope, tool_invocation llm_generate present, llm_generate success with provider.default bound; variant: exit 0, greet output",
            "actual": f"shipped_exit={run_shipped['exit']}, code={s_code}, tool_events={s_tool_events}, codes={codes_all}, llm_status={s_llm.get('execution_status')}, binding={(s_llm.get('provider_binding') or {}).get('provider_name')}; "
            f"variant_exit={run_variant['exit']}, variant_output={vg.get('output_text')!r}",
        },
        tool_identity="llm_generate (shipped) / greet (variant)",
        provider_identity="provider.default (shipped; bound via Option C join) / probe@0.1.0 (variant)",
        cli_command=f"{run_shipped['cmd']} | {run_variant['cmd']}",
        exit_status=[run_shipped["exit"], run_variant["exit"]],
        typed_result={"variant_output_text": vg.get("output_text")},
        error_classification={"shipped_code": s_code, "fail_closed": True},
        output_digest=digest_of(vg) if vg else None,
        governance_disposition="governed admission both postures; shipped example fails at provider binding, not at stage admission",
        conformance_classification="PASS — ANCHORED FORM EXECUTES; PROVIDER DEFAULT BOUND VIA RC-WS5A OPTION C (LIMITATION CLOSED)",
        evidence_files=["R2-F13-shipped-example.json", "R2-F13-shipped-example.err", "R2-F13-plugin-variant.json", "R2-F13-plugin-variant.err"],
        notes=(
            "HISTORICAL RECORD (pre-Option C, superseded 2026-12-21): this fixture previously asserted the recorded "
            "limitation (successor-owned, RC-WS5A-TOOL-BINDING-01) that provider_id: \"provider.default\" could not be "
            "resolved in the default CLI posture while the anchored authoring pattern executed via a plugin-resolvable "
            "variant. RC-WS5A-TOOL-BINDING-01 was closed by AUTHORITY-CHORAIS-MVP-ER-01-RC-WS5A-OPTION-C-PROVIDER-"
            "IDENTITY-BINDING-IMPLEMENTATION-COMMISSION-01 (declared inner provider_id values joined to runtime "
            "provider discovery at chord/bootstrap/run_chord.py::_to_persona_runtime_context; no grammar, IR or "
            "transport change). Per production-conformance fixture authority, the corrected example graduated to this "
            "ordinary positive conformance test; no permanent expected-failure classification is retained."
        ),
    )


def _normalize_volatile(obj: Any) -> Any:
    """Replace per-run varying concurrency-accounting values before digesting.

    Observed: the ws6b deliberation cluster fixture records per-member
    ``provider_metadata.invocation_count`` values that vary between two fresh
    runs (concurrent member dispatch ordering). The value is replaced with a
    placeholder; the raw observed values are recorded in the fixture record.
    """
    if isinstance(obj, dict):
        return {
            k: (_normalize_volatile(v) if k != "invocation_count" else "<run-varying>")
            for k, v in obj.items()
        }
    if isinstance(obj, list):
        return [_normalize_volatile(v) for v in obj]
    return obj


def f14_legacy_provider_regression(provenance: dict) -> None:
    """F14: legacy provider execution — no regression (deterministic cluster fixture)."""
    fixture = "tests/fixtures/cluster/ws6b_cluster_three_member.chord"
    env_path = WORK / "r2_f14_env.json"
    a = cli(["run", fixture, "--output", "json", "--envelope-out", str(env_path)], label="R2-F14-legacy-a", env=default_env_no_plugin())
    b = cli(["run", fixture, "--output", "json"], label="R2-F14-legacy-b", env=default_env_no_plugin())
    replay = cli(["run", fixture, "--mode", "replay", "--envelope-in", str(env_path), "--output", "json"], label="R2-F14-legacy-replay", env=default_env_no_plugin())
    ra = result_of(a["doc"])
    rb = result_of(b["doc"])
    da = digest_of(_normalize_volatile(ra))
    db = digest_of(_normalize_volatile(rb))
    # Accepted MVP-R1 replay contract: recorded replay reconstructs the exact result.
    run_digest = digest_of(result_of(json.loads(env_path.read_text(encoding="utf-8")))) if env_path.exists() else None
    rep_digest = digest_of(result_of(replay["doc"]))
    observed_counts = {
        "a": {
            "Alpha": ((((ra.get("accumulated_outputs") or {}).get("stage_Deliberate") or {}).get("members") or {}).get("Alpha") or {}).get("outputs", {}).get("provider_metadata", {}).get("invocation_count"),
            "Zeta": ((((ra.get("accumulated_outputs") or {}).get("stage_Deliberate") or {}).get("members") or {}).get("Zeta") or {}).get("outputs", {}).get("provider_metadata", {}).get("invocation_count"),
        },
        "b": {
            "Alpha": ((((rb.get("accumulated_outputs") or {}).get("stage_Deliberate") or {}).get("members") or {}).get("Alpha") or {}).get("outputs", {}).get("provider_metadata", {}).get("invocation_count"),
            "Zeta": ((((rb.get("accumulated_outputs") or {}).get("stage_Deliberate") or {}).get("members") or {}).get("Zeta") or {}).get("outputs", {}).get("provider_metadata", {}).get("invocation_count"),
        },
    }
    ok = (
        a["exit"] == 0
        and b["exit"] == 0
        and replay["exit"] == 0
        and da == db
        and run_digest is not None
        and run_digest == rep_digest
        and a["tracebacks"] == 0
    )
    record(
        "R2-F14",
        "Legacy provider execution — no regression",
        "Two fresh CLI runs exit 0 with equal execution_result digest after normalising the observed per-run concurrency-accounting variance; "
        "recorded replay reconstructs the exact result (accepted MVP-R1 replay contract); WS-1 golden loudness byte-unchanged (targeted regression)",
        ok,
        test_function="f14_legacy_provider_regression",
        evidence_class="observed (production CLI, fresh processes + recorded replay)",
        expected_actual={
            "expected": "exit 0 all; two-run digest equality (normalised); run-vs-replay digest exact equality",
            "actual": f"exits={a['exit']}/{b['exit']}/{replay['exit']}, two_run_digest_equal={da == db}, run_vs_replay_digest_equal={run_digest == rep_digest}, "
            f"observed_invocation_counts={json.dumps(observed_counts)}",
        },
        tool_identity=None,
        provider_identity="deterministic mock providers (recorded legacy pathway)",
        cli_command=a["cmd"],
        exit_status=[a["exit"], b["exit"], replay["exit"]],
        typed_result={"execution_result_digest": da, "run_vs_replay_digest": run_digest},
        error_classification=None,
        output_digest=da,
        governance_disposition="governed admission (legacy provider pathway unchanged)",
        conformance_classification="NO REGRESSION OBSERVED",
        evidence_files=["R2-F14-legacy-a.json", "R2-F14-legacy-a.err", "R2-F14-legacy-b.json", "R2-F14-legacy-b.err", "R2-F14-legacy-replay.json", "R2-F14-legacy-replay.err"],
        notes=(
            "Observed pre-existing runtime characteristic (recorded honestly, not masked): per-member provider_metadata.invocation_count "
            "varies between fresh runs of this concurrent deliberation fixture (concurrent member dispatch ordering). MVP-R2 changed zero product "
            "source. The normalisation replaces only this observed per-run accounting value; all other content digests equal. "
            "WS-1 EBC-1A/1F golden loudness tests verified byte-unchanged in the MVP-R2 targeted regression run (see MVP-R2-IMPLEMENTATION-REPORT-01.md)."
        ),
    )


def f15_restricted_tool_no_side_effects(provenance: dict) -> None:
    """F15: restricted externally-consequential tool — no unauthorised side effect."""
    # RC-WS5A Option C transition (2026-12-21): pre-Option C this fixture used
    # provider_id "provider.default", which was unresolvable, so the fixture
    # proved refusal-by-unresolvability. Post-Option C a DECLARED
    # "provider.default" binds to the built-in registry record and executes
    # (simulated success envelope, zero subprocess starts) — an authorised
    # positive path, not a refusal. The fixture's property under test — an
    # externally consequential tool attempted WITHOUT an authorised provider
    # is refused with zero side effects — is now exercised via an UNDECLARED
    # provider identity, which remains fail-closed.
    path = write_chord(
        "r2_f15_restricted",
        """
  stage Fetch: tool {
    tool http_fetch(provider_id: "provider.nonexistent", url: "http://example.invalid/f15")
    goto End
  }

  stage End {}
""",
    )
    run = cli(["run", path, "--output", "json"], label="R2-F15-restricted-tool", env=default_env_no_plugin())
    doc = run["doc"]
    code = last_error_code(doc)
    child = child_observer_run((WORK / "r2_f15_restricted.chord").read_text(encoding="utf-8"), label="R2-F15-child", plugin=False)
    payload = child["payload"]
    outputs = payload.get("outputs") or {}
    # An admitted-but-unresolved binding may leave an EMPTY tool record key in
    # in-process accumulated outputs; the side-effect evidence is that every
    # leaf record is an empty mapping (no invocation content, no side effects).
    def _all_empty(node: Any) -> bool:
        if isinstance(node, dict):
            return all(_all_empty(v) for v in node.values())
        if isinstance(node, list):
            return all(_all_empty(v) for v in node)
        return node is None or node == ""
    ok = (
        run["exit"] == 1
        and code == "runtime.binding.provider_not_found"
        and run["tracebacks"] == 0
        and payload.get("raised") is False
        and payload.get("observed_subprocess_starts") == []
        and _all_empty(outputs)
    )
    record(
        "R2-F15",
        "Restricted/destructive tool — no unauthorised side effect",
        "Registered provider-backed http_fetch (externally consequential) attempted with an UNDECLARED provider identity: exit 1, canonical binding refusal, "
        "zero observed subprocess starts (Popen boundary), zero tool outputs — no side effects",
        ok,
        test_function="f15_restricted_tool_no_side_effects",
        evidence_class="observed (production CLI + in-process Popen-boundary observer, SP-08B pattern)",
        expected_actual={
            "expected": "exit 1; runtime.binding.provider_not_found; observed_subprocess_starts == []; no tool outputs",
            "actual": f"cli_exit={run['exit']}, code={code}, child_status={payload.get('status')}, starts={payload.get('observed_subprocess_starts')}, outputs={payload.get('outputs')}",
        },
        tool_identity="http_fetch (registered provider-backed tool)",
        provider_identity="provider.nonexistent (undeclared; fail-closed) — pre-Option C form used provider.default, which post-Option C is an authorised declared identity executing through the built-in simulated provider (observed: success envelope for example.invalid, empty body, zero subprocess starts)",
        cli_command=run["cmd"],
        exit_status=run["exit"],
        typed_result=None,
        error_classification={"code": code, "fail_closed": True},
        output_digest=None,
        governance_disposition="fail-closed binding refusal; no tool invocation admitted",
        conformance_classification="GOVERNED REFUSAL — correct negative path",
        evidence_files=["R2-F15-restricted-tool.json", "R2-F15-restricted-tool.err", "R2-F15-child.json"],
        notes=(
            "A registered tool is not automatically authorised for invocation (commission §17); externally consequential "
            "tools require an authorised provider identity. RC-WS5A Option C (2026-12-21) made authored provider_id "
            "declarations bindable, so the original provider.default form now executes through the built-in registry "
            "(simulated provider; no network access, zero subprocess starts observed) and this fixture was re-pointed to "
            "an undeclared identity to preserve the refusal property. Authorised execution of consequential tools "
            "through registered real providers remains governed by admission and capability checks."
        ),
    )


def f16_end_user_production_conformance(provenance: dict) -> None:
    """F16: end-user production conformance — observable accepted result through the full CLI flow."""
    path = write_chord(
        "r2_f16_enduser",
        """
  stage Hello: tool {
    tool greet(provider_id: "probe@0.1.0", value: "MVP-R2-F16")
    goto End
  }

  stage End {}
""",
    )
    validate = cli(["validate-chord", path], label="R2-F16-validate", env=plugin_env())
    run = cli(["run", path, "--output", "json"], label="R2-F16-enduser", env=plugin_env())
    doc = run["doc"]
    rr = result_of(doc)
    greet = (((rr.get("accumulated_outputs") or {}).get("stage_Hello") or {}).get("greet")) or {}
    stdout_has_output = "Hello MVP-R2-F16" in (EVIDENCE / "R2-F16-enduser.json").read_text(encoding="utf-8")
    ok = (
        validate["exit"] == 0
        and run["exit"] == 0
        and doc.get("envelope_type") == "runtime.success"
        and greet.get("output_text") == "Hello MVP-R2-F16"
        and stdout_has_output
        and run["tracebacks"] == 0
    )
    record(
        "R2-F16",
        "End-user production conformance — observable accepted result",
        "validate-chord ok; chorais run exit 0; runtime.success; the accepted greet result is observable in the CLI stdout",
        ok,
        test_function="f16_end_user_production_conformance",
        evidence_class="observed (production CLI, full end-user flow)",
        expected_actual={
            "expected": "validate exit 0; run exit 0; envelope runtime.success; output_text 'Hello MVP-R2-F16' observable in stdout",
            "actual": f"validate_exit={validate['exit']}, run_exit={run['exit']}, envelope={doc.get('envelope_type')}, "
            f"output_text={greet.get('output_text')!r}, stdout_observable={stdout_has_output}",
        },
        tool_identity="greet",
        provider_identity="probe@0.1.0",
        cli_command=f"{validate['cmd']} | {run['cmd']}",
        exit_status=[validate["exit"], run["exit"]],
        typed_result={"output_text": greet.get("output_text")},
        error_classification=None,
        output_digest=digest_of(greet) if greet else None,
        governance_disposition="governed admission",
        conformance_classification="PRODUCTION-CONFORMANT (end-user CLI flow, authorised plugin posture)",
        evidence_files=["R2-F16-validate.json", "R2-F16-validate.err", "R2-F16-enduser.json", "R2-F16-enduser.err"],
    )


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------

FIXTURES = {
    "F01": f01_anchored_tool_stage_success,
    "F02": f02_resolved_typed_arguments,
    "F03": f03_ws3_reference_argument,
    "F04": f04_typed_result_materialisation,
    "F05": f05_downstream_ws3_consumption,
    "F06": f06_multiple_invocations_ordering,
    "F07": f07_governance_refused_tool_zero_calls,
    "F08": f08_unknown_tool,
    "F09": f09_invalid_arguments,
    "F10": f10_tool_execution_failure,
    "F11": f11_invocation_identity,
    "F12": f12_replay_capability_boundary,
    "F13": f13_corrected_onboarding_example,
    "F14": f14_legacy_provider_regression,
    "F15": f15_restricted_tool_no_side_effects,
    "F16": f16_end_user_production_conformance,
}


def main(argv: list[str]) -> int:
    WORK.mkdir(parents=True, exist_ok=True)
    selected = [k for k in argv if k.upper() in FIXTURES] or list(FIXTURES)
    provenance = build_probe_target()
    print(f"probe wheel: {provenance['wheel']} sha256={provenance['wheel_sha256'][:16]}…")
    for key in selected:
        FIXTURES[key.upper()](provenance)
    counts = {}
    for r in RESULTS:
        counts[r["result"]] = counts.get(r["result"], 0) + 1
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(REPO), capture_output=True, text=True).stdout.strip()
    manifest = {
        "runner": "R2-FIXTURE-RUNNER-01.py",
        "commission": "AUTHORITY-CHORAIS-MVP-ER-01-MVP-R2-ANCHORED-TOOL-STAGE-EXAMPLES-AND-PRODUCTION-CONFORMANCE-COMMISSION-01",
        "repo_head": head,
        "probe_plugin": provenance,
        "counts": counts,
        "total": len(RESULTS),
        "results": RESULTS,
    }
    save_json("manifest", manifest)
    print(f"\n{counts} of {len(RESULTS)} fixtures — manifest.json written")
    return 0 if all(r["result"] == "PASS" for r in RESULTS) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
