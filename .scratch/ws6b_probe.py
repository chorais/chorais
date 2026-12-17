"""WS6-B probe: run each fixture through the canonical mirror routes and dump
the observed result shapes. Read-only scratch; not part of the battery."""
from __future__ import annotations

import json
from pathlib import Path

from tests.unit.test_ws5a_persona_e2e import run_mirror as run_mirror_e2e, _spy_for
from tests.unit.test_ws5b_p4_e2e import run_mirror as run_mirror_p4, _ws5b_p4_registry, _narrow_allowlist
from tests.unit.test_ws5a_persona_dispatch import _Stub, _persona_context
from chorais.runtime.persona_executor import PersonaExecutor
from chorais.providers.mock_provider import MockProviderAdapter
from chorais.providers.registry import ProviderRegistry

FIX = Path("tests/fixtures/cluster")


def read(name: str) -> str:
    return (FIX / name).read_text()


def dump(label: str, obj) -> None:
    print(f"=== {label} ===")
    print(json.dumps(obj, indent=2, sort_keys=True, default=str)[:4000])
    print()


def probe_typed():
    doc = json.dumps({
        "summary": "typed deliberation",
        "confidence": 0.9,
        "retries": 2,
        "ok": True,
        "tags": ["a", "b"],
        "meta": {"k": "v"},
    })
    result = run_mirror_e2e(
        read("ws6b_cluster_typed.chord"), filename="ws6b_cluster_typed.chord",
        spy=_spy_for({"mock-llm": doc}),
    )
    print("typed status:", result.status)
    if result.canonical_errors:
        dump("typed canonical_errors", result.canonical_errors)
    acc = result.accumulated_outputs
    stage = acc.get("stage_Deliberate")
    dump("typed stage_Deliberate", stage)
    provs = [
        (e.get("metadata") or {}).get("cluster_provenance")
        for e in result.trace
        if e.get("event_kind") == "stage_end" and (e.get("metadata") or {}).get("cluster_provenance")
    ]
    dump("typed cluster_provenance", provs)


def probe_downstream():
    result = run_mirror_p4(
        read("ws6b_cluster_downstream.chord"), filename="ws6b_cluster_downstream.chord",
        persona_executor=PersonaExecutor(_ws5b_p4_registry()),
    )
    print("downstream status:", result.status)
    if result.canonical_errors:
        dump("downstream canonical_errors", result.canonical_errors)
    acc = result.accumulated_outputs or {}
    dump("downstream stage_Deliberate", acc.get("stage_Deliberate"))
    dump("downstream stage_ScenaOutputs", acc.get("stage_ScenaOutputs"))
    dump("downstream stage_Consume", acc.get("stage_Consume"))


def probe_downstream_negref():
    source = read("ws6b_cluster_downstream.chord").replace(
        "selected.value", "selected.nonexistent"
    )
    result = run_mirror_p4(
        source, filename="ws6b_cluster_downstream_negref.chord",
        persona_executor=PersonaExecutor(_ws5b_p4_registry()),
    )
    print("negref status:", result.status)
    dump("negref canonical_errors", result.canonical_errors)


def probe_all_empty():
    result = run_mirror_e2e(
        read("ws6b_cluster_all_empty.chord"), filename="ws6b_cluster_all_empty.chord",
        spy=_spy_for({"mock-llm": ""}),
    )
    print("all_empty status:", result.status)
    dump("all_empty canonical_errors", result.canonical_errors)


def probe_multiplicity():
    result = run_mirror_e2e(
        read("ws6b_cluster_multiplicity_unsupported.chord"),
        filename="ws6b_cluster_multiplicity_unsupported.chord",
        spy=_spy_for({"mock-llm": json.dumps({"finding": "x"})}),
    )
    print("multiplicity status:", result.status)
    dump("multiplicity canonical_errors", result.canonical_errors)
    print(
        "multiplicity trace stage_end events:",
        [(e.get("event_kind")) for e in result.trace if e.get("event_kind") == "stage_end"],
    )


def probe_dissent():
    doc = json.dumps({
        "verdict": "proceed",
        "dissent": ["objection to assumption-2"],
    })
    result = run_mirror_e2e(
        read("ws6b_cluster_dissent_field.chord"), filename="ws6b_cluster_dissent_field.chord",
        spy=_spy_for({"mock-llm": doc}),
    )
    print("dissent status:", result.status)
    if result.canonical_errors:
        dump("dissent canonical_errors", result.canonical_errors)
    dump("dissent stage_Deliberate", result.accumulated_outputs.get("stage_Deliberate"))


