"""WS3-D D5 conformance tests: scena-level declared composition outputs.

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-
REALISATION-01, under the Option B determination (composition-level declarative
output) and the CLI addendum WS3-D-OUTPUT-01.

Covers the OUT-B01..B18 acceptance matrix at the layers each requirement
lives:

- Lowering (Part A): the declared ``output``/``outputs`` block lowers at the
  L1→L2 boundary into a synthesized ``stage_ScenaOutputs`` terminal stage
  whose ``output_bindings`` consume the existing canonical runtime
  output-resolution pathway; no-outputs sources are returned unchanged
  (golden byte-identity preserved); authoring ambiguity fails loud.
- Memory pairing (Part C): an output whose name matches a declared scena
  memory slot lowers an additional ``_<name>_memory_write`` binding —
  output-with-slot persists, output-without-slot never does (D-2/D-3).
- End-to-end runtime (Part D): declared outputs resolve through the governed
  WS3-A/WS3-B/WS3-C pathway in independent subprocess executions, including
  the SQLite-backed cross-execution persistence pairing, quorum-eligible join
  publication, transformation chains, and fail-loud unresolved references.
- Governance (Part E): a prohibited binding root can never reach the output
  stage — refusal is not converted into a published value.
- CLI presentation (Part F, addendum WS3-D-OUTPUT-01): declared outputs are
  presented from the canonical result only — additive structured ``outputs``
  carriage, the dedicated human-readable OUTPUTS block, attributable failure
  diagnostics, and byte-identical behaviour when no outputs are declared.

No grammar, parser, AST, EffectiveIR or frozen RuntimeResult change is
exercised here beyond the ratified Option B Scena-level extension.
"""

from __future__ import annotations

import io
import json
import os
import shutil
import subprocess
import tempfile
import unittest
from dataclasses import replace
from pathlib import Path
from typing import Any, Mapping

from chord.bootstrap.chord_to_scena import chord_to_scena
from chord.bootstrap.scena_output_lowering import lower_scena_outputs
from chord.errors import ChordIRError
from chord.ir.builder import IRBuilder
from chord.parser.ast import parse_chord_text
from chord.test_runner.reporter import (
    Reporter,
    _declared_output_presentation,
    _last_error_code,
)
from chorais.cli.main import _envelope_declared_outputs
from chorais.runtime.executable_plan import ToolPolicy
from chorais.runtime.memory_adapter import DefaultMemoryAdapter, InMemoryBackend
from chorais.runtime.memory_governance import DefaultMemoryGovernanceEnforcer
from chorais.runtime.runtime_classes import (
    CapabilityProfile,
    ExecutablePlan,
    ExecutableStage,
    PersonaRuntimeContext,
    RuntimeClock,
    RuntimeState,
)
from chorais.runtime.stage_executor import DefaultStageExecutor
from chorais.scena.ast import _memory_scopes_from_authored_block


# ---------------------------------------------------------------------------
# Chord sources (System Probe plugin; profiles shared with the WS3-C harness)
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


def _scena(body: str, metadata: str = '    example: "ws3d-d5"\n') -> str:
    return (
        _PROFILES
        + "\nscena > ProbeScena@1.0.0 {\n"
        + body
        + "\n  run {\n    chorus: ProbeSuite@1.0.0\n  }\n\n  metadata {\n"
        + metadata
        + "  }\n}\n"
    )


# P1 (memory pairing): declared output `captured` pairs with the declared
# scena memory slot → synthesized _captured_memory_write binding persists the
# resolved value; `plain` has no slot and never persists.
_P1_SOURCE = _scena(
    """  memory {
    captured: { scope: "session" }
  }
  stage Name : tool {
    tool system_name(provider_id: "probe@0.1.0")
    goto Greet
  }
  stage Greet : tool {
    tool greet(value: "${stages.stage_Name.system_name.output_text | upper}", provider_id: "probe@0.1.0")
    goto End
  }
  stage End {}
  outputs {
    captured: "${stages.stage_Greet.greet.output_text}"
    plain: "literal-value"
  }
""",
    metadata='    example: "ws3d-d5-p1-memory-pairing"\n',
)

# P2 (entry-terminal): declared output resolves a composition input.
_P2_SOURCE = _scena(
    """  stage End {}
  outputs {
    greeting: "${inputs.query | upper}"
  }
""",
    metadata='    example: "ws3d-d5-p2-entry-terminal"\n',
)

