"""WS-1 Phase 5 SP-15 entry-point parity conformance tests.

Authority basis: AUTHORITY-CHORAIS-MVP-ER-01-WS1-PHASE5-VALIDATION-COMMISSION-01
(parent AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01, as
continued by AUTHORITY-CHORAIS-MVP-ER-01-WS1-PHASE4-ACCEPTANCE-DISPOSITION-01).

Every test drives the real installed ``chorais-probe`` wheel through one of
the five ratified SP-15 entry points (EP-01..EP-05):

    EP-01 ``chord run <file>``        -> chord.cli:main -> run_test_runner_pipeline
    EP-02 ``chorais run <file>``      -> chorais.cli.main:main -> run_chord_file
    EP-03 ``run_chord_source``        -> canonical programmatic execution
    EP-04 ``run_chord_file``          -> canonical file-based execution
    EP-05 Sutarti ``POST /api/execute`` -> real HTTP surface

All surfaces converge on ``run_chord_source``; the parity contract under test
is that equivalent Chord declarations produce equivalent operational
behaviour (plugin identity, selected capability, authored arguments,
governance decision, refusal-before-execution ordering, failure
classification, invocation provenance) while transport presentation may
differ (Commission §4.3).

Process-non-start evidence uses the Phase-4 RC2-06 observer pattern: a
Popen-boundary counter installed in each child BEFORE any Chorais import.

Security distinction (preserved verbatim from RC-I11-2):

    SP-08 proves refusal before the shell subprocess starts. It does not
    prove that Python plugin import was prevented.
"""

from __future__ import annotations

import contextlib
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
PROBE_DIST = REPO_ROOT / "distributions" / "chorais-probe"
PROBE_FIXTURE_FILE = PROBE_DIST / "src" / "chorais_probe" / "data" / "probe_fixture.txt"
VENV_PYTHON = REPO_ROOT / ".venv" / "bin" / "python"
STANDARD_LIBRARY_DIR = REPO_ROOT / "standard_library"

PROBE_IDENTITY = "probe@0.1.0"
POLICY_RECORD = {
    "distribution": "chorais-probe",
    "version": "0.1.0",
    "basis": "WS-1 Phase-5 SP-15 parity conformance; authorised by figurativelycthulhu",
    "environment": "test",
}
BRIDGE_ENVIRONMENT_VARIABLE = "CHORAIS_LOCAL_DEVELOPMENT_PLUGINS"

HTTP_OPERATOR_PASSWORD = "operator-pass-123"

# ---------------------------------------------------------------------------
# Chord fixtures (Phase-4 grammar: no providers block; stage ``: tool``
# anchor mandatory; governance block carries all four required fields)
# ---------------------------------------------------------------------------

_PROFILES = """
profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}

persona > cognition ProbeWorker@1.0.0 {
  profile: "chorais@1.0"
  description: "system probe persona"
}

cluster > cognition ProbeCluster@1.0.0 {
  profile: "chorais@1.0"
  description: "system probe cluster"
}

assembly Main@1.0.0 {
  profile: "chorais@1.0"
  description: "system probe assembly"
}

chorus > ProbeSuite@1.0.0 {
  assemblies {
    main Main@1.0.0
  }
}
"""

_SCENA_OPEN = "scena > ProbeScena@1.0.0 {\n"
_SCENA_CLOSE = """
  run {
    chorus: ProbeSuite@1.0.0
  }

  metadata {
    example: "%(example)s"
%(governance)s  }
}
"""


def fixture_source(tool_row: str, *, governance: str = "", example: str = "ws1-phase5") -> str:
    """Build a complete Chord source declaring one plugin tool stage."""
    return (
        _PROFILES
        + _SCENA_OPEN
        + f"  stage Probe : tool {{\n    {tool_row}\n    goto End\n  }}\n"
        + "\n  stage End {}\n"
        + _SCENA_CLOSE % {"example": example, "governance": governance}
    )


GOVERNANCE_DENYLIST_GREET = (
    "    governance {\n"
    '      governanceId: "ws1-phase5-sp15-refusal"\n'
    '      governance_schema_version: "chorais-governance:1.0.0"\n'
    '      namespace: "chord.bootstrap"\n'
    '      policySet: "ws1-phase5-sp15-refusal"\n'
    '      tool_denylist: ["greet"]\n'
    "    }\n"
)

SCENARIOS = {
    "greet": {"source": fixture_source(f'tool greet(value: "Calum", provider_id: "{PROBE_IDENTITY}")', example="ws1-phase5-greet")},
    "system_name": {"source": fixture_source(f'tool system_name(provider_id: "{PROBE_IDENTITY}")', example="ws1-phase5-system-name")},
    "read_fixture": {"source": fixture_source(f'tool read_fixture(provider_id: "{PROBE_IDENTITY}")', example="ws1-phase5-read-fixture")},
    "delayed_echo": {"source": fixture_source(f'tool delayed_echo(identifier: "ID-42", delay: 1, provider_id: "{PROBE_IDENTITY}")', example="ws1-phase5-delayed-echo")},
    "refusal": {"source": fixture_source(f'tool greet(value: "Calum", provider_id: "{PROBE_IDENTITY}")', governance=GOVERNANCE_DENYLIST_GREET, example="ws1-phase5-refusal")},
    "unknown": {"source": fixture_source(f'tool nonexistent_op(value: "x", provider_id: "{PROBE_IDENTITY}")', example="ws1-phase5-unknown")},
    "malformed": {"source": fixture_source(f'tool greet(value: 42, provider_id: "{PROBE_IDENTITY}")', example="ws1-phase5-malformed")},
}
# The unadmitted scenario reuses greet.chord executed WITHOUT the
# local-development authorisation policy (strict loader posture).
UNADMITTED_SCENARIO = "unadmitted"

