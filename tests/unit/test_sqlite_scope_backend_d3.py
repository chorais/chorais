"""WS3-D3 conformance tests: durable memory persistence and Chord-authored retrieval.

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01.

Covers:

- ``SQLiteScopeBackend`` protocol conformance through the real
  ``DefaultMemoryAdapter`` (MEM-04/07/13/14 backend level; scalar write
  normalisation; ``key_contains`` search; loud unknown-scope and empty-key
  refusals).
- Cross-execution persistence (MEM-03/MEM-12): a value written through backend
  instance A is retrieved with identity and type preserved through a NEW
  backend instance reopened on the same database path. A second stage within
  the same execution is NOT accepted as persistence evidence (commission §7.1).
- Chord-authored run-level retrieval: a real Chord composition executed via
  ``run_chord_source(memory_backend="sqlite", memory_db_path=...)`` consumes a
  persisted value through the WS3-C transformation chain into the System Probe
  ``greet`` operation (SP-D3 preparation; MEM-10/MEM-11 run level), and a
  missing memory key fails loudly before the dependent subprocess starts.

No grammar, parser, AST or EffectiveIR change is exercised here. The write
side of the run-level scenario is seeded through the authorised
``DefaultMemoryAdapter`` transport; the Chord-authored memory-write authoring
gap for tool-stage scenas is recorded as a WS3-D residual concern that closes
naturally in D5 output synthesis.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from chord.errors import ChordRuntimeError
from chorais.runtime.memory_adapter import DefaultMemoryAdapter
from chorais.runtime.runtime_classes import (
    CapabilityProfile,
    PersonaRuntimeContext,
    RuntimeClock,
)
from chorais.runtime.sqlite_scope_backend import SQLiteScopeBackend


# ---------------------------------------------------------------------------
# Shared harness (mirrors the accepted WS3-A/B/C/G1 executor harness)
# ---------------------------------------------------------------------------


def _persona_context() -> PersonaRuntimeContext:
    return PersonaRuntimeContext(
        persona_id="Persona@Test",
        correlation_id="corr-d3",
        governance_profile_id="gov-default",
        capability_profile=CapabilityProfile(
            tools=(),
            providers=("openai",),
            memory_scopes=("short_term", "long_term", "persona", "session"),
        ),
        provider_registry_ref="providers:v1",
        randomness_seed="seed-d3",
        runtime_clock=RuntimeClock(logical_time=0),
        trace_id="trace-d3",
        initial_payload={},
        governance_metadata={},
        provider_bindings={},
    )


def _adapter(db_path: str | Path) -> DefaultMemoryAdapter:
    return DefaultMemoryAdapter(backend=SQLiteScopeBackend(db_path=str(db_path)))


def _write(adapter: DefaultMemoryAdapter, scope: str, key: str, value) -> None:
    result = adapter.write(scope, {"key": key, "value": value}, context=_persona_context())
    error_codes = [e["code"] for e in result.canonical_errors]
    assert result.success, f"seed write failed: {error_codes}"


def _read(adapter: DefaultMemoryAdapter, scope: str, key: str):
    return adapter.read(scope, {"key": key}, context=_persona_context())


# ---------------------------------------------------------------------------
# Backend protocol conformance through the real adapter
# ---------------------------------------------------------------------------


class SQLiteScopeBackendConformanceTest(unittest.TestCase):
    """MEM backend-level matrix through DefaultMemoryAdapter."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory(prefix="ws3d-d3-")
        self.db_path = str(Path(self._tmp.name) / "memory.db")
        self.addCleanup(self._tmp.cleanup)
        self.context = _persona_context()

    def test_supports_canonical_scopes_only(self) -> None:
        backend = SQLiteScopeBackend(db_path=self.db_path)
        for scope in ("short_term", "long_term", "persona", "session"):
            self.assertTrue(backend.supports_scope(scope), scope)
        self.assertFalse(backend.supports_scope("notes"))
        self.assertFalse(backend.supports_scope(""))

    def test_scalar_write_read_roundtrip_types(self) -> None:
        # MEM-04 (backend level): scalar types preserved across the KV surface.
        adapter = _adapter(self.db_path)
        cases = [
            ("greeting", "Calum"),
            ("count", 42),
            ("ratio", 1.5),
            ("enabled", True),
        ]
        for key, value in cases:
            _write(adapter, "session", key, value)
            read = _read(adapter, "session", key)
            self.assertTrue(read.success, (key, [e["code"] for e in read.canonical_errors]))
            self.assertEqual(read.value, value)
            self.assertIsInstance(read.value, type(value))

    def test_mapping_value_structure_preserved(self) -> None:
        adapter = _adapter(self.db_path)
        value = {"user": {"name": "Dave"}, "items": [1, 2, 3], "flag": True}
        _write(adapter, "session", "profile", value)
        read = _read(adapter, "session", "profile")
        self.assertTrue(read.success)
        self.assertEqual(json.loads(json.dumps(read.value)), value)

    def test_missing_read_maps_to_not_found(self) -> None:
        # MEM-07 (backend level): retrieval of an absent key is an explicit
        # not_found failure, never a silent empty value.
        adapter = _adapter(self.db_path)
        read = _read(adapter, "session", "never_written")
        self.assertFalse(read.success)
        self.assertIsNone(read.value)
        self.assertEqual([e["code"] for e in read.canonical_errors], ["runtime.memory.not_found"])

    def test_backend_missing_read_raises_keyerror(self) -> None:
        # Hub read_json returns None on miss; the scope wrapper MUST convert
        # the miss to KeyError(key) so the adapter maps it to not_found.
        backend = SQLiteScopeBackend(db_path=self.db_path)
        with self.assertRaises(KeyError) as raised:
            backend.read("session", {"key": "absent"}, context=self.context)
        self.assertEqual(str(raised.exception), "'absent'")

    def test_empty_key_loud_failures(self) -> None:
        backend = SQLiteScopeBackend(db_path=self.db_path)
        with self.assertRaises(KeyError):
            backend.read("session", {"key": ""}, context=self.context)
        with self.assertRaises(KeyError):
            backend.write("session", {"key": "", "value": "x"}, context=self.context)

    def test_unknown_scope_adapter_refusal(self) -> None:
        adapter = _adapter(self.db_path)
        read = adapter.read("notes", {"key": "k"}, context=self.context)
        self.assertFalse(read.success)
        self.assertEqual([e["code"] for e in read.canonical_errors], ["runtime.memory.unknown_scope"])

    def test_key_contains_search_sorted(self) -> None:
        # Search enumerates the namespace and applies the authored substring
        # filter; results arrive canonically sorted by key.
        adapter = _adapter(self.db_path)
        for key, value in (("check_beta", "B"), ("check_alpha", "A"), ("other", "O")):
            _write(adapter, "session", key, value)
        result = adapter.search("session", {"key_contains": "check_"}, context=self.context)
        self.assertTrue(result.success)
        self.assertEqual(
            [item["key"] for item in result.results],
            ["check_alpha", "check_beta"],
        )
        # Row values are the STORED normalised form, mirroring InMemoryBackend
        # search parity (scalars persist under their {"value": v} envelope).
        self.assertEqual(
            [item["value"] for item in result.results],
            [{"value": "A"}, {"value": "B"}],
        )

    def test_scope_isolation_same_key(self) -> None:
        # MEM-14 (backend level): scopes are distinct namespaces.
        adapter = _adapter(self.db_path)
        _write(adapter, "session", "shared_key", "session-value")
        _write(adapter, "short_term", "shared_key", "short-term-value")
        self.assertEqual(_read(adapter, "session", "shared_key").value, "session-value")
        self.assertEqual(_read(adapter, "short_term", "shared_key").value, "short-term-value")

    def test_delete_roundtrip(self) -> None:
        adapter = _adapter(self.db_path)
        _write(adapter, "session", "doomed", "value")
        deleted = adapter.delete("session", "doomed", context=self.context)
        self.assertTrue(deleted.success)
        read = _read(adapter, "session", "doomed")
        self.assertEqual([e["code"] for e in read.canonical_errors], ["runtime.memory.not_found"])
        deleted_again = adapter.delete("session", "doomed", context=self.context)
        self.assertFalse(deleted_again.success)
        self.assertEqual(
            [e["code"] for e in deleted_again.canonical_errors],
            ["runtime.memory.not_found"],
        )

    def test_retrieval_without_write_leaves_no_mutation(self) -> None:
        # MEM-13 (backend level): a failed retrieval neither mutates the store
        # nor prevents subsequent authorised writes.
        adapter = _adapter(self.db_path)
        read = _read(adapter, "session", "absent")
        self.assertFalse(read.success)
        search = adapter.search("session", {"key_contains": ""}, context=self.context)
        self.assertEqual(list(search.results), [])
        _write(adapter, "session", "later", "ok")
        self.assertEqual(_read(adapter, "session", "later").value, "ok")

    def test_stored_null_reads_as_null_not_missing(self) -> None:
        # Null vs Missing parity (verified, not assumed): an explicitly stored
        # null round-trips as the stored row {"value": None} and reaches the
        # adapter as a SUCCESSFUL read returning None (Null); only an absent
        # row observes as Missing (runtime.memory.not_found). The WS3-D4
        # absence distinction survives SQLite persistence identically to
        # InMemoryBackend — no envelope hack, no divergence.
        adapter = _adapter(self.db_path)
        _write(adapter, "session", "null_value", None)
        read = _read(adapter, "session", "null_value")
        self.assertTrue(read.success)
        self.assertIsNone(read.value)
        self.assertEqual(read.canonical_errors, ())
        absent = _read(adapter, "session", "genuinely_absent")
        self.assertEqual([e["code"] for e in absent.canonical_errors], ["runtime.memory.not_found"])