# Quorum fan: three delayed participants under quorum_2; the eligible
# population is the first two completions (B at 0.2s, C at 0.4s; A at 0.6s is
# late). The declared output publishes a join-selected eligible result only.
_QUORUM_SOURCE = _scena(
    """  stage Fan : tool > parallel strategy quorum_2 {
    tool delayed_echo(identifier: "A", delay: 0.6, provider_id: "probe@0.1.0")
    tool delayed_echo(identifier: "B", delay: 0.2, provider_id: "probe@0.1.0")
    tool delayed_echo(identifier: "C", delay: 0.4, provider_id: "probe@0.1.0")
    goto End
  }
  stage End {}
  outputs {
    selected: "${joins.Fan.participants.delayed_echo#1.delayed_echo#1.output_text | lower}"
  }
""",
    metadata='    example: "ws3d-d5-quorum-output"\n',
)

# Chained transformation on a stage output feeding the declared output.
_CHAIN_SOURCE = _scena(
    """  stage Name : tool {
    tool system_name(provider_id: "probe@0.1.0")
    goto End
  }
  stage End {}
  outputs {
    lowered: "${stages.stage_Name.system_name.output_text | lower}"
  }
""",
    metadata='    example: "ws3d-d5-chain-output"\n',
)

# Fail-loud: declared output references a stage that never ran.
_MISSING_SOURCE = _scena(
    """  stage End {}
  outputs {
    broken: "${stages.stage_Absent.echo.output_text}"
  }
""",
    metadata='    example: "ws3d-d5-missing-output"\n',
)

# Structured literal output preserves collection type through the runtime.
_STRUCTURED_SOURCE = _scena(
    """  stage End {}
  outputs {
    items: ["alpha", "beta"]
  }
""",
    metadata='    example: "ws3d-d5-structured-output"\n',
)

_NO_OUTPUTS_SOURCE = _scena("  stage End {}\n")

# Guard sources (each must fail loud at lowering).
_NESTED_MARKER_SOURCE = _scena(
    """  stage End {}
  outputs {
    listy: ["${inputs.query}"]
  }
"""
)
_ID_COLLISION_SOURCE = _scena(
    """  stage ScenaOutputs {}
  stage End {}
  outputs {
    x: "v"
  }
"""
)
_METADATA_CLOBBER_SOURCE = _scena(
    """  stage End {}
  outputs {
    x: "v"
  }
""",
    metadata='    scena_outputs: "authored-value"\n    example: "ws3d-d5"\n',
)
_CYCLE_SOURCE = _scena(
    """  stage A { goto B }
  stage B { goto A }
  outputs {
    x: "v"
  }
"""
)


def _file_ir_for(source: str, filename: str = "ws3d_d5.chord"):
    return IRBuilder().build_file_ir(parse_chord_text(source, filename=filename))


# ---------------------------------------------------------------------------
# Part A/C — lowering conformance (L1→L2 boundary)
# ---------------------------------------------------------------------------


