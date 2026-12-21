"""MVP-R1 zero-call spy harness (R1-F13..F16, R1-F32 zero-call component).

Runs the production replay pathway IN-PROCESS with instrumented spies over the
concrete CLI runtime classes:

  - _ReplayIdentityBackend.invoke   (F13: zero provider calls; raises if hit)
  - _CliProviderBackend.invoke      (F13: zero provider calls)
  - _CliMemoryBackend.retrieve/embed/write (F14: zero memory/tool calls)
  - ProviderRegistry construction   (F15: hub construction counted; expected
    exactly one construction for the replay hub itself, zero model/backend
    discovery invocations)

Evidence-only harness; no behavioural modification. Exit 0 = all zero-call
assertions pass with the recorded result carried from envelope evidence.
"""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(REPO))

from chorais.cli import runtime_cli as rc  # noqa: E402

CALLS: list[str] = []


def _spy(name):
    def _inner(*args, **kwargs):  # noqa: ANN002, ANN003
        CALLS.append(name)
        raise AssertionError(f"{name} attempted during recorded replay")

    return _inner


def main() -> int:
    evidence = Path(__file__).resolve().parent
    work = evidence / "work"
    envelope = work / "three_env.json"
    source = work / "three.chord"

    # --- Instrument concrete replay-path classes -----------------------------
    orig = {
        "_ReplayIdentityBackend.invoke": rc._ReplayIdentityBackend.invoke,
        "_CliProviderBackend.invoke": rc._CliProviderBackend.invoke,
        "_CliMemoryBackend.retrieve": rc._CliMemoryBackend.retrieve,
        "_CliMemoryBackend.embed": rc._CliMemoryBackend.embed,
        "_CliMemoryBackend.write": rc._CliMemoryBackend.write,
    }
    rc._ReplayIdentityBackend.invoke = _spy("_ReplayIdentityBackend.invoke")
    rc._CliProviderBackend.invoke = _spy("_CliProviderBackend.invoke")
    rc._CliMemoryBackend.retrieve = _spy("_CliMemoryBackend.retrieve")
    rc._CliMemoryBackend.embed = _spy("_CliMemoryBackend.embed")
    rc._CliMemoryBackend.write = _spy("_CliMemoryBackend.write")

    hub_constructions: list[int] = []
    real_registry = rc.ProviderRegistry

    class CountingRegistry(real_registry):  # type: ignore[misc, valid-type]
        def __init__(self, *args, **kwargs):  # noqa: ANN002, ANN003
            hub_constructions.append(1)
            super().__init__(*args, **kwargs)

    rc.ProviderRegistry = CountingRegistry

    try:
        # --- Recorded replay with zero-call spies active ----------------------
        result = rc.run_runtime_pipeline(str(source), mode="replay", envelope_in=str(envelope))
        recorded = result.get("recorded_execution_result")
        envelope_dict = json.loads(envelope.read_text(encoding="utf-8"))
        recorded_digest = hashlib.sha256(
            json.dumps(recorded, sort_keys=True, default=str).encode()
        ).hexdigest()
        envelope_digest = hashlib.sha256(
            json.dumps(
                envelope_dict.get("execution_result"), sort_keys=True, default=str
            ).encode()
        ).hexdigest()
        report = {
            "fixture": "R1-F13+F14+F15+F32 (zero-call replay spy)",
            "mode": "replay (in-process, production runtime_cli pipeline)",
            "source": "work/three.chord (map-form provider, canonical CLI route)",
            "envelope": "work/three_env.json",
            "provider_invoke_attempts": len(
                [c for c in CALLS if "invoke" in c]
            ),
            "memory_call_attempts": len(
                [c for c in CALLS if "MemoryBackend" in c]
            ),
            "provider_registry_constructions": len(hub_constructions),
            "recorded_result_present": recorded is not None,
            "recorded_result_digest_sha256": recorded_digest,
            "envelope_execution_result_digest_sha256": envelope_digest,
            "digests_equal": recorded_digest == envelope_digest,
            "attempted_calls": CALLS,
            "assertion": (
                "PASS"
                if (
                    not CALLS
                    and len(hub_constructions) == 1
                    and recorded is not None
                    and recorded_digest == envelope_digest
                )
                else "FAIL"
            ),
        }
    finally:
        rc._ReplayIdentityBackend.invoke = orig["_ReplayIdentityBackend.invoke"]
        rc._CliProviderBackend.invoke = orig["_CliProviderBackend.invoke"]
        rc._CliMemoryBackend.retrieve = orig["_CliMemoryBackend.retrieve"]
        rc._CliMemoryBackend.embed = orig["_CliMemoryBackend.embed"]
        rc._CliMemoryBackend.write = orig["_CliMemoryBackend.write"]
        rc.ProviderRegistry = real_registry

    print(json.dumps(report, indent=2, default=str))
    return 0 if report["assertion"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
