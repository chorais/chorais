"""WS-4 probe conformance tests: scheduling, join semantics and coordination
realised through the canonical Chord-to-Chorais runtime (P4-01..P4-12,
STG-01..STG-07).

Authority basis:
    AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01
    AUTHORITY-CHORAIS-MVP-ER-01-WS4-STRATEGY-SEMANTICS-DETERMINATION-01

Every child-process test executes an actual Chord composition through the
canonical ``run_chord_source`` pathway in an isolated child process with the
real ``chorais-probe`` wheel installed (I-11 authorised local-development
posture). ``delayed_echo`` is the WS-4 conformance instrument (commission §4);
no new probe operations are used (WS4-SP-3). A timestamped subprocess observer
is installed at the child's process start — before any Chorais import — so
fan-out overlap, sequential ordering and refusal non-start evidence are all
measured at the Popen boundary.

Chain and gate mapping:

    STG-01..STG-04 (parse -> AST -> EffectiveIR -> materialisation) are
    exercised in-process by ``TestStg01to04StrategyCarriage``.

    STG-05 (runtime consumption), STG-06 (replay evidence) and STG-07
    (user-visible evidence) are exercised by the child tests: join evidence
    emitted at the executor/loop loci is the STG-05/STG-06 surface, and the
    accumulated stage outputs are the STG-07 surface.

    P4-01 sequential, P4-02 parallel fan-out, P4-03 ALL, P4-04 ANY, P4-05
    NAMED, P4-06 QUORUM, P4-07 timeout, P4-08 participant failure, P4-09
    impossible quorum, P4-10 replay, P4-11 governance refusal during parallel
    execution and P4-12 repeated-execution stability map one-to-one onto test
    classes below (gates WS4-A..WS4-G).

Known authoring limitations discovered by these tests and recorded for the
D11/D12 matrices (not corrected here — language changes are outside WS-4
authority, WS4-PC-1):

    - ``> parallel strategy all`` does not parse (``all`` is a keyword token);
      the default (absent strategy) carries all-join semantics.
    - Level-I ``strategy named`` is materialised but refused loudly at runtime
      (``runtime.join.named_required_set_unresolvable``).
    - Level-S ``> wait <name>`` over zero deferred participants silently
      no-ops (recorded, not enshrined as a passing test).
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
PROBE_DIST = REPO_ROOT / "distributions" / "chorais-probe"
VENV_PYTHON = REPO_ROOT / ".venv" / "bin" / "python"

PROBE_IDENTITY = "probe@0.1.0"
POLICY_RECORD = {
    "distribution": "chorais-probe",
    "version": "0.1.0",
    "basis": "WS-4 probe conformance; authorised by figurativelycthulhu",
    "environment": "test",
}
BRIDGE_ENVIRONMENT_VARIABLE = "CHORAIS_LOCAL_DEVELOPMENT_PLUGINS"

# ---------------------------------------------------------------------------
# Chord fixtures (shared by in-process STG tests and child-process tests)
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

_SCENA_CLOSE = """
  run {
    chorus: ProbeSuite@1.0.0
  }

  metadata {
    example: "ws4-probe"
%(governance)s  }
}
"""


def composition(stages: str, *, governance: str = "") -> str:
    """Build a complete Chord source around a scena stage body."""
    return _PROFILES + f"scena > WS4Probe@1.0.0 {{\n{stages}" + (
        _SCENA_CLOSE % {"governance": governance}
    )


def decho(ident: str, delay: float) -> str:
    """Author one delayed_echo tool row bound to the probe provider."""
    return (
        f'tool delayed_echo(identifier: "{ident}", delay: {delay}, '
        f'provider_id: "{PROBE_IDENTITY}")'
    )


def _governance_deny_delayed_echo() -> str:
    return (
        "    governance {\n"
        '      governanceId: "ws4-probe-refusal"\n'
        '      governance_schema_version: "chorais-governance:1.0.0"\n'
        '      namespace: "chord.bootstrap"\n'
        '      policySet: "ws4-probe-refusal"\n'
        '      tool_denylist: ["delayed_echo"]\n'
        "    }\n"
    )


# Reusable stage-body builders ------------------------------------------------

def _seq_tool_stage(name: str, nxt: str, ident: str, delay: float) -> str:
    """Plain sequential tool stage (P4-01 baseline; no parallel qualifier)."""
    return (
        f"  stage {name} : tool {{\n    {decho(ident, delay)}\n    goto {nxt}\n  }}\n\n"
    )


def _marker_stage(name: str, nxt: str) -> str:
    """Level-S parallel marker stage (goto-only body)."""
    return f"  stage {name} > parallel {{\n    goto {nxt}\n  }}\n\n"


def _parallel_block(
    name: str,
    nxt: str,
    rows: list[tuple[str, float]],
    *,
    qualifier: str = "> parallel",
) -> str:
    """Level-I parallel block with one tool row per entry."""
    body = "\n".join(f"    {decho(i, d)}" for i, d in rows)
    return (
        f"  stage {name} : tool {qualifier} {{\n{body}\n    goto {nxt}\n  }}\n\n"
    )


# ---------------------------------------------------------------------------
# Child runner: canonical run_chord_source with timestamped process observer
# ---------------------------------------------------------------------------

_CHILD_SCRIPT = r'''
import json
import sys

# Timestamped process-boundary observer installed BEFORE any Chorais import:
# records every subprocess start (argv + monotonic offset) at the Popen
# boundary, providing fan-out overlap, sequential-ordering and refusal
# non-start evidence independent of the returned execution status.
import subprocess

_OBSERVED_STARTS = []
_original_popen_init = subprocess.Popen.__init__


def _observing_popen_init(self, argv, *args, **kwargs):
    _OBSERVED_STARTS.append({
        "ts": _time.monotonic(),
        "argv": [str(a) for a in argv],
    })
    _original_popen_init(self, argv, *args, **kwargs)


import time as _time
subprocess.Popen.__init__ = _observing_popen_init

import os

_T0 = _time.monotonic()

config = json.loads(sys.argv[1])
policy = config["policy"]
if policy is None:
    os.environ.pop("CHORAIS_LOCAL_DEVELOPMENT_PLUGINS", None)
else:
    os.environ["CHORAIS_LOCAL_DEVELOPMENT_PLUGINS"] = json.dumps(policy)

from chord.bootstrap.run_chord import run_chord_source  # noqa: E402


def _err_d(e):
    if isinstance(e, dict):
        return {"code": e.get("code"), "message": e.get("message"),
                "metadata": dict(e.get("metadata") or {})}
    return {"code": e.code, "message": e.message,
            "metadata": dict(getattr(e, "metadata", {}) or {})}


try:
    result = run_chord_source(config["source"], filename="ws4_probe.chord")
    last_error = None
    for e in result.canonical_errors:
        last_error = _err_d(e)
    join_evidence = []
    for t in result.trace:
        kind = t.get("event_kind") if isinstance(t, dict) else t.event_kind
        md = (t.get("metadata") if isinstance(t, dict) else t.metadata) or {}
        if kind == "stage_execution_end" and md.get("join_flush"):
            join_evidence.append({
                "locus": "loop", "stage": md.get("stage_id"),
                "status": md.get("status"), "join_flush": md.get("join_flush"),
            })
        elif kind == "stage_end" and md.get("join_evidence"):
            join_evidence.append({
                "locus": "executor", "stage": md.get("stage_id"),
                "status": md.get("status"), "join_evidence": md.get("join_evidence"),
            })
    payload = {
        "raised": False,
        "status": result.status,
        "final_stage": result.final_stage_id,
        "termination_reason": result.termination_reason,
        "outputs": {
            k: v for k, v in result.accumulated_outputs.items()
            if k != "__last_error__"
        },
        "last_error": last_error,
        "join_evidence": join_evidence,
        "plugin_imported": "chorais_probe" in sys.modules,
        "observed_subprocess_starts": [
            {"at_ms": round((s["ts"] - _T0) * 1000, 1), "argv": s["argv"]}
            for s in _OBSERVED_STARTS
        ],
    }
except Exception as exc:  # noqa: BLE001
    payload = {
        "raised": True,
        "exception": f"{type(exc).__name__}: {exc}",
        "plugin_imported": "chorais_probe" in sys.modules,
        "observed_subprocess_starts": [
            {"at_ms": round((s["ts"] - _T0) * 1000, 1), "argv": s["argv"]}
            for s in _OBSERVED_STARTS
        ],
    }

print(json.dumps(payload, indent=1, default=str))
'''

_REAL_WHEEL_TARGET_DIR: Path | None = None


def setUpModule() -> None:
    global _REAL_WHEEL_TARGET_DIR
    workdir = Path(tempfile.mkdtemp(prefix="ws4-probe-conformance-"))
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
    globals()["_REAL_WHEEL_EGG_INFOS"] = list(PROBE_DIST.rglob("*.egg-info"))


def tearDownModule() -> None:
    workdir = globals().get("_REAL_WHEEL_WORKDIR")
    if workdir is not None:
        shutil.rmtree(workdir, ignore_errors=True)
    for egg_info in globals().get("_REAL_WHEEL_EGG_INFOS", []) or []:
        shutil.rmtree(egg_info, ignore_errors=True)


def run_chord_child(config: dict) -> dict:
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
    return run_chord_child({**config, "policy": {PROBE_IDENTITY: dict(POLICY_RECORD)}})


# ---------------------------------------------------------------------------
# Payload helpers
# ---------------------------------------------------------------------------

def _starts(payload: dict) -> list[dict]:
    return payload["observed_subprocess_starts"]


def _sleep_starts(payload: dict) -> list[dict]:
    return [s for s in _starts(payload) if s["argv"][:1] == ["sleep"]]


def _error_code(payload: dict) -> str | None:
    err = payload.get("last_error")
    return err.get("code") if err else None


def _executor_evidence(payload: dict) -> list[dict]:
    return [
        e["join_evidence"] for e in payload["join_evidence"]
        if e["locus"] == "executor"
    ]


def _loop_flushes(payload: dict) -> list[dict]:
    return [
        e["join_flush"] for e in payload["join_evidence"] if e["locus"] == "loop"
    ]


def _stage_outputs(payload: dict, stage_id: str) -> dict:
    return payload["outputs"].get(stage_id) or {}


def _row_output_text(payload: dict, stage_id: str, row_key: str) -> str:
    row = _stage_outputs(payload, stage_id).get(row_key) or {}
    return str(row.get("output_text", ""))


def _stage_output_text(payload: dict, stage_id: str) -> str:
    """Text of a single-invocation stage (keyed by plain tool name)."""
    stage = _stage_outputs(payload, stage_id)
    tool = next(iter(stage.values()), {})
    return str(tool.get("output_text", ""))


def _canonical_evidence(evidence: dict) -> dict:
    """Strip volatile fields for replay comparison (P4-10).

    Volatile: observed completion order (wall-clock dependent), per-participant
    completion order, drain expiry timing. Deterministic core kept: strategy,
    quorum, decision kind/winner/metadata, participant terminal statuses,
    attribution codes, post-join/drain outcomes, cancelled keys, merge order.
    """
    out = {
        k: v for k, v in evidence.items()
        if k not in ("completion_order_observed", "drain")
    }
    out["drain_outcomes"] = {
        key: d.get("abandoned_outcome")
        for key, d in (evidence.get("drain") or {}).items()
    }
    participants = []
    for p in evidence.get("participants") or []:
        participants.append({
            "key": p.get("key"),
            "terminal_status": p.get("terminal_status"),
            "attribution_codes": list(p.get("attribution_codes") or []),
            "post_join": p.get("post_join"),
            "authored_order": p.get("authored_order"),
        })
    out["participants"] = participants
    return out


# ---------------------------------------------------------------------------
# STG-01..STG-04: strategy carriage through parse, AST, EffectiveIR and
# materialisation (in-process; D12 chain evidence, no runtime execution)
# ---------------------------------------------------------------------------


class TestStg01to04StrategyCarriage(unittest.TestCase):
    """Strategy-first chain evidence per WS4-STRATEGY-SEMANTICS-DETERMINATION-01
    §9-§11: every candidate strategy is traced parse -> AST -> EffectiveIR ->
    materialised canonical stage config without any grammar/AST/IR change."""

    def _chain(self, source: str) -> tuple[list[dict], dict, dict]:
        from chord.bootstrap.chord_to_scena import chord_to_scena
        from chord.ir.builder import IRBuilder
        from chord.parser.ast import parse_chord_text

        ast = parse_chord_text(source, filename="ws4_conformance.chord")
        scena_decl = next(
            d for d in ast["declarations"] if d.get("type") == "scena"
        )
        ast_stages = [
            s for b in scena_decl["body"] if "stages" in b for s in b["stages"]
        ]
        file_ir = IRBuilder().build_file_ir(ast)
        scena_ir = next(iter(file_ir.scenas.values()))
        ir_stages = {}
        for stage in scena_ir.stages.values():
            ir_stages[stage.name] = stage
        plan = chord_to_scena(source, filename="ws4_conformance.chord")
        configs = {s.id: dict(s.config) for s in plan.stages}
        return ast_stages, ir_stages, configs

    def _ir_fields(self, stage) -> dict:
        return {
            "parallel_mode": stage.parallel_mode,
            "parallel_strategy": stage.parallel_strategy,
            "timeout_ms": stage.timeout_ms,
            "timeout_mode": stage.timeout_mode,
            "wait_for": list(stage.wait_for or []),
        }

    _IR_KEYS = (
        "parallel_mode", "parallel_strategy", "timeout_ms", "timeout_mode",
        "wait_for",
    )
    _CFG_KEYS = (
        "parallel_strategy", "timeout_ms", "timeout_mode", "wait_for",
        "execution_parallel",
    )

    def _assert_chain(
        self,
        stages: str,
        *,
        expected_ast: dict,
        expected_ir: dict,
        expected_cfg: dict,
    ) -> None:
        ast_stages, ir_stages, configs = self._chain(composition(stages))
        by_name = {s.get("name"): s for s in ast_stages}
        for name, want in expected_ast.items():
            self.assertIn(name, by_name, f"STG-01/02: stage {name} missing")
            qualifier = by_name[name].get("qualifier") or {}
            self.assertEqual(
                want, {k: qualifier.get(k) for k in want},
                f"STG-01/02: qualifier mismatch on {name}",
            )
        for name, want in expected_ir.items():
            self.assertIn(name, ir_stages, f"STG-03: IR stage {name} missing")
            got = self._ir_fields(ir_stages[name])
            self.assertEqual(
                want, got, f"STG-03: EffectiveIR mismatch on {name}",
            )
        for sid, want in expected_cfg.items():
            self.assertIn(sid, configs, f"STG-04: config stage {sid} missing")
            got = {k: configs[sid].get(k) for k in want}
            if isinstance(got.get("wait_for"), tuple):
                got["wait_for"] = list(got["wait_for"])
            self.assertEqual(want, got, f"STG-04: materialisation mismatch on {sid}")

    def test_stg_default_all_join_chain(self) -> None:
        """Default (absent strategy) carries all-join semantics; the qualifier
        omits the strategy key entirely (STG-01..04)."""
        self._assert_chain(
            _parallel_block("Fan", "End", [("P1", 0.2), ("P2", 0.25)])
            + "  stage End {}\n",
            expected_ast={
                "Fan": {"type": "parallel", "strategy": None,
                        "timeout_ms": None, "timeout_mode": None},
            },
            expected_ir={
                "Fan": {"parallel_mode": True, "parallel_strategy": None,
                        "timeout_ms": None, "timeout_mode": None, "wait_for": []},
            },
            expected_cfg={
                "stage_Fan": {"parallel_strategy": None, "timeout_ms": None,
                              "timeout_mode": None, "wait_for": None,
                              "execution_parallel": True},
            },
        )

    def test_stg_any_strategy_chain(self) -> None:
        self._assert_chain(
            _parallel_block("Fan", "End", [("P", 0.2)],
                            qualifier="> parallel strategy any")
            + "  stage End {}\n",
            expected_ast={"Fan": {"strategy": "any"}},
            expected_ir={"Fan": {"parallel_mode": True, "parallel_strategy": "any",
                                 "timeout_ms": None, "timeout_mode": None,
                                 "wait_for": []}},
            expected_cfg={"stage_Fan": {"parallel_strategy": "any",
                                        "timeout_ms": None, "timeout_mode": None,
                                        "wait_for": None,
                                        "execution_parallel": True}},
        )

    def test_stg_first_strategy_chain(self) -> None:
        self._assert_chain(
            _parallel_block("Fan", "End", [("P", 0.2)],
                            qualifier="> parallel strategy first")
            + "  stage End {}\n",
            expected_ast={"Fan": {"strategy": "first"}},
            expected_ir={"Fan": {"parallel_mode": True, "parallel_strategy": "first",
                                 "timeout_ms": None, "timeout_mode": None,
                                 "wait_for": []}},
            expected_cfg={"stage_Fan": {"parallel_strategy": "first",
                                        "timeout_ms": None, "timeout_mode": None,
                                        "wait_for": None,
                                        "execution_parallel": True}},
        )

    def test_stg_quorum_strategy_chain(self) -> None:
        """QUORUM(2) is expressible today as ``strategy quorum_2`` — no new
        syntax required (Determination §5)."""
        self._assert_chain(
            _parallel_block("Fan", "End", [("P", 0.2)],
                            qualifier="> parallel strategy quorum_2")
            + "  stage End {}\n",
            expected_ast={"Fan": {"strategy": "quorum_2"}},
            expected_ir={"Fan": {"parallel_mode": True,
                                 "parallel_strategy": "quorum_2",
                                 "timeout_ms": None, "timeout_mode": None,
                                 "wait_for": []}},
            expected_cfg={"stage_Fan": {"parallel_strategy": "quorum_2",
                                        "timeout_ms": None, "timeout_mode": None,
                                        "wait_for": None,
                                        "execution_parallel": True}},
        )

    def test_stg_timeout_chain(self) -> None:
        """Author-level timeout clause (continue mode) survives the full chain."""
        self._assert_chain(
            _parallel_block("Fan", "End", [("P", 0.2)],
                            qualifier="> parallel timeout 500ms continue")
            + "  stage End {}\n",
            expected_ast={"Fan": {"timeout_ms": 500, "timeout_mode": "continue"}},
            expected_ir={"Fan": {"parallel_mode": True, "parallel_strategy": None,
                                 "timeout_ms": 500, "timeout_mode": "continue",
                                 "wait_for": []}},
            expected_cfg={"stage_Fan": {"parallel_strategy": None,
                                        "timeout_ms": 500,
                                        "timeout_mode": "continue",
                                        "wait_for": None,
                                        "execution_parallel": True}},
        )

    def test_stg_named_wait_chain(self) -> None:
        """Level-S NAMED coordination: parallel markers buffer as deferred
        participants; ``> wait stage_<name>`` carries the named set through
        parse, EffectiveIR (``wait_for``) and materialisation (STG-01..04)."""
        self._assert_chain(
            _marker_stage("A", "B")
            + _marker_stage("B", "Join")
            + "  stage Join > wait stage_B {\n    goto End\n  }\n\n"
            + "  stage End {}\n",
            expected_ast={"Join": {"type": "wait", "stages": ["stage_B"]}},
            expected_ir={"Join": {"parallel_mode": False,
                                  "parallel_strategy": None, "timeout_ms": None,
                                  "timeout_mode": None,
                                  "wait_for": ["stage_B"]}},
            expected_cfg={"stage_Join": {"parallel_strategy": None,
                                         "timeout_ms": None, "timeout_mode": None,
                                         "wait_for": ["stage_B"],
                                         "execution_parallel": None}},
        )

    def test_stg_strategy_all_is_unauthorable_parse_gap(self) -> None:
        """``strategy all`` fails to parse — ``all`` is a keyword token
        (D12 row: grammar gap; the absent-strategy default is the only
        all-join authoring form). Recorded as evidence, not corrected here
        (WS4-PC-1: language changes need separate authority)."""
        from chord.errors import ChordParseError

        source = composition(
            _parallel_block("Fan", "End", [("P", 0.2)],
                            qualifier="> parallel strategy all")
            + "  stage End {}\n"
        )
        with self.assertRaises(ChordParseError):
            from chord.parser.ast import parse_chord_text
            parse_chord_text(source, filename="ws4_conformance.chord")

    def test_stg_level_i_named_materialises_strategy(self) -> None:
        """Level-I ``strategy named`` survives parse/AST/EffectiveIR/materialisation
        (runtime refusal is proven separately at P4-05)."""
        self._assert_chain(
            _parallel_block("Fan", "End", [("A", 0.2), ("B", 0.25)],
                            qualifier="> parallel strategy named")
            + "  stage End {}\n",
            expected_ast={"Fan": {"strategy": "named"}},
            expected_ir={"Fan": {"parallel_mode": True, "parallel_strategy": "named",
                                 "timeout_ms": None, "timeout_mode": None,
                                 "wait_for": []}},
            expected_cfg={"stage_Fan": {"parallel_strategy": "named",
                                        "timeout_ms": None, "timeout_mode": None,
                                        "wait_for": None,
                                        "execution_parallel": True}},
        )


# ---------------------------------------------------------------------------
# P4-01: sequential model preserved (Gate WS4-A)
# ---------------------------------------------------------------------------


class TestP401SequentialExecution(unittest.TestCase):
    """STG-05..07 for the sequential baseline: three sequential tool stages
    start their probe subprocesses strictly in declaration order, each at
    least one delay after the previous start."""

    def test_p401_sequential_ordering_unchanged(self) -> None:
        source = composition(
            _seq_tool_stage("A", "B", "A", 0.3)
            + _seq_tool_stage("B", "C", "B", 0.3)
            + _seq_tool_stage("C", "End", "C", 0.3)
            + "  stage End {}\n"
        )
        payload = _authorised_child({"source": source})
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual("terminated", payload["status"])
        self.assertEqual("stage_End", payload["final_stage"])
        self.assertIsNone(_error_code(payload))

        sleeps = _sleep_starts(payload)
        self.assertEqual(3, len(sleeps))
        times = [s["at_ms"] for s in sleeps]
        self.assertGreaterEqual(times[1] - times[0], 290.0)
        self.assertGreaterEqual(times[2] - times[1], 290.0)
        # Attributable per-stage results, declaration order preserved.
        self.assertEqual("A", _stage_output_text(payload, "stage_A"))
        self.assertEqual("B", _stage_output_text(payload, "stage_B"))
        self.assertEqual("C", _stage_output_text(payload, "stage_C"))


# ---------------------------------------------------------------------------
# P4-02: parallel fan-out (Gate WS4-B)
# ---------------------------------------------------------------------------


class TestP402ParallelFanOut(unittest.TestCase):
    """STG-05..07 for fan-out: independent invocations overlap in time, keep
    distinct identities and remain individually attributable."""

    def test_p402_concurrent_execution_overlap(self) -> None:
        source = composition(
            _parallel_block("Fan", "End",
                            [("A", 0.5), ("B", 0.4), ("C", 0.3)])
            + "  stage End {}\n"
        )
        payload = _authorised_child({"source": source})
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual("terminated", payload["status"])

        sleeps = _sleep_starts(payload)
        self.assertEqual(3, len(sleeps))
        times = sorted(s["at_ms"] for s in sleeps)
        # All three sleeps started within a small window of the first start:
        # genuine temporal overlap, not sequential dispatch (P4-02).
        self.assertLessEqual(times[-1] - times[0], 100.0)
        # Concurrency proof: even the earliest echo result lands well before
        # the sequential sum (0.5 + 0.4 = 0.9s for the first echo) would allow.
        printf_starts = [s["at_ms"] for s in _starts(payload)
                         if s["argv"][:1] == ["printf"]]
        self.assertEqual(3, len(printf_starts))
        # Sequential dispatch would place the earliest echo at first_start +
        # 0.5s + 0.4s = +900ms; overlap brings it to ~+730ms.
        self.assertLess(min(printf_starts), times[0] + 800.0)

        # Distinct invocation identities, per-row attribution preserved.
        evidence = _executor_evidence(payload)[0]
        keys = [p["key"] for p in evidence["participants"]]
        self.assertEqual(
            ["tool:delayed_echo#0", "tool:delayed_echo#1", "tool:delayed_echo#2"],
            sorted(keys),
        )
        self.assertEqual(["succeeded"] * 3,
                         [p["terminal_status"] for p in evidence["participants"]])
        self.assertEqual(
            {"A", "B", "C"},
            {_row_output_text(payload, "stage_Fan", f"delayed_echo#{i}")
             for i in range(3)},
        )


# ---------------------------------------------------------------------------
# P4-03: ALL join (Gate WS4-C)
# ---------------------------------------------------------------------------


class TestP403AllJoin(unittest.TestCase):
    """Default strategy (absent) = ALL join: stage completes only after every
    participant succeeds; aggregation deterministic."""

    def test_p403_all_join_completes_after_all_participants(self) -> None:
        source = composition(
            _parallel_block("Fan", "End",
                            [("A", 0.2), ("B", 0.25), ("C", 0.3)])
            + "  stage End {}\n"
        )
        payload = _authorised_child({"source": source})
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual("terminated", payload["status"])
        self.assertIsNone(_error_code(payload))

        evidence = _executor_evidence(payload)[0]
        self.assertEqual("all", evidence["join_strategy"])
        self.assertIsNone(evidence["quorum_n"])
        self.assertEqual(
            ["succeeded"] * 3,
            [p["terminal_status"] for p in evidence["participants"]],
        )
        self.assertEqual("complete", evidence["decision"]["kind"])
        self.assertEqual("success", evidence["decision"]["stage_status"])
        # Merge order covers every participant key; every row's result is
        # individually attributable in the merged stage outputs.
        self.assertEqual(
            sorted(p["key"] for p in evidence["participants"]),
            sorted(evidence["merge_order"]),
        )
        self.assertEqual(
            {"A", "B", "C"},
            {_row_output_text(payload, "stage_Fan", f"delayed_echo#{i}")
             for i in range(3)},
        )

    def test_p403_all_join_level_s_aggregate_locus(self) -> None:
        """Level-S markers flushed at an ``> aggregate`` join locus produce the
        same ALL semantics at the loop locus (join_flush evidence)."""
        source = composition(
            _marker_stage("A", "B")
            + _marker_stage("B", "C")
            + _marker_stage("C", "Join")
            + "  stage Join > aggregate {\n    goto End\n  }\n\n"
            + "  stage End {}\n"
        )
        payload = _authorised_child({"source": source})
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual("terminated", payload["status"])
        flushes = _loop_flushes(payload)
        self.assertEqual(1, len(flushes))
        flush = flushes[0]
        self.assertEqual("all", flush["join_strategy"])
        self.assertEqual(
            ["stage:stage_A", "stage:stage_B", "stage:stage_C"],
            flush["merge_order"],
        )
        self.assertEqual(
            ["succeeded"] * 3,
            [p["terminal_status"] for p in flush["participants"]],
        )
        self.assertEqual("complete", flush["decision"]["kind"])


# ---------------------------------------------------------------------------
# P4-04: ANY join (Gate WS4-C)
# ---------------------------------------------------------------------------


class TestP404AnyJoin(unittest.TestCase):
    """``strategy any``: the first successful participant decides; remaining
    work is excluded post-join and drained; selection explicit."""

    def test_p404_any_join_first_success_wins(self) -> None:
        source = composition(
            _parallel_block("Fan", "End", [("SLOW", 1.5), ("FAST", 0.2)],
                            qualifier="> parallel strategy any")
            + "  stage End {}\n"
        )
        payload = _authorised_child({"source": source})
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual("terminated", payload["status"])
        self.assertIsNone(_error_code(payload))

        evidence = _executor_evidence(payload)[0]
        self.assertEqual("any", evidence["join_strategy"])
        self.assertEqual("tool:delayed_echo#1", evidence["decision"]["winner"])
        self.assertEqual(["tool:delayed_echo#1"], evidence["merge_order"])
        self.assertEqual(["tool:delayed_echo#0"], evidence["cancelled_keys"])

        slow = evidence["participants"][0]
        self.assertEqual("tool:delayed_echo#0", slow["key"])
        self.assertEqual("abandoned", slow["terminal_status"])
        self.assertTrue(slow["post_join"])
        # Drain policy: the abandoned slow participant still completes and its
        # outcome is recorded (continue-drain semantics).
        self.assertEqual(
            "succeeded",
            (evidence.get("drain") or {})
            .get("tool:delayed_echo#0", {}).get("abandoned_outcome"),
        )
        # Result selection is explicit and attributable: only the winner's
        # output merges into the stage result.
        self.assertEqual(["delayed_echo#1"], list(_stage_outputs(payload, "stage_Fan")))
        self.assertEqual("FAST",
                         _row_output_text(payload, "stage_Fan", "delayed_echo#1"))


# ---------------------------------------------------------------------------
# P4-05: NAMED join (Gate WS4-C) — Level-S realised, Level-I deferred-explicit
# ---------------------------------------------------------------------------


class TestP405NamedJoin(unittest.TestCase):
    """Named coordination: Level-S markers + ``> wait stage_<name>`` honour
    declared dependencies; bare names and Level-I named strategy refuse
    loudly rather than silently degrading."""

    def test_p405_named_join_via_wait_completes_after_required(self) -> None:
        source = composition(
            _marker_stage("A", "B")
            + _marker_stage("B", "Join")
            + "  stage Join > wait stage_B {\n    goto End\n  }\n\n"
            + "  stage End {}\n"
        )
        payload = _authorised_child({"source": source})
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual("terminated", payload["status"])
        self.assertIsNone(_error_code(payload))

        flushes = _loop_flushes(payload)
        self.assertEqual(1, len(flushes))
        flush = flushes[0]
        self.assertEqual("named", flush["join_strategy"])
        self.assertEqual(
            ["stage:stage_A", "stage:stage_B"], flush["merge_order"]
        )
        self.assertEqual(
            ["stage:stage_A", "stage:stage_B"],
            [p["key"] for p in flush["participants"]],
        )
        self.assertEqual(
            ["succeeded", "succeeded"],
            [p["terminal_status"] for p in flush["participants"]],
        )
        self.assertEqual("complete", flush["decision"]["kind"])

    def test_p405_bare_wait_name_refused_loudly(self) -> None:
        """``> wait B`` (bare authored name) is refused at materialisation with
        an explicit diagnostic — never silently reinterpreted."""
        source = composition(
            _marker_stage("A", "B")
            + _marker_stage("B", "Join")
            + "  stage Join > wait B {\n    goto End\n  }\n\n"
            + "  stage End {}\n"
        )
        payload = _authorised_child({"source": source})
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual("error", payload["status"])
        self.assertEqual(
            "scena.materialisation.wait_target_not_parallel",
            _error_code(payload),
        )
        self.assertEqual([], _starts(payload))

    def test_p405_level_i_named_strategy_refused_loudly(self) -> None:
        """Level-I ``strategy named`` materialises (STG-04) but is refused by
        the runtime with an explicit, attributable diagnostic (D3 §6
        DEFERRED-EXPLICIT): the required-name set cannot be resolved from
        Level-I rows."""
        source = composition(
            _parallel_block("Fan", "End", [("A", 0.2), ("B", 0.25)],
                            qualifier="> parallel strategy named")
            + "  stage End {}\n"
        )
        payload = _authorised_child({"source": source})
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual("error", payload["status"])
        self.assertEqual(
            "runtime.join.named_required_set_unresolvable",
            _error_code(payload),
        )
        # No probe subprocess started: refusal precedes execution.
        self.assertEqual([], _starts(payload))


# ---------------------------------------------------------------------------
# P4-06: QUORUM join (Gate WS4-C)
# ---------------------------------------------------------------------------


class TestP406QuorumJoin(unittest.TestCase):
    """``strategy quorum_2``: completion after any two successful participants;
    quorum counted deterministically; surplus work abandoned post-join."""

    def test_p406_quorum_two_of_three(self) -> None:
        source = composition(
            _parallel_block("Fan", "End",
                            [("P1", 0.2), ("P2", 0.25), ("P3", 0.3)],
                            qualifier="> parallel strategy quorum_2")
            + "  stage End {}\n"
        )
        payload = _authorised_child({"source": source})
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual("terminated", payload["status"])
        self.assertIsNone(_error_code(payload))

        evidence = _executor_evidence(payload)[0]
        self.assertEqual("quorum", evidence["join_strategy"])
        self.assertEqual(2, evidence["quorum_n"])
        self.assertEqual("complete", evidence["decision"]["kind"])
        self.assertEqual({"quorum_n": 2, "success_count": 2},
                         evidence["decision"]["metadata"])
        succeeded = [p for p in evidence["participants"]
                     if p["terminal_status"] == "succeeded"]
        abandoned = [p for p in evidence["participants"]
                     if p["terminal_status"] == "abandoned"]
        self.assertEqual(2, len(succeeded))
        self.assertEqual(1, len(abandoned))
        self.assertTrue(abandoned[0]["post_join"])
        # Merge order is the first two successful keys, deterministically.
        self.assertEqual(
            [p["key"] for p in succeeded], evidence["merge_order"],
        )


# ---------------------------------------------------------------------------
# P4-07: participant timeout (Gate WS4-C)
# ---------------------------------------------------------------------------


class TestP407ParticipantTimeout(unittest.TestCase):
    """``timeout 500ms continue``: deadline applies per participant; the timed
    out participant is recorded loudly and the stage fails explicitly; drain
    mode lets unfinished work finish while excluded from aggregation."""

    def test_p407_timeout_continue_deadline_enforced(self) -> None:
        source = composition(
            _parallel_block("Fan", "End", [("SLOW", 1.5), ("FAST", 0.2)],
                            qualifier="> parallel timeout 500ms continue")
            + "  stage End {}\n"
        )
        payload = _authorised_child({"source": source})
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual("error", payload["status"])
        self.assertEqual(
            "runtime.join.participant_timeout", _error_code(payload)
        )

        evidence = _executor_evidence(payload)[0]
        self.assertEqual(0.5, evidence["participant_deadline_s"])
        self.assertEqual("continue", evidence["timeout_mode"])
        statuses = {p["key"]: p["terminal_status"]
                    for p in evidence["participants"]}
        self.assertEqual("timeout", statuses["tool:delayed_echo#0"])
        self.assertEqual("succeeded", statuses["tool:delayed_echo#1"])
        self.assertEqual("error", evidence["decision"]["stage_status"])
        # continue-drain: slow participant still finished after the deadline,
        # excluded from aggregation, outcome recorded.
        self.assertEqual("succeeded",
                         (evidence.get("drain") or {})
                         .get("tool:delayed_echo#0", {}).get("abandoned_outcome"))


# ---------------------------------------------------------------------------
# P4-08: participant failure (Gate WS4-C)
# ---------------------------------------------------------------------------


class TestP408ParticipantFailure(unittest.TestCase):
    """A participant whose probe operation fails (delay out of bounds) is
    recorded with explicit failure typing and attribution; the healthy
    participant still completes; the stage fails explicitly."""

    def test_p408_participant_failure_explicit_and_attributed(self) -> None:
        source = composition(
            _parallel_block("Fan", "End", [("BAD", 99.0), ("GOOD", 0.2)])
            + "  stage End {}\n"
        )
        payload = _authorised_child({"source": source})
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual("error", payload["status"])
        self.assertEqual("runtime.tool.invocation_failed", _error_code(payload))

        evidence = _executor_evidence(payload)[0]
        participants = {p["key"]: p for p in evidence["participants"]}
        bad = participants["tool:delayed_echo#0"]
        good = participants["tool:delayed_echo#1"]
        self.assertEqual("failed", bad["terminal_status"])
        self.assertIn("runtime.tool.invocation_failed", bad["attribution_codes"])
        self.assertEqual("succeeded", good["terminal_status"])
        self.assertEqual("error", evidence["decision"]["stage_status"])


# ---------------------------------------------------------------------------
# P4-09: impossible quorum (Gate WS4-C)
# ---------------------------------------------------------------------------


class TestP409ImpossibleQuorum(unittest.TestCase):
    """QUORUM(5) over three participants is detected before execution: loud
    materialisation failure, no probe subprocess ever starts."""

    def test_p409_impossible_quorum_detected_at_materialisation(self) -> None:
        source = composition(
            _parallel_block("Fan", "End",
                            [("P1", 0.2), ("P2", 0.25), ("P3", 0.3)],
                            qualifier="> parallel strategy quorum_5")
            + "  stage End {}\n"
        )
        payload = _authorised_child({"source": source})
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual("error", payload["status"])
        self.assertEqual(
            "scena.materialisation.impossible_quorum", _error_code(payload)
        )
        self.assertEqual([], _starts(payload))


# ---------------------------------------------------------------------------
# P4-10 / P4-12: replay determinism (Gate WS4-F)
# ---------------------------------------------------------------------------


class TestP410ReplayDeterminism(unittest.TestCase):
    """Repeated execution of an equivalent composition produces stable join
    evidence after stripping environmental values (P4-10) and a stable ANY
    winner selection (P4-12)."""

    def test_p410_replay_join_evidence_stable(self) -> None:
        source = composition(
            _parallel_block("Fan", "End",
                            [("A", 0.2), ("B", 0.25), ("C", 0.3)])
            + "  stage End {}\n"
        )
        first = _authorised_child({"source": source})
        second = _authorised_child({"source": source})
        for payload in (first, second):
            self.assertFalse(payload["raised"], payload.get("exception"))
            self.assertEqual("terminated", payload["status"])
        self.assertEqual(
            _canonical_evidence(_executor_evidence(first)[0]),
            _canonical_evidence(_executor_evidence(second)[0]),
        )
        # User-visible results are equally stable.
        self.assertEqual(_stage_output_text(first, "stage_Fan"),
                         _stage_output_text(second, "stage_Fan"))

    def test_p412_repeated_any_winner_stability(self) -> None:
        source = composition(
            _parallel_block("Fan", "End", [("SLOW", 0.9), ("FAST", 0.2)],
                            qualifier="> parallel strategy any")
            + "  stage End {}\n"
        )
        winners = []
        for _ in range(2):
            payload = _authorised_child({"source": source})
            self.assertFalse(payload["raised"], payload.get("exception"))
            self.assertEqual("terminated", payload["status"])
            evidence = _executor_evidence(payload)[0]
            winners.append((
                evidence["decision"]["winner"],
                tuple(evidence["merge_order"]),
                tuple(p["terminal_status"] for p in evidence["participants"]),
            ))
        self.assertEqual(winners[0], winners[1])
        self.assertEqual("tool:delayed_echo#1", winners[0][0])

    def test_p412_repeated_any_winner_stability_outputs(self) -> None:
        """P4-12 at the STG-07 surface: the merged user-visible result of a
        repeated ANY composition is identical across runs."""
        source = composition(
            _parallel_block("Fan", "End", [("SLOW", 0.9), ("FAST", 0.2)],
                            qualifier="> parallel strategy any")
            + "  stage End {}\n"
        )
        texts = []
        for _ in range(2):
            payload = _authorised_child({"source": source})
            self.assertFalse(payload["raised"], payload.get("exception"))
            fan = _stage_outputs(payload, "stage_Fan")
            texts.append(
                {k: str(v.get("output_text")) for k, v in fan.items()}
            )
        self.assertEqual(texts[0], texts[1])


# ---------------------------------------------------------------------------
# P4-11: governance refusal during parallel execution (Gate WS4-E)
# ---------------------------------------------------------------------------


class TestP411GovernanceRefusalInParallel(unittest.TestCase):
    """Tool denylist governance applies inside parallel fan-out: the denied
    row is refused with attribution, never starts a subprocess, and the
    permitted row still executes (governance preserved under concurrency)."""

    def test_p411_refusal_pre_subprocess_in_parallel_block(self) -> None:
        source = composition(
            _parallel_block("Fan", "End",
                            [("DENIED", 0.3), ("PERMITTED-GREET", 0.0)])
            + "  stage End {}\n",
            governance=_governance_deny_delayed_echo(),
        )
        # Replace the second row with an authorised greet invocation.
        source = source.replace(
            decho("PERMITTED-GREET", 0.0),
            f'tool greet(value: "Calum", provider_id: "{PROBE_IDENTITY}")',
        )
        payload = _authorised_child({"source": source})
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual("error", payload["status"])
        self.assertEqual("runtime.policy.tool_disallowed", _error_code(payload))

        evidence = _executor_evidence(payload)[0]
        participants = {p["key"]: p for p in evidence["participants"]}
        denied = participants["tool:delayed_echo#0"]
        self.assertEqual("refused", denied["terminal_status"])
        self.assertIn("runtime.policy.tool_disallowed",
                      denied["attribution_codes"])
        permitted = participants["tool:greet#1"]
        self.assertEqual("succeeded", permitted["terminal_status"])

        # Exactly one subprocess started (the permitted greet); the denied
        # delayed_echo row never reached the shell boundary.
        starts = _starts(payload)
        self.assertEqual(1, len(starts))
        self.assertEqual("printf", starts[0]["argv"][0])
        self.assertEqual("Hello %s", starts[0]["argv"][1])


if __name__ == "__main__":
    unittest.main()