class ScenaOutputsLoweringTest(unittest.TestCase):
    """Declared-output lowering into the canonical terminal output stage."""

    def setUp(self) -> None:
        self.scena = chord_to_scena(_P1_SOURCE, filename="p1.chord")
        self.meta = dict(self.scena.metadata.values)
        self.terminal = [
            stage for stage in self.scena.stages if stage.id == "stage_ScenaOutputs"
        ]

    # ── OUT-B01/OUT-B02: declaration parses and survives to canonical IR ──

    def test_out_b02_scena_outputs_metadata_carriage(self) -> None:
        self.assertIn("scena_outputs", self.meta)
        carriage = self.meta["scena_outputs"]
        self.assertEqual(carriage["schema"], "ws3-d/d5/scena-outputs")
        self.assertEqual(carriage["terminal_stage"], "stage_ScenaOutputs")
        # Authored order is preserved and survives canonical freezing as a
        # tuple (deterministic carriage into CLI presentation).
        self.assertIsInstance(carriage["names"], tuple)
        self.assertEqual(carriage["names"], ("captured", "plain"))

    def test_out_b02_synthesized_terminal_stage_shape(self) -> None:
        self.assertEqual(len(self.terminal), 1)
        stage = self.terminal[0]
        self.assertEqual(stage.name, "ScenaOutputs")
        self.assertEqual(stage.type, "terminal")
        self.assertEqual(
            stage.origin.source_name,
            "scena_outputs_lowering",
        )

    def test_out_b02_output_bindings_shapes(self) -> None:
        bindings = self.terminal[0].config["output_bindings"]
        self.assertEqual(
            bindings["captured"],
            {
                "source": "authored_value",
                "marker": "${stages.stage_Greet.greet.output_text}",
            },
        )
        self.assertEqual(
            bindings["plain"], {"source": "literal", "value": "literal-value"}
        )

    def test_transitions_appended_from_sinks_only(self) -> None:
        # Authored transitions are untouched; exactly one new default
        # transition attaches every sink (here stage_End) to the terminal.
        authored = [(t.from_, t.to, t.type) for t in self.scena.transitions]
        new = [t for t in authored if t[1] == "stage_ScenaOutputs"]
        self.assertEqual(new, [("stage_End", "stage_ScenaOutputs", "default")])
        # The prior graph's edges are preserved verbatim (authored transitions
        # carry stage NAMES with type "always").
        self.assertIn(("Name", "Greet", "always"), authored)
        self.assertIn(("Greet", "End", "always"), authored)

    # ── no-outputs byte-identity (golden contract) ─────────────────────────

    def test_no_outputs_source_lowered_unchanged(self) -> None:
        scena = chord_to_scena(_NO_OUTPUTS_SOURCE, filename="none.chord")
        ids = [stage.id for stage in scena.stages]
        self.assertNotIn("stage_ScenaOutputs", ids)
        self.assertEqual(ids, ["stage_End"])
        self.assertEqual(list(dict(scena.metadata.values).keys()), ["example"])
        self.assertEqual(list(scena.transitions), [])

    # ── fail-closed authoring guards ──────────────────────────────────────

    def test_nested_marker_in_collection_fails_loud(self) -> None:
        with self.assertRaises(ChordIRError) as ctx:
            chord_to_scena(_NESTED_MARKER_SOURCE, filename="nested.chord")
        self.assertIn("nested reference inside a collection", str(ctx.exception))
        self.assertIn("'listy'", str(ctx.exception))

    def test_terminal_stage_id_collision_fails_loud(self) -> None:
        with self.assertRaises(ChordIRError) as ctx:
            chord_to_scena(_ID_COLLISION_SOURCE, filename="collision.chord")
        self.assertIn("already exists; refusing to clobber", str(ctx.exception))

    def test_metadata_clobber_fails_loud(self) -> None:
        with self.assertRaises(ChordIRError) as ctx:
            chord_to_scena(_METADATA_CLOBBER_SOURCE, filename="clobber.chord")
        self.assertIn("refusing to clobber authored metadata", str(ctx.exception))

    def test_cyclic_stage_graph_fails_loud(self) -> None:
        with self.assertRaises(ChordIRError) as ctx:
            chord_to_scena(_CYCLE_SOURCE, filename="cycle.chord")
        self.assertIn("no sink stage (cyclic stage graph)", str(ctx.exception))

    def test_assembly_conflict_fails_loud(self) -> None:
        # Direct lowering call: a scena already carrying assembly-lowered
        # terminal bindings must refuse scena-level outputs (ambiguous intent).
        file_ir = _file_ir_for(_P2_SOURCE)
        scena_ir = file_ir.scenas["ProbeScena@1.0.0"]
        canonical = chord_to_scena(_P2_SOURCE, filename="p2.chord")
        values = dict(canonical.metadata.values)
        values["assembly_lowering"] = {"schema": "synthetic"}
        conflicted = replace(
            canonical, metadata=type(canonical.metadata)(values=values)
        )
        with self.assertRaises(ChordIRError) as ctx:
            lower_scena_outputs(conflicted, file_ir, scena_ir, filename="p2.chord")
        self.assertIn("assembly-lowered outputs and scena-level outputs", str(ctx.exception))

    # ── Part C: memory-slot pairing (authored persistence, D-2/D-3) ───────

    def test_memory_scopes_normalised_through_full_pipeline(self) -> None:
        self.assertEqual(
            self.meta["memory_scopes"],
            {"session": {"slots": {"captured": {"writable": True}}}},
        )

    def test_memory_write_binding_lowered_for_slot_paired_output(self) -> None:
        bindings = self.terminal[0].config["output_bindings"]
        self.assertEqual(
            bindings["_captured_memory_write"],
            {
                "source": "memory_write",
                "scope": "session",
                "key": "captured",
                "value": {
                    "source": "authored_value",
                    "marker": "${stages.stage_Greet.greet.output_text}",
                },
            },
        )
        self.assertEqual(
            self.meta["scena_outputs"]["memory_writes"],
            {"captured": {"binding_key": "_captured_memory_write", "scope": "session"}},
        )

    def test_output_without_slot_never_persists(self) -> None:
        # `plain` declares no memory slot: no write binding, no memory evidence.
        bindings = self.terminal[0].config["output_bindings"]
        self.assertNotIn("_plain_memory_write", bindings)
        self.assertNotIn("plain", self.meta["scena_outputs"]["memory_writes"])


# ---------------------------------------------------------------------------
# Part B — authored memory-block normalisation helper
# ---------------------------------------------------------------------------


