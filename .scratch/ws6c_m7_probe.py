"""WS6-C M7 live-runner mock pre-validation probe (deterministic; zero live calls).

Pre-validates tests/fixtures/cluster/ws6c_cluster_live.chord plumbing before any
live invocation: aliased members, R-28 multiple-output materialisation,
unanimous/majority agreement, dissent evidence, alias-indexed downstream
binding, declared outputs, per-document journal identity, collective-result
journalling, and the all-refused governance-refusal route.
"""

import json
from pathlib import Path

from chorais.providers.adapter import (
    ProviderAdapter,
    ProviderRequest,
    ProviderResponse,
)
from chorais.providers.models import ProviderBackendCapabilities
from chorais.providers.registry import ProviderRegistry
from chorais.runtime.accepted_output_journal import (
    journals_for_execution_id,
    release_execution,
)
from chorais.runtime.persona_executor import PersonaExecutor
from tests.unit.test_ws5a_persona_e2e import (
    _SpyPersonaExecutor,
    run_mirror as run_e2e_mirror,
)
from tests.unit.test_ws5b_p4_e2e import _narrow_allowlist

SOURCE = Path("tests/fixtures/cluster/ws6c_cluster_live.chord").read_text()
EXECUTION_ID = "trace:WS6CClusterLive"
_SEEN: set[int] = set()

_SCRIPTED = {
    "Summariser": json.dumps(
        {"verdict": "approve", "statement": "mock approve statement", "confidence": 0.9}
    ),
    "Critic": json.dumps(
        {"verdict": "approve", "statement": "mock critic statement", "confidence": 0.8}
    ),
    "Explorer": json.dumps(
        [
            {"verdict": "approve", "argument": "branch one", "branch_id": "b1"},
            {"verdict": "approve", "argument": "branch two", "branch_id": "b2"},
        ]
    ),
    "Skeptic": json.dumps(
        {"verdict": "reject", "statement": "mock skeptic statement", "dissent": True}
    ),
    "Echo": "plain opaque echo text",
}


class _ScriptedAdapter(ProviderAdapter):
    def capabilities(self) -> ProviderBackendCapabilities:
        return ProviderBackendCapabilities(metadata={"provider": "scripted"})

    def invoke(self, request: ProviderRequest, context=None) -> ProviderResponse:
        persona = (request.metadata or {}).get("persona") or {}
        name = str(persona.get("name") or "")
        assert name in _SCRIPTED, f"no scripted output for persona {name!r}"
        return ProviderResponse(
            provider_name=request.provider_name,
            model_name="mock-model",
            output_text=_SCRIPTED[name],
            metadata={"provider": "scripted"},
        )


def _run(override):
    registry = ProviderRegistry()
    registry.register_backend("ollama", _ScriptedAdapter(), identity_version="1.0")
    spy = _SpyPersonaExecutor(inner=PersonaExecutor(registry))
    return run_e2e_mirror(
        SOURCE,
        filename="ws6c_cluster_live.chord",
        spy=spy,
        persona_context_override=override,
    )


def _dump(result, label):
    journals = [
        j for j in journals_for_execution_id(EXECUTION_ID) if id(j) not in _SEEN
    ]
    _SEEN.update(id(j) for j in journals)
    print(f"=== {label} ===")
    print("status:", result.status)
    print("termination:", getattr(result, "termination_reason", None))
    print("errors:", json.dumps(result.canonical_errors, default=str)[:3000])
    for event in result.trace:
        md = event.get("metadata") or {}
        if event.get("event_kind") == "stage_end" and "cluster_provenance" in md:
            prov = md["cluster_provenance"]
            print(
                "stage",
                md.get("stage_id"),
                "status:",
                prov.get("status"),
                "procedure:",
                (prov.get("agreement") or {}).get("procedure"),
                "result:",
                (prov.get("agreement") or {}).get("result"),
                "selected:",
                json.dumps(prov.get("selected"), default=str)[:300],
                "dissent:",
                json.dumps(prov.get("dissent"), default=str)[:300],
            )
    acc = result.accumulated_outputs or {}
    print("acc keys:", sorted(str(k) for k in acc))
    for key in sorted(str(k) for k in acc):
        if key.startswith("__"):
            continue
        print(f"acc[{key}] ->", json.dumps(acc[key], sort_keys=True, default=str)[:1500])
    for journal in journals:
        print("journal records:")
        for record in journal.records():
            print(
                "  record:",
                json.dumps(
                    {
                        "persona": record.persona_name,
                        "member_id": getattr(record, "member_id", None),
                        "output_index": getattr(record, "output_index", None),
                        "alias": getattr(record, "authored_alias", None),
                        "value": str(record.value)[:120],
                    },
                    sort_keys=True,
                ),
            )
        for cr in journal.collective_results():
            print(
                "  collective:",
                json.dumps(
                    {
                        "stage": cr.stage_id,
                        "procedure": cr.decision_procedure,
                        "selected": cr.result.get("selected"),
                        "member_aliases": [
                            r.get("authored_alias")
                            for r in cr.result.get("member_references", [])
                        ],
                    },
                    sort_keys=True,
                    default=str,
                ),
            )
    release_execution(EXECUTION_ID)


_dump(_run(None), "SCENARIO 1 — full plumbing (unanimous + majority + dissent + R-28)")
_dump(_run(_narrow_allowlist), "SCENARIO 2 — all-refused governance refusal")