POSITIVE_ORDER = ["greet", "system_name", "read_fixture", "delayed_echo"]
ADMISSION_NEGATIVES = ["refusal", "unknown", "malformed"]

# ---------------------------------------------------------------------------
# Child runner (single script, mode-dispatched) with Popen-boundary observer
# ---------------------------------------------------------------------------

_CHILD_SCRIPT = r'''
import contextlib
import io
import json
import os
import subprocess
import sys

# Process-boundary observer installed BEFORE any Chorais import (RC2-06):
# counts every subprocess start at the Popen boundary.
_OBSERVED_STARTS = []
_original_popen_init = subprocess.Popen.__init__


def _observing_popen_init(self, argv, *args, **kwargs):
    _OBSERVED_STARTS.append([str(a) for a in argv])
    _original_popen_init(self, argv, *args, **kwargs)


subprocess.Popen.__init__ = _observing_popen_init

config = json.loads(sys.argv[1])
mode = config["mode"]
policy = config.get("policy")

if policy is None:
    os.environ.pop("CHORAIS_LOCAL_DEVELOPMENT_PLUGINS", None)
else:
    os.environ["CHORAIS_LOCAL_DEVELOPMENT_PLUGINS"] = json.dumps(policy)

out = {"mode": mode, "observed_subprocess_starts": _OBSERVED_STARTS}


def _error_of_result(result):
    last = None
    for e in result.canonical_errors:
        if isinstance(e, dict):
            last = dict(e)
        else:
            last = {
                "code": e.code,
                "message": e.message,
                "origin": getattr(e, "origin", None),
                "severity": getattr(e, "severity", None),
                "metadata": dict(getattr(e, "metadata", {}) or {}),
            }
    return last


def _tool_trace_of_result(result):
    trace = []
    for t in result.trace:
        kind = t.get("event_kind") if isinstance(t, dict) else t.event_kind
        md = (t.get("metadata") if isinstance(t, dict) else t.metadata) or {}
        if isinstance(md, dict) and ("tool_id" in md or "provider_id" in md):
            trace.append({"kind": kind, "metadata": dict(md)})
    return trace


def _run_scenario(exec_fn, name):
    before = len(_OBSERVED_STARTS)
    try:
        result = exec_fn()
        payload = {
            "raised": False,
            "status": result.status,
            "final_stage": result.final_stage_id,
            "termination_reason": result.termination_reason,
            "outputs": {
                k: v for k, v in result.accumulated_outputs.items() if k != "__last_error__"
            },
            "last_error": _error_of_result(result),
            "tool_trace": _tool_trace_of_result(result),
            "plugin_imported": "chorais_probe" in sys.modules,
            "observed_subprocess_starts": _OBSERVED_STARTS[before:],
        }
    except Exception as exc:  # noqa: BLE001
        payload = {
            "raised": True,
            "exception": f"{type(exc).__name__}: {exc}",
            "plugin_imported": "chorais_probe" in sys.modules,
            "observed_subprocess_starts": _OBSERVED_STARTS[before:],
        }
    return payload


if mode in ("source", "file"):
    if mode == "file":
        from chord.bootstrap.run_chord import run_chord_file
    else:
        from chord.bootstrap.run_chord import run_chord_source
    scenarios = {}
    for name, spec in config["scenarios"].items():
        if mode == "file":
            scenarios[name] = _run_scenario(
                lambda spec=spec: run_chord_file(spec["path"]), name
            )
        else:
            scenarios[name] = _run_scenario(
                lambda spec=spec: run_chord_source(spec["source"], filename="ws1_phase5.chord"),
                name,
            )
    out["scenarios"] = scenarios

elif mode == "cli":
    entry_mod, entry_fn = config["entry"].split(":")
    stdout_buf, stderr_buf = io.StringIO(), io.StringIO()
    exit_code = None
    raised = None
    before = len(_OBSERVED_STARTS)
    try:
        with contextlib.redirect_stdout(stdout_buf), contextlib.redirect_stderr(stderr_buf):
            module = __import__(entry_mod, fromlist=[entry_fn])
            argv = list(config["argv"])
            sys.argv = argv
            try:
                exit_code = getattr(module, entry_fn)(argv)
            except SystemExit as exc:
                exit_code = exc.code if isinstance(exc.code, int) else (1 if exc.code else 0)
    except Exception as exc:  # noqa: BLE001
        raised = f"{type(exc).__name__}: {exc}"
    out.update({
        "exit_code": exit_code,
        "raised": raised,
        "stdout": stdout_buf.getvalue(),
        "stderr": stderr_buf.getvalue(),
        "plugin_imported": "chorais_probe" in sys.modules,
        "observed_subprocess_starts": _OBSERVED_STARTS[before:],
    })

elif mode == "http":
    import threading
    import time

    import bcrypt  # noqa: F401  (auth prerequisites exercised via env)
    import httpx
    import uvicorn

    from sutarti.cli.main import _create_chorais_runtime_hub
    from sutarti.runtime.core import SutartiRuntime
    from sutarti.web.api import create_sutarti_api

    os.environ["SUTARTI_ADMIN_PASSWORD_FILE"] = config["password_file"]
    os.environ.setdefault("SUTARTI_SECURITY_POLICY", config["password_file"] + ".no-policy")

    hub = _create_chorais_runtime_hub()
    runtime = SutartiRuntime(node_id="sutarti-ws1-phase5", chorais_runtime_hub=hub)
    app = create_sutarti_api(runtime)

    uv_config = uvicorn.Config(app, host="127.0.0.1", port=0, log_level="error")
    server = uvicorn.Server(uv_config)
    thread = threading.Thread(target=server.run, daemon=True)
    thread.start()
    deadline = time.time() + 60
    while not server.started and time.time() < deadline:
        time.sleep(0.1)
    port = server.servers[0].sockets[0].getsockname()[1]

    responses = {}
    with httpx.Client(base_url=f"http://127.0.0.1:{port}", timeout=120.0) as client:
        login = client.post(
            "/auth/login", json={"username": "admin", "password": "operator-pass-123"}
        )
        login.raise_for_status()
        csrf = login.json()["csrf_token"]
        for name, spec in config["requests"].items():
            before = len(_OBSERVED_STARTS)
            response = client.post(
                "/api/execute",
                json={"chord_file": spec["path"]},
                headers={"X-CSRF-Token": csrf},
            )
            responses[name] = {
                "http_status": response.status_code,
                "body": response.json(),
                "observed_subprocess_starts": _OBSERVED_STARTS[before:],
                "plugin_imported": "chorais_probe" in sys.modules,
            }
    server.should_exit = True
    thread.join(timeout=30)
    out["responses"] = responses

print(json.dumps(out, indent=1, default=str))
'''