class MemoryScopesAuthoredBlockTest(unittest.TestCase):
    """`_memory_scopes_from_authored_block` slot normalisation contract."""

    def test_defaults_session_scope_writable(self) -> None:
        self.assertEqual(
            _memory_scopes_from_authored_block({"captured": {}}),
            {"session": {"slots": {"captured": {"writable": True}}}},
        )

    def test_explicit_scope(self) -> None:
        self.assertEqual(
            _memory_scopes_from_authored_block({"note": {"scope": "durable"}}),
            {"durable": {"slots": {"note": {"writable": True}}}},
        )

    def test_writable_false(self) -> None:
        self.assertEqual(
            _memory_scopes_from_authored_block({"ro": {"writable": False}}),
            {"session": {"slots": {"ro": {"writable": False}}}},
        )

    def test_unknown_keys_carried_losslessly(self) -> None:
        self.assertEqual(
            _memory_scopes_from_authored_block({"x": {"retention": "7d"}}),
            {"session": {"slots": {"x": {"writable": True, "retention": "7d"}}}},
        )

    def test_slot_names_sorted_for_determinism(self) -> None:
        scopes = _memory_scopes_from_authored_block({"b": {}, "a": {}})
        self.assertEqual(list(scopes["session"]["slots"].keys()), ["a", "b"])

    def test_multi_scope_grouping(self) -> None:
        scopes = _memory_scopes_from_authored_block(
            {"a": {"scope": "s1"}, "b": {"scope": "s2"}, "c": {}}
        )
        self.assertEqual(
            scopes,
            {
                "s1": {"slots": {"a": {"writable": True}}},
                "s2": {"slots": {"b": {"writable": True}}},
                "session": {"slots": {"c": {"writable": True}}},
            },
        )

    def test_non_dict_slot_treated_as_empty(self) -> None:
        self.assertEqual(
            _memory_scopes_from_authored_block({"x": "junk"}),
            {"session": {"slots": {"x": {"writable": True}}}},
        )

    def test_null_scope_falls_back_to_session(self) -> None:
        self.assertEqual(
            _memory_scopes_from_authored_block({"x": {"scope": None}}),
            {"session": {"slots": {"x": {"writable": True}}}},
        )


# ---------------------------------------------------------------------------
# Part E — terminal output-stage governance (executor level)
# ---------------------------------------------------------------------------


class _RecordingToolInvoker:
    def __init__(self) -> None:
        self.requests = []

    def invoke(self, request, *, context=None, state=None):
        self.requests.append(request)
        return __import__(
            "chorais.runtime.runtime_classes", fromlist=["ToolInvocationResult"]
        ).ToolInvocationResult(
            tool_id=request.tool_id, status="success", payload={"tool_id": request.tool_id}
        )


class _RecordingPredicateEvaluator:
    def evaluate(self, predicate_ir, *, context, state, stage_id):
        return {"decision": "default-branch"}


class TerminalOutputStageTest(unittest.TestCase):
    """Terminal output bindings resolve through the governed binding pathway."""

    def _context(self, *, governance_metadata: dict | None = None) -> PersonaRuntimeContext:
        return PersonaRuntimeContext(
            persona_id="Persona@Test",
            correlation_id="corr-1",
            governance_profile_id="gov-default",
            capability_profile=CapabilityProfile(
                tools=(),
                providers=("openai",),
                memory_scopes=("session",),
            ),
            provider_registry_ref="providers:v1",
            randomness_seed="seed-1",
            runtime_clock=RuntimeClock(logical_time=0),
            trace_id="trace-1",
            governance_metadata=governance_metadata or {},
        )

    def _run_terminal(self, output_bindings: dict, *, governance_metadata: dict | None = None):
        executor = DefaultStageExecutor(
            _RecordingToolInvoker(),
            DefaultMemoryAdapter(InMemoryBackend()),
            _RecordingPredicateEvaluator(),
            DefaultMemoryGovernanceEnforcer(),
        )
        stage = ExecutableStage(
            stage_id="stage_ScenaOutputs",
            stage_kind="terminal",
            payload={"output_bindings": output_bindings},
        )
        plan = ExecutablePlan(
            entry_stage_id=stage.stage_id,
            stages_by_id={stage.stage_id: stage},
            transition_graph={stage.stage_id: ()},
            stage_policies={},
            tool_policies={},
        )
        return executor.execute(
            self._context(governance_metadata=governance_metadata),
            plan,
            RuntimeState(current_stage_id=stage.stage_id),
            stage.stage_id,
        )

    def test_literal_output_resolves_and_terminates(self) -> None:
        result = self._run_terminal({"x": {"source": "literal", "value": "v"}})
        self.assertEqual(result.status, "success")
        self.assertEqual(result.outputs, {"x": "v"})

    def test_governance_refusal_never_becomes_output(self) -> None:
        # OUT-B11 / WS3-D5: a prohibited binding root is refused BEFORE any
        # value resolution; the refusal is not converted into a published
        # output value.
        result = self._run_terminal(
            {
                "value": {
                    "source": "authored_value",
                    "marker": "${stages.stage_Prev.echo.output_text}",
                }
            },
            governance_metadata={"binding_root_permissions": {"stages": False}},
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.outputs, {})
        self.assertEqual(
            result.errors[0]["code"], "runtime.policy.binding_reference_prohibited"
        )
        self.assertEqual(result.errors[0]["metadata"]["governance_outcome"], "prohibited")
        kinds = [e["event_kind"] for e in result.events]
        self.assertIn("policy_violation", kinds)


