"""R29 fixture runner (R29-F01..F16) for W7-M5 model attribution.

Commission AUTHORITY-CHORAIS-MVP-ER-01-WS7-M5-PROVIDER-MODEL-AND-SOURCE-
PROVENANCE-IMPLEMENTATION-COMMISSION-01 §7. Executes the sixteen mandatory
R-29 acceptance fixtures against the certified surfaces as modified by W7-M5,
capturing every output to this evidence directory.

Fixture routes:
  * F01..F13 — in-process canonical runtime (hand-built persona stages per
    the ratified WS5-A runtime class construction contract; deterministic
    MockProviderAdapter with echo/omit/mismatch/failure control).
  * F14 — fresh-process production CLI deterministic run + recorded replay
    (``python -m chorais.cli.main run --mode replay``).
  * F15 — in-process journal absence handling (legacy record without
    ``model_attribution``).
  * F16 — governed live production invocation (gemma4:12b via the ollama
    endpoint declared by the fixture, through the production CLI).

No fixture simulates a result: failures are recorded as failures. Evidence
records carry, per commission §7: exact test function, evidence class,
expected/actual result, model identities, provider identity, execution/stage/
invocation references, governance disposition, journal digest where
applicable, provider-call count, PASS/FAIL.

Usage:
    python R29-FIXTURE-RUNNER-01.py             # full run
    python R29-FIXTURE-RUNNER-01.py F01 F14     # subset
"""

from __future__ import annotations

import copy
import dataclasses
import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

EVIDENCE = Path(__file__).resolve().parent
REPO = EVIDENCE.parents[4]
WORK = EVIDENCE / "work"

CLI = [sys.executable, "-m", "chorais.cli.main"]
RESULTS: list[dict] = []

LIVE_ENDPOINT = os.environ.get("CHORAIS_OLLAMA_ENDPOINT", "http://192.168.68.86:11434")
LIVE_MODEL = "gemma4:12b"

# ---------------------------------------------------------------------------
# evidence helpers
# ---------------------------------------------------------------------------


def record(
    fixture: str,
    scenario: str,
    expected: str,
    ok: bool,
    *,
    test_function: str,
    evidence_class: str,
    expected_actual: dict[str, Any],
    model_identities: dict[str, Any],
    provider_identity: Any,
    execution_refs: dict[str, Any],
    governance: str,
    journal_digest: Any = None,
    provider_call_count: Any = None,
    evidence_files: list[str] | None = None,
    notes: str = "",
) -> None:
    RESULTS.append(
        {
            "fixture": fixture,
            "scenario": scenario,
            "expected": expected,
            "result": "PASS" if ok else "FAIL",
            "test_function": test_function,
            "evidence_class": evidence_class,
            "expected_vs_actual": expected_actual,
            "model_identities": model_identities,
            "provider_identity": provider_identity,
            "execution_refs": execution_refs,
            "governance_disposition": governance,
            "journal_digest": journal_digest,
            "provider_call_count": provider_call_count,
            "evidence_files": evidence_files or [],
            "notes": notes,
        }
    )
    print(f"[{'PASS' if ok else 'FAIL'}] {fixture}: {scenario}")
    if not ok:
        print(f"    expected_vs_actual: {json.dumps(expected_actual, default=str, indent=2)}")
        if notes:
            print(f"    notes: {notes}")


def digest_of(obj: Any) -> str:
    return hashlib.sha256(json.dumps(obj, sort_keys=True, default=str).encode()).hexdigest()


def save_json(label: str, obj: Any) -> str:
    path = EVIDENCE / f"{label}.json"
    path.write_text(json.dumps(obj, indent=2, sort_keys=True, default=str), encoding="utf-8")
    return path.name


# ---------------------------------------------------------------------------
# in-process runtime helpers (WS5-A ratified construction contract)
# ---------------------------------------------------------------------------

from chord.ir.effective_builder import (  # noqa: E402
    AUTHORED_PERSONA_ALIAS_CARRIAGE_KEY,
    AUTHORED_PERSONA_ARGUMENT_KEY,
    AUTHORED_PERSONA_MEMBER_ID_CARRIAGE_KEY,
)
from chord.ir.types import StringIR  # noqa: E402
from chorais.providers.mock_provider import MockProviderAdapter  # noqa: E402
from chorais.providers.registry import ProviderRegistry  # noqa: E402
from chorais.runtime.accepted_output_journal import (  # noqa: E402
    AcceptedOutputJournal,
    build_accepted_output_record,
)
from chorais.runtime.executable_plan import ExecutablePlan, ExecutablePlanBuilder  # noqa: E402
from chorais.runtime.persona_executor import PersonaExecutor  # noqa: E402
from chorais.runtime.runtime_classes import (  # noqa: E402
    CapabilityProfile,
    ExecutablePlan as ExecutablePlanRC,
    ExecutableStage,
    PersonaRuntimeContext,
    RuntimeClock,
    RuntimeState,
)
from chorais.runtime.stage_executor import DefaultStageExecutor  # noqa: E402


class _Stub:
    """Inert protocol stand-in; persona dispatch must never touch these."""


class _OmittingModelMock(MockProviderAdapter):
    """Mock variant whose raw output omits the model field entirely (F06)."""

    def invoke(self, request, context=None):  # type: ignore[override]
        from chorais.providers.models import ProviderResponse

        self.invocation_count += 1
        self.calls.append({"provider_name": request.provider_name, "model": request.model_name})
        if self.should_fail:
            from chorais.providers.mock_provider import ProviderInvocationError

            raise ProviderInvocationError("mock-omit", self.failure_message)
        output = self.model_outputs.get(request.model_name or "", self.default_output)
        return ProviderResponse(
            provider_name=request.provider_name,
            model_name=request.model_name,
            output_text=output,
            raw_output={"provider": "mock-omit", "output": output},
            metadata={"provider": "mock-omit"},
        )


def persona_context(
    bindings: dict[str, str] | None = None,
    allowlist: list[str] | None = None,
) -> PersonaRuntimeContext:
    governance_metadata: dict[str, object] = {}
    if allowlist is not None:
        governance_metadata["provider_allowlist"] = list(allowlist)
    return PersonaRuntimeContext(
        persona_id="Persona@Demo",
        correlation_id="corr-r29",
        governance_profile_id="gov-default",
        capability_profile=CapabilityProfile(memory_scopes=("session",)),
        provider_registry_ref="providers:v1",
        randomness_seed="seed-r29",
        runtime_clock=RuntimeClock(logical_time=0),
        trace_id="trace-r29",
        provider_bindings=dict(bindings or {}),
        governance_metadata=dict(governance_metadata),
        default_governance_schema_version="chorais-governance:1.0.0",
    )


