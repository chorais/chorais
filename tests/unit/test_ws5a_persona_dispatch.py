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

import unittest

from chord.bootstrap.chord_to_scena import chord_to_scena
from chord.ir.effective_builder import WS5A_AUTHORED_PERSONA_ARGUMENT_KEY
from chorais.providers.mock_provider import MockProviderAdapter
from chorais.providers.registry import ProviderRegistry
from chorais.runtime.executable_plan import ExecutablePlanBuilder
from chorais.runtime.persona_executor import PersonaExecutor
from chorais.runtime.runtime_classes import (
    CapabilityProfile,
    ExecutablePlan,
    ExecutableStage,
    PersonaRuntimeContext,
    RuntimeClock,
    RuntimeState,
)
from chorais.runtime.stage_executor import DefaultStageExecutor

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


def _carriage_arguments(**extra: object) -> dict[str, object]:
    arguments: dict[str, object] = {
        WS5A_AUTHORED_PERSONA_ARGUMENT_KEY: {"name": "Analyst", "version": "1.0.0"}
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

    def test_parallel_persona_rows_fail_loud(self) -> None:
        # PA-21: parallel interception precedes kind dispatch; persona
        # participants in a parallel block are not executed and fail loudly
        # (general parallel persona execution remains WS5-B).
        payload = {
            "parallel_invocations": [
                {"kind": "persona", "arguments": _carriage_arguments(question="hi")}
            ]
        }
        result, _ = _run(
            self._executor(),
            _hand_persona_stage(payload),
            _persona_context({"default": "mock-a"}),
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(_error_code(result), "runtime.stage.invocations_unexecuted")
        self.assertEqual(_error_metadata(result)["invocation_kinds"], ["persona"])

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


if __name__ == "__main__":
    unittest.main()