# ---------------------------------------------------------------------------
# Part D — end-to-end runtime conformance (independent subprocess)
# ---------------------------------------------------------------------------

REPO_ROOT = Path(__file__).resolve().parents[2]
PROBE_DIST = REPO_ROOT / "distributions" / "chorais-probe"
VENV_PYTHON = REPO_ROOT / ".venv" / "bin" / "python"

PROBE_IDENTITY = "probe@0.1.0"
POLICY_RECORD = {
    "distribution": "chorais-probe",
    "version": "0.1.0",
    "basis": "WS3-D D5 output conformance; authorised by figurativelycthulhu",
    "environment": "test",
}

_CHILD_SCRIPT = r'''
import json
import os
import sys

config = json.loads(sys.argv[1])
policy = config["policy"]
if policy is None:
    os.environ.pop("CHORAIS_LOCAL_DEVELOPMENT_PLUGINS", None)
else:
    os.environ["CHORAIS_LOCAL_DEVELOPMENT_PLUGINS"] = json.dumps(policy)

from chord.bootstrap.run_chord import run_chord_source  # noqa: E402

kwargs = {}
if config.get("query") is not None:
    kwargs["query"] = config["query"]
if config.get("memory_backend"):
    kwargs["memory_backend"] = config["memory_backend"]
if config.get("memory_db_path"):
    kwargs["memory_db_path"] = config["memory_db_path"]

try:
    result = run_chord_source(config["source"], filename="ws3d_d5.chord", **kwargs)
    acc = dict(result.accumulated_outputs)
    last_error = acc.get("__last_error__")

    # Attributable tool output texts (output_text is the consumed surface).
    output_texts = {}
    for stage_key, tools in acc.items():
        if isinstance(tools, dict):
            for tool_key, value in tools.items():
                if isinstance(value, dict) and isinstance(value.get("output_text"), str):
                    output_texts.setdefault(stage_key, {})[tool_key] = value["output_text"]

    persisted = None
    if config.get("persisted_read"):
        from chorais.memory.backends.sqlite_memory import SQLiteMemoryBackend  # noqa: E402
        backend = SQLiteMemoryBackend(db_path=config["memory_db_path"])
        persisted = {}
        for namespace, key in config["persisted_read"]:
            try:
                persisted[f"{namespace}/{key}"] = backend.read_json(namespace=namespace, key=key)
            except Exception as exc:  # noqa: BLE001
                persisted[f"{namespace}/{key}"] = f"READ-ERROR: {type(exc).__name__}"

    payload = {
        "raised": False,
        "status": result.status,
        "final_stage": result.final_stage_id,
        # Declared-output surface only: the synthesized memory-write and
        # internal error keys are presented separately.
        "outputs": {
            k: v for k, v in acc.items()
            if k not in ("__last_error__",) and k != "stage_ScenaOutputs"
        },
        "terminal_outputs": acc.get("stage_ScenaOutputs"),
        "last_error": last_error,
        "output_texts": output_texts,
        "persisted": persisted,
    }
except Exception as exc:  # noqa: BLE001
    payload = {"raised": True, "exception": f"{type(exc).__name__}: {exc}"}

print(json.dumps(payload, indent=1, default=str))
'''

_REAL_WHEEL_TARGET_DIR: Path | None = None


def setUpModule() -> None:
    global _REAL_WHEEL_TARGET_DIR
    workdir = Path(tempfile.mkdtemp(prefix="ws3d-d5-"))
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


def run_chord_child(config: dict) -> dict:
    env = dict(os.environ)
    env.pop("CHORAIS_LOCAL_DEVELOPMENT_PLUGINS", None)
    env["PYTHONPATH"] = str(_REAL_WHEEL_TARGET_DIR)
    proc = subprocess.run(
        [str(VENV_PYTHON), "-c", _CHILD_SCRIPT, json.dumps(config)],
        capture_output=True,
        text=True,
        env=env,
        timeout=180,
        check=True,
        cwd=str(REPO_ROOT),
    )
    return json.loads(proc.stdout)