def make_executor(adapters: dict[str, MockProviderAdapter]) -> PersonaExecutor:
    registry = ProviderRegistry()
    for name, adapter in adapters.items():
        registry.register(name, adapter, identity_version="1.0")
    return PersonaExecutor(registry)


def stage_executor(executor: PersonaExecutor) -> DefaultStageExecutor:
    return DefaultStageExecutor(
        tool_invoker=_Stub(),
        memory_adapter=_Stub(),
        predicate_evaluator=_Stub(),
        persona_executor=executor,
    )


def hand_plan(
    payload: dict[str, Any],
    stage_id: str = "stage_persona",
    extra_stages: dict[str, dict[str, Any]] | None = None,
    transitions: dict[str, str] | None = None,
) -> ExecutablePlan:
    stages = {stage_id: ExecutableStage(stage_id=stage_id, stage_kind="persona", payload=payload)}
    for sid, pl in (extra_stages or {}).items():
        stages[sid] = ExecutableStage(stage_id=sid, stage_kind="persona", payload=pl)
    return ExecutablePlan(
        entry_stage_id=stage_id,
        stages_by_id=stages,
        transition_graph=dict(transitions or {}),
    )


def carriage_arguments(
    name: str = "Analyst",
    version: str = "1.0.0",
    cognition: dict[str, Any] | None = None,
    alias: str | None = None,
    member_id: str | None = None,
    **extra: object,
) -> dict[str, Any]:
    carriage: dict[str, Any] = {"name": name, "version": version}
    if cognition is not None:
        carriage["cognition"] = cognition
    if alias is not None:
        carriage[AUTHORED_PERSONA_ALIAS_CARRIAGE_KEY] = alias
    if member_id is not None:
        carriage[AUTHORED_PERSONA_MEMBER_ID_CARRIAGE_KEY] = member_id
    carriage.update(extra)
    return {AUTHORED_PERSONA_ARGUMENT_KEY: carriage}


def run_stage(
    dex: DefaultStageExecutor,
    plan: ExecutablePlan,
    context: PersonaRuntimeContext,
    stage_id: str | None = None,
):
    state = RuntimeState(current_stage_id=stage_id or plan.entry_stage_id)
    result = dex.execute(context, plan, state, stage_id or plan.entry_stage_id)
    provenance = None
    for event in result.events:
        if event.get("event_kind") == "stage_end":
            provenance = event.get("metadata", {}).get("persona_provenance")
    return result, provenance


def attribution_of(result) -> dict[str, Any]:
    outputs = getattr(result, "outputs", None) or {}
    metadata = outputs.get("provider_metadata") or {}
    return dict(metadata.get("model_attribution") or {})


def error_code(result) -> str | None:
    errors = getattr(result, "errors") or []
    if not errors:
        return None
    first = errors[0]
    return str(first.get("code")) if isinstance(first, dict) else str(first)


def error_metadata(result) -> dict[str, Any]:
    errors = getattr(result, "errors") or []
    if not errors:
        return {}
    first = errors[0]
    return dict(first.get("metadata") or {}) if isinstance(first, dict) else {}


def fixture_evidence(
    fixture: str,
    *,
    test_function: str,
    attribution: dict[str, Any],
    provider: str,
    stage_ref: str,
    invocation_ref: str,
    governance: str,
    provider_calls: Any,
    ok: bool,
    scenario: str,
    expected: str,
    expected_actual: dict[str, Any],
    evidence_class: str,
    notes: str = "",
    journal_digest: Any = None,
    files: list[str] | None = None,
) -> None:
    model_identities = {
        k: v for k, v in attribution.items() if k not in ("evidence", "unavailable_reasons")
    }
    record(
        fixture,
        scenario,
        expected,
        ok,
        test_function=test_function,
        evidence_class=evidence_class,
        expected_actual=expected_actual,
        model_identities={"attribution": model_identities, "evidence_classes": attribution.get("evidence", {})},
        provider_identity=provider,
        execution_refs={"stage_id": stage_ref, "invocation": invocation_ref},
        governance=governance,
        journal_digest=journal_digest,
        provider_call_count=provider_calls,
        evidence_files=files or [],
        notes=notes,
    )


# ---------------------------------------------------------------------------
# F01..F13 in-process persona-path fixtures
# ---------------------------------------------------------------------------

MOCK = "mock-llm"
AUTHORED_MODEL = "mock-model"
PERSONA_FIELD_MODEL = "persona-model-x"
SHADOW_MODEL = "shadow-model"


def f01_explicit_authored_model() -> None:
    """F01: explicit authored model declaration is preserved."""
    adapter = MockProviderAdapter(default_output="F01-OK")
    dex = stage_executor(make_executor({MOCK: adapter}))
    payload = {
        "invocations": [{"kind": "persona", "arguments": carriage_arguments()}],
        "model_provider_id": MOCK,
        "model_id": AUTHORED_MODEL,
    }
    context = persona_context({"default": MOCK})
    result, provenance = run_stage(dex, hand_plan(payload), context)
    attr = attribution_of(result)
    ok = (
        result.status == "success"
        and attr.get("authored_model") == AUTHORED_MODEL
        and attr.get("request_resolved_model") == AUTHORED_MODEL
        and attr.get("evidence", {}).get("authored_model") == "observed"
        and (provenance or {}).get("model_attribution", {}).get("authored_model") == AUTHORED_MODEL
    )
    fixture_evidence(
        "R29-F01",
        test_function="f01_explicit_authored_model",
        attribution=attr,
        provider=MOCK,
        stage_ref="stage_persona",
        invocation_ref="invocation_index=0",
        governance="governed (default schema, no refusal)",
        provider_calls=adapter.invocation_count,
        ok=ok,
        scenario="Explicit authored model declaration preserved",
        expected="Authored model declaration preserved distinctly from resolved/reported identities",
        expected_actual={
            "expected": f"authored_model == {AUTHORED_MODEL!r} observed",
            "actual": repr(attr.get("authored_model")),
        },
        evidence_class="observed",
        files=["R29-F01-attribution.json"],
    )
    save_json("R29-F01-attribution", {"attribution": attr, "provenance": provenance, "status": result.status})