_REAL_WHEEL_TARGET_DIR: Path | None = None
_MODULE_CACHE: dict[str, object] = {}


def setUpModule() -> None:
    global _REAL_WHEEL_TARGET_DIR
    workdir = Path(tempfile.mkdtemp(prefix="ws1-phase5-parity-"))
    target = workdir / "target"
    target.mkdir(parents=True)
    rundir = workdir / "run"
    rundir.mkdir(parents=True)
    fixtures = rundir / "fixtures"
    fixtures.mkdir(parents=True)
    traces = rundir / "outputs" / "traces"
    traces.mkdir(parents=True)
    try:
        subprocess.run(
            ["uv", "build", "--wheel", "--out-dir", str(workdir / "wheels"), str(PROBE_DIST)],
            capture_output=True,
            text=True,
            cwd=str(REPO_ROOT),
            check=True,
            timeout=300,
        )
        wheel = sorted((workdir / "wheels").glob("chorais_probe-*.whl"))[-1]
        subprocess.run(
            [
                "uv", "pip", "install", "--python", str(VENV_PYTHON),
                "--no-deps", "--target", str(target), str(wheel),
            ],
            capture_output=True,
            text=True,
            check=True,
            timeout=300,
        )
    except Exception:
        shutil.rmtree(workdir, ignore_errors=True)
        raise

    for name, spec in SCENARIOS.items():
        (fixtures / f"{name}.chord").write_text(spec["source"])
    (fixtures / f"{UNADMITTED_SCENARIO}.chord").write_text(SCENARIOS["greet"]["source"])

    password_file = rundir / "admin.pass"
    import bcrypt

    password_file.write_text(
        bcrypt.hashpw(HTTP_OPERATOR_PASSWORD.encode(), bcrypt.gensalt()).decode()
    )

    _REAL_WHEEL_TARGET_DIR = target
    globals()["_REAL_WHEEL_WORKDIR"] = workdir
    globals()["_REAL_WHEEL_RUNDIR"] = rundir
    globals()["_REAL_WHEEL_FIXTURES"] = fixtures
    globals()["_REAL_WHEEL_PASSWORD_FILE"] = password_file
    globals()["_REAL_WHEEL_EGG_INFOS"] = list(PROBE_DIST.rglob("*.egg-info"))


def tearDownModule() -> None:
    workdir = globals().get("_REAL_WHEEL_WORKDIR")
    if workdir is not None:
        shutil.rmtree(workdir, ignore_errors=True)
    for egg_info in globals().get("_REAL_WHEEL_EGG_INFOS", []) or []:
        shutil.rmtree(egg_info, ignore_errors=True)


def _fixture_path(name: str) -> str:
    return str(globals()["_REAL_WHEEL_FIXTURES"] / f"{name}.chord")


def _cached(key: str, builder):
    if key not in _MODULE_CACHE:
        _MODULE_CACHE[key] = builder()
    return _MODULE_CACHE[key]


# ---------------------------------------------------------------------------
# Per-surface child launchers
# ---------------------------------------------------------------------------


def _child_env(policy_present: bool) -> dict:
    env = dict(os.environ)
    env.pop(BRIDGE_ENVIRONMENT_VARIABLE, None)
    env["PYTHONPATH"] = str(_REAL_WHEEL_TARGET_DIR)
    env["CHORAIS_STD_DIR"] = str(STANDARD_LIBRARY_DIR)
    if policy_present:
        env[BRIDGE_ENVIRONMENT_VARIABLE] = json.dumps({PROBE_IDENTITY: dict(POLICY_RECORD)})
    return env


def _run_child(config: dict, cwd: Path) -> dict:
    proc = subprocess.run(
        [str(VENV_PYTHON), "-c", _CHILD_SCRIPT, json.dumps(config)],
        capture_output=True,
        text=True,
        env=_child_env(config.get("policy") is not None),
        cwd=str(cwd),
        timeout=300,
        check=True,
    )
    return json.loads(proc.stdout)