# ---------------------------------------------------------------------------
# Cross-execution persistence (MEM-03 / MEM-12)
# ---------------------------------------------------------------------------


class SQLiteCrossExecutionPersistenceTest(unittest.TestCase):
    """A value produced through backend A is retrieved through a NEW backend."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory(prefix="ws3d-d3-persist-")
        self.db_path = str(Path(self._tmp.name) / "durable.db")
        self.addCleanup(self._tmp.cleanup)

    def test_value_persists_across_backend_reopen(self) -> None:
        # Write through instance A, destroy it, then reopen a NEW backend
        # instance on the same path. Identity and type must survive.
        adapter_a = _adapter(self.db_path)
        _write(adapter_a, "session", "durable_scalar", "Calum")
        _write(adapter_a, "long_term", "durable_map", {"run": 1, "ok": True})
        del adapter_a

        adapter_b = _adapter(self.db_path)
        read = _read(adapter_b, "session", "durable_scalar")
        self.assertTrue(read.success)
        self.assertEqual(read.value, "Calum")
        self.assertIsInstance(read.value, str)

        read_map = _read(adapter_b, "long_term", "durable_map")
        self.assertTrue(read_map.success)
        self.assertEqual(json.loads(json.dumps(read_map.value)), {"run": 1, "ok": True})

    def test_continuity_across_three_generations(self) -> None:
        # A -> B -> C: each generation sees the previous generation's writes
        # and its own writes survive to the next.
        adapter_a = _adapter(self.db_path)
        _write(adapter_a, "session", "gen", "one")
        del adapter_a

        adapter_b = _adapter(self.db_path)
        self.assertEqual(_read(adapter_b, "session", "gen").value, "one")
        _write(adapter_b, "session", "gen", "two")
        del adapter_b

        adapter_c = _adapter(self.db_path)
        self.assertEqual(_read(adapter_c, "session", "gen").value, "two")

    def test_database_file_created_durable(self) -> None:
        adapter = _adapter(self.db_path)
        _write(adapter, "session", "marker", "value")
        del adapter
        self.assertTrue(Path(self.db_path).exists())
        self.assertGreater(Path(self.db_path).stat().st_size, 0)


# ---------------------------------------------------------------------------
# Chord-authored run-level retrieval (SP-D3 preparation; MEM-10 / MEM-11)
# ---------------------------------------------------------------------------

REPO_ROOT = Path(__file__).resolve().parents[2]
PROBE_DIST = REPO_ROOT / "distributions" / "chorais-probe"
VENV_PYTHON = REPO_ROOT / ".venv" / "bin" / "python"

PROBE_IDENTITY = "probe@0.1.0"
POLICY_RECORD = {
    "distribution": "chorais-probe",
    "version": "0.1.0",
    "basis": "WS3-D memory persistence conformance; authorised by figurativelycthulhu",
    "environment": "test",
}
BRIDGE_ENVIRONMENT_VARIABLE = "CHORAIS_LOCAL_DEVELOPMENT_PLUGINS"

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


def _d3_source(stage_body: str) -> str:
    """Build a complete Chord source with one probe tool stage."""
    return (
        _PROFILES
        + "scena > ProbeScena@1.0.0 {\n"
        + stage_body
        + """  stage End {}

  run {
    chorus: ProbeSuite@1.0.0
  }

  metadata {
    example: "ws3d-sp-d3"
  }
}
"""
    )


# Retrieval side fully Chord-authored: the persisted value flows through the
# WS3-C chain into greet. The write side is seeded via the authorised
# DefaultMemoryAdapter transport (see module docstring residual note).
_D3_RETRIEVAL_SOURCE = _d3_source(
    """  stage Probe : tool {
    tool greet(value: "${memory.session.probe_greeting | upper}", provider_id: "probe@0.1.0")
    goto End
  }