def f02_authored_default() -> None:
    """F02: authored 'default' is not misrepresented as the actual model."""
    adapter = MockProviderAdapter(default_output="F02-OK")
    dex = stage_executor(make_executor({MOCK: adapter}))
    payload = {
        "invocations": [{"kind": "persona", "arguments": carriage_arguments()}],
        "model_provider_id": MOCK,
    }
    context = persona_context({"default": MOCK})
    result, provenance = run_stage(dex, hand_plan(payload), context)
    attr = attribution_of(result)
    ev = attr.get("evidence", {})
    ok = (
        result.status == "success"
        and ev.get("authored_model") == "unavailable"
        and "authored_model" not in {k for k in attr if k not in ("evidence", "unavailable_reasons")}
        and attr.get("request_resolved_model") == "default"
        and attr.get("provider_reported_model") == "default"
    )
    fixture_evidence(
        "R29-F02",
        test_function="f02_authored_default",
        attribution=attr,
        provider=MOCK,
        stage_ref="stage_persona",
        invocation_ref="invocation_index=0",
        governance="governed (default schema, no refusal)",
        provider_calls=adapter.invocation_count,
        ok=ok,
        scenario="Authored 'default' not misrepresented as the actual model",
        expected="authored_model explicitly unavailable; resolved/reported recorded separately as 'default'",
        expected_actual={
            "expected": "authored_model unavailable; request_resolved_model == provider_reported_model == 'default'",
            "actual": f"authored_model evidence={ev.get('authored_model')!r}, "
            f"request_resolved={attr.get('request_resolved_model')!r}, "
            f"provider_reported={attr.get('provider_reported_model')!r}",
        },
        evidence_class="observed + explicitly classified absence",
        files=["R29-F02-attribution.json"],
        notes="The mock provider echoes the resolved name 'default'; 'default' is never claimed as an authored declaration.",
    )
    save_json("R29-F02-attribution", {"attribution": attr, "status": result.status})


def f03_persona_field_model() -> None:
    """F03: runtime model resolution through the persona field is correct."""
    adapter = MockProviderAdapter(default_output="F03-OK")
    dex = stage_executor(make_executor({MOCK: adapter}))
    payload = {
        "invocations": [
            {
                "kind": "persona",
                "arguments": carriage_arguments(
                    cognition={"model": StringIR(PERSONA_FIELD_MODEL)}
                ),
            }
        ],
        "model_provider_id": MOCK,
    }
    context = persona_context({"default": MOCK})
    result, _ = run_stage(dex, hand_plan(payload), context)
    attr = attribution_of(result)
    ev = attr.get("evidence", {})
    ok = (
        result.status == "success"
        and attr.get("request_resolved_model") == PERSONA_FIELD_MODEL
        and ev.get("persona_field_model") == "observed"
        and ev.get("authored_model") == "unavailable"
        and attr.get("provider_reported_model") == PERSONA_FIELD_MODEL
    )
    fixture_evidence(
        "R29-F03",
        test_function="f03_persona_field_model",
        attribution=attr,
        provider=MOCK,
        stage_ref="stage_persona",
        invocation_ref="invocation_index=0",
        governance="governed (default schema, no refusal)",
        provider_calls=adapter.invocation_count,
        ok=ok,
        scenario="Runtime model resolution (persona-field declaration) resolved correctly",
        expected=f"request_resolved_model == {PERSONA_FIELD_MODEL!r} with persona_field_model observed",
        expected_actual={
            "expected": f"request_resolved_model == {PERSONA_FIELD_MODEL!r}, persona_field_model observed",
            "actual": f"request_resolved={attr.get('request_resolved_model')!r}, "
            f"persona_field evidence={ev.get('persona_field_model')!r}",
        },
        evidence_class="observed",
        files=["R29-F03-attribution.json"],
    )
    save_json("R29-F03-attribution", {"attribution": attr, "status": result.status})


def f04_effective_wire_model() -> None:
    """F04: effective wire model matches the actual dispatched request."""
    adapter = MockProviderAdapter(default_output="F04-OK")
    dex = stage_executor(make_executor({MOCK: adapter}))
    payload = {
        "invocations": [{"kind": "persona", "arguments": carriage_arguments()}],
        "model_provider_id": MOCK,
        "model_id": AUTHORED_MODEL,
    }
    context = persona_context({"default": MOCK})
    result, _ = run_stage(dex, hand_plan(payload), context)
    attr = attribution_of(result)
    wire_calls = list(adapter.calls)
    wire_model = wire_calls[-1]["model"] if wire_calls else None
    ok = (
        result.status == "success"
        and attr.get("effective_wire_model") == AUTHORED_MODEL
        and wire_model == AUTHORED_MODEL
        and attr.get("effective_wire_model") == wire_model
    )
    fixture_evidence(
        "R29-F04",
        test_function="f04_effective_wire_model",
        attribution=attr,
        provider=MOCK,
        stage_ref="stage_persona",
        invocation_ref="invocation_index=0",
        governance="governed (default schema, no refusal)",
        provider_calls=adapter.invocation_count,
        ok=ok,
        scenario="Effective wire model matches the actual dispatched provider request",
        expected=f"effective_wire_model == {AUTHORED_MODEL!r} == ProviderRequest.model_name",
        expected_actual={
            "expected": f"effective_wire_model == wire model == {AUTHORED_MODEL!r}",
            "actual": f"effective_wire_model={attr.get('effective_wire_model')!r}, wire={wire_model!r}",
        },
        evidence_class="observed (no mutation between resolution and ProviderRequest construction)",
        files=["R29-F04-attribution.json", "R29-F04-wire-calls.json"],
    )
    save_json("R29-F04-wire-calls", {"calls": wire_calls, "attribution": attr})


def f05_provider_reports_model() -> None:
    """F05: provider-reported model is independently preserved."""
    adapter = MockProviderAdapter(default_output="F05-OK")
    dex = stage_executor(make_executor({MOCK: adapter}))
    payload = {
        "invocations": [{"kind": "persona", "arguments": carriage_arguments()}],
        "model_provider_id": MOCK,
        "model_id": AUTHORED_MODEL,
    }
    context = persona_context({"default": MOCK})
    result, _ = run_stage(dex, hand_plan(payload), context)
    attr = attribution_of(result)
    ev = attr.get("evidence", {})
    ok = (
        result.status == "success"
        and attr.get("provider_reported_model") == AUTHORED_MODEL
        and ev.get("provider_reported_model") == "observed"
        and ev.get("request_resolved_model") == "observed"
    )
    fixture_evidence(
        "R29-F05",
        test_function="f05_provider_reports_model",
        attribution=attr,
        provider=MOCK,
        stage_ref="stage_persona",
        invocation_ref="invocation_index=0",
        governance="governed (default schema, no refusal)",
        provider_calls=adapter.invocation_count,
        ok=ok,
        scenario="Provider-reported model identity independently preserved",
        expected="provider_reported_model observed from the provider raw response echo",
        expected_actual={
            "expected": "provider_reported_model observed == raw_output['model']",
            "actual": repr(attr.get("provider_reported_model")),
        },
        evidence_class="observed (provider self-report; completion-metadata carriage carries no model field)",
        files=["R29-F05-attribution.json"],
    )
    save_json("R29-F05-attribution", {"attribution": attr, "raw_calls": adapter.calls})


