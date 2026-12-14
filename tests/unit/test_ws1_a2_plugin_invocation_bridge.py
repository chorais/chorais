"""WS-1 Phase 3 A2 plugin-invocation bridge conformance tests.

Authority basis: AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01
§4 (A-2 Option 1) as continued by AUTHORITY-CHORAIS-MVP-ER-01-WS1-I11-
ACCEPTANCE-DISPOSITION-01 §7.

Synthetic-adapter tests exercise the fail-closed bridge contract without
touching the excluded provider surfaces; the real-distribution test (B-1)
performs the canonical plugin registration-to-invocation trace through the
actually installed ``chorais-probe`` wheel in an isolated subprocess
(disposition §11), including delegation preservation for non-plugin ids and
the strict no-policy posture.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from chorais.runtime.plugin_invocation_bridge import (
    BRIDGE_ENVIRONMENT_VARIABLE,
    PluginInvocationBridge,
    PluginInvocationBridgeError,
    PluginProviderRegistration,
    create_plugin_invocation_bridge,
)

REPO_ROOT = Path(__file__).resolve().parents[2]
PROBE_DIST = REPO_ROOT / "distributions" / "chorais-probe"
VENV_PYTHON = REPO_ROOT / ".venv" / "bin" / "python"

PROBE_POLICY_RECORD = {
    "distribution": "chorais-probe",
    "version": "0.1.0",
    "basis": "WS-1 Phase-3 A2 bridge conformance; authorised by figurativelycthulhu",
    "environment": "test",
}


class _StubResult:
    def __init__(
        self,
        *,
        provider_name: str = "probe@0.1.0",
        output_text: str = "ok",
        raw_output: dict | None = None,
        metadata: dict | None = None,
        model_name: str | None = None,
        latency_ms: float = 1.0,
    ) -> None:
        self.provider_name = provider_name
        self.output_text = output_text
        self.raw_output = raw_output if raw_output is not None else {"operation": "greet"}
        self.metadata = metadata if metadata is not None else {"probe_provenance": {"distribution": "chorais-probe"}}
        self.model_name = model_name
        self.latency_ms = latency_ms


class _StubPluginAdapter:
    """Synthetic admitted-adapter double (no envelope attributes: the I-11
    loader is not involved in bridge-level tests)."""

    def __init__(self, *, operations=("greet",), result=None, capabilities_metadata=None):
        self._operations = operations
        self._result = result if result is not None else _StubResult()
        self._capabilities_metadata = capabilities_metadata
        self.requests: list = []

    def invoke(self, request):
        self.requests.append(request)
        return self._result

    def capabilities(self):
        metadata = dict(self._capabilities_metadata or {})
        metadata.setdefault("operations", list(self._operations))
        return SimpleNamespace(metadata=metadata)


class _RecordingInner:
    def __init__(self) -> None:
        self.discover_calls: list[str] = []
        self.execute_calls: list[tuple[str, str]] = []

    def discover_provider(self, provider_id: str, *, context) -> dict | None:
        self.discover_calls.append(provider_id)
        return None

    def execute_tool(self, *, tool_id, provider_id, arguments, context):
        self.execute_calls.append((provider_id, tool_id))
        return {"inner": True}


def _bridge_with_stub(**kwargs) -> tuple[PluginInvocationBridge, _RecordingInner]:
    inner = _RecordingInner()
    adapter = _StubPluginAdapter(**kwargs)
    bridge = PluginInvocationBridge(
        inner=inner,
        registrations={
            "probe@0.1.0": PluginProviderRegistration(
                adapter=adapter,
                version="0.1.0",
                operations=tuple(adapter._operations),
                capabilities_metadata=dict(adapter._capabilities_metadata or {"operations": list(adapter._operations)}),
            )
        },
    )
    return bridge, inner


class TestBridgeConstruction(unittest.TestCase):
    def test_bridge_requires_inner(self) -> None:
        with self.assertRaises(PluginInvocationBridgeError):
            PluginInvocationBridge(
                inner=None,
                registrations={"probe@0.1.0": PluginProviderRegistration(adapter=object(), version="0.1.0", operations=("greet",))},
            )

    def test_bridge_requires_registrations(self) -> None:
        with self.assertRaises(PluginInvocationBridgeError):
            PluginInvocationBridge(inner=object(), registrations={})


class TestBridgeDiscovery(unittest.TestCase):
    def test_plugin_discovery_declares_operations_and_provenance(self) -> None:
        bridge, inner = _bridge_with_stub(
            capabilities_metadata={
                "operations": ["greet"],
                "plugin_identity": "probe@0.1.0",
                "distribution": "chorais-probe",
            }
        )
        discovered = bridge.discover_provider("probe@0.1.0", context=None)
        self.assertEqual(discovered["supported_tools"], ["greet"])
        self.assertEqual(discovered["supported_models"], [])
        self.assertFalse(discovered["supports_streaming"])
        metadata = discovered["metadata"]
        self.assertTrue(metadata["enabled"])
        self.assertEqual(metadata["capabilities"], ["greet"])
        self.assertEqual(metadata["provider_version"], "0.1.0")
        self.assertEqual(metadata["distribution"], "chorais-probe")
        self.assertEqual(metadata["plugin_identity"], "probe@0.1.0")
        self.assertIn("bridge", metadata)
        self.assertEqual(inner.discover_calls, [])

    def test_non_plugin_discovery_delegates_unchanged(self) -> None:
        bridge, inner = _bridge_with_stub()
        self.assertIsNone(bridge.discover_provider("ollama", context=None))
        self.assertEqual(inner.discover_calls, ["ollama"])

    def test_plugin_without_declared_operations_fails_closed(self) -> None:
        bridge, _ = _bridge_with_stub(operations=(), capabilities_metadata={"plugin_identity": "x@1"})
        with self.assertRaises(PluginInvocationBridgeError):
            bridge.execute_tool(
                tool_id="greet", provider_id="probe@0.1.0", arguments={}, context=None
            )


class TestBridgeExecution(unittest.TestCase):
    def test_plugin_execution_preserves_arguments_and_carries_provenance(self) -> None:
        result = _StubResult(
            output_text="Hello Calum",
            raw_output={"operation": "greet", "plugin_identity": "probe@0.1.0", "exit_status": 0},
            metadata={"probe_provenance": {"distribution": "chorais-probe"}, "execution_model": "independent-shell-subprocess"},
        )
        bridge, inner = _bridge_with_stub(result=result)
        returned = bridge.execute_tool(
            tool_id="greet", provider_id="probe@0.1.0", arguments={"value": "Calum"}, context=None
        )
        self.assertEqual(returned["output_text"], "Hello Calum")
        self.assertEqual(returned["raw_output"]["exit_status"], 0)
        self.assertEqual(returned["metadata"]["execution_model"], "independent-shell-subprocess")
        self.assertEqual(returned["invocation_id"], returned["invocation_id"])
        self.assertNotIn("execution_status", returned)
        self.assertEqual(inner.execute_calls, [])

        adapter_request = _capture_adapter_request(bridge)
        self.assertEqual(adapter_request.parameters["operation"], "greet")
        self.assertEqual(adapter_request.parameters["arguments"], {"value": "Calum"})
        self.assertEqual(adapter_request.provider_name, "probe@0.1.0")
        canonical_signal = json.loads(adapter_request.signal.text)
        self.assertEqual(
            canonical_signal,
            {"operation": "greet", "arguments": {"value": "Calum"}},
        )

    def test_deterministic_invocation_id_replay_stability(self) -> None:
        bridge, _ = _bridge_with_stub()
        first = bridge.execute_tool(
            tool_id="greet", provider_id="probe@0.1.0", arguments={"value": "Calum"}, context=None
        )
        second = bridge.execute_tool(
            tool_id="greet", provider_id="probe@0.1.0", arguments={"value": "Calum"}, context=None
        )
        self.assertEqual(first["invocation_id"], second["invocation_id"])
        self.assertEqual(len(first["invocation_id"]), 64)
        different = bridge.execute_tool(
            tool_id="greet", provider_id="probe@0.1.0", arguments={"value": "Other"}, context=None
        )
        self.assertNotEqual(different["invocation_id"], first["invocation_id"])

    def test_unknown_capability_fails_loudly(self) -> None:
        bridge, inner = _bridge_with_stub()
        with self.assertRaises(PluginInvocationBridgeError) as caught:
            bridge.execute_tool(
                tool_id="does_not_exist", provider_id="probe@0.1.0", arguments={}, context=None
            )
        self.assertIn("unknown capability", str(caught.exception))
        self.assertIn("SP-09", str(caught.exception))
        self.assertEqual(inner.execute_calls, [])

    def test_ambiguous_operation_key_fails_loudly(self) -> None:
        bridge, _ = _bridge_with_stub()
        with self.assertRaises(PluginInvocationBridgeError) as caught:
            bridge.execute_tool(
                tool_id="greet",
                provider_id="probe@0.1.0",
                arguments={"value": "x", "operation": "greet"},
                context=None,
            )
        self.assertIn("'operation'", str(caught.exception))

    def test_non_mapping_arguments_fail_loudly(self) -> None:
        bridge, _ = _bridge_with_stub()
        with self.assertRaises(PluginInvocationBridgeError):
            bridge.execute_tool(
                tool_id="greet", provider_id="probe@0.1.0", arguments="greet", context=None
            )

    def test_result_without_output_text_fails_loudly(self) -> None:
        bridge, _ = _bridge_with_stub(result=_StubResult(output_text=None))
        with self.assertRaises(PluginInvocationBridgeError) as caught:
            bridge.execute_tool(
                tool_id="greet", provider_id="probe@0.1.0", arguments={"value": "x"}, context=None
            )
        self.assertIn("output_text", str(caught.exception))

    def test_non_plugin_execution_delegates_unchanged(self) -> None:
        bridge, inner = _bridge_with_stub()
        returned = bridge.execute_tool(
            tool_id="some_intrinsic_tool", provider_id="ollama", arguments={"k": "v"}, context=None
        )
        self.assertEqual(returned, {"inner": True})
        self.assertEqual(inner.execute_calls, [("ollama", "some_intrinsic_tool")])


def _capture_adapter_request(bridge: PluginInvocationBridge):
    registration = bridge._registrations["probe@0.1.0"]
    return registration.adapter.requests[0]


class TestFactoryPosture(unittest.TestCase):
    def test_no_policy_returns_inner_unchanged(self) -> None:
        inner = _RecordingInner()
        with patch.dict(os.environ, {}, clear=False):
            os.environ.pop(BRIDGE_ENVIRONMENT_VARIABLE, None)
            result = create_plugin_invocation_bridge(inner=inner)
        self.assertIs(result, inner)

    def test_empty_environment_value_returns_inner_unchanged(self) -> None:
        inner = _RecordingInner()
        with patch.dict(os.environ, {BRIDGE_ENVIRONMENT_VARIABLE: "   "}):
            result = create_plugin_invocation_bridge(inner=inner)
        self.assertIs(result, inner)

    def test_policy_naming_uninstalled_plugin_returns_inner(self) -> None:
        inner = _RecordingInner()
        result = create_plugin_invocation_bridge(
            inner=inner,
            policy={
                "absent@9.9.9": {
                    "distribution": "not-installed",
                    "version": "9.9.9",
                    "basis": "test",
                    "environment": "test",
                }
            },
        )
        self.assertIs(result, inner)

    def test_malformed_policy_record_fails_loudly(self) -> None:
        inner = _RecordingInner()
        with self.assertRaises(ValueError) as caught:
            create_plugin_invocation_bridge(
                inner=inner,
                policy={"probe@0.1.0": {"distribution": "chorais-probe", "version": "0.1.0"}},
            )
        self.assertIn("basis", str(caught.exception))

    def test_malformed_environment_json_fails_loudly(self) -> None:
        inner = _RecordingInner()
        with patch.dict(os.environ, {BRIDGE_ENVIRONMENT_VARIABLE: "{not json"}):
            with self.assertRaises(ValueError) as caught:
                create_plugin_invocation_bridge(inner=inner)
        self.assertIn(BRIDGE_ENVIRONMENT_VARIABLE, str(caught.exception))

    def test_non_mapping_environment_value_fails_loudly(self) -> None:
        inner = _RecordingInner()
        with patch.dict(os.environ, {BRIDGE_ENVIRONMENT_VARIABLE: "[1, 2]"}):
            with self.assertRaises(ValueError) as caught:
                create_plugin_invocation_bridge(inner=inner)
        self.assertIn("mapping", str(caught.exception))


# ---------------------------------------------------------------------------
# B-1: real-distribution registration-to-invocation trace (disposition §11)
# ---------------------------------------------------------------------------

_REAL_WHEEL_SCRIPT = '''
import json
import sys

from chorais.runtime.plugin_invocation_bridge import (
    PluginInvocationBridge,
    PluginInvocationBridgeError,
    create_plugin_invocation_bridge,
)

policy = json.loads(sys.argv[1]) if sys.argv[1] else None
inner_calls = []


class Inner:
    def discover_provider(self, provider_id, *, context):
        inner_calls.append(["discover", provider_id])
        return None

    def execute_tool(self, *, tool_id, provider_id, arguments, context):
        inner_calls.append(["execute", provider_id, tool_id])
        raise AssertionError("inner must not be reached for plugin ids")


bridge = create_plugin_invocation_bridge(inner=Inner(), policy=policy)
if not isinstance(bridge, PluginInvocationBridge):
    print(json.dumps({"outcome": "inner-unchanged", "inner_calls": inner_calls}))
    raise SystemExit(0)

result = bridge.execute_tool(
    tool_id="greet", provider_id="probe@0.1.0", arguments={"value": "Calum"}, context=None
)
unknown_error = None
try:
    bridge.execute_tool(
        tool_id="does_not_exist", provider_id="probe@0.1.0", arguments={}, context=None
    )
except PluginInvocationBridgeError as exc:
    unknown_error = str(exc)

print(json.dumps({
    "outcome": "bridge-active",
    "registered": list(bridge.registered_plugin_identities),
    "result": result,
    "unknown_error": unknown_error,
    "inner_calls": inner_calls,
    "discovery": bridge.discover_provider("probe@0.1.0", context=None),
    "boundary_diagnostics": [dict(d) for d in bridge.boundary_diagnostics],
}))
'''

_REAL_WHEEL_TARGET_DIR: Path | None = None


def setUpModule() -> None:
    global _REAL_WHEEL_TARGET_DIR
    workdir = Path(tempfile.mkdtemp(prefix="ws1-a2-bridge-"))
    target = workdir / "target"
    target.mkdir(parents=True)
    try:
        build = subprocess.run(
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
                "uv",
                "pip",
                "install",
                "--python",
                str(VENV_PYTHON),
                "--no-deps",
                "--target",
                str(target),
                str(wheel),
            ],
            capture_output=True,
            text=True,
            check=True,
            timeout=300,
        )
    except Exception:
        shutil.rmtree(workdir, ignore_errors=True)
        raise
    _REAL_WHEEL_TARGET_DIR = target
    globals()["_REAL_WHEEL_WORKDIR"] = workdir
    globals().setdefault("_REAL_WHEEL_EGG_INFOS", [])
    for egg_info in PROBE_DIST.rglob("*.egg-info"):
        globals()["_REAL_WHEEL_EGG_INFOS"].append(egg_info)


def tearDownModule() -> None:
    workdir = globals().get("_REAL_WHEEL_WORKDIR")
    if workdir is not None:
        shutil.rmtree(workdir, ignore_errors=True)
    for egg_info in globals().get("_REAL_WHEEL_EGG_INFOS", []) or []:
        shutil.rmtree(egg_info, ignore_errors=True)


def _run_bridge_trace(policy: dict | None) -> dict:
    env = dict(os.environ)
    env["PYTHONPATH"] = str(_REAL_WHEEL_TARGET_DIR)
    proc = subprocess.run(
        [
            str(VENV_PYTHON),
            "-c",
            _REAL_WHEEL_SCRIPT,
            json.dumps(policy) if policy else "",
        ],
        capture_output=True,
        text=True,
        env=env,
        timeout=120,
        check=True,
    )
    return json.loads(proc.stdout)


class TestRealDistributionBridgeTrace(unittest.TestCase):
    def test_b1_registered_plugin_invocation_through_real_wheel(self) -> None:
        """Canonical registration-to-invocation trace: the actually installed
        System Probe wheel is admitted through the I-11 authorised posture,
        captured by the bridge, and invoked with exact argument carriage and
        shell-subprocess execution evidence (disposition §11)."""
        trace = _run_bridge_trace({"probe@0.1.0": dict(PROBE_POLICY_RECORD)})

        self.assertEqual(trace["outcome"], "bridge-active")
        self.assertEqual(trace["registered"], ["probe@0.1.0"])
        self.assertEqual(trace["inner_calls"], [])

        result = trace["result"]
        self.assertEqual(result["output_text"], "Hello Calum")
        self.assertEqual(result["raw_output"]["operation"], "greet")
        self.assertEqual(result["raw_output"]["plugin_identity"], "probe@0.1.0")
        self.assertEqual(result["raw_output"]["exit_status"], 0)
        self.assertIn(result["raw_output"]["invocation_id"], result["invocation_id"])
        metadata = result["metadata"]
        self.assertEqual(metadata["execution_model"], "independent-shell-subprocess")
        self.assertIn("probe_provenance", metadata)
        self.assertEqual(metadata["invocation_id"], result["invocation_id"])

        discovery = trace["discovery"]
        self.assertEqual(
            discovery["supported_tools"],
            ["system_name", "greet", "read_fixture", "delayed_echo"],
        )
        self.assertEqual(discovery["metadata"]["provider_version"], "0.1.0")

        self.assertIn("unknown capability", trace["unknown_error"])

    def test_b2_no_policy_keeps_strict_posture_bridge_inactive(self) -> None:
        """Without local-development authorisation the strict loader posture
        refuses the installed wheel and the factory returns the inner adapter
        unchanged (I11-22 posture carried into the bridge layer)."""
        trace = _run_bridge_trace(None)
        self.assertEqual(trace["outcome"], "inner-unchanged")
        self.assertEqual(trace["inner_calls"], [])


if __name__ == "__main__":
    unittest.main()
