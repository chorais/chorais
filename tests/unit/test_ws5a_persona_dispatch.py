"""WS5-A persona stage dispatch conformance tests.

Commission AUTHORITY-CHORAIS-MVP-ER-01-WS5A-PROVIDER-RESOLUTION-AND-
MATERIALISATION-IMPLEMENTATION-01, Phase P1 D2: a Chord-authored persona
stage dispatches to the existing ``PersonaExecutor`` through the canonical
runtime (Option A bounded delegation), preserving authored identity and
governance, failing loudly on every unsupported situation (PA-01..PA-08,
PA-13, PA-14, PA-21, PR-05, PR-07).

Canonical-path scenarios run through the real Chord lowering
(``chord_to_scena`` → ``ExecutablePlanBuilder``) against a deterministic
``MockProviderAdapter``. Negative payload scenarios use hand-built
``ExecutableStage``/``ExecutablePlan`` fixtures per the ratified runtime
class construction contract.
"""

from __future__ import annotations

import json
import textwrap
import unittest
from collections.abc import Mapping

from chord.bootstrap.chord_to_scena import chord_to_scena
from chord.ir.effective_builder import WS5A_AUTHORED_PERSONA_ARGUMENT_KEY
from chord.ir.types import PersonaIR
from chorais.providers.mock_provider import MockProviderAdapter
from chorais.providers.registry import ProviderRegistry
from chorais.runtime.executable_plan import ExecutablePlan, ExecutablePlanBuilder
from chorais.runtime.persona_executor import PersonaExecutor
from chorais.runtime.runtime_classes import (
    CapabilityProfile,
    ExecutablePlan,
    ExecutableStage,
    PersonaRuntimeContext,
    RuntimeClock,
    RuntimeState,
)
from chorais.runtime.stage_executor import WS3B_JOIN_RESULTS_KEY, DefaultStageExecutor

_SRC = """
persona > cognition Analyst@1.0.0 {
  description: "Deterministic conformance persona."
  reasoning_modality: "analytical"
}

scena > Demo@1.0.0 {
  providers {
    mock-llm: {
      provider_id: "mock-llm"
      model: "mock-model"
    }
  }
  stage Invoke : persona {
    Analyst(question: "hi")
    goto End
  }
  stage End {
  }
  run {
    chorus: PatternChorus@1.0.0
  }
}

chorus > PatternChorus@1.0.0 {}
"""

_GOVERNANCE_SCHEMA_VERSION = "chorais-governance:1.0.0"


class _Stub:
    """Inert protocol stand-in; persona dispatch must never touch these."""


def _persona_context(
    bindings: dict[str, str] | None = None,
    schema_version: str | None = None,
    allowlist: list[str] | None = None,
) -> PersonaRuntimeContext:
    governance_metadata: dict[str, object] = {}
    if allowlist is not None:
        governance_metadata["provider_allowlist"] = list(allowlist)
    return PersonaRuntimeContext(
        persona_id="Persona@Demo",
        correlation_id="corr-ws5a",
        governance_profile_id="gov-default",
        capability_profile=CapabilityProfile(memory_scopes=("session",)),
        provider_registry_ref="providers:v1",
        randomness_seed="seed-ws5a",
        runtime_clock=RuntimeClock(logical_time=0),
        trace_id="trace-ws5a",
        provider_bindings=dict(bindings or {}),
        governance_metadata=dict(governance_metadata),
        default_governance_schema_version=schema_version,
    )


def _make_executor(outputs: dict[str, str] | None = None) -> PersonaExecutor:
    registry = ProviderRegistry()
    for name, output in (outputs or {"mock-llm": "MOCK-ANALYST-OK"}).items():
        registry.register(
            name, MockProviderAdapter(default_output=output), identity_version="1.0"
        )
    return PersonaExecutor(registry)


def _stage_executor(executor: PersonaExecutor) -> DefaultStageExecutor:
    return DefaultStageExecutor(
        tool_invoker=_Stub(),
        memory_adapter=_Stub(),
        predicate_evaluator=_Stub(),
        persona_executor=executor,
    )


def _canonical_plan(context: PersonaRuntimeContext) -> ExecutablePlan:
    builder = ExecutablePlanBuilder(
        governance_resolver=lambda _sid: {"stage_policies": {}},
        tool_registry={},
    )
    return builder.build(chord_to_scena(_SRC), context)


def _hand_persona_stage(
    payload: dict[str, object],
    stage_id: str = "stage_personarow",
) -> ExecutablePlan:
    stage = ExecutableStage(stage_id=stage_id, stage_kind="persona", payload=payload)
    return ExecutablePlan(
        entry_stage_id=stage_id,
        stages_by_id={stage_id: stage},
        transition_graph={},
    )


def _carriage_arguments(
    name: str = "Analyst", version: str = "1.0.0", **extra: object
) -> dict[str, object]:
    arguments: dict[str, object] = {
        WS5A_AUTHORED_PERSONA_ARGUMENT_KEY: {"name": name, "version": version}
    }
    arguments.update(extra)
    return arguments