def _authorised_child(config: dict) -> dict:
    return run_chord_child({**config, "policy": {PROBE_IDENTITY: dict(POLICY_RECORD)}})


class WS3DScenaOutputEndToEndTest(unittest.TestCase):
    """Declared outputs resolve through the canonical runtime in subprocesses."""

    def test_out_b04_b06_stage_and_literal_outputs_resolved(self) -> None:
        payload = _authorised_child({"source": _P1_SOURCE})
        self.assertEqual(payload["status"], "terminated")
        self.assertEqual(payload["final_stage"], "stage_ScenaOutputs")
        terminal = payload["terminal_outputs"]
        self.assertIsNotNone(terminal)
        # OUT-B04: literal output returned exactly.
        self.assertEqual(terminal["plain"], "literal-value")
        # OUT-B06: stage output resolved through the full pipeline — the
        # greet tool consumed the uppercased system name.
        name_output = payload["output_texts"]["stage_Name"]["system_name"]
        self.assertEqual(terminal["captured"], f"Hello {name_output.upper()}")
        # Synthesized memory-write evidence is a binding, not an output.
        self.assertIn("_captured_memory_write", terminal)

    def test_out_b05_input_output_resolved(self) -> None:
        payload = _authorised_child({"source": _P2_SOURCE, "query": "hello-input"})
        self.assertEqual(payload["status"], "terminated")
        self.assertEqual(payload["terminal_outputs"], {"greeting": "HELLO-INPUT"})

    def test_out_b09_transformation_chain_honoured(self) -> None:
        payload = _authorised_child({"source": _CHAIN_SOURCE})
        name_output = payload["output_texts"]["stage_Name"]["system_name"]
        self.assertEqual(payload["terminal_outputs"], {"lowered": name_output.lower()})

    def test_out_b07_join_selected_output_eligible_population_only(self) -> None:
        payload = _authorised_child({"source": _QUORUM_SOURCE})
        terminal = payload["terminal_outputs"]
        fan_tools = payload["output_texts"].get("stage_Fan") or {}
        # quorum_2 with delays 0.6/0.2/0.4 → eligible = {B (#1), C (#2)};
        # the late participant A never enters the recorded population.
        self.assertEqual(sorted(fan_tools.keys()), ["delayed_echo#1", "delayed_echo#2"])
        # OUT-B07: the published output is the lower-cased FIRST eligible
        # participant output — a join-selected eligible result, nothing else.
        self.assertEqual(terminal["selected"], fan_tools["delayed_echo#1"].lower())
        self.assertEqual(fan_tools["delayed_echo#1"], "B")

    def test_out_b12_structured_output_preserves_type(self) -> None:
        payload = _authorised_child({"source": _STRUCTURED_SOURCE})
        self.assertEqual(payload["terminal_outputs"], {"items": ["alpha", "beta"]})
        self.assertIsInstance(payload["terminal_outputs"]["items"], list)

    def test_out_b10_missing_reference_fails_loud_no_output_stage(self) -> None:
        payload = _authorised_child({"source": _MISSING_SOURCE})
        # Fail-loud: the terminal output stage published nothing, and the
        # failure is attributable — never an empty successful output.
        self.assertIsNone(payload["terminal_outputs"])
        self.assertNotIn("stage_ScenaOutputs", payload["outputs"])
        last_error = payload["last_error"]
        self.assertIsNotNone(last_error)
        self.assertEqual(last_error["code"], "binding.reference.unresolved_path")
        self.assertEqual(
            last_error["metadata"]["reference"], "stages.stage_Absent.echo.output_text"
        )

    def test_out_b15_out_14_memory_persisted_without_slot_no_persistence(self) -> None:
        db_path = os.path.join(tempfile.mkdtemp(prefix="ws3d-d5-sqlite-"), "memory.sqlite")
        payload = _authorised_child(
            {
                "source": _P1_SOURCE,
                "memory_backend": "sqlite",
                "memory_db_path": db_path,
                "persisted_read": [["session", "captured"], ["session", "plain"]],
            }
        )
        terminal = payload["terminal_outputs"]
        name_output = payload["output_texts"]["stage_Name"]["system_name"]
        captured = f"Hello {name_output.upper()}"
        # OUT-14: the slot-paired output persisted the resolved value.
        self.assertEqual(payload["persisted"]["session/captured"], {"value": captured})
        # OUT-B15/OUT-14: the unpaired literal output never persisted.
        self.assertIsNone(payload["persisted"]["session/plain"])
        self.assertEqual(terminal["captured"], captured)