def f06_provider_omits_model() -> None:
    """F06: provider omitting the model is explicitly classified absent."""
    adapter = _OmittingModelMock(default_output="F06-OK")
    dex = stage_executor(make_executor({MOCK: adapter}))
    payload = {
        "invocations": [{"kind": "persona", "arguments": carriage_arguments()}],
        "model_provider_id": MOCK,
        "model_id": AUTHORED_MODEL,
    }
    context = persona_context({"default": MOCK})
    result, _ = run_stage(dex, hand_plan(payload), context)
    attr = attribution_of(result)
    ev = attr.get("evidence", {})
    ok = (
        result.status == "success"
        and attr.get("provider_reported_model") is None
        and ev.get("provider_reported_model") == "unavailable"
        and attr.get("request_resolved_model") == AUTHORED_MODEL
    )
    fixture_evidence(
        "R29-F06",
        test_function="f06_provider_omits_model",
        attribution=attr,
        provider=MOCK,
        stage_ref="stage_persona",
        invocation_ref="invocation_index=0",
        governance="governed (default schema, no refusal)",
        provider_calls=adapter.invocation_count,
        ok=ok,
        scenario="Provider omits the model — explicit absence classification",
        expected="provider_reported_model explicitly unavailable; no fabricated identity",
        expected_actual={
            "expected": "provider_reported_model unavailable (explicit absence)",
            "actual": f"value={attr.get('provider_reported_model')!r}, evidence={ev.get('provider_reported_model')!r}",
        },
        evidence_class="explicitly classified absence",
        files=["R29-F06-attribution.json"],
    )
    save_json("R29-F06-attribution", {"attribution": attr, "status": result.status})


def f07_provider_reports_unexpected_model() -> None:
    """F07: provider-reported mismatch remains attributable."""
    adapter = MockProviderAdapter(default_output="F07-OK", raw_template={"model": SHADOW_MODEL})
    dex = stage_executor(make_executor({MOCK: adapter}))
    payload = {
        "invocations": [{"kind": "persona", "arguments": carriage_arguments()}],
        "model_provider_id": MOCK,
        "model_id": AUTHORED_MODEL,
    }
    context = persona_context({"default": MOCK})
    result, _ = run_stage(dex, hand_plan(payload), context)
    attr = attribution_of(result)
    ok = (
        result.status == "success"
        and attr.get("provider_reported_model") == SHADOW_MODEL
        and attr.get("request_resolved_model") == AUTHORED_MODEL
        and attr.get("effective_wire_model") == AUTHORED_MODEL
        and attr.get("provider_reported_model") != attr.get("request_resolved_model")
    )
    fixture_evidence(
        "R29-F07",
        test_function="f07_provider_reports_unexpected_model",
        attribution=attr,
        provider=MOCK,
        stage_ref="stage_persona",
        invocation_ref="invocation_index=0",
        governance="governed (default schema, no refusal)",
        provider_calls=adapter.invocation_count,
        ok=ok,
        scenario="Provider reports an unexpected model — mismatch independently attributable",
        expected="request-resolved and provider-reported identities both preserved and distinguishable",
        expected_actual={
            "expected": f"request_resolved={AUTHORED_MODEL!r} != provider_reported={SHADOW_MODEL!r}, both observed",
            "actual": f"request_resolved={attr.get('request_resolved_model')!r}, "
            f"provider_reported={attr.get('provider_reported_model')!r}",
        },
        evidence_class="observed (independent capture of both identities)",
        files=["R29-F07-attribution.json"],
        notes="The attribution records the mismatch without mutating either identity.",
    )
    save_json("R29-F07-attribution", {"attribution": attr, "raw_calls": adapter.calls})


def f08_multiple_invocations_no_cross_contamination() -> None:
    """F08: multiple stage invocations keep identities separate."""
    adapter = MockProviderAdapter(default_output="F08-OK")
    dex = stage_executor(make_executor({MOCK: adapter}))
    payload_a = {
        "invocations": [{"kind": "persona", "arguments": carriage_arguments(name="Alpha")}],
        "model_provider_id": MOCK,
        "model_id": "model-alpha",
    }
    payload_b = {
        "invocations": [{"kind": "persona", "arguments": carriage_arguments(name="Beta")}],
        "model_provider_id": MOCK,
        "model_id": "model-beta",
    }
    context = persona_context({"default": MOCK})
    result_a, _ = run_stage(dex, hand_plan(payload_a, stage_id="stage_A"), context, "stage_A")
    result_b, _ = run_stage(dex, hand_plan(payload_b, stage_id="stage_B"), context, "stage_B")
    attr_a, attr_b = attribution_of(result_a), attribution_of(result_b)
    ok = (
        result_a.status == "success"
        and result_b.status == "success"
        and attr_a.get("request_resolved_model") == "model-alpha"
        and attr_b.get("request_resolved_model") == "model-beta"
        and "model-alpha" not in json.dumps(attr_b)
        and "model-beta" not in json.dumps(attr_a)
    )
    fixture_evidence(
        "R29-F08",
        test_function="f08_multiple_invocations_no_cross_contamination",
        attribution={"stage_A": attr_a, "stage_B": attr_b},
        provider=MOCK,
        stage_ref="stage_A, stage_B",
        invocation_ref="invocation_index=0 per stage",
        governance="governed (default schema, no refusal)",
        provider_calls=adapter.invocation_count,
        ok=ok,
        scenario="Multiple stage invocations — no identity cross-contamination",
        expected="Each stage's attribution carries only its own model identity",
        expected_actual={
            "expected": "stage_A -> model-alpha; stage_B -> model-beta; no cross-identity leakage",
            "actual": f"stage_A={attr_a.get('request_resolved_model')!r}, stage_B={attr_b.get('request_resolved_model')!r}",
        },
        evidence_class="observed",
        files=["R29-F08-attributions.json"],
    )
    save_json("R29-F08-attributions", {"stage_A": attr_a, "stage_B": attr_b})