"""
)

_D3_MISSING_SOURCE = _d3_source(
    """  stage Probe : tool {
    tool greet(value: "${memory.session.absent_key | upper}", provider_id: "probe@0.1.0")
    goto End
  }
"""
)

_CHILD_SCRIPT = r'''
import json
import sys

# Process-boundary observer installed BEFORE any Chorais import: counts every
# subprocess start at the Popen boundary, providing process-non-start
# evidence independent of the returned execution status.
import subprocess

_OBSERVED_STARTS = []
_original_popen_init = subprocess.Popen.__init__


def _observing_popen_init(self, argv, *args, **kwargs):
    _OBSERVED_STARTS.append([str(a) for a in argv])
    _original_popen_init(self, argv, *args, **kwargs)


subprocess.Popen.__init__ = _observing_popen_init

import os

config = json.loads(sys.argv[1])
policy = config["policy"]
if policy is None:
    os.environ.pop("CHORAIS_LOCAL_DEVELOPMENT_PLUGINS", None)
else:
    os.environ["CHORAIS_LOCAL_DEVELOPMENT_PLUGINS"] = json.dumps(policy)

from chord.bootstrap.run_chord import run_chord_source  # noqa: E402

try:
    result = run_chord_source(
        config["source"],
        filename="ws3d_d3.chord",
        query=config.get("query"),
        memory_backend=config.get("memory_backend"),
        memory_db_path=config.get("memory_db_path"),
    )
    last_error = None
    for e in result.canonical_errors:
        if isinstance(e, dict):
            last_error = {
                "code": e.get("code"),
                "message": e.get("message"),
                "origin": e.get("origin"),
                "severity": e.get("severity"),
                "metadata": dict(e.get("metadata") or {}),
            }
        else:
            last_error = {
                "code": e.code,
                "message": e.message,
                "origin": getattr(e, "origin", None),
                "severity": getattr(e, "severity", None),
                "metadata": dict(getattr(e, "metadata", {}) or {}),
            }
    binding_events = []
    for t in result.trace:
        kind = t.get("event_kind") if isinstance(t, dict) else t.event_kind
        if kind in ("binding_resolved", "binding_refused"):
            md = (t.get("metadata") if isinstance(t, dict) else t.metadata) or {}
            binding_events.append({"kind": kind, "metadata": dict(md)})
    payload = {
        "raised": False,
        "status": result.status,
        "final_stage": result.final_stage_id,
        "outputs": {
            k: v for k, v in result.accumulated_outputs.items() if k != "__last_error__"
        },
        "last_error": last_error,
        "binding_events": binding_events,
        "observed_subprocess_starts": _OBSERVED_STARTS,
    }
except Exception as exc:  # noqa: BLE001
    payload = {
        "raised": True,
        "exception": f"{type(exc).__name__}: {exc}",
        "observed_subprocess_starts": _OBSERVED_STARTS,
    }

print(json.dumps(payload, indent=1, default=str))
'''

_REAL_WHEEL_TARGET_DIR: Path | None = None


def setUpModule() -> None:
    global _REAL_WHEEL_TARGET_DIR
    workdir = Path(tempfile.mkdtemp(prefix="ws3d-sp-d3-"))
    target = workdir / "target"
    target.mkdir(parents=True)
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
    _REAL_WHEEL_TARGET_DIR = target
    globals()["_REAL_WHEEL_WORKDIR"] = workdir


def tearDownModule() -> None:
    workdir = globals().get("_REAL_WHEEL_WORKDIR")
    if workdir is not None:
        shutil.rmtree(workdir, ignore_errors=True)


def _run_child(config: dict) -> dict:
    env = dict(os.environ)
    env.pop(BRIDGE_ENVIRONMENT_VARIABLE, None)
    env["PYTHONPATH"] = str(_REAL_WHEEL_TARGET_DIR)
    proc = subprocess.run(
        [str(VENV_PYTHON), "-c", _CHILD_SCRIPT, json.dumps(config)],
        capture_output=True,
        text=True,
        env=env,
        timeout=180,
        check=True,
    )
    return json.loads(proc.stdout)


def _authorised_child(config: dict) -> dict:
    return _run_child({**config, "policy": {PROBE_IDENTITY: dict(POLICY_RECORD)}})


def _stage_tool_output(payload: dict, stage_id: str, tool_id: str) -> dict:
    stage_outputs = payload["outputs"].get(stage_id) or {}
    return stage_outputs.get(tool_id) or {}


def _resolved_events(payload: dict) -> list[dict]:
    return [e for e in payload["binding_events"] if e["kind"] == "binding_resolved"]


class SQLiteRunLevelRetrievalTest(unittest.TestCase):
    """Chord-authored memory retrieval through the canonical bootstrap runtime."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory(prefix="ws3d-d3-run-")
        self.addCleanup(self._tmp.cleanup)
        self.db_path = str(Path(self._tmp.name) / "run_memory.db")

    def _seed(self, key: str, value: str) -> None:
        adapter = _adapter(self.db_path)
        _write(adapter, "session", key, value)

    def test_run_level_retrieval_transformed_into_tool(self) -> None:
        # MEM-10 / MEM-11 (run level): a Chord-authored memory reference
        # resolves through the bootstrap runtime against the DURABLE store,
        # passes the WS3-C chain (upper), and the transformed value reaches
        # the probe subprocess.
        self._seed("probe_greeting", "Calum")

        payload = _authorised_child({
            "source": _D3_RETRIEVAL_SOURCE,
            "memory_backend": "sqlite",
            "memory_db_path": self.db_path,
        })
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual(payload["status"], "terminated")
        self.assertEqual(
            payload["observed_subprocess_starts"],
            [["printf", "Hello %s", "CALUM"]],
        )
        greet = _stage_tool_output(payload, "stage_Probe", "greet")
        self.assertEqual(greet.get("output_text"), "Hello CALUM")

        resolved = _resolved_events(payload)
        self.assertEqual(len(resolved), 1)
        metadata = resolved[0]["metadata"]
        self.assertEqual(metadata["root"], "memory")
        self.assertEqual(metadata["reference"], "memory.session.probe_greeting")
        self.assertEqual(metadata["authored_marker"], "${memory.session.probe_greeting | upper}")
        self.assertEqual(metadata["governance_outcome"], "allowed")
        self.assertEqual(
            metadata["transformation"],
            {"filters": [{"name": "upper", "args": []}], "input_type": "str", "output_type": "str"},
        )

    def test_run_level_missing_memory_key_fails_before_subprocess(self) -> None:
        # MEM-07 (run level): retrieval of an absent key fails loudly through
        # the chain; no dependent subprocess starts; no silent fallback value.
        payload = _authorised_child({
            "source": _D3_MISSING_SOURCE,
            "memory_backend": "sqlite",
            "memory_db_path": self.db_path,
        })
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual(payload["status"], "error")
        self.assertEqual(payload["last_error"]["code"], "binding.interpolation.absent_value")
        metadata = payload["last_error"]["metadata"]
        self.assertEqual(metadata["reference"], "memory.session.absent_key")
        self.assertEqual(metadata["filter"], "upper")
        self.assertEqual(metadata["governance_outcome"], "allowed")
        self.assertEqual(payload["observed_subprocess_starts"], [])