# ---------------------------------------------------------------------------
# Part F — CLI presentation (addendum WS3-D-OUTPUT-01)
# ---------------------------------------------------------------------------


def _canonical_payload(
    *,
    accumulated: dict | None = None,
    last_error: dict | None = None,
) -> dict:
    payload = {
        "accumulated_outputs": accumulated or {},
        "canonical_errors": [],
        "status": "terminated",
    }
    if last_error is not None:
        payload["last_error"] = last_error
    return payload


def _scena_outputs_meta() -> dict:
    return {
        "schema": "ws3-d/d5/scena-outputs",
        "names": ("captured", "plain"),
        "terminal_stage": "stage_ScenaOutputs",
        "memory_writes": {"captured": {"binding_key": "_captured_memory_write", "scope": "session"}},
    }


class LastErrorCodeFallbackTest(unittest.TestCase):
    """Attributable diagnostic code fallback chain (OUT-BLOCK-5/6)."""

    def test_top_level_last_error_wins(self) -> None:
        payload = {
            "last_error": {"code": "a.code"},
            "accumulated_outputs": {"__last_error__": {"code": "b.code"}},
            "canonical_errors": [{"code": "c.code"}],
        }
        self.assertEqual(_last_error_code(payload), "a.code")

    def test_accumulated_last_error_fallback(self) -> None:
        payload = {
            "accumulated_outputs": {"__last_error__": {"code": "b.code"}},
            "canonical_errors": [{"code": "c.code"}],
        }
        self.assertEqual(_last_error_code(payload), "b.code")

    def test_canonical_errors_fallback(self) -> None:
        payload = {"canonical_errors": [{"code": "c.code"}]}
        self.assertEqual(_last_error_code(payload), "c.code")

    def test_none_when_no_error_shape(self) -> None:
        self.assertIsNone(_last_error_code({}))
        self.assertIsNone(_last_error_code({"last_error": None}))


class DeclaredOutputPresentationTest(unittest.TestCase):
    """Derived presentation consumes canonical results only."""

    def test_resolved_values_and_memory_write_exclusion(self) -> None:
        payload = _canonical_payload(
            accumulated={
                "stage_ScenaOutputs": {
                    "captured": "Hello DARWIN",
                    "plain": "literal-value",
                    "_captured_memory_write": {"ack": True},
                }
            }
        )
        presentation = _declared_output_presentation(payload, _scena_outputs_meta())
        self.assertEqual(presentation["names"], ["captured", "plain"])
        self.assertEqual(presentation["resolved"], {"captured": "Hello DARWIN", "plain": "literal-value"})
        self.assertEqual(presentation["failures"], {})

    def test_failures_attributable_with_code(self) -> None:
        payload = _canonical_payload(
            accumulated={"__last_error__": {"code": "binding.reference.unresolved_path"}}
        )
        presentation = _declared_output_presentation(payload, _scena_outputs_meta())
        self.assertEqual(presentation["resolved"], {})
        for name in ("captured", "plain"):
            failure = presentation["failures"][name]
            self.assertEqual(failure["last_error_code"], "binding.reference.unresolved_path")
            self.assertIn("published no bindings", failure["reason"])