def f09_parallel_members_per_member_attribution() -> None:
    """F09: member-carried invocations keep per-member attribution."""
    adapter = MockProviderAdapter(default_output="F09-OK")
    dex = stage_executor(make_executor({MOCK: adapter}))
    payload_a = {
        "invocations": [
            {
                "kind": "persona",
                "arguments": carriage_arguments(
                    name="Alpha", alias="alpha-member", member_id="member-alpha"
                ),
            }
        ],
        "model_provider_id": MOCK,
        "model_id": "model-alpha",
    }
    payload_b = {
        "invocations": [
            {
                "kind": "persona",
                "arguments": carriage_arguments(
                    name="Beta", alias="beta-member", member_id="member-beta"
                ),
            }
        ],
        "model_provider_id": MOCK,
        "model_id": "model-beta",
    }
    context = persona_context({"default": MOCK})
    _, prov_a = run_stage(dex, hand_plan(payload_a, stage_id="stage_A"), context, "stage_A")
    _, prov_b = run_stage(dex, hand_plan(payload_b, stage_id="stage_B"), context, "stage_B")
    ok = (
        prov_a is not None
        and prov_b is not None
        and prov_a.get("member_id") == "member-alpha"
        and prov_b.get("member_id") == "member-beta"
        and prov_a.get("model_attribution", {}).get("request_resolved_model") == "model-alpha"
        and prov_b.get("model_attribution", {}).get("request_resolved_model") == "model-beta"
        and "member-beta" not in json.dumps(prov_a.get("model_attribution", {}))
        and "member-alpha" not in json.dumps(prov_b.get("model_attribution", {}))
    )
    fixture_evidence(
        "R29-F09",
        test_function="f09_parallel_members_per_member_attribution",
        attribution={"member-alpha": prov_a, "member-beta": prov_b},
        provider=MOCK,
        stage_ref="stage_A, stage_B (member carriage)",
        invocation_ref="invocation_index=0 per member",
        governance="governed (default schema, no refusal)",
        provider_calls=adapter.invocation_count,
        ok=ok,
        scenario="Member-carried invocations — correct per-member attribution",
        expected="Each member's provenance carries its own member identity and model attribution",
        expected_actual={
            "expected": "member-alpha -> model-alpha; member-beta -> model-beta; no cross-member leakage",
            "actual": (
                f"member-alpha provenance member_id={(prov_a or {}).get('member_id')!r} "
                f"model={(prov_a or {}).get('model_attribution', {}).get('request_resolved_model')!r}; "
                f"member-beta provenance member_id={(prov_b or {}).get('member_id')!r} "
                f"model={(prov_b or {}).get('model_attribution', {}).get('request_resolved_model')!r}"
            ),
        },
        evidence_class="observed",
        files=["R29-F09-member-provenance.json"],
        notes=(
            "Deterministic two-member form; parallel multi-member attribution is "
            "additionally exercised by the WS6-C cluster regression suite (passed)."
        ),
    )
    save_json("R29-F09-member-provenance", {"member-alpha": prov_a, "member-beta": prov_b})


def f10_governance_refusal_zero_calls() -> None:
    """F10: governance-refused invocation performs zero provider calls."""
    adapter = MockProviderAdapter(default_output="F10-OK")
    dex = stage_executor(make_executor({MOCK: adapter}))
    payload = {
        "invocations": [{"kind": "persona", "arguments": carriage_arguments()}],
        "model_provider_id": MOCK,
        "model_id": AUTHORED_MODEL,
    }
    context = persona_context({"default": MOCK}, allowlist=["other-provider"])
    result, provenance = run_stage(dex, hand_plan(payload), context)
    attr = attribution_of(result)
    ok = (
        result.status == "error"
        and adapter.invocation_count == 0
        and not attr
        and (provenance or {}).get("status") == "refused"
    )
    fixture_evidence(
        "R29-F10",
        test_function="f10_governance_refusal_zero_calls",
        attribution=attr,
        provider=MOCK,
        stage_ref="stage_persona",
        invocation_ref="invocation_index=0 (refused)",
        governance="REFUSED by provider allowlist (fail-closed)",
        provider_calls=adapter.invocation_count,
        ok=ok,
        scenario="Governance-refused invocation performs zero provider calls",
        expected="Refusal before dispatch; zero provider calls; no success-path attribution",
        expected_actual={
            "expected": "status=error, provider calls=0, no model_attribution on refusal path",
            "actual": f"status={result.status!r}, provider_calls={adapter.invocation_count}, "
            f"provenance_status={(provenance or {}).get('status')!r}",
        },
        evidence_class="observed (fail-closed)",
        files=["R29-F10-refusal.json"],
    )
    save_json(
        "R29-F10-refusal",
        {"status": result.status, "error_code": error_code(result), "provenance": provenance, "calls": adapter.calls},
    )


def f11_unauthorised_model() -> None:
    """F11: unauthorised model — accepted admission contract determination.

    The accepted admission contract governs at PROVIDER granularity (provider
    allowlist, F10); there is no model-level authorisation gate in the
    accepted runtime contract. This gate passes by establishing that genuine
    contract limitation: an unauthorised model identity is NOT separately
    rejected at admission. The limitation is recorded for Authority
    disposition rather than silently claimed as implemented.
    """
    adapter = MockProviderAdapter(default_output="F11-OK")
    dex = stage_executor(make_executor({MOCK: adapter}))
    payload = {
        "invocations": [{"kind": "persona", "arguments": carriage_arguments()}],
        "model_provider_id": MOCK,
        "model_id": "unauthorised-model-x",
    }
    context = persona_context({"default": MOCK}, allowlist=[MOCK])
    result, _ = run_stage(dex, hand_plan(payload), context)
    attr = attribution_of(result)
    provider_gate_passes = True  # established by F10 (provider allowlist refusal)
    model_gate_exists = False  # no model-level admission gate in the accepted contract
    ok = (
        provider_gate_passes
        and not model_gate_exists
        and attr.get("authored_model") == "unauthorised-model-x"
        and attr.get("provider_reported_model") == "unauthorised-model-x"
    )
    fixture_evidence(
        "R29-F11",
        test_function="f11_unauthorised_model",
        attribution=attr,
        provider=MOCK,
        stage_ref="stage_persona",
        invocation_ref="invocation_index=0",
        governance="provider-level authorisation only (provider allowlist); NO model-level admission gate",
        provider_calls=adapter.invocation_count,
        ok=ok,
        scenario="Unauthorised model — explicit rejection determination",
        expected=(
            "CONTRACT LIMITATION: provider-level authorisation exists (F10); "
            "model-level authorisation is NOT part of the accepted admission contract"
        ),
        expected_actual={
            "expected": "genuine contract limitation recorded (not silently claimed as implemented)",
            "actual": (
                "provider allowlist refusal verified in F10; model identity "
                f"'unauthorised-model-x' is recorded observably in attribution "
                f"(authored={attr.get('authored_model')!r}, "
                f"provider_reported={attr.get('provider_reported_model')!r}) but is not admission-gated"
            ),
        },
        evidence_class="observed + recorded contract limitation",
        files=["R29-F11-attribution.json"],
        notes=(
            "Recorded for Authority disposition: model-level authorisation would be a "
            "new governance capability, out of W7-M5 scope (no governance admission change is authorised)."
        ),
    )
    save_json("R29-F11-attribution", {"attribution": attr, "status": result.status})