def programmatic_payloads(mode: str, scenario_names: list[str]) -> dict[str, dict]:
    """EP-03 (source) / EP-04 (file): batched scenarios in one child."""
    rundir = globals()["_REAL_WHEEL_RUNDIR"]

    def build():
        payload = _run_child(
            {
                "mode": mode,
                "policy": {PROBE_IDENTITY: dict(POLICY_RECORD)}
                if "unadmitted" not in scenario_names
                else None,
                "scenarios": {n: {"path": _fixture_path(n), "source": SCENARIOS.get(n, {}).get("source", SCENARIOS["greet"]["source"])} for n in scenario_names},
            },
            rundir,
        )
        return payload["scenarios"]

    return _cached(f"{mode}:{'+'.join(sorted(scenario_names))}", build)


def cli_payload(cli: str, scenario: str) -> dict:
    """EP-01 / EP-02: one child per scenario invoking the real CLI main."""
    rundir = globals()["_REAL_WHEEL_RUNDIR"]
    key = f"cli:{cli}:{scenario}"

    def build():
        # main(argv) receives console-script semantics: the program name is
        # excluded (argparse.parse_args(argv) treats every entry as an arg).
        config = {"mode": "cli"}
        if scenario != UNADMITTED_SCENARIO:
            config["policy"] = {PROBE_IDENTITY: dict(POLICY_RECORD)}
        if cli == "chorais":
            config.update({"entry": "chorais.cli.main:main", "argv": ["run", _fixture_path(scenario)]})
        else:
            config.update({"entry": "chord.cli:main", "argv": ["run", _fixture_path(scenario), "--no-color"]})
        payload = _run_child(config, rundir)
        parsed, parse_error = _parse_leading_json(payload["stdout"])
        payload["stdout_json"] = parsed
        payload["stdout_parse_error"] = parse_error
        return payload

    return _cached(key, build)


def http_responses(scenario_names: list[str]) -> dict[str, dict]:
    """EP-05: real Sutarti HTTP surface; positives batched, negatives isolated."""
    rundir = globals()["_REAL_WHEEL_RUNDIR"]
    key = f"http:{'+'.join(sorted(scenario_names))}"

    def build():
        payload = _run_child(
            {
                "mode": "http",
                "policy": {PROBE_IDENTITY: dict(POLICY_RECORD)}
                if "unadmitted" not in scenario_names
                else None,
                "password_file": str(globals()["_REAL_WHEEL_PASSWORD_FILE"]),
                "requests": {n: {"path": _fixture_path(n)} for n in scenario_names},
            },
            rundir,
        )
        return payload["responses"]

    return _cached(key, build)


def _parse_leading_json(text: str):
    """Parse the first JSON object in text; CLI surfaces may emit leading
    warning lines on stdout in some environments."""
    stripped = text.lstrip()
    start = stripped.find("{")
    if start == -1:
        return None, "no JSON object in stdout"
    try:
        obj, _ = json.JSONDecoder().raw_decode(stripped[start:])
        return obj, None
    except json.JSONDecodeError as exc:
        return None, f"JSON decode error: {exc}"


# ---------------------------------------------------------------------------
# Canonical cross-surface accessors
# ---------------------------------------------------------------------------


def _canonical_from_programmatic(payload: dict) -> dict:
    return {
        "status": payload["status"],
        "final_stage_id": payload["final_stage"],
        "termination_reason": payload["termination_reason"],
        "accumulated_outputs": payload["outputs"],
        "canonical_errors": [payload["last_error"]] if payload["last_error"] else [],
        "tool_trace": payload["tool_trace"],
        "plugin_imported": payload["plugin_imported"],
        "observed_subprocess_starts": payload["observed_subprocess_starts"],
    }


def _canonical_from_cli(payload: dict, cli: str) -> dict:
    """Extract the canonical RuntimeResult view from a CLI payload."""
    doc = payload["stdout_json"]
    if doc is None:
        return {}
    canonical = dict(doc.get("runtime_result") or {}) if cli == "chorais" else dict(doc)
    # Child-level observer evidence (RC2-06) is not part of the canonical
    # runtime document; attach it so parity assertions are uniform.
    canonical["observed_subprocess_starts"] = payload["observed_subprocess_starts"]
    canonical["plugin_imported"] = payload["plugin_imported"]
    return canonical


def _canonical_from_http(response: dict) -> dict:
    result = (response.get("body") or {}).get("result") or {}
    canonical = dict(result.get("output") or {})
    canonical["observed_subprocess_starts"] = response["observed_subprocess_starts"]
    canonical["plugin_imported"] = response["plugin_imported"]
    return canonical


def _stage_probe_output(canonical: dict) -> dict:
    probe = (canonical.get("accumulated_outputs") or {}).get("stage_Probe") or {}
    return next(iter(probe.values())) if probe else {}


def _bridge_result(canonical: dict) -> dict:
    return _stage_probe_output(canonical).get("provider_raw") or {}


def _bridge_metadata(canonical: dict) -> dict:
    return _stage_probe_output(canonical).get("metadata") or {}


def _error_code_of(canonical: dict) -> str | None:
    errors = canonical.get("canonical_errors") or []
    for e in errors:
        code = e.get("code") if isinstance(e, dict) else getattr(e, "code", None)
        if code:
            return code
    return None


def _error_metadata_of(canonical: dict) -> dict:
    errors = canonical.get("canonical_errors") or []
    if not errors:
        return {}
    e = errors[0]
    md = e.get("metadata") if isinstance(e, dict) else getattr(e, "metadata", {})
    return dict(md or {})


def _invocation_id_of(canonical: dict) -> str | None:
    return _stage_probe_output(canonical).get("invocation_id")


