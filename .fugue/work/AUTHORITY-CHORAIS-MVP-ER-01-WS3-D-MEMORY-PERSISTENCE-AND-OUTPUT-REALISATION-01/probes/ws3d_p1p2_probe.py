"""WS3-D D5 P1/P2 runtime probes (workdir recorded in /tmp/ws3d_d5_workdir).

P1: scena-level memory slot + output pairing -> the synthesized
_captured_memory_write binding executes the governed memory_write pathway and
the resolved (not literal) value is persisted to the SQLite KV store.

P2: host-style entry-terminal scena with declared outputs consuming
inputs.query at the synthesized output stage.

Reuses the probe wheel target from the prior D5 session:
/tmp/ws3d-d5-probe.Vkxs/target

Run:  .venv/bin/python <this file>
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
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

# P1: memory slot declared via the scena memory block (ScenaMemoryEntry
# requires ':'), outputs pair `captured` with the slot -> synthesized
# _captured_memory_write binding resolves the authored marker then writes.
_P1_SOURCE = _PROFILES + """
scena > ProbeScena@1.0.0 {
  memory {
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
  run {
    chorus: ProbeSuite@1.0.0
  }
  metadata {
    example: "ws3d-d5-p1-memory-pairing"
  }
}
"""

# P2: host-style entry-terminal scena (single authored terminal stage) whose
# declared outputs resolve inputs.query at the synthesized output stage.
_P2_SOURCE = _PROFILES + """
scena > ProbeScena@1.0.0 {
  stage End {}
  outputs {
    greeting: "${inputs.query | upper}"
  }
  run {
    chorus: ProbeSuite@1.0.0
  }
  metadata {
    example: "ws3d-d5-p2-entry-terminal"
  }
}
"""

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
    result = run_chord_source(config["source"], filename="ws3d_d5_probe.chord", **kwargs)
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
        if kind in ("binding_resolved", "binding_refused", "memory_operation_start"):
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
    }
    # P1 persistence check: read the SQLite KV store directly.
    if config.get("persisted_read"):
        from chorais.memory.backends.sqlite_memory import SQLiteMemoryBackend  # noqa: E402
        backend = SQLiteMemoryBackend(db_path=config["memory_db_path"])
        persisted = {}
        for namespace, key in config["persisted_read"]:
            try:
                persisted[f"{namespace}/{key}"] = backend.read_json(namespace=namespace, key=key)
            except Exception as exc:  # noqa: BLE001
                persisted[f"{namespace}/{key}"] = f"READ-ERROR: {type(exc).__name__}: {exc}"
        payload["persisted"] = persisted
except Exception as exc:  # noqa: BLE001
    payload = {
        "raised": True,
        "exception": f"{type(exc).__name__}: {exc}",
    }

print(json.dumps(payload, indent=1, default=str))
'''


def run_child(config: dict) -> dict:
    env = dict(os.environ)
    env["PYTHONPATH"] = str(PROBE_TARGET)
    proc = subprocess.run(
        [str(VENV_PYTHON), "-c", _CHILD_SCRIPT, json.dumps(config)],
        capture_output=True,
        text=True,
        env=env,
        timeout=180,
        check=True,
        cwd=str(REPO_ROOT),
    )
    if proc.stderr.strip():
        print("[child stderr]", proc.stderr[-2000:], file=sys.stderr)
    return json.loads(proc.stdout)


def authorised(config: dict) -> dict:
    return {**config, "policy": {PROBE_IDENTITY: dict(POLICY_RECORD)}}


def main() -> None:
    db_path = "/tmp/ws3d_d5_p1_memory.sqlite"

    print("=" * 30, "P1: memory pairing (sqlite backend)", "=" * 30)
    p1 = run_child(
        authorised(
            {
                "source": _P1_SOURCE,
                "memory_backend": "sqlite",
                "memory_db_path": db_path,
                "persisted_read": [["session", "captured"]],
            }
        )
    )
    print(json.dumps(p1, indent=1, default=str))

    print("=" * 30, "P2: entry-terminal outputs", "=" * 30)
    p2 = run_child(authorised({"source": _P2_SOURCE, "query": "hello-input"}))
    print(json.dumps(p2, indent=1, default=str))


if __name__ == "__main__":
    main()