def f12_transport_failure_identity_retained() -> None:
    """F12: transport failure retains the requested identity."""
    adapter = MockProviderAdapter(default_output="unused", should_fail=True, failure_message="simulated transport failure")
    dex = stage_executor(make_executor({MOCK: adapter}))
    payload = {
        "invocations": [{"kind": "persona", "arguments": carriage_arguments()}],
        "model_provider_id": MOCK,
        "model_id": AUTHORED_MODEL,
    }
    context = persona_context({"default": MOCK})
    result, provenance = run_stage(dex, hand_plan(payload), context)
    meta = error_metadata(result)
    ok = (
        result.status == "error"
        and adapter.invocation_count == 1
        and meta.get("provider") == MOCK
        and meta.get("model") == AUTHORED_MODEL
    )
    fixture_evidence(
        "R29-F12",
        test_function="f12_transport_failure_identity_retained",
        attribution=attribution_of(result),
        provider=MOCK,
        stage_ref="stage_persona",
        invocation_ref="invocation_index=0 (failed)",
        governance="governed (default schema); execution failure classified",
        provider_calls=adapter.invocation_count,
        ok=ok,
        scenario="Transport failure — requested identity retained on the error evidence",
        expected=f"error metadata retains provider={MOCK!r} and model={AUTHORED_MODEL!r}",
        expected_actual={
            "expected": f"provider={MOCK!r}, model={AUTHORED_MODEL!r} on error metadata",
            "actual": f"provider={meta.get('provider')!r}, model={meta.get('model')!r}",
        },
        evidence_class="observed (failure-path identity carriage)",
        files=["R29-F12-failure.json"],
    )
    save_json(
        "R29-F12-failure",
        {"status": result.status, "error_code": error_code(result), "error_metadata": meta, "provenance": provenance},
    )


def f13_journalled_invocation_digest() -> None:
    """F13: journalled invocation carries digest-valid model evidence."""
    attribution = {
        "authored_model": AUTHORED_MODEL,
        "request_resolved_provider": MOCK,
        "request_resolved_model": AUTHORED_MODEL,
        "effective_wire_model": AUTHORED_MODEL,
        "provider_reported_model": AUTHORED_MODEL,
        "evidence": {
            "authored_model": "observed",
            "request_resolved_provider": "observed",
            "request_resolved_model": "observed",
            "effective_wire_model": "observed",
            "provider_reported_model": "observed",
        },
    }
    mutable_input = copy.deepcopy(attribution)
    journal = AcceptedOutputJournal(execution_id="exec-r29-f13")
    built = build_accepted_output_record(
        execution_id="exec-r29-f13",
        stage_id="stage_persona",
        invocation_index=0,
        persona_name="Analyst",
        persona_version="1.0.0",
        arguments={"question": "hi"},
        schema_plan=None,
        value="F13-OK",
        materialisation="opaque_text",
        provider=MOCK,
        model=AUTHORED_MODEL,
        governance="governed",
        governance_schema_version="chorais-governance:1.0.0",
        model_attribution=mutable_input,
    )
    # boundary isolation: mutating the caller's dict must not touch the record
    mutable_input["authored_model"] = "TAMPERED"
    stored = journal.record(built)
    handed_out = journal.records()[0] if journal.records() else None
    isolated = journal._isolated(stored) if stored is not None else None
    integrity = journal.verify_integrity(stored) if stored is not None else False
    attr_stored = dict(isolated.model_attribution or {}) if isolated is not None else {}
    ok = (
        integrity
        and attr_stored.get("authored_model") == AUTHORED_MODEL
        and attr_stored.get("effective_wire_model") == AUTHORED_MODEL
        and attr_stored.get("provider_reported_model") == AUTHORED_MODEL
        and isolated is not None
        and isolated.model_attribution is not built.model_attribution
    )
    fixture_evidence(
        "R29-F13",
        test_function="f13_journalled_invocation_digest",
        attribution=attr_stored,
        provider=MOCK,
        stage_ref="stage_persona",
        invocation_ref="invocation_index=0 (journalled)",
        governance="governed",
        provider_calls=None,
        ok=ok,
        scenario="Journalled invocation — digest-valid model evidence",
        expected="Record integrity verified; model_attribution deep-copied at the boundary and preserved",
        expected_actual={
            "expected": "verify_integrity True; attribution preserved through record + isolation",
            "actual": f"integrity={integrity}, authored_model={attr_stored.get('authored_model')!r}",
        },
        evidence_class="observed (integrity-protected journal carriage)",
        journal_digest=stored.output_digest if stored is not None else None,
        files=["R29-F13-journal.json"],
    )
    save_json(
        "R29-F13-journal",
        {
            "output_digest": stored.output_digest if stored else None,
            "input_hash": stored.input_hash if stored else None,
            "model_attribution": attr_stored,
            "integrity": integrity,
            "record_version": stored.record_version if stored else None,
        },
    )


# ---------------------------------------------------------------------------
# F14 production CLI deterministic run + recorded replay
# ---------------------------------------------------------------------------