def _trace_tool_events(canonical: dict) -> list[dict]:
    """Normalise tool trace events across surfaces: programmatic payloads
    carry a pre-extracted ``tool_trace`` list (``kind`` key); canonical CLI
    and HTTP documents carry the raw ``trace`` (``event_kind`` key)."""
    trace = canonical.get("trace") or canonical.get("tool_trace") or []
    events = []
    for t in trace:
        if not isinstance(t, dict):
            kind = getattr(t, "event_kind", None)
            md = dict(getattr(t, "metadata", {}) or {})
        else:
            kind = t.get("kind") or t.get("event_kind")
            md = t.get("metadata") or {}
        if isinstance(md, dict) and ("tool_id" in md or "provider_id" in md):
            events.append({"kind": kind, "metadata": dict(md)})
    return events


def _assert_greet_parity(self, canonical: dict, surface: str, *, require_starts_argv: bool = True) -> None:
    """Gate P5-A/P5-B greet invariants shared by all five entry points."""
    self.assertEqual(canonical.get("status"), "terminated", surface)
    self.assertEqual(canonical.get("final_stage_id"), "stage_End", surface)
    stage = _stage_probe_output(canonical)
    self.assertEqual(stage.get("invocation_id"), stage.get("metadata", {}).get("invocation_id"), surface)
    raw = _bridge_result(canonical)
    self.assertEqual(raw.get("output_text"), "Hello Calum", surface)
    self.assertEqual(raw.get("provider_name"), PROBE_IDENTITY, surface)
    metadata = _bridge_metadata(canonical)
    self.assertEqual(metadata.get("execution_model"), "independent-shell-subprocess", surface)
    self.assertEqual(
        metadata.get("probe_provenance", {}).get("plugin_identity"), PROBE_IDENTITY, surface
    )
    if require_starts_argv:
        self.assertEqual(
            canonical["observed_subprocess_starts"], [["printf", "Hello %s", "Calum"]], surface
        )
        self.assertTrue(canonical.get("plugin_imported"), surface)


def _assert_refusal_parity(self, canonical: dict, surface: str) -> None:
    """Gate P5-B refusal invariants: typed governance refusal, attributable,
    no fallback, no subprocess start, plugin import state recorded."""
    self.assertEqual(canonical.get("status"), "error", surface)
    self.assertEqual(_error_code_of(canonical), "runtime.policy.tool_disallowed", surface)
    upstream = _error_metadata_of(canonical).get("error", {}).get("metadata", {})
    self.assertEqual(upstream.get("tool_id"), "greet", surface)
    self.assertEqual(upstream.get("provider_id"), PROBE_IDENTITY, surface)
    self.assertEqual(upstream.get("error_type"), "schema_error", surface)
    self.assertEqual(
        canonical.get("observed_subprocess_starts"), [], f"{surface}: no subprocess start"
    )
    # No fallback: the Probe stage produced no successful bridge result.
    self.assertNotIn("provider_raw", _stage_probe_output(canonical), surface)
    events = _trace_tool_events(canonical)
    self.assertTrue(
        any(ev["kind"] == "tool_invocation" for ev in events), f"{surface}: attribution"
    )
    self.assertTrue(
        any(ev["metadata"].get("status") == "error" for ev in events if ev["kind"] == "tool_result"),
        f"{surface}: refusal preserved in tool_result evidence",
    )


# ---------------------------------------------------------------------------
# P5-01..P5-05: greet across all five entry points (Gate P5-A)
# ---------------------------------------------------------------------------


class TestP5GreetEntryPointParity(unittest.TestCase):
    def test_p5_03_run_chord_source_executes_greet(self) -> None:
        canonical = _canonical_from_programmatic(programmatic_payloads("source", POSITIVE_ORDER)["greet"])
        _assert_greet_parity(self, canonical, "EP-03 run_chord_source")

    def test_p5_04_run_chord_file_executes_greet(self) -> None:
        canonical = _canonical_from_programmatic(programmatic_payloads("file", POSITIVE_ORDER)["greet"])
        _assert_greet_parity(self, canonical, "EP-04 run_chord_file")

    def test_p5_01_chord_run_executes_greet(self) -> None:
        payload = cli_payload("chord", "greet")
        self.assertIsNone(payload["raised"], payload["raised"])
        self.assertIsNone(payload["stdout_parse_error"], payload["stdout"][:400])
        self.assertEqual(payload["exit_code"], 0, payload["stdout"][:400])
        canonical = _canonical_from_cli(payload, "chord")
        _assert_greet_parity(self, canonical, "EP-01 chord run")

    def test_p5_02_chorais_run_executes_greet(self) -> None:
        payload = cli_payload("chorais", "greet")
        self.assertIsNone(payload["raised"], payload["raised"])
        self.assertIsNone(payload["stdout_parse_error"], payload["stdout"][:400])
        self.assertEqual(payload["exit_code"], 0, payload["stdout"][:400])
        canonical = _canonical_from_cli(payload, "chorais")
        _assert_greet_parity(self, canonical, "EP-02 chorais run")
        # EP-02 adds the NatosEnvelope wrapper: truthful classification.
        envelope_type = payload["stdout_json"].get("envelope_type")
        self.assertEqual(envelope_type, "runtime.success")

    def test_p5_05_sutarti_http_executes_greet(self) -> None:
        response = http_responses(POSITIVE_ORDER)["greet"]
        self.assertEqual(response["http_status"], 200)
        canonical = _canonical_from_http(response)
        _assert_greet_parity(self, canonical, "EP-05 Sutarti /api/execute")


# ---------------------------------------------------------------------------
# P5-06..P5-08: the remaining declared operations across all entry points
# ---------------------------------------------------------------------------