def probe_failed_member():
    # typed fixture, non-JSON provider output -> AlphaTyped parse-fails,
    # ZetaEcho succeeds with the raw string.
    result = run_mirror_e2e(
        read("ws6b_cluster_typed.chord"), filename="ws6b_cluster_typed.chord",
        spy=_spy_for({"mock-llm": "definitely-not-json"}),
    )
    print("failed_member status:", result.status)
    if result.canonical_errors:
        dump("failed_member canonical_errors", result.canonical_errors)
    dump("failed_member stage_Deliberate", result.accumulated_outputs.get("stage_Deliberate"))


def probe_refusal():
    result = run_mirror_p4(
        read("ws6a_cluster_refusal.chord"), filename="ws6a_cluster_refusal.chord",
        persona_executor=PersonaExecutor(_ws5b_p4_registry()),
        persona_context_override=_narrow_allowlist,
    )
    print("refusal status:", result.status)
    dump("refusal canonical_errors", result.canonical_errors)


def probe_three_member():
    result = run_mirror_p4(
        read("ws6b_cluster_three_member.chord"), filename="ws6b_cluster_three_member.chord",
        persona_executor=PersonaExecutor(_ws5b_p4_registry()),
    )
    print("three_member status:", result.status)
    if result.canonical_errors:
        dump("three_member canonical_errors", result.canonical_errors)
    acc = result.accumulated_outputs or {}
    dump("three_member stage_Deliberate", acc.get("stage_Deliberate"))
    dump("three_member stage_ScenaOutputs", acc.get("stage_ScenaOutputs"))


def probe_invalid_schema_member():
    from tests.unit.test_ws6a_cluster_dispatch import (
        _cluster_row, _run_cluster, _registry,
    )
    from chord.ir.effective_builder import AUTHORED_PERSONA_ARGUMENT_KEY

    bad_row = {
        "kind": "persona",
        "target": "BadSchema",
        "arguments": {
            AUTHORED_PERSONA_ARGUMENT_KEY: {
                "name": "BadSchema",
                "version": "1.0.0",
                "cognition": {},
                "config": {"io_schema": {"outputs": {"fields": {"x": 42}}}},
            }
        },
    }
    good = {
        "kind": "persona",
        "target": "Good",
        "arguments": {
            AUTHORED_PERSONA_ARGUMENT_KEY: {
                "name": "Good", "version": "1.0.0", "cognition": {}, "config": {},
            }
        },
    }
    result = _run_cluster([_cluster_row(), bad_row, good], PersonaExecutor(_registry()))
    print("invalid_schema status:", result.status)
    if result.errors:
        dump("invalid_schema stage errors", result.errors)
    dump("invalid_schema outputs", result.outputs)


def probe_missing_member():
    from tests.unit.test_ws6a_cluster_dispatch import _cluster_row, _run_cluster, _registry
    from chord.ir.effective_builder import AUTHORED_PERSONA_ARGUMENT_KEY

    no_carriage = {"kind": "persona", "target": "NoCarriage", "arguments": {}}
    good = {
        "kind": "persona",
        "target": "Good",
        "arguments": {
            AUTHORED_PERSONA_ARGUMENT_KEY: {
                "name": "Good", "version": "1.0.0", "cognition": {}, "config": {},
            }
        },
    }
    result = _run_cluster([_cluster_row(), no_carriage, good], PersonaExecutor(_registry()))
    print("missing_member status:", result.status)
    if result.errors:
        dump("missing_member stage errors", result.errors)
    dump("missing_member outputs", result.outputs)


def probe_invalid_identity():
    from tests.unit.test_ws6a_cluster_dispatch import _cluster_row, _run_cluster, _registry
    from chord.ir.effective_builder import AUTHORED_PERSONA_ARGUMENT_KEY

    bad_id = {
        "kind": "persona",
        "target": "NoName",
        "arguments": {
            AUTHORED_PERSONA_ARGUMENT_KEY: {
                "name": "", "version": "1.0.0", "cognition": {}, "config": {},
            }
        },
    }
    good = {
        "kind": "persona",
        "target": "Good",
        "arguments": {
            AUTHORED_PERSONA_ARGUMENT_KEY: {
                "name": "Good", "version": "1.0.0", "cognition": {}, "config": {},
            }
        },
    }
    result = _run_cluster([_cluster_row(), bad_id, good], PersonaExecutor(_registry()))
    print("invalid_identity status:", result.status)
    if result.errors:
        dump("invalid_identity stage errors", result.errors)
    dump("invalid_identity outputs", result.outputs)


if __name__ == "__main__":
    probe_typed()
    probe_downstream()
    probe_downstream_negref()
    probe_all_empty()
    probe_multiplicity()
    probe_dissent()
    probe_failed_member()
    probe_refusal()
    probe_three_member()
    probe_invalid_schema_member()
    probe_missing_member()
    probe_invalid_identity()