def _run(
    executor: PersonaExecutor,
    plan: ExecutablePlan,
    context: PersonaRuntimeContext,
    stage_id: str | None = None,
) -> tuple[object, dict[str, object] | None]:
    dex = _stage_executor(executor)
    state = RuntimeState(current_stage_id=plan.entry_stage_id)
    result = dex.execute(context, plan, state, stage_id or plan.entry_stage_id)
    provenance: dict[str, object] | None = None
    for event in result.events:
        if event.get("event_kind") == "stage_end":
            provenance = event.get("metadata", {}).get("persona_provenance")
    return result, provenance


def _error_code(result: object) -> str:
    errors = getattr(result, "errors") or []
    first = errors[0]
    assert isinstance(first, dict), type(first)
    return str(first.get("code"))


def _error_metadata(result: object) -> dict[str, object]:
    errors = getattr(result, "errors") or []
    first = errors[0]
    assert isinstance(first, dict), type(first)
    metadata = first.get("metadata") or {}
    assert isinstance(metadata, dict), type(metadata)
    return metadata


class TestWS5ACanonicalPersonaDispatch(unittest.TestCase):
    """Chord-authored persona dispatch through the canonical lowering."""

    def setUp(self) -> None:
        self.context = _persona_context({"default": "mock-llm"})
        self.plan = _canonical_plan(self.context)
        self.executor = _make_executor()

    def test_persona_stage_executes_with_authored_identity(self) -> None:
        # PA-01/PA-02/PA-05/PA-06: the persona stage dispatches the existing
        # PersonaExecutor and the authored name/version reach the outputs
        # unchanged (no synthetic default persona).
        result, _ = _run(self.executor, self.plan, self.context)
        self.assertEqual(result.status, "success")
        self.assertEqual(result.outputs["output"], "MOCK-ANALYST-OK")
        self.assertEqual(
            result.outputs["persona"], {"name": "Analyst", "version": "1.0.0"}
        )

    def test_stage_end_provenance_names_authored_persona(self) -> None:
        # PA-18: provenance attributes execution to the authored persona, the
        # selected provider and the authored-Chord carriage source.
        _, provenance = _run(self.executor, self.plan, self.context)
        assert provenance is not None
        self.assertEqual(provenance["persona"], {"name": "Analyst", "version": "1.0.0"})
        self.assertEqual(provenance["provider"], "mock-llm")
        self.assertEqual(provenance["source"], "authored_chord_persona")
        self.assertEqual(provenance["status"], "executed")
        self.assertEqual(provenance["governance"], "ungoverned")

    def test_outputs_carry_provider_metadata(self) -> None:
        # The bridge carries the existing PersonaResult.provider_metadata
        # contract through verbatim: the adapter-supplied response metadata
        # (provider "mock", model "default") is preserved, not rewritten.
        # The dispatch-level resolved provider identity is asserted in
        # provenance (test_stage_end_provenance_names_authored_persona).
        result, _ = _run(self.executor, self.plan, self.context)
        provider_metadata = result.outputs["provider_metadata"]
        self.assertEqual(provider_metadata["provider"], "mock")
        self.assertIn("model", provider_metadata)

    def test_governed_allowlisted_provider_executes(self) -> None:
        # PA-12: governed dispatch with the provider inside the derived
        # allowlist executes; provenance records the governance posture.
        context = _persona_context(
            {"default": "mock-llm"},
            schema_version=_GOVERNANCE_SCHEMA_VERSION,
            allowlist=["mock-llm"],
        )
        result, provenance = _run(self.executor, self.plan, context)
        self.assertEqual(result.status, "success")
        self.assertEqual(result.outputs["output"], "MOCK-ANALYST-OK")
        assert provenance is not None
        self.assertEqual(provenance["governance"], "governed")
        self.assertEqual(
            provenance["governance_schema_version"], _GOVERNANCE_SCHEMA_VERSION
        )
        self.assertEqual(provenance["status"], "executed")

    def test_governed_non_allowlisted_provider_refused_x9e002(self) -> None:
        # PA-13/PA-14: a governed dispatch whose provider is outside the
        # derived allowlist is refused with X9.E002 before provider execution;
        # no successful output is published.
        context = _persona_context(
            {"default": "mock-llm"},
            schema_version=_GOVERNANCE_SCHEMA_VERSION,
            allowlist=["other-llm"],
        )
        result, provenance = _run(self.executor, self.plan, context)
        self.assertEqual(result.status, "error")
        self.assertFalse(result.outputs)
        self.assertEqual(
            _error_code(result), "runtime.stage.persona_execution_failed"
        )
        metadata = _error_metadata(result)
        self.assertEqual(metadata.get("admission_code"), "X9.E002")
        self.assertTrue(metadata.get("refused_before_provider_execution"))
        assert provenance is not None
        self.assertEqual(provenance["status"], "refused")
        self.assertEqual(provenance["governance"], "governed")

    def test_default_provider_binding_resolves_when_stage_config_absent(self) -> None:
        # PR-03 at dispatch level: the canonical plan carries the scena
        # providers block as the default provider binding; the bridge resolves
        # the actual provider identity from it (never the literal alias).
        result, provenance = _run(self.executor, self.plan, self.context)
        self.assertEqual(result.status, "success")
        assert provenance is not None
        self.assertEqual(provenance["provider"], "mock-llm")