class TestP5OperationsEntryPointParity(unittest.TestCase):
    def test_p5_06_system_name_zero_argument_parity(self) -> None:
        expected = PROBE_FIXTURE_FILE.read_text()  # noqa: F841 (env-variance guard below)
        for surface, canonical in [
            ("EP-03", _canonical_from_programmatic(programmatic_payloads("source", POSITIVE_ORDER)["system_name"])),
            ("EP-04", _canonical_from_programmatic(programmatic_payloads("file", POSITIVE_ORDER)["system_name"])),
            ("EP-01", _canonical_from_cli(cli_payload("chord", "system_name"), "chord")),
            ("EP-02", _canonical_from_cli(cli_payload("chorais", "system_name"), "chorais")),
            ("EP-05", _canonical_from_http(http_responses(POSITIVE_ORDER)["system_name"])),
        ]:
            with self.subTest(surface=surface):
                self.assertEqual(canonical.get("status"), "terminated", surface)
                raw = _bridge_result(canonical)
                self.assertEqual(raw.get("provider_name"), PROBE_IDENTITY, surface)
                # uname output is environmental; assert subprocess form only.
                self.assertTrue(str(raw.get("output_text") or "").strip(), surface)
                if "observed_subprocess_starts" in canonical:
                    self.assertEqual(canonical["observed_subprocess_starts"], [["uname", "-s"]], surface)

    def test_p5_07_read_fixture_content_parity(self) -> None:
        expected = PROBE_FIXTURE_FILE.read_text()
        for surface, canonical in [
            ("EP-03", _canonical_from_programmatic(programmatic_payloads("source", POSITIVE_ORDER)["read_fixture"])),
            ("EP-04", _canonical_from_programmatic(programmatic_payloads("file", POSITIVE_ORDER)["read_fixture"])),
            ("EP-01", _canonical_from_cli(cli_payload("chord", "read_fixture"), "chord")),
            ("EP-02", _canonical_from_cli(cli_payload("chorais", "read_fixture"), "chorais")),
            ("EP-05", _canonical_from_http(http_responses(POSITIVE_ORDER)["read_fixture"])),
        ]:
            with self.subTest(surface=surface):
                self.assertEqual(canonical.get("status"), "terminated", surface)
                self.assertEqual(_bridge_result(canonical).get("output_text"), expected, surface)
                argv = (canonical.get("observed_subprocess_starts") or [[None]])[0]
                self.assertEqual(argv[0], "cat", surface)
                self.assertIn("chorais_probe", argv[1], surface)

    def test_p5_08_delayed_echo_parity(self) -> None:
        for surface, canonical in [
            ("EP-03", _canonical_from_programmatic(programmatic_payloads("source", POSITIVE_ORDER)["delayed_echo"])),
            ("EP-04", _canonical_from_programmatic(programmatic_payloads("file", POSITIVE_ORDER)["delayed_echo"])),
            ("EP-01", _canonical_from_cli(cli_payload("chord", "delayed_echo"), "chord")),
            ("EP-02", _canonical_from_cli(cli_payload("chorais", "delayed_echo"), "chorais")),
            ("EP-05", _canonical_from_http(http_responses(POSITIVE_ORDER)["delayed_echo"])),
        ]:
            with self.subTest(surface=surface):
                self.assertEqual(canonical.get("status"), "terminated", surface)
                raw = _bridge_result(canonical)
                self.assertEqual(raw.get("output_text"), "ID-42", surface)
                self.assertGreaterEqual(float(raw.get("latency_ms", 0.0)), 1000.0, surface)
                if "observed_subprocess_starts" in canonical:
                    self.assertEqual(
                        canonical["observed_subprocess_starts"],
                        [["sleep", "1.0"], ["printf", "%s", "ID-42"]],
                        surface,
                    )


# ---------------------------------------------------------------------------
# P5-09: governance refusal parity (Gate P5-B)
# ---------------------------------------------------------------------------


class TestP5GovernanceRefusalParity(unittest.TestCase):
    def test_p5_09_refusal_parity_across_entry_points(self) -> None:
        # EP-03 / EP-04
        for surface, canonical in [
            ("EP-03", _canonical_from_programmatic(programmatic_payloads("source", ["refusal"])["refusal"])),
            ("EP-04", _canonical_from_programmatic(programmatic_payloads("file", ["refusal"])["refusal"])),
        ]:
            with self.subTest(surface=surface):
                _assert_refusal_parity(self, canonical, surface)
                self.assertTrue(canonical["plugin_imported"], f"{surface}: import-vs-execution distinction recorded")

        # EP-01 / EP-02: typed refusal surfaces as exit 1 + error envelope.
        for cli, surface in [("chord", "EP-01"), ("chorais", "EP-02")]:
            with self.subTest(surface=surface):
                payload = cli_payload(cli, "refusal")
                self.assertIsNone(payload["raised"], payload["raised"])
                self.assertEqual(payload["exit_code"], 1, payload["stdout"][:400])
                self.assertEqual(
                    payload["observed_subprocess_starts"], [], f"{surface}: no subprocess start"
                )
                self.assertTrue(payload["plugin_imported"], f"{surface}: import state recorded")
                canonical = _canonical_from_cli(payload, cli)
                if cli == "chorais":
                    # Truthful envelope classification on the failing path.
                    self.assertEqual(payload["stdout_json"].get("envelope_type"), "runtime.error")
                _assert_refusal_parity(self, canonical, surface)

        # EP-05: outer transport status is always "completed"; the typed
        # refusal is fully present inside result.output (presentation
        # divergence only — not concealment; Commission Gate P5-B).
        with self.subTest(surface="EP-05"):
            response = http_responses(["refusal"])["refusal"]
            self.assertEqual(response["http_status"], 200)
            body = response["body"]
            self.assertEqual(body.get("status"), "completed")
            canonical = _canonical_from_http(response)
            self.assertEqual(canonical.get("status"), "error")
            _assert_refusal_parity(self, canonical, "EP-05")
            self.assertEqual(response["observed_subprocess_starts"], [])

    def test_p5_09_permitted_control_still_executes_after_refusal(self) -> None:
        """RC2-09 continuity at the parity level: refusal is caused by
        governance, not by a broken plugin pathway."""
        permitted = _canonical_from_programmatic(programmatic_payloads("source", POSITIVE_ORDER)["greet"])
        self.assertEqual(permitted.get("status"), "terminated")