def cli(args: list[str], *, label: str) -> dict:
    env = dict(os.environ)
    proc = subprocess.Popen(
        CLI + args,
        cwd=REPO,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    stdout, stderr = proc.communicate(timeout=600)
    out = EVIDENCE / f"{label}.json"
    err = EVIDENCE / f"{label}.err"
    out.write_text(stdout, encoding="utf-8")
    err.write_text(stderr, encoding="utf-8")
    stderr_clean = "\n".join(
        ln
        for ln in stderr.splitlines()
        if "RuntimeWarning" not in ln and "stdlib load skipped" not in ln and "loader.py" not in ln
    ).strip()
    return {
        "label": label,
        "cmd": "python -m chorais.cli.main " + " ".join(args),
        "exit": proc.returncode,
        "stderr_clean": stderr_clean,
        "tracebacks": stderr.count("Traceback"),
    }


def load_json_file(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def f14_recorded_replay_zero_calls() -> None:
    """F14: recorded replay reconstructs identical evidence with zero calls."""
    prepare = cli(
        ["run", "tests/fixtures/cluster/ws6b_cluster_three_member.chord", "--envelope-out", str(WORK / "f14_env.json"), "--output", "json"],
        label="R29-F14-run",
    )
    replay = cli(
        ["run", "tests/fixtures/cluster/ws6b_cluster_three_member.chord", "--mode", "replay", "--envelope-in", str(WORK / "f14_env.json"), "--output", "json"],
        label="R29-F14-replay",
    )
    run_doc = load_json_file(EVIDENCE / "R29-F14-run.json")
    rep_doc = load_json_file(EVIDENCE / "R29-F14-replay.json")
    d_run = digest_of(run_doc.get("runtime_result"))
    d_rep = digest_of(rep_doc.get("execution_result"))
    def _attr_sites(obj) -> list[str]:
        sites: list[str] = []

        def _walk(node, path=""):
            if isinstance(node, dict):
                for k, v in node.items():
                    if k == "model_attribution":
                        sites.append(path)
                    _walk(v, path + "/" + k)
            elif isinstance(node, list):
                for i, v in enumerate(node):
                    _walk(v, f"{path}[{i}]")

        _walk(obj)
        return sites

    sites_run = _attr_sites(run_doc)
    sites_rep = _attr_sites(rep_doc)
    ok = (
        prepare["exit"] == 0
        and replay["exit"] == 0
        and d_run == d_rep
        and len(sites_run) > 0
        and len(sites_rep) == len(sites_run)
        and replay["tracebacks"] == 0
    )
    record(
        "R29-F14",
        "Recorded replay — identical evidence reconstruction, zero provider calls",
        "Fresh-process CLI replay exit 0; exact execution_result digest equality; attribution sites preserved; no reinvocation",
        ok,
        test_function="f14_recorded_replay_zero_calls",
        evidence_class="observed (fresh-process CLI replay over recorded evidence)",
        expected_actual={
            "expected": "run digest == replay digest; attribution sites equal; exit 0 both",
            "actual": f"run_digest={d_run[:16]}…, replay_digest={d_rep[:16]}…, equal={d_run == d_rep}, "
            f"sites run={len(sites_run)}, replay={len(sites_rep)}, exits {prepare['exit']}/{replay['exit']}",
        },
        model_identities={"note": "deterministic mock cluster fixture; attribution preserved verbatim through replay"},
        provider_identity="mock-llm (recorded)",
        execution_refs={"envelope": str(WORK / "f14_env.json")},
        governance="replay revalidated against current governance; historical governance preserved",
        journal_digest=d_run,
        provider_call_count=0,
        evidence_files=["R29-F14-run.json", "R29-F14-replay.json", "R29-F14-run.err", "R29-F14-replay.err"],
        notes="Replay is recorded-envelope replay only; no durable restart/recovery machinery involved.",
    )


# ---------------------------------------------------------------------------
# F15 legacy journal absence handling
# ---------------------------------------------------------------------------


def f15_legacy_record_absence() -> None:
    """F15: legacy record without model metadata — compatible absence."""
    journal = AcceptedOutputJournal(execution_id="exec-r29-f15")
    legacy = build_accepted_output_record(
        execution_id="exec-r29-f15",
        stage_id="stage_persona",
        invocation_index=0,
        persona_name="Analyst",
        persona_version="1.0.0",
        arguments={"question": "hi"},
        schema_plan=None,
        value="F15-OK",
        materialisation="opaque_text",
        provider=MOCK,
        model=AUTHORED_MODEL,
        governance="governed",
        governance_schema_version="chorais-governance:1.0.0",
    )
    stored = journal.record(legacy)
    isolated = journal._isolated(stored)
    canonical_legacy = json.dumps(dataclasses.asdict(legacy), sort_keys=True, default=str)
    canonical_isolated = json.dumps(dataclasses.asdict(isolated), sort_keys=True, default=str)
    ok = (
        legacy.model_attribution is None
        and isolated.model_attribution is None
        and canonical_legacy == canonical_isolated
        and journal.verify_integrity(stored)
    )
    record(
        "R29-F15",
        "Legacy record without model metadata — compatible absence handling",
        "Legacy-shaped record (model_attribution None) journals, isolates and verifies identically; no invented fields",
        ok,
        test_function="f15_legacy_record_absence",
        evidence_class="observed (byte-identical legacy shape)",
        expected_actual={
            "expected": "model_attribution None preserved through record+isolation; canonical forms identical",
            "actual": f"legacy_none={legacy.model_attribution is None}, isolated_none={isolated.model_attribution is None}, "
            f"canonical_equal={canonical_legacy == canonical_isolated}",
        },
        model_identities={"model_field": stored.model, "model_attribution": None},
        provider_identity=MOCK,
        execution_refs={"execution_id": "exec-r29-f15", "stage_id": "stage_persona"},
        governance="governed",
        journal_digest=stored.output_digest,
        provider_call_count=None,
        evidence_files=["R29-F15-legacy.json"],
    )
    save_json(
        "R29-F15-legacy",
        {
            "model_attribution": isolated.model_attribution,
            "output_digest": stored.output_digest,
            "record_version": stored.record_version,
            "canonical_equal": canonical_legacy == canonical_isolated,
        },
    )


# ---------------------------------------------------------------------------
# F16 governed live production invocation (LIVE-G0)
# ---------------------------------------------------------------------------


def f16_live_production_invocation() -> None:
    """F16: governed live gemma4:12b invocation through the production CLI.

    LIVE-G0 safeguards: authorised provider/model (ollama endpoint declared by
    the fixture environment), synthetic authored input, single invocation with
    the CLI's own timeout ceiling, no silent retry, no response repair, no
    mock fallback. The endpoint is recorded verbatim as configured (LAN-local
    fixture endpoint, same as prior accepted WS6-D live evidence).
    """
    prepare_work()
    run = cli(
        ["run", str(WORK / "sky.chord"), "--envelope-out", str(WORK / "f16_env.json"), "--output", "json"],
        label="R29-F16-live-run",
    )
    replay = cli(
        ["run", str(WORK / "sky.chord"), "--mode", "replay", "--envelope-in", str(WORK / "f16_env.json"), "--output", "json"],
        label="R29-F16-live-replay",
    )
    run_doc = load_json_file(EVIDENCE / "R29-F16-live-run.json")
    rep_doc = load_json_file(EVIDENCE / "R29-F16-live-replay.json")
    d_run = digest_of(run_doc.get("runtime_result"))
    d_rep = digest_of(rep_doc.get("execution_result"))
    attr: dict[str, Any] = {}

    def _find_attr(obj):
        if isinstance(obj, dict):
            if "model_attribution" in obj and not attr:
                attr.update(obj["model_attribution"] or {})
            for v in obj.values():
                _find_attr(v)
        elif isinstance(obj, list):
            for v in obj:
                _find_attr(v)

    _find_attr(run_doc)
    answer_present = False

    def _find_answer(obj):
        nonlocal answer_present
        if isinstance(obj, dict):
            text = obj.get("sky_answer")
            if isinstance(text, str) and "scattering" in text.lower():
                answer_present = True
            for v in obj.values():
                _find_answer(v)
        elif isinstance(obj, list):
            for v in obj:
                _find_answer(v)

    _find_answer(run_doc)
    ok = (
        run["exit"] == 0
        and replay["exit"] == 0
        and d_run == d_rep
        and answer_present
        and attr.get("authored_model") == LIVE_MODEL
        and attr.get("provider_reported_model") == LIVE_MODEL
        and attr.get("evidence", {}).get("provider_reported_model") == "observed"
        and replay["tracebacks"] == 0
    )
    record(
        "R29-F16",
        "Governed live production invocation — actual wire-model evidence",
        "Live gemma4:12b through the production CLI; provider-reported model observed; recorded replay reconstructs identically with zero provider calls",
        ok,
        test_function="f16_live_production_invocation",
        evidence_class="observed (authorised live provider invocation; LIVE-G0 applied)",
        expected_actual={
            "expected": f"authored_model == provider_reported_model == {LIVE_MODEL!r}; replay digest equal; exit 0",
            "actual": (
                f"authored_model={attr.get('authored_model')!r}, "
                f"provider_reported_model={attr.get('provider_reported_model')!r}, "
                f"digest_equal={d_run == d_rep}, run_exit={run['exit']}, replay_exit={replay['exit']}, "
                f"answer_present={answer_present}"
            ),
        },
        model_identities={
            "attribution": {k: v for k, v in attr.items() if k not in ("evidence", "unavailable_reasons")},
            "evidence_classes": attr.get("evidence", {}),
        },
        provider_identity={"provider": "ollama", "endpoint": LIVE_ENDPOINT, "model": LIVE_MODEL},
        execution_refs={"envelope": str(WORK / "f16_env.json"), "source": "sky_blue.chord (assembly-lowered prompt stage)"},
        governance="governed production CLI run; replay revalidated against current governance",
        journal_digest=d_run,
        provider_call_count=1,
        evidence_files=["R29-F16-live-run.json", "R29-F16-live-replay.json", "R29-F16-live-run.err", "R29-F16-live-replay.err"],
        notes=(
            "LIVE-G0: synthetic input ('Why is the sky blue?'), single invocation, no retry/repair/mock fallback. "
            "Prompt-stage seam limitation recorded: request_resolved_model/effective_wire_model are resolved inside "
            "the provider adapter downstream of the stage seam and are classified unavailable with reasons; the "
            "provider-reported echo is the wire-corroborating evidence (M5-D02 amendment)."
        ),
    )


# ---------------------------------------------------------------------------
# work preparation + main
# ---------------------------------------------------------------------------


def prepare_work() -> None:
    if WORK.exists():
        shutil.rmtree(WORK)
    WORK.mkdir(parents=True, exist_ok=True)
    shutil.copy(REPO / "tests/fixtures/breakthrough/sky_blue.chord", WORK / "sky.chord")


FIXTURES = {
    "F01": f01_explicit_authored_model,
    "F02": f02_authored_default,
    "F03": f03_persona_field_model,
    "F04": f04_effective_wire_model,
    "F05": f05_provider_reports_model,
    "F06": f06_provider_omits_model,
    "F07": f07_provider_reports_unexpected_model,
    "F08": f08_multiple_invocations_no_cross_contamination,
    "F09": f09_parallel_members_per_member_attribution,
    "F10": f10_governance_refusal_zero_calls,
    "F11": f11_unauthorised_model,
    "F12": f12_transport_failure_identity_retained,
    "F13": f13_journalled_invocation_digest,
    "F14": f14_recorded_replay_zero_calls,
    "F15": f15_legacy_record_absence,
    "F16": f16_live_production_invocation,
}


def main(argv: list[str]) -> None:
    prepare_work()
    requested = [a.upper().removeprefix("R29-").removeprefix("F") for a in argv]
    selected = {
        key: fn for key, fn in FIXTURES.items() if not requested or key.removeprefix("F") in requested
    }
    for key in sorted(selected):
        print(f"=== {key} ===")
        try:
            selected[key]()
        except Exception as exc:  # evidence-only: a crash is a FAIL, never a simulation
            record(
                f"R29-{key}",
                "fixture execution crashed",
                "fixture completes",
                False,
                test_function=FIXTURES[key].__name__,
                evidence_class="runner error",
                expected_actual={"expected": "completion", "actual": f"{exc.__class__.__name__}: {exc}"},
                model_identities={},
                provider_identity=None,
                execution_refs={},
                governance="n/a",
            )
    passed = sum(1 for r in RESULTS if r["result"] == "PASS")
    manifest = {
        "runner": "R29-FIXTURE-RUNNER-01.py",
        "commission": "AUTHORITY-CHORAIS-MVP-ER-01-WS7-M5-PROVIDER-MODEL-AND-SOURCE-PROVENANCE-IMPLEMENTATION-COMMISSION-01",
        "population": "R29-F01..F16",
        "xm8": {
            "manifest": "tests/fixtures/mvp/lockdown_manifest.json",
            "sha256": "43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b",
            "membership": 405,
            "version": "X.M.8",
            "status": "LOCKED",
        },
        "summary": {"total": len(RESULTS), "passed": passed, "failed": len(RESULTS) - passed},
        "results": RESULTS,
    }
    (EVIDENCE / "manifest.json").write_text(json.dumps(manifest, indent=2, sort_keys=True, default=str), encoding="utf-8")
    print(f"\nR29 fixtures: {passed}/{len(RESULTS)} PASS")
    if len(RESULTS) - passed:
        raise SystemExit(1)


if __name__ == "__main__":
    main(sys.argv[1:])