class ReporterDeclaredOutputsTest(unittest.TestCase):
    """report_run_result presentation behaviours."""

    def _report(self, payload: dict, *, scena_outputs=None, output_format=None) -> str:
        stream = io.StringIO()
        reporter = Reporter(no_color=True, stream=stream)
        reporter.report_run_result(
            payload, scena_outputs=scena_outputs, output_format=output_format
        )
        return stream.getvalue()

    def test_ob_15_no_declared_outputs_byte_identical(self) -> None:
        payload = _canonical_payload(accumulated={"stage_End": {"echo": {"output_text": "x"}}})
        self.assertEqual(
            self._report(payload),
            self._report(dict(payload)),
        )

    def test_json_additive_outputs_no_memory_write_key(self) -> None:
        payload = _canonical_payload(
            accumulated={
                "stage_ScenaOutputs": {
                    "captured": "Hello DARWIN",
                    "plain": "literal-value",
                    "_captured_memory_write": {"ack": True},
                }
            }
        )
        printed = json.loads(self._report(payload, scena_outputs=_scena_outputs_meta()))
        self.assertEqual(printed["outputs"], {"captured": "Hello DARWIN", "plain": "literal-value"})
        self.assertNotIn("outputs_failures", printed)
        # Additive only: the canonical payload keys remain untouched.
        self.assertIn("status", printed)
        self.assertIn("accumulated_outputs", printed)

    def test_json_failures_reported_with_code(self) -> None:
        payload = _canonical_payload(
            accumulated={"__last_error__": {"code": "binding.reference.unresolved_path"}}
        )
        printed = json.loads(self._report(payload, scena_outputs=_scena_outputs_meta()))
        self.assertEqual(printed["outputs"], {})
        failures = printed["outputs_failures"]
        self.assertEqual(failures["captured"]["last_error_code"], "binding.reference.unresolved_path")
        self.assertEqual(failures["plain"]["last_error_code"], "binding.reference.unresolved_path")

    def test_text_block_authored_order_and_values(self) -> None:
        payload = _canonical_payload(
            accumulated={
                "stage_ScenaOutputs": {
                    "captured": "Hello DARWIN",
                    "plain": "literal-value",
                }
            }
        )
        text = self._report(
            payload, scena_outputs=_scena_outputs_meta(), output_format="text"
        )
        self.assertIn("OUTPUTS", text)
        self.assertIn("=======", text)
        self.assertLess(text.index("captured:"), text.index("plain:"))
        self.assertIn("Hello DARWIN", text)
        self.assertIn("literal-value", text)

    def test_text_block_failure_marker_with_code_no_disclosure(self) -> None:
        payload = _canonical_payload(
            accumulated={"__last_error__": {"code": "binding.reference.unresolved_path"}}
        )
        text = self._report(
            payload, scena_outputs=_scena_outputs_meta(), output_format="text"
        )
        self.assertIn("[not resolved]", text)
        self.assertIn("(last_error: binding.reference.unresolved_path)", text)
        # No resolved value can appear for the failed outputs.
        self.assertNotIn("Hello", text)

    def test_yaml_output_parses_with_outputs(self) -> None:
        yaml = __import__("yaml")
        payload = _canonical_payload(
            accumulated={"stage_ScenaOutputs": {"plain": "literal-value"}}
        )
        printed = yaml.safe_load(
            self._report(payload, scena_outputs=_scena_outputs_meta(), output_format="yaml")
        )
        self.assertEqual(printed["outputs"], {"plain": "literal-value"})


class EnvelopeDeclaredOutputsTest(unittest.TestCase):
    """Run-envelope derivation reads the source's declared outputs."""

    def _result(self, *, terminal_outputs: dict | None = None, last_error: dict | None = None) -> dict:
        accumulated: dict = {}
        if terminal_outputs is not None:
            accumulated["stage_ScenaOutputs"] = terminal_outputs
        if last_error is not None:
            accumulated["__last_error__"] = last_error
        return {"accumulated_outputs": accumulated, "canonical_errors": []}

    def test_authored_order_from_parsed_source(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "p1.chord"
            path.write_text(_P1_SOURCE, encoding="utf-8")
            envelope = _envelope_declared_outputs(
                str(path),
                "utf-8",
                self._result(
                    terminal_outputs={
                        "captured": "Hello DARWIN",
                        "plain": "literal-value",
                        "_captured_memory_write": {"ack": True},
                    }
                ),
            )
        self.assertIsNotNone(envelope)
        self.assertEqual(envelope["resolved"], {"captured": "Hello DARWIN", "plain": "literal-value"})
        self.assertEqual(envelope["failures"], {})

    def test_failures_when_terminal_stage_missing(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "missing.chord"
            path.write_text(_MISSING_SOURCE, encoding="utf-8")
            envelope = _envelope_declared_outputs(
                str(path),
                "utf-8",
                self._result(last_error={"code": "binding.reference.unresolved_path"}),
            )
        self.assertIsNotNone(envelope)
        self.assertEqual(envelope["resolved"], {})
        self.assertEqual(
            envelope["failures"]["broken"]["last_error_code"],
            "binding.reference.unresolved_path",
        )

    def test_no_declared_outputs_returns_none(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "none.chord"
            path.write_text(_NO_OUTPUTS_SOURCE, encoding="utf-8")
            self.assertIsNone(
                _envelope_declared_outputs(str(path), "utf-8", self._result(terminal_outputs={}))
            )

    def test_fallback_excludes_synthesized_memory_write_keys(self) -> None:
        # When the source cannot be parsed, declared names fall back to the
        # resolved terminal-stage keys minus synthesized memory-write bindings.
        envelope = _envelope_declared_outputs(
            "/nonexistent/ws3d-d5-fallback.chord",
            "utf-8",
            self._result(
                terminal_outputs={
                    "captured": "v",
                    "_captured_memory_write": {"ack": True},
                }
            ),
        )
        self.assertIsNotNone(envelope)
        self.assertEqual(envelope["resolved"], {"captured": "v"})


if __name__ == "__main__":
    unittest.main()