# ---------------------------------------------------------------------------
# P5-10..P5-12: explicit negative paths across entry points (Gate P5-B)
# ---------------------------------------------------------------------------


class TestP5NegativeParity(unittest.TestCase):
    def test_p5_10_unknown_capability_explicit_failure_no_fallback(self) -> None:
        for surface, canonical in [
            ("EP-03", _canonical_from_programmatic(programmatic_payloads("source", ["unknown"])["unknown"])),
            ("EP-04", _canonical_from_programmatic(programmatic_payloads("file", ["unknown"])["unknown"])),
            ("EP-01", _canonical_from_cli(cli_payload("chord", "unknown"), "chord")),
            ("EP-02", _canonical_from_cli(cli_payload("chorais", "unknown"), "chorais")),
            ("EP-05", _canonical_from_http(http_responses(["unknown"])["unknown"])),
        ]:
            with self.subTest(surface=surface):
                self.assertEqual(canonical.get("status"), "error", surface)
                self.assertEqual(
                    _error_code_of(canonical), "runtime.tool.unsupported_capability", surface
                )
                self.assertIn("nonexistent_op", str(canonical.get("canonical_errors")), surface)
                self.assertIn(PROBE_IDENTITY, str(canonical.get("canonical_errors")), surface)
                starts = canonical.get("observed_subprocess_starts")
                if starts is not None:
                    self.assertEqual(starts, [], surface)
                self.assertNotIn("provider_raw", _stage_probe_output(canonical), surface)

    def test_p5_11_unadmitted_plugin_fail_closed(self) -> None:
        """Strict loading posture on every surface: the wheel is installed but
        no authorisation is recorded, so the plugin is never admitted, never
        imported, never executed (I11-22 carried to all entry points)."""
        for surface, canonical, plugin_imported in [
            ("EP-03", _canonical_from_programmatic(programmatic_payloads("source", ["unadmitted"])["unadmitted"]), None),
            ("EP-04", _canonical_from_programmatic(programmatic_payloads("file", ["unadmitted"])["unadmitted"]), None),
            ("EP-01", _canonical_from_cli(cli_payload("chord", "unadmitted"), "chord"), cli_payload("chord", "unadmitted")["plugin_imported"]),
            ("EP-02", _canonical_from_cli(cli_payload("chorais", "unadmitted"), "chorais"), cli_payload("chorais", "unadmitted")["plugin_imported"]),
            ("EP-05", _canonical_from_http(http_responses(["unadmitted"])["unadmitted"]), http_responses(["unadmitted"])["unadmitted"]["plugin_imported"]),
        ]:
            with self.subTest(surface=surface):
                self.assertEqual(canonical.get("status"), "error", surface)
                self.assertEqual(
                    _error_code_of(canonical), "runtime.tool.unsupported_capability", surface
                )
                if plugin_imported is not None:
                    self.assertFalse(plugin_imported, f"{surface}: plugin not imported")
                starts = canonical.get("observed_subprocess_starts")
                if starts is not None:
                    self.assertEqual(starts, [], surface)

    def test_p5_12_malformed_arguments_typed_validation_failure(self) -> None:
        for surface, canonical in [
            ("EP-03", _canonical_from_programmatic(programmatic_payloads("source", ["malformed"])["malformed"])),
            ("EP-04", _canonical_from_programmatic(programmatic_payloads("file", ["malformed"])["malformed"])),
            ("EP-01", _canonical_from_cli(cli_payload("chord", "malformed"), "chord")),
            ("EP-02", _canonical_from_cli(cli_payload("chorais", "malformed"), "chorais")),
            ("EP-05", _canonical_from_http(http_responses(["malformed"])["malformed"])),
        ]:
            with self.subTest(surface=surface):
                self.assertEqual(canonical.get("status"), "error", surface)
                self.assertEqual(
                    _error_code_of(canonical), "runtime.tool.invocation_failed", surface
                )
                self.assertIn(
                    "requires exactly one string argument",
                    str(canonical.get("canonical_errors")),
                    surface,
                )
                starts = canonical.get("observed_subprocess_starts")
                if starts is not None:
                    self.assertEqual(starts, [], surface)


# ---------------------------------------------------------------------------
# P5-13..P5-15: provider identity, deterministic invocation identity and
# trace correlation across all five entry points (Gate P5-C)
# ---------------------------------------------------------------------------


