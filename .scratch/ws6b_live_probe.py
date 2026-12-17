"""WS6-B live-runner mock pre-validation probe (deterministic; zero live calls).

Pre-validates tests/fixtures/cluster/ws6b_cluster_live.chord plumbing before any
live invocation: arbitration, typed selected value, downstream consumption,
declared outputs, and the targeted RefusedWitness governance override.
"""

import json
from pathlib import Path

from chorais.providers.mock_provider import MockProviderAdapter
from chorais.providers.registry import ProviderRegistry
from chorais.runtime.persona_executor import PersonaExecutor
from tests.unit.test_ws5a_persona_e2e import (
    _SpyPersonaExecutor,
    run_mirror as run_e2e_mirror,
)
from tests.unit.test_ws5b_p4_e2e import _narrow_allowlist

SOURCE = Path("tests/fixtures/cluster/ws6b_cluster_live.chord").read_text()


def _refuse_witness_only(pc):
    pid = str(getattr(pc, "persona_id", ""))
    print("   [override] persona_id:", pid)
    if "RefusedWitness" in pid:
        return _narrow_allowlist(pc)
    return pc


def _run(override):
    registry = ProviderRegistry()
    registry.register(
        "ollama",
        MockProviderAdapter(
            default_output=json.dumps({"statement": "mock statement", "confidence": 0.9})
        ),
        identity_version="1.0",
    )
    spy = _SpyPersonaExecutor(inner=PersonaExecutor(registry))
    result = run_e2e_mirror(
        SOURCE,
        filename="ws6b_cluster_live.chord",
        spy=spy,
        persona_context_override=override,
    )
    return result


def _dump(result, label):
    print(f"=== {label} ===")
    print("status:", result.status)
    print("termination:", getattr(result, "termination_reason", None))
    print("errors:", result.canonical_errors)
    for event in result.trace:
        md = event.get("metadata") or {}
        if event.get("event_kind") == "stage_end" and "cluster_provenance" in md:
            print(
                "envelope:",
                json.dumps(md["cluster_provenance"], sort_keys=True, default=str)[:4000],
            )
    acc = result.accumulated_outputs or {}
    print("acc keys:", sorted(str(k) for k in acc))
    for key in sorted(str(k) for k in acc):
        if key.startswith("__"):
            continue
        print(f"acc[{key}] ->", json.dumps(acc[key], sort_keys=True, default=str)[:1200])


_dump(_run(None), "SCENARIO 1 — no refusal (full plumbing)")
_dump(_run(_narrow_allowlist), "SCENARIO 2 — all-refused governance refusal (accepted route)")