# ---------------------------------------------------------------------------
# Fail-closed backend selection through the public entrypoint
# ---------------------------------------------------------------------------


_PREAMBLE = """\
profile chorais@1.0 {
    posture: "chorais@1.0.0"
    compatibility: { postures ["chorais@1.0.0"] }
}

assembly Main@1.0 {}

chorus > Suite@1.0 {
  assemblies {
    main Main@1.0
  }
}
"""

_HOST_SOURCE = _PREAMBLE + "scena > Smoke@1.0.0 {\n  run {\n    chorus: Suite@1.0\n  }\n}\n"


class MemoryBackendSelectionFailClosedTest(unittest.TestCase):
    """Backend selection is explicit kwargs > environment > default InMemory."""

    def test_unknown_backend_name_fails_loudly(self) -> None:
        from chord.bootstrap.run_chord import run_chord_source

        with self.assertRaises(ChordRuntimeError) as raised:
            run_chord_source(_HOST_SOURCE, memory_backend="bogus")
        self.assertIn("Unknown memory backend 'bogus'", str(raised.exception))

    def test_sqlite_without_db_path_fails_loudly(self) -> None:
        from chord.bootstrap.run_chord import run_chord_source

        with self.assertRaises(ChordRuntimeError) as raised:
            run_chord_source(_HOST_SOURCE, memory_backend="sqlite")
        self.assertIn("requires an explicit database path", str(raised.exception))

    def test_db_path_without_backend_fails_loudly(self) -> None:
        # No implicit backend inference: a bare path is a loud failure.
        from chord.bootstrap.run_chord import run_chord_source

        with tempfile.TemporaryDirectory() as td:
            with self.assertRaises(ChordRuntimeError) as raised:
                run_chord_source(_HOST_SOURCE, memory_db_path=str(Path(td) / "m.db"))
            self.assertIn("no implicit backend inference", str(raised.exception))

    def test_db_path_with_non_sqlite_backend_fails_loudly(self) -> None:
        from chord.bootstrap.run_chord import run_chord_source

        with tempfile.TemporaryDirectory() as td:
            with self.assertRaises(ChordRuntimeError) as raised:
                run_chord_source(
                    _HOST_SOURCE,
                    memory_backend="in_memory",
                    memory_db_path=str(Path(td) / "m.db"),
                )
            self.assertIn("no implicit backend inference", str(raised.exception))

    def test_default_path_remains_in_memory(self) -> None:
        # Default execution path unchanged: no sqlite kwargs, no sqlite file.
        from chord.bootstrap.run_chord import run_chord_source

        result = run_chord_source(_HOST_SOURCE)
        self.assertIn(result.status, {"terminated", "success"})

    def test_run_chord_file_forwards_backend_kwargs(self) -> None:
        from chord.bootstrap.run_chord import run_chord_file

        with tempfile.TemporaryDirectory() as td:
            source_path = Path(td) / "host.chord"
            source_path.write_text(_HOST_SOURCE, encoding="utf-8")
            db_path = Path(td) / "forwarded.db"
            result = run_chord_file(
                str(source_path), memory_backend="sqlite", memory_db_path=str(db_path)
            )
            self.assertIn(result.status, {"terminated", "success"})
            self.assertTrue(db_path.exists())


if __name__ == "__main__":
    unittest.main()