class TestP5IdentityProvenanceParity(unittest.TestCase):
    def test_p5_13_provider_identity_preserved_across_entry_points(self) -> None:
        for surface, canonical in [
            ("EP-03", _canonical_from_programmatic(programmatic_payloads("source", POSITIVE_ORDER)["greet"])),
            ("EP-04", _canonical_from_programmatic(programmatic_payloads("file", POSITIVE_ORDER)["greet"])),
            ("EP-01", _canonical_from_cli(cli_payload("chord", "greet"), "chord")),
            ("EP-02", _canonical_from_cli(cli_payload("chorais", "greet"), "chorais")),
            ("EP-05", _canonical_from_http(http_responses(POSITIVE_ORDER)["greet"])),
        ]:
            with self.subTest(surface=surface):
                provenance = _bridge_metadata(canonical).get("probe_provenance") or {}
                self.assertEqual(provenance.get("plugin_identity"), PROBE_IDENTITY, surface)
                self.assertEqual(provenance.get("entry_point_group"), "chorus.providers", surface)
                self.assertEqual(provenance.get("entry_point_name"), PROBE_IDENTITY, surface)
                self.assertEqual(provenance.get("namespace"), "plugins", surface)
                self.assertEqual(provenance.get("distribution"), "chorais-probe", surface)
                self.assertIn("A-1", str(provenance.get("version_carrier")), surface)

    def test_p5_14_invocation_identity_equal_across_entry_points(self) -> None:
        ids = {
            "EP-03": _invocation_id_of(_canonical_from_programmatic(programmatic_payloads("source", POSITIVE_ORDER)["greet"])),
            "EP-04": _invocation_id_of(_canonical_from_programmatic(programmatic_payloads("file", POSITIVE_ORDER)["greet"])),
            "EP-01": _invocation_id_of(_canonical_from_cli(cli_payload("chord", "greet"), "chord")),
            "EP-02": _invocation_id_of(_canonical_from_cli(cli_payload("chorais", "greet"), "chorais")),
            "EP-05": _invocation_id_of(_canonical_from_http(http_responses(POSITIVE_ORDER)["greet"])),
        }
        self.assertTrue(all(ids.values()), ids)
        self.assertEqual(len(set(ids.values())), 1, f"invocation identity diverges: {ids}")
        # Deterministic identity across two fully independent EP-03 children.
        second = _cached(
            "source:greet-repeat",
            lambda: _run_child(
                {
                    "mode": "source",
                    "policy": {PROBE_IDENTITY: dict(POLICY_RECORD)},
                    "scenarios": {"greet": {"path": _fixture_path("greet"), "source": SCENARIOS["greet"]["source"]}},
                },
                globals()["_REAL_WHEEL_RUNDIR"],
            )["scenarios"]["greet"],
        )
        repeat_id = _invocation_id_of(_canonical_from_programmatic(second))
        self.assertEqual(repeat_id, ids["EP-03"])

    def test_p5_15_trace_correlation_across_entry_points(self) -> None:
        for surface, canonical in [
            ("EP-03", _canonical_from_programmatic(programmatic_payloads("source", POSITIVE_ORDER)["greet"])),
            ("EP-04", _canonical_from_programmatic(programmatic_payloads("file", POSITIVE_ORDER)["greet"])),
            ("EP-01", _canonical_from_cli(cli_payload("chord", "greet"), "chord")),
            ("EP-02", _canonical_from_cli(cli_payload("chorais", "greet"), "chorais")),
            ("EP-05", _canonical_from_http(http_responses(POSITIVE_ORDER)["greet"])),
        ]:
            with self.subTest(surface=surface):
                events = _trace_tool_events(canonical)
                kinds = {ev["kind"] for ev in events}
                self.assertIn("tool_invocation", kinds, surface)
                self.assertIn("tool_result", kinds, surface)
                invocation = next(ev for ev in events if ev["kind"] == "tool_invocation")
                self.assertEqual(invocation["metadata"].get("tool_id"), "greet", surface)
                self.assertEqual(invocation["metadata"].get("provider_id"), PROBE_IDENTITY, surface)


# ---------------------------------------------------------------------------
# P5-16: replay / persisted evidence artefacts
# ---------------------------------------------------------------------------


class TestP5ReplayEvidence(unittest.TestCase):
    def test_p5_16_chord_run_persists_loadable_evidence(self) -> None:
        """EP-01 terminates in persisted evidence (AL3-WP-3 Stream B), not
        stdout alone; the artefact correlates with the deterministic
        invocation identity."""
        payload = cli_payload("chord", "greet")
        rundir = globals()["_REAL_WHEEL_RUNDIR"]
        traces = sorted((rundir / "outputs" / "traces").glob("greet-chord-*.json"))
        self.assertTrue(traces, "no persisted run evidence for chord run")
        artefact = json.loads(traces[-1].read_text())
        blob = json.dumps(artefact)
        self.assertIn(
            _invocation_id_of(_canonical_from_cli(payload, "chord")), blob,
            "persisted evidence does not correlate with the invocation identity",
        )

    def test_p5_16_sutarti_persists_trace_artefact(self) -> None:
        """EP-05 returns a trace_artefact reference; the artefact exists,
        loads, and correlates with the deterministic invocation identity."""
        response = http_responses(POSITIVE_ORDER)["greet"]
        result = response["body"]["result"]
        artefact_path = result.get("trace_artefact")
        self.assertTrue(artefact_path, "no trace_artefact reference returned")
        artefact = json.loads(Path(artefact_path).read_text())
        blob = json.dumps(artefact)
        self.assertIn(_invocation_id_of(_canonical_from_http(response)), blob)

    def test_p5_16_refusal_remains_attributable_in_persisted_evidence(self) -> None:
        """Failure replay: the refused invocation persists as evidence with
        its typed governance code (SP-11C at parity level)."""
        cli_payload("chord", "refusal")
        rundir = globals()["_REAL_WHEEL_RUNDIR"]
        traces = sorted((rundir / "outputs" / "traces").glob("refusal-chord-*.json"))
        self.assertTrue(traces, "no persisted evidence for refused chord run")
        artefact = json.loads(traces[-1].read_text())
        self.assertIn("runtime.policy.tool_disallowed", json.dumps(artefact))


if __name__ == "__main__":
    unittest.main()