class TestWS5APersonaDispatchLoudFailures(unittest.TestCase):
    """Hand-built persona stage payloads: every unsupported situation fails."""

    def _executor(self) -> PersonaExecutor:
        return _make_executor(
            {"mock-a": "FROM-CONFIG", "mock-b": "FROM-BINDING", "mock-llm": "MOCK-OK"}
        )

    def test_stage_config_provider_takes_precedence_over_default_binding(self) -> None:
        # PA-P07 at dispatch level: an explicit stage-level provider selection
        # wins over the default provider binding.
        payload = {
            "invocations": [
                {"kind": "persona", "arguments": _carriage_arguments(question="hi")}
            ],
            "model_provider_id": "mock-a",
        }
        context = _persona_context({"default": "mock-b"})
        result, provenance = _run(self._executor(), _hand_persona_stage(payload), context)
        self.assertEqual(result.status, "success")
        self.assertEqual(result.outputs["output"], "FROM-CONFIG")
        assert provenance is not None
        self.assertEqual(provenance["provider"], "mock-a")

    def test_model_selection_carried_into_provenance(self) -> None:
        payload = {
            "invocations": [
                {"kind": "persona", "arguments": _carriage_arguments(question="hi")}
            ],
            "model_provider_id": "mock-a",
            "model_id": "mock-model",
        }
        result, provenance = _run(
            self._executor(),
            _hand_persona_stage(payload),
            _persona_context({"default": "mock-a"}),
        )
        self.assertEqual(result.status, "success")
        assert provenance is not None
        self.assertEqual(provenance["model"], "mock-model")

    def test_carriage_argument_missing_fails_loud(self) -> None:
        # PA-08 posture: authored identity is never replaced by a synthetic
        # default persona.
        payload = {
            "invocations": [{"kind": "persona", "arguments": {"question": "hi"}}]
        }
        result, _ = _run(
            self._executor(),
            _hand_persona_stage(payload),
            _persona_context({"default": "mock-a"}),
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(_error_code(result), "runtime.stage.authored_persona_missing")

    def test_carriage_argument_malformed_fails_loud(self) -> None:
        for carriage in ("Analyst", {"name": "Analyst"}):
            with self.subTest(carriage=carriage):
                payload = {
                    "invocations": [
                        {
                            "kind": "persona",
                            "arguments": {
                                WS5A_AUTHORED_PERSONA_ARGUMENT_KEY: carriage,
                                "question": "hi",
                            },
                        }
                    ]
                }
                result, _ = _run(
                    self._executor(),
                    _hand_persona_stage(payload),
                    _persona_context({"default": "mock-a"}),
                )
                self.assertEqual(result.status, "error")
                self.assertEqual(
                    _error_code(result), "runtime.stage.authored_persona_invalid"
                )
                self.assertIn("carriage_type", _error_metadata(result))

    def test_non_persona_invocation_rows_fail_loud(self) -> None:
        # EBC-1A: non-persona rows declare behaviour the persona dispatcher
        # does not run; loud refusal, no silent skip.
        payload = {
            "invocations": [
                {"kind": "persona", "arguments": _carriage_arguments(question="hi")},
                {"kind": "tool", "tool": "audit", "arguments": {}},
            ]
        }
        result, _ = _run(
            self._executor(),
            _hand_persona_stage(payload),
            _persona_context({"default": "mock-a"}),
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(_error_code(result), "runtime.stage.invocations_unexecuted")
        self.assertEqual(_error_metadata(result)["invocation_kinds"], ["tool"])

    def test_persona_invocation_count_not_exactly_one_fails_loud(self) -> None:
        for rows in ([], [
            {"kind": "persona", "arguments": _carriage_arguments(question="hi")},
            {"kind": "persona", "arguments": _carriage_arguments(question="ho")},
        ]):
            with self.subTest(rows=len(rows)):
                payload = {"invocations": rows}
                result, _ = _run(
                    self._executor(),
                    _hand_persona_stage(payload),
                    _persona_context({"default": "mock-a"}),
                )
                self.assertEqual(result.status, "error")
                self.assertEqual(
                    _error_code(result), "runtime.stage.persona_invocation_ambiguous"
                )
                self.assertEqual(_error_metadata(result)["persona_row_count"], len(rows))

    def test_missing_provider_fails_loud(self) -> None:
        # PR-05: no eligible provider means explicit failure — never a silent
        # fallback or a literal alias passed as a provider identity.
        payload = {
            "invocations": [
                {"kind": "persona", "arguments": _carriage_arguments(question="hi")}
            ]
        }
        result, _ = _run(
            self._executor(), _hand_persona_stage(payload), _persona_context({})
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(_error_code(result), "runtime.policy.provider_missing")

    def test_uninjected_persona_executor_fails_loud(self) -> None:
        # PRM-D1 structural disposition: with no injected executor the bridge
        # self-constructs one over an empty ProviderRegistry; adapter lookup
        # then fails loudly instead of silently substituting a provider.
        payload = {
            "invocations": [
                {"kind": "persona", "arguments": _carriage_arguments(question="hi")}
            ]
        }
        context = _persona_context({"default": "mock-llm"})
        dex = DefaultStageExecutor(
            tool_invoker=_Stub(), memory_adapter=_Stub(), predicate_evaluator=_Stub()
        )
        plan = _hand_persona_stage(payload)
        state = RuntimeState(current_stage_id=plan.entry_stage_id)
        result = dex.execute(context, plan, state, plan.entry_stage_id)
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _error_code(result), "runtime.stage.persona_execution_failed"
        )
        metadata = _error_metadata(result)
        self.assertEqual(metadata.get("error_type"), "PersonaProviderError")
        self.assertNotIn("admission_code", metadata)
        provenance = None
        for event in result.events:
            if event.get("event_kind") == "stage_end":
                provenance = event.get("metadata", {}).get("persona_provenance")
        assert provenance is not None
        self.assertEqual(provenance["status"], "failed")


# ---------------------------------------------------------------------------
# WS5-B Level-I persona participants (certified-surface disposition §3.2,
# surface 2; AUTHORITY-CHORAIS-MVP-ER-01-WS5B-CERTIFIED-SURFACE-AND-
# IMPLEMENTATION-DIRECTION-01). Persona-kind rows in ``parallel_invocations``
# dispatch through the SAME accepted WS5-A persona pathway. The superseded
# PA-21 posture (parallel persona rows fail loudly) is replaced by
# Authority-authorised positive dispatch (WS5-B1); non-tool, non-persona
# kinds retain their loud failure (EBC-1A).
# ---------------------------------------------------------------------------


class TestWS5BLevelIPersonaParticipants(unittest.TestCase):
    """Level-I persona participants execute through the WS5-A pathway."""

    def _executor(self) -> PersonaExecutor:
        return _make_executor(
            {"mock-a": "FROM-CONFIG", "mock-b": "FROM-BINDING", "mock-llm": "MOCK-OK"}
        )

    def _run_parallel(
        self,
        payload: dict[str, object],
        context: PersonaRuntimeContext,
        executor: PersonaExecutor | None = None,
    ) -> tuple[object, RuntimeState]:
        # The WS3-B join record is written to the RuntimeState (not the
        # StageResult), so the state is held explicitly here.
        dex = _stage_executor(executor or self._executor())
        plan = _hand_persona_stage(payload)
        state = RuntimeState(current_stage_id=plan.entry_stage_id)
        result = dex.execute(context, plan, state, plan.entry_stage_id)
        return result, state

    def _join_record(self, state: RuntimeState) -> dict[str, object]:
        records = state.accumulated_outputs.get(WS3B_JOIN_RESULTS_KEY)
        assert isinstance(records, dict), records
        record = records.get("personarow")
        assert isinstance(record, dict), record
        return record

    def test_persona_participant_dispatches_and_succeeds(self) -> None:
        # PP-01/PP-02: a persona row with carriage and target dispatches the
        # existing PersonaExecutor; authored identity is preserved in the
        # participant payload; the eligible join result is recorded through
        # the existing WS3-B contract at the Level-B locus.
        payload = {
            "parallel_invocations": [
                {
                    "kind": "persona",
                    "target": "Analyst",
                    "arguments": _carriage_arguments(question="hi"),
                }
            ]
        }
        result, state = self._run_parallel(
            payload, _persona_context({"default": "mock-a"})
        )
        self.assertEqual(result.status, "success")
        # FROM-CONFIG is the mock-a adapter output: the governed default
        # binding resolved to the mock-a provider identity, not the literal
        # alias and not another provider.
        self.assertEqual(result.outputs["Analyst"]["output"], "FROM-CONFIG")
        self.assertEqual(
            result.outputs["Analyst"]["persona"], {"name": "Analyst", "version": "1.0.0"}
        )
        record = self._join_record(state)
        self.assertEqual(record["eligible_participants"], ["Analyst"])
        # Accepted WS3-B shape: selected[pid] carries the participant's
        # outputs mapping keyed by output key.
        self.assertEqual(
            record["selected"]["Analyst"]["Analyst"]["output"], "FROM-CONFIG"
        )

    def test_two_persona_participants_both_execute_under_all(self) -> None:
        # PP-01/PP-02 (population): two authored personas participate under
        # the default ``all`` strategy, each preserving its own carriage
        # identity; both enter the eligible join population.
        payload = {
            "parallel_invocations": [
                {
                    "kind": "persona",
                    "target": "Analyst",
                    "arguments": _carriage_arguments(question="hi"),
                },
                {
                    "kind": "persona",
                    "target": "Reviewer",
                    "arguments": _carriage_arguments(
                        name="Reviewer", version="2.0.0", question="ho"
                    ),
                },
            ]
        }
        result, state = self._run_parallel(
            payload, _persona_context({"default": "mock-a"})
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(
            result.outputs["Analyst"]["persona"], {"name": "Analyst", "version": "1.0.0"}
        )
        self.assertEqual(
            result.outputs["Reviewer"]["persona"],
            {"name": "Reviewer", "version": "2.0.0"},
        )
        record = self._join_record(state)
        self.assertEqual(record["eligible_participants"], ["Analyst", "Reviewer"])
        self.assertEqual(sorted(record["selected"]), ["Analyst", "Reviewer"])

    def test_persona_participant_resolves_provider_from_default_binding(self) -> None:
        # PP-03 (dispatch-level posture): persona participants resolve their
        # provider through the governed default binding only — no tool-stage
        # ``provider_id`` inheritance (block config carries none here).
        payload = {
            "parallel_invocations": [
                {
                    "kind": "persona",
                    "target": "Analyst",
                    "arguments": _carriage_arguments(question="hi"),
                }
            ]
        }
        result, _ = self._run_parallel(
            payload, _persona_context({"default": "mock-b"})
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(result.outputs["Analyst"]["output"], "FROM-BINDING")

    def test_governed_refused_persona_participant_excluded_from_join(self) -> None:
        # PP-04/PP-11: a governed participant whose provider is outside the
        # derived allowlist is refused with X9.E002 before provider execution;
        # the refusal is attributable and the refused participant never enters
        # the eligible ``selected`` population.
        payload = {
            "parallel_invocations": [
                {
                    "kind": "persona",
                    "target": "Analyst",
                    "arguments": _carriage_arguments(question="hi"),
                }
            ],
            "parallel_strategy": "any",
        }
        context = _persona_context(
            {"default": "mock-a"},
            schema_version=_GOVERNANCE_SCHEMA_VERSION,
            allowlist=["other-llm"],
        )
        result, state = self._run_parallel(payload, context)
        self.assertEqual(result.status, "error")
        refusals = [
            error
            for error in result.errors
            if error.get("metadata", {}).get("admission_code") == "X9.E002"
        ]
        self.assertTrue(refusals)
        self.assertTrue(refusals[0]["metadata"]["refused_before_provider_execution"])
        record = self._join_record(state)
        self.assertEqual(record["eligible_participants"], [])
        self.assertEqual(record["selected"], {})

    def test_persona_row_without_carriage_fails_loud(self) -> None:
        # Authored identity is never synthetically replaced: a persona
        # participant row without the carriage argument fails loudly through
        # the shared dispatch boundary.
        payload = {
            "parallel_invocations": [
                {"kind": "persona", "target": "Analyst", "arguments": {"question": "hi"}}
            ],
            "parallel_strategy": "any",
        }
        result, _ = self._run_parallel(
            payload, _persona_context({"default": "mock-a"})
        )
        self.assertEqual(result.status, "error")
        codes = {error.get("code") for error in result.errors}
        self.assertIn("runtime.stage.authored_persona_missing", codes)

    def test_unsupported_parallel_kind_fails_loud(self) -> None:
        # Loudness regression preserved from the superseded PA-21 test: a
        # participant kind the coordinator does not execute (neither tool nor
        # persona) still fails loudly before any dispatch (EBC-1A).
        payload = {
            "parallel_invocations": [
                {"kind": "memory", "target": "scratch", "arguments": {}}
            ]
        }
        result, _ = self._run_parallel(
            payload, _persona_context({"default": "mock-a"})
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(_error_code(result), "runtime.stage.invocations_unexecuted")
        self.assertEqual(_error_metadata(result)["invocation_kinds"], ["memory"])


# ---------------------------------------------------------------------------
# WS5-A Phase P2: authored cognition/config carriage (WS5-A2/PA-03) and
# persona response materialisation (addendum WS5-A2-P Part B; supplementary
# commission §6). Canonical-path scenarios declare the response schema
# through the accepted ``persona > config { io_schema { ... } } }`` authoring
# vocabulary — no new Chord syntax is introduced.
# ---------------------------------------------------------------------------


def _schema_persona_src(config_body: str) -> str:
    """Canonical Chord source declaring persona cognition AND config blocks
    (the closed enums merge them into one ``PersonaIR``) with an authored
    ``io_schema`` response-schema declaration."""
    return f"""
persona > cognition Analyst@1.0.0 {{
  description: "Deterministic conformance persona."
  reasoning_modality: "analytical"
}}

persona > config Analyst@1.0.0 {{
{textwrap.indent(config_body, "  ")}
}}

scena > Demo@1.0.0 {{
  providers {{
    mock-llm: {{
      provider_id: "mock-llm"
      model: "mock-model"
    }}
  }}
  stage Invoke : persona {{
    Analyst(question: "hi")
    goto End
  }}
  stage End {{
  }}
  run {{
    chorus: PatternChorus@1.0.0
  }}
}}

chorus > PatternChorus@1.0.0 {{}}
"""


def _canonical_plan_for(src: str, context: PersonaRuntimeContext) -> ExecutablePlan:
    builder = ExecutablePlanBuilder(
        governance_resolver=lambda _sid: {"stage_policies": {}},
        tool_registry={},
    )
    return builder.build(chord_to_scena(src), context)


class _SpyPersonaExecutor:
    """Wraps the real PersonaExecutor and captures the PersonaIR the bridge
    dispatches (PA-03 runtime-side carriage fidelity)."""

    def __init__(self, inner: PersonaExecutor) -> None:
        self._inner = inner
        self.captured: list[PersonaIR] = []

    @property
    def compatibility_diagnostics(self) -> list:
        return self._inner.compatibility_diagnostics

    def execute(self, persona_ir: PersonaIR, arguments: dict, context: object) -> object:
        self.captured.append(persona_ir)
        return self._inner.execute(persona_ir, arguments, context)


class TestWS5APersonaCarriageFidelity(unittest.TestCase):
    """PA-03: authored cognition/config survive lowering into the dispatched
    PersonaIR (carriage MapIR extended in Phase P2)."""

    def test_lowering_carries_authored_cognition_and_config(self) -> None:
        context = _persona_context({"default": "mock-llm"})
        plan = _canonical_plan_for(_SRC, context)
        stage = plan.stages_by_id[plan.entry_stage_id]
        row = next(
            invocation
            for invocation in stage.config["invocations"]
            if invocation["kind"] == "persona"
        )
        carriage = row["arguments"][WS5A_AUTHORED_PERSONA_ARGUMENT_KEY]
        self.assertEqual(
            set(carriage), {"name", "version", "cognition", "config"}
        )
        self.assertEqual(
            carriage["cognition"],
            {
                "description": "Deterministic conformance persona.",
                "reasoning_modality": "analytical",
            },
        )
        self.assertEqual(carriage["config"], {})

    def test_runtime_persona_ir_carries_authored_cognition_and_config(self) -> None:
        schema_src = _schema_persona_src(
            "io_schema {\n"
            "  outputs {\n"
            "    fields {\n"
            '      summary: "string"\n'
            "    }\n"
            "  }\n"
            "}"
        )
        context = _persona_context({"default": "mock-llm"})
        plan = _canonical_plan_for(schema_src, context)
        spy = _SpyPersonaExecutor(_make_executor({"mock-llm": '{"summary": "ok"}'}))
        result, _ = _run(spy, plan, context)
        self.assertEqual(result.status, "success")
        self.assertEqual(len(spy.captured), 1)
        persona_ir = spy.captured[0]
        self.assertEqual(persona_ir.name, "Analyst")
        self.assertEqual(persona_ir.version, "1.0.0")
        self.assertEqual(
            persona_ir.cognition,
            {
                "description": "Deterministic conformance persona.",
                "reasoning_modality": "analytical",
            },
        )
        io_schema = persona_ir.config.get("io_schema")
        assert isinstance(io_schema, Mapping)
        fields = io_schema["outputs"]["fields"]
        self.assertEqual(fields, {"summary": "string"})


class TestWS5APersonaResponseMaterialisation(unittest.TestCase):
    """Persona response materialisation against the declared authored IO
    schema (PM-01..PM-20 subset over canonical execution; the IOValidator is
    the existing CIET machinery, never reimplemented bridge-side)."""

    _FIELDS_SCHEMA = (
        "io_schema {\n"
        "  outputs {\n"
        "    type: \"single\"\n"
        "    metadata {\n"
        '      contract: \"research-result\"\n'
        "    }\n"
        "    fields {\n"
        '      summary: "string"\n'
        '      score: "number"\n'
        "      tags {\n"
        '        type: "list"\n'
        "        required: false\n"
        "      }\n"
        "    }\n"
        "  }\n"
        "}"
    )

    def _scenario(
        self,
        output: str,
        config_body: str | None = None,
        bindings: dict[str, str] | None = None,
        schema_version: str | None = None,
        allowlist: list[str] | None = None,
    ) -> tuple[object, dict[str, object] | None, ExecutablePlan, _SpyPersonaExecutor]:
        src = _schema_persona_src(
            config_body if config_body is not None else self._FIELDS_SCHEMA
        )
        context = _persona_context(
            bindings if bindings is not None else {"default": "mock-llm"},
            schema_version=schema_version,
            allowlist=allowlist,
        )
        plan = _canonical_plan_for(src, context)
        spy = _SpyPersonaExecutor(_make_executor({"mock-llm": output}))
        result, provenance = _run(spy, plan, context)
        return result, provenance, plan, spy

    def test_structured_envelope_success(self) -> None:
        # PM-02/PM-07/PM-09/PM-10/PM-12/PM-16: a valid structured response is
        # parsed, validated and materialised into the additive ``structured``
        # envelope; persona-specific fields are preserved, common metadata is
        # consistent, authored identity is preserved, JSON types round-trip.
        output = json.dumps(
            {"summary": "all good", "score": 0.75, "tags": ["a"], "extra": "kept"}
        )
        result, provenance, _, _ = self._scenario(output)
        self.assertEqual(result.status, "success")
        # PM-18 complement: the raw ``output`` stays the byte-identical text.
        self.assertEqual(result.outputs["output"], output)
        structured = result.outputs["structured"]
        self.assertEqual(structured["persona"], {"name": "Analyst", "version": "1.0.0"})
        self.assertEqual(structured["status"], "success")
        self.assertEqual(
            structured["content"],
            {"summary": "all good", "score": 0.75, "tags": ["a"], "extra": "kept"},
        )
        self.assertIsInstance(structured["content"]["score"], float)
        self.assertIsInstance(structured["content"]["tags"], list)
        self.assertIsInstance(structured["content"]["extra"], str)
        schema = structured["schema"]
        self.assertEqual(schema["source"], "authored_persona_config_io_schema")
        self.assertEqual(schema["declared_fields"], ["score", "summary", "tags"])
        self.assertEqual(
            schema["type_tokens"], {"summary": "string", "score": "number", "tags": "list"}
        )
        self.assertEqual(schema["payload_kind"], "single")
        self.assertEqual(schema["metadata"], {"contract": "research-result"})
        self.assertFalse(structured["trailing_prose"])
        assert provenance is not None
        self.assertEqual(provenance["materialisation"], "validated")
        self.assertEqual(provenance["status"], "executed")

    def test_invalid_json_fails_loud(self) -> None:
        # PM-03: invalid JSON is an explicit parsing failure; no successful
        # output is published.
        result, provenance, _, _ = self._scenario("definitely not json at all")
        self.assertEqual(result.status, "error")
        self.assertFalse(result.outputs)
        self.assertEqual(
            _error_code(result), "runtime.stage.persona_output_parse_failed"
        )
        metadata = _error_metadata(result)
        self.assertEqual(metadata.get("reason"), "invalid_json")
        self.assertEqual(metadata.get("output_length"), len("definitely not json at all"))
        self.assertNotIn("output", metadata)
        assert provenance is not None
        self.assertEqual(provenance["status"], "materialisation_failed")
        self.assertEqual(provenance["materialisation"], "parse_failed")

    def test_missing_required_field_fails_loud(self) -> None:
        # PM-04: a declared required field absent from the response is an
        # explicit validation failure (constraint_violation).
        output = json.dumps({"score": 0.5})
        result, provenance, _, _ = self._scenario(output)
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _error_code(result), "runtime.stage.persona_output_schema_failed"
        )
        metadata = _error_metadata(result)
        self.assertEqual(metadata.get("reason"), "constraint_violation")
        self.assertIn("summary", str(metadata.get("detail")))
        assert provenance is not None
        self.assertEqual(provenance["status"], "materialisation_failed")
        self.assertEqual(provenance["materialisation"], "constraint_violation")

    def test_wrong_field_type_fails_loud(self) -> None:
        # PM-05: a declared-type mismatch is an explicit validation failure
        # (schema_violation).
        output = json.dumps({"summary": "ok", "score": "high"})
        result, provenance, _, _ = self._scenario(output)
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _error_code(result), "runtime.stage.persona_output_schema_failed"
        )
        metadata = _error_metadata(result)
        self.assertEqual(metadata.get("reason"), "schema_violation")
        self.assertIn("score", str(metadata.get("detail")))
        assert provenance is not None
        self.assertEqual(provenance["status"], "materialisation_failed")
        self.assertEqual(provenance["materialisation"], "schema_violation")

    def test_optional_field_absent_accepted(self) -> None:
        # PM-06: an authored ``required: false`` field may be absent; the
        # declared field is still recorded in the envelope schema.
        output = json.dumps({"summary": "ok", "score": 1})
        result, provenance, _, _ = self._scenario(output)
        self.assertEqual(result.status, "success")
        structured = result.outputs["structured"]
        self.assertNotIn("tags", structured["content"])
        self.assertIn("tags", structured["schema"]["declared_fields"])
        assert provenance is not None
        self.assertEqual(provenance["materialisation"], "validated")

    def test_two_personas_different_schemas_independent(self) -> None:
        # PM-08: two persona definitions with different content schemas are
        # supported independently through the same common materialisation
        # boundary (separate single-persona executions; WS5-B not authorised).
        researcher = self._scenario(
            json.dumps({"summary": "findings", "score": 2}),
        )
        reviewer_schema = (
            "io_schema {\n"
            "  outputs {\n"
            "    fields {\n"
            '      assessment: "string"\n'
            "      approved {\n"
            '        type: "boolean"\n'
            "      }\n"
            "    }\n"
            "  }\n"
            "}"
        )
        reviewer = self._scenario(
            json.dumps({"assessment": "fine", "approved": True}),
            config_body=reviewer_schema,
        )
        self.assertEqual(researcher[0].status, "success")
        self.assertEqual(reviewer[0].status, "success")
        researcher_content = researcher[0].outputs["structured"]["content"]
        reviewer_content = reviewer[0].outputs["structured"]["content"]
        self.assertEqual(set(researcher_content), {"summary", "score"})
        self.assertEqual(set(reviewer_content), {"assessment", "approved"})
        self.assertEqual(
            researcher[0].outputs["structured"]["schema"]["declared_fields"],
            ["score", "summary", "tags"],
        )
        self.assertEqual(
            reviewer[0].outputs["structured"]["schema"]["declared_fields"],
            ["approved", "assessment"],
        )

    def test_list_element_constraint_is_declarative_only(self) -> None:
        # ``list<X>`` maps to the IOValidator ``array`` type; the element
        # constraint is recorded as a declarative-only note, never enforced at
        # the materialisation boundary.
        schema = (
            "io_schema {\n"
            "  outputs {\n"
            "    fields {\n"
            '      tags: "list<string>"\n'
            "    }\n"
            "  }\n"
            "}"
        )
        result, provenance, _, _ = self._scenario(
            json.dumps({"tags": ["a", "b"]}), config_body=schema
        )
        self.assertEqual(result.status, "success")
        structured = result.outputs["structured"]
        self.assertEqual(structured["schema"]["type_tokens"], {"tags": "list<string>"})
        notes = structured["schema"]["notes"]
        self.assertEqual(len(notes), 1)
        self.assertIn("declarative-only", notes[0])
        assert provenance is not None
        self.assertEqual(provenance["materialisation"], "validated")

    def test_unknown_type_token_fails_loud_when_present(self) -> None:
        # Unknown tokens pass verbatim to the IOValidator, which raises its own
        # loud SchemaViolation when the field is present.
        schema = (
            "io_schema {\n"
            "  outputs {\n"
            "    fields {\n"
            '      mood: "vibes"\n'
            "    }\n"
            "  }\n"
            "}"
        )
        result, provenance, _, _ = self._scenario(
            json.dumps({"mood": "sunny"}), config_body=schema
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _error_code(result), "runtime.stage.persona_output_schema_failed"
        )
        metadata = _error_metadata(result)
        self.assertEqual(metadata.get("reason"), "schema_violation")
        self.assertIn("Unsupported schema type", str(metadata.get("detail")))
        assert provenance is not None
        self.assertEqual(provenance["materialisation"], "schema_violation")

    def test_malformed_declared_schema_fails_before_execution(self) -> None:
        # A malformed authored IO schema declaration fails loudly BEFORE any
        # execution side effect (fail-closed); the provider is never invoked.
        schema = (
            "io_schema {\n"
            "  outputs {\n"
            "    fields {\n"
            "      broken: 5\n"
            "    }\n"
            "  }\n"
            "}"
        )
        result, provenance, _, spy = self._scenario(
            json.dumps({"broken": "x"}), config_body=schema
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _error_code(result), "runtime.stage.authored_io_schema_invalid"
        )
        self.assertEqual(spy.captured, [])
        assert provenance is None

    def test_validation_decision_reproducible(self) -> None:
        # PM-17: the same response against the same declared schema yields the
        # same validation decision (deterministic materialisation).
        output = json.dumps({"summary": "ok", "score": 0.5})
        first, first_prov, _, _ = self._scenario(output)
        second, second_prov, _, _ = self._scenario(output)
        self.assertEqual(first.status, second.status)
        self.assertEqual(first.status, "success")
        self.assertEqual(
            first.outputs["structured"], second.outputs["structured"]
        )
        assert first_prov is not None and second_prov is not None
        self.assertEqual(
            first_prov["materialisation"], second_prov["materialisation"]
        )

    def test_no_schema_outputs_unchanged(self) -> None:
        # PM-18: without an authored io_schema the D2 opaque-text output shape
        # is byte-identical (no ``structured`` key) and provenance records the
        # opaque materialisation posture.
        context = _persona_context({"default": "mock-llm"})
        plan = _canonical_plan(context)
        executor = _make_executor()
        result, provenance = _run(executor, plan, context)
        self.assertEqual(result.status, "success")
        self.assertEqual(
            set(result.outputs), {"output", "persona", "provider_metadata"}
        )
        assert provenance is not None
        self.assertEqual(provenance["materialisation"], "opaque_text")

    def test_governance_refusal_never_materialises(self) -> None:
        # PM-13: a governance refusal happens before provider execution and
        # before materialisation; no structured result and no successful
        # output is published.
        result, provenance, _, spy = self._scenario(
            json.dumps({"summary": "ok", "score": 1}),
            schema_version=_GOVERNANCE_SCHEMA_VERSION,
            allowlist=["other-llm"],
        )
        self.assertEqual(result.status, "error")
        self.assertFalse(result.outputs)
        self.assertEqual(
            _error_code(result), "runtime.stage.persona_execution_failed"
        )
        # The refusal is the executor's admission gate (X9.E002 recorded in
        # metadata, refused_before_provider_execution); the provider is never
        # invoked and materialisation never runs.
        assert provenance is not None
        self.assertEqual(provenance["status"], "refused")
        self.assertNotIn("materialisation", provenance)


if __name__ == "__main__":
    unittest.main()
