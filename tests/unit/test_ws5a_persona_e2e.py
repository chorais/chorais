"""WS5-A Phase P3 end-to-end persona conformance (E2E-P1..P10).

Commission AUTHORITY-CHORAIS-MVP-ER-01-WS5A-PROVIDER-RESOLUTION-AND-
MATERIALISATION-IMPLEMENTATION-01 (Phase P3), under the parent commission
AUTHORITY-CHORAIS-MVP-ER-01-WS5-A-PERSONA-EXECUTION-REALISATION-01 and the
certified-surface disposition section 3.3 (addendum WS5-A2-P binding).

Evidence route (recorded qualification): every scenario here executes the
PINNED ``run_chord`` bootstrap pipeline mirrored exactly — ``chord_to_scena``
→ ``build_runtime_context`` → ``ExecutablePlanBuilder`` → ``GovernorRuntime``/
``_GovernedBootstrapStageExecutor``/``_GovernedBootstrapTransitionRouter`` →
``DefaultRuntimeLoop`` — with the ONLY permitted WS5-A difference being the
authorised ``persona_executor`` injection into ``DefaultStageExecutor``
(certified-surface disposition D-7). ``run_chord.py`` itself is XM8-pinned
and NOT in the approved surface schedule; it constructs ``DefaultStageExecutor``
without a ``persona_executor`` (structural finding 3), so a literal-CLI
successful persona execution is unreachable and is recorded as an Authority
decision item — component-only tests are NOT claimed as R5 end-user evidence.

E2E-P4 uses two SEQUENTIAL persona stages within one canonical execution; it
does NOT authorise Level-S parallel persona execution (WS5-B remains
unopened). PA-16 downstream TOOL-stage consumption is not exercised here:
tool stages require plugin targets (the separately built ``chorais-probe``
wheel apparatus) and are recorded as a qualification against structural
finding 3; downstream consumption is evidenced through the WS-3 declared
composition-output model instead.
"""

from __future__ import annotations

import json
import unittest
from dataclasses import asdict, is_dataclass, replace
from types import SimpleNamespace
from typing import Any, Mapping

from chord.bootstrap.chord_to_scena import chord_to_scena
from chord.bootstrap.observability import TraceEventCountingToolObserver
from chord.bootstrap.run_chord import (
    _BootstrapPermissiveGovernorBackend,
    _GovernedBootstrapStageExecutor,
    _GovernedBootstrapTransitionRouter,
    _to_persona_runtime_context,
)
from chorais.execution.governor.runtime import GovernorRuntime
from chorais.execution.precedence_engine import PrecedenceArbitrationEngine
from chorais.providers.mock_provider import MockProviderAdapter
from chorais.providers.registry import ProviderRegistry
from chorais.runtime.context_builder import build_runtime_context
from chorais.runtime.executable_plan import ExecutablePlanBuilder
from chorais.runtime.memory_adapter import DefaultMemoryAdapter, InMemoryBackend
from chorais.runtime.persona_executor import PersonaExecutor
from chorais.runtime.plugin_invocation_bridge import create_plugin_invocation_bridge
from chorais.runtime.predicate_evaluator import DefaultPredicateEvaluator
from chorais.runtime.provider_adapter import DefaultProviderAdapter
from chorais.runtime.provider_backed_tools import ProviderBackedWorkspaceAdapter
from chorais.runtime.runtime_classes import (
    build_runtime_steps_from_plan,
    RuntimeState,
)
from chorais.runtime.runtime_loop import DefaultRuntimeLoop
from chorais.runtime.stage_executor import DefaultStageExecutor
from chorais.runtime.tool_governance import DefaultToolGovernanceEnforcer
from chorais.runtime.tool_invoker import DefaultToolInvoker


# ---------------------------------------------------------------------------
# Chord sources (accepted syntax only)
# ---------------------------------------------------------------------------

# io_schema persona + declared composition output referencing the structured
# envelope (E2E-P3/P8/P9/P10).
_SRC_SUCCESS = """
persona > cognition Analyst@1.0.0 {
  description: "Deterministic conformance persona."
  reasoning_modality: "analytical"
}

persona > config Analyst@1.0.0 {
  io_schema {
    outputs {
      fields {
        summary: "string"
      }
    }
  }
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
  outputs {
    result: "${stages.Invoke.structured.content.summary}"
  }
  run {
    chorus: PatternChorus@1.0.0
  }
}

chorus > PatternChorus@1.0.0 {}
"""

# Identity/cognition carriage with no config block: the opaque-text path.
_SRC_NO_SCHEMA = """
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

# Two authored providers; the bootstrap default binding aliases the first
# sorted provider name (E2E-P2 default-resolution evidence).
_SRC_TWO_PROVIDERS = """
persona > cognition Analyst@1.0.0 {
  description: "Deterministic conformance persona."
  reasoning_modality: "analytical"
}

scena > Demo@1.0.0 {
  providers {
    zeta-llm: {
      provider_id: "zeta-llm"
      model: "mock-model"
    }
    alpha-llm: {
      provider_id: "alpha-llm"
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

# Two SEQUENTIAL persona stages with different authored io_schemas; the
# deterministic provider returns one payload carrying both declared fields so
# each persona validates against its own schema through the common
# materialisation boundary (E2E-P4; WS5-B NOT authorised).
_SRC_TWO_PERSONAS = """
persona > cognition Analyst@1.0.0 {
  description: "Deterministic conformance persona."
  reasoning_modality: "analytical"
}

persona > config Analyst@1.0.0 {
  io_schema {
    outputs {
      fields {
        summary: "string"
      }
    }
  }
}

persona > cognition Reviewer@1.0.0 {
  description: "Deterministic review persona."
  reasoning_modality: "evaluative"
}

persona > config Reviewer@1.0.0 {
  io_schema {
    outputs {
      fields {
        verdict: "string"
      }
    }
  }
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
    goto Review
  }
  stage Review : persona {
    Reviewer(text: "hi")
    goto End
  }
  stage End {
  }
  outputs {
    analysis: "${stages.Invoke.structured.content.summary}"
    review: "${stages.Review.structured.content.verdict}"
  }
  run {
    chorus: PatternChorus@1.0.0
  }
}

chorus > PatternChorus@1.0.0 {}
"""

# Wrong-form reference: persona-name key instead of the WS-3 field-keyed form.
# Must fail loud, never publish a value (PM-15 negative evidence).
_SRC_WRONG_FORM = """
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
  outputs {
    result: "${stages.stage_Invoke.Analyst.output}"
  }
  run {
    chorus: PatternChorus@1.0.0
  }
}

chorus > PatternChorus@1.0.0 {}
"""


# ---------------------------------------------------------------------------
# Canonical harness mirror (run_chord pipeline + authorised executor injection)
# ---------------------------------------------------------------------------


def _governor_runtime_context(context, usage):
    """Mirror of the pinned ``run_chord`` governor-runtime-context helper."""
    provider_name = usage.provider_name or "bootstrap"
    return SimpleNamespace(
        scena_context=SimpleNamespace(
            resources_effective_ir=SimpleNamespace(name="BootstrapScena"),
            governor_config={
                "backend_name": "bootstrap_permissive",
                "token_budget": {"max_total_tokens": 10_000_000},
                "concurrency_limit": {"max_concurrent_requests": 1000},
                "rate_limit": {"max_requests": 1_000_000, "window_seconds": 60},
            },
        ),
        registry=SimpleNamespace(
            governors={"bootstrap_permissive": _BootstrapPermissiveGovernorBackend()}
        ),
        metadata={"governor": {}},
        provider_context=SimpleNamespace(active_provider=provider_name),
        current_concurrency=0,
        current_rate_count=0,
    )


class _SpyPersonaExecutor:
    """Wraps the real ``PersonaExecutor`` and captures the dispatched
    ``PersonaIR`` (dispatch evidence); ``compatibility_diagnostics`` MUST
    delegate to the inner executor — the bridge's admission-code detection is
    a diagnostics-delta scan on the executor object."""

    def __init__(self, inner: PersonaExecutor) -> None:
        self._inner = inner
        self.captured: list = []

    @property
    def compatibility_diagnostics(self) -> list:
        return self._inner.compatibility_diagnostics

    def execute(self, persona_ir, arguments, context):
        self.captured.append(persona_ir)
        return self._inner.execute(persona_ir, arguments, context)


def run_mirror(
    source: str,
    *,
    filename: str | None = None,
    spy: _SpyPersonaExecutor | None = None,
    persona_context_override=None,
):
    """Execute the canonical ``run_chord`` pipeline over ``source`` with the
    sole permitted WS5-A difference: ``persona_executor`` injection."""
    canonical_scena = chord_to_scena(source, filename=filename)
    runtime_context = build_runtime_context(canonical_scena, filename=filename)

    workspace_adapter = create_plugin_invocation_bridge(
        inner=ProviderBackedWorkspaceAdapter()
    )
    persona_context = _to_persona_runtime_context(runtime_context)
    if persona_context_override is not None:
        persona_context = persona_context_override(persona_context)

    def _governance_resolver(_sid: str) -> Mapping[str, Any] | None:
        stage_policies = runtime_context.governance.get("stage_policies", {})
        if not isinstance(stage_policies, Mapping):
            stage_policies = {}
        return {"stage_policies": dict(stage_policies)}

    builder = ExecutablePlanBuilder(
        governance_resolver=_governance_resolver,
        tool_registry=dict(runtime_context.tool_registry),
    )
    plan = builder.build(canonical_scena, persona_context)

    governor_runtime = GovernorRuntime()
    precedence_engine = PrecedenceArbitrationEngine()
    memory_adapter = DefaultMemoryAdapter(backend=InMemoryBackend())
    default_stage_executor = DefaultStageExecutor(
        tool_invoker=DefaultToolInvoker(
            provider_adapter=DefaultProviderAdapter(workspace_adapter=workspace_adapter),
            governance_enforcer=DefaultToolGovernanceEnforcer(),
        ),
        memory_adapter=memory_adapter,
        predicate_evaluator=DefaultPredicateEvaluator(memory_adapter=memory_adapter),
        persona_executor=spy if spy is not None else None,
    )
    loop = DefaultRuntimeLoop(
        stage_executor=_GovernedBootstrapStageExecutor(
            governor_runtime=governor_runtime,
            stage_executor=default_stage_executor,
        ),
        transition_router=_GovernedBootstrapTransitionRouter(precedence_engine=precedence_engine),
        observer=TraceEventCountingToolObserver(),
    )
    state = RuntimeState(current_stage_id=str(plan.entry_stage_id or ""))
    runtime_steps = build_runtime_steps_from_plan(
        plan=plan,
        governance=None,
        persona_id=persona_context.persona_id,
        cluster_id="cluster:default",
    )
    return loop.run(
        context=persona_context,
        plan=plan,
        state=state,
        runtime_steps=runtime_steps,
    )


# ---------------------------------------------------------------------------
# Scenario helpers
# ---------------------------------------------------------------------------


def _spy_for(outputs: dict[str, str]) -> _SpyPersonaExecutor:
    registry = ProviderRegistry()
    for name, output in outputs.items():
        registry.register(
            name, MockProviderAdapter(default_output=output), identity_version="1.0"
        )
    return _SpyPersonaExecutor(inner=PersonaExecutor(registry))


def _provenances(result) -> list[dict]:
    """Authored-persona provenance entries from the canonical trace.

    The loop extends ``result.trace`` with stage ``StageResult`` events
    (dict ``RuntimeTraceEvent`` entries); the dispatch provenance lives on
    the ``stage_end`` event metadata key ``persona_provenance``.
    """
    entries: list[dict] = []
    for event in result.trace:
        metadata = event.get("metadata") or {}
        if isinstance(metadata, Mapping) and metadata.get("persona_provenance"):
            entries.append(metadata["persona_provenance"])
    return entries


def _first_error(result) -> dict:
    errors = result.canonical_errors or []
    assert errors, "expected canonical errors"
    first = errors[0]
    assert isinstance(first, dict), type(first)
    return first


def _serialise(result) -> str:
    """Canonical result serialisation: ``asdict`` → ``json.dumps(sort_keys)``."""
    if hasattr(result, "to_dict"):
        payload = result.to_dict()
    elif is_dataclass(result):
        payload = asdict(result)
    else:
        payload = result
    return json.dumps(payload, sort_keys=True)


def _narrow_allowlist(pc):
    """Governance-narrowing override (E2E-P7).

    ``PersonaRuntimeContext.governanceMetadata`` is the CANONICAL field name;
    the snake_case ``governance_metadata`` is an InitVar alias consumed only
    when ``governanceMetadata`` is empty — replacing the snake_case name is a
    silent no-op. The schema version is required so the dispatch governance
    envelope composes (a governed marker without one would induce X9.E001
    refuse-all, which is never permitted).
    """
    return replace(
        pc,
        governanceMetadata={
            **pc.governanceMetadata,
            "provider_allowlist": ["other-provider"],
        },
        default_governance_schema_version="chorais-governance:1.0.0",
    )


# ---------------------------------------------------------------------------
# E2E-P1..P10 conformance
# ---------------------------------------------------------------------------


class WS5APersonaEndToEndConformance(unittest.TestCase):
    """Chord-authored persona execution through the canonical runtime."""

    def test_e2e_p1_explicit_provider_injection_and_dispatch(self) -> None:
        # E2E-P1 / PA-06 / PR-01: the canonical dispatch reaches the injected
        # existing PersonaExecutor; the execution record identifies the
        # provider actually selected; a second registered-but-unbound provider
        # is never substituted (PR-11 no silent substitution).
        spy = _spy_for({"mock-llm": "FROM-MOCK", "zeta-llm": "FROM-ZETA"})
        result = run_mirror(_SRC_NO_SCHEMA, filename="e2e_p1.chord", spy=spy)
        self.assertEqual(result.status, "terminated")
        self.assertEqual(result.termination_reason, "normal_no_transitions")
        invoke = result.accumulated_outputs.get("stage_Invoke") or {}
        self.assertEqual(invoke.get("output"), "FROM-MOCK")
        self.assertNotIn("FROM-ZETA", json.dumps(result.accumulated_outputs, default=str))
        # Dispatch evidence: the spy captured the authored PersonaIR.
        self.assertEqual(len(spy.captured), 1)
        self.assertEqual(spy.captured[0].name, "Analyst")
        self.assertEqual(spy.captured[0].version, "1.0.0")
        provs = _provenances(result)
        self.assertEqual(len(provs), 1)
        self.assertEqual(provs[0]["persona"], {"name": "Analyst", "version": "1.0.0"})
        self.assertEqual(provs[0]["provider"], "mock-llm")
        self.assertEqual(provs[0]["source"], "authored_chord_persona")
        self.assertEqual(provs[0]["status"], "executed")

    def test_e2e_p2_default_provider_resolution_records_actual_identity(self) -> None:
        # E2E-P2 / PR-03/PR-04/PR-10: the bootstrap ``default`` alias resolves
        # to the first sorted authored provider; the ACTUAL selected provider
        # identity (never the literal alias) is recorded in provenance.
        spy = _spy_for({"alpha-llm": "FROM-ALPHA", "zeta-llm": "FROM-ZETA"})
        result = run_mirror(_SRC_TWO_PROVIDERS, filename="e2e_p2.chord", spy=spy)
        self.assertEqual(result.status, "terminated")
        invoke = result.accumulated_outputs.get("stage_Invoke") or {}
        self.assertEqual(invoke.get("output"), "FROM-ALPHA")
        provs = _provenances(result)
        self.assertEqual(len(provs), 1)
        self.assertEqual(provs[0]["provider"], "alpha-llm")
        # The literal alias never stands in for resolution evidence.
        self.assertNotEqual(provs[0]["provider"], "default")

    def test_e2e_p3_structured_response_materialised(self) -> None:
        # E2E-P3 / PM-02/PM-07/PM-09/PM-10/PM-12: a deterministic mock returns
        # valid JSON; the response is parsed, validated against the authored
        # io_schema and materialised into the additive ``structured`` envelope
        # with JSON types preserved.
        spy = _spy_for({"mock-llm": json.dumps({"summary": "all good", "score": 0.75})})
        result = run_mirror(_SRC_SUCCESS, filename="e2e_p3.chord", spy=spy)
        self.assertEqual(result.status, "terminated")
        self.assertEqual(result.final_stage_id, "stage_ScenaOutputs")
        invoke = result.accumulated_outputs.get("stage_Invoke") or {}
        # PM-18 complement: the raw output stays byte-identical.
        self.assertEqual(
            invoke.get("output"), json.dumps({"summary": "all good", "score": 0.75})
        )
        structured = invoke.get("structured") or {}
        self.assertEqual(structured.get("persona"), {"name": "Analyst", "version": "1.0.0"})
        self.assertEqual(structured.get("status"), "success")
        self.assertEqual(
            structured.get("content"), {"summary": "all good", "score": 0.75}
        )
        self.assertIsInstance(structured["content"]["score"], float)
        schema = structured.get("schema") or {}
        self.assertEqual(schema.get("source"), "authored_persona_config_io_schema")
        self.assertEqual(schema.get("declared_fields"), ["summary"])
        self.assertEqual(schema.get("type_tokens"), {"summary": "string"})
        provs = _provenances(result)
        self.assertEqual(provs[0]["materialisation"], "validated")
        self.assertEqual(provs[0]["status"], "executed")

    def test_e2e_p4_two_persona_schemas_through_one_canonical_execution(self) -> None:
        # E2E-P4 / PM-08: two personas with different authored content schemas
        # are supported independently through the same common materialisation
        # boundary in ONE sequential canonical execution (two sequential
        # persona stages; Level-S parallel persona execution is NOT authorised
        # and WS5-B remains unopened).
        spy = _spy_for(
            {"mock-llm": json.dumps({"summary": "findings", "verdict": "approve"})}
        )
        result = run_mirror(_SRC_TWO_PERSONAS, filename="e2e_p4.chord", spy=spy)
        self.assertEqual(result.status, "terminated")
        self.assertEqual(result.final_stage_id, "stage_ScenaOutputs")
        analyst = result.accumulated_outputs.get("stage_Invoke") or {}
        reviewer = result.accumulated_outputs.get("stage_Review") or {}
        analyst_structured = analyst.get("structured") or {}
        reviewer_structured = reviewer.get("structured") or {}
        # Each persona validates against its OWN authored schema; extra
        # declared-for-the-other-persona fields are preserved (additive
        # additional-fields semantics), never silently dropped.
        self.assertEqual(analyst_structured.get("persona"), {"name": "Analyst", "version": "1.0.0"})
        self.assertEqual(analyst_structured["schema"]["declared_fields"], ["summary"])
        self.assertEqual(
            analyst_structured["content"], {"summary": "findings", "verdict": "approve"}
        )
        self.assertEqual(
            reviewer_structured.get("persona"), {"name": "Reviewer", "version": "1.0.0"}
        )
        self.assertEqual(reviewer_structured["schema"]["declared_fields"], ["verdict"])
        self.assertEqual(
            reviewer_structured["content"], {"summary": "findings", "verdict": "approve"}
        )
        # Both authored identities appear in provenance, in execution order.
        provs = _provenances(result)
        self.assertEqual(len(provs), 2)
        self.assertEqual(provs[0]["persona"], {"name": "Analyst", "version": "1.0.0"})
        self.assertEqual(provs[1]["persona"], {"name": "Reviewer", "version": "1.0.0"})
        # Declared composition outputs resolve both persona results.
        terminal = result.accumulated_outputs.get("stage_ScenaOutputs") or {}
        self.assertEqual(
            terminal, {"analysis": "findings", "review": "approve"}
        )

    def test_e2e_p5_malformed_json_fails_loud_no_publish(self) -> None:
        # E2E-P5 / PM-03/PM-14: a malformed provider response is an explicit
        # parsing failure; no successful persona output is published and the
        # declared-outputs stage never runs.
        spy = _spy_for({"mock-llm": "definitely not json at all"})
        result = run_mirror(_SRC_SUCCESS, filename="e2e_p5.chord", spy=spy)
        self.assertEqual(result.status, "error")
        error = _first_error(result)
        self.assertEqual(error.get("code"), "runtime.stage.persona_output_parse_failed")
        metadata = error.get("metadata") or {}
        self.assertEqual(metadata.get("reason"), "invalid_json")
        self.assertEqual(metadata.get("output_length"), len("definitely not json at all"))
        # The raw response text is never embedded in attributable evidence.
        self.assertNotIn("definitely not json", json.dumps(result.canonical_errors))
        acc = result.accumulated_outputs
        self.assertNotIn("stage_Invoke", acc)
        self.assertNotIn("stage_ScenaOutputs", acc)
        provs = _provenances(result)
        self.assertEqual(provs[0]["status"], "materialisation_failed")
        self.assertEqual(provs[0]["materialisation"], "parse_failed")

    def test_e2e_p6_schema_invalid_fails_loud(self) -> None:
        # E2E-P6 / PM-04: a structurally valid JSON response missing a
        # declared required field is an explicit validation failure.
        spy = _spy_for({"mock-llm": json.dumps({"score": 0.5})})
        result = run_mirror(_SRC_SUCCESS, filename="e2e_p6.chord", spy=spy)
        self.assertEqual(result.status, "error")
        error = _first_error(result)
        self.assertEqual(
            error.get("code"), "runtime.stage.persona_output_schema_failed"
        )
        metadata = error.get("metadata") or {}
        self.assertEqual(metadata.get("reason"), "constraint_violation")
        self.assertIn("summary", str(metadata.get("detail")))
        acc = result.accumulated_outputs
        self.assertNotIn("stage_Invoke", acc)
        self.assertNotIn("stage_ScenaOutputs", acc)
        provs = _provenances(result)
        self.assertEqual(provs[0]["status"], "materialisation_failed")
        self.assertEqual(provs[0]["materialisation"], "constraint_violation")

    def test_e2e_p7_governance_refusal_before_provider_execution(self) -> None:
        # E2E-P7 / PA-13/PA-14 / PM-13: a narrowed provider allowlist refuses
        # the persona BEFORE provider execution (X9.E002); the refusal can
        # never materialise as a successful output.
        spy = _spy_for({"mock-llm": json.dumps({"summary": "never"})})
        result = run_mirror(
            _SRC_SUCCESS,
            filename="e2e_p7.chord",
            spy=spy,
            persona_context_override=_narrow_allowlist,
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.termination_reason, "unhandled_error")
        error = _first_error(result)
        self.assertEqual(error.get("code"), "runtime.stage.persona_execution_failed")
        metadata = error.get("metadata") or {}
        self.assertEqual(metadata.get("admission_code"), "X9.E002")
        self.assertIs(metadata.get("refused_before_provider_execution"), True)
        # Admission refuses INSIDE PersonaExecutor.execute: the spy captured
        # the dispatched PersonaIR, and the provider produced no output.
        self.assertEqual(len(spy.captured), 1)
        acc = result.accumulated_outputs
        self.assertEqual(sorted(acc), ["__last_error__"])
        provs = _provenances(result)
        self.assertEqual(provs[0]["status"], "refused")
        self.assertNotIn("materialisation", provs[0])

    def test_e2e_p8_declared_output_field_keyed_consumption(self) -> None:
        # E2E-P8 / PA-17 / PM-15: the persona structured result is consumed
        # through the WS-3 declared composition-output model via the
        # authored-identity stage mapping (``stages.Invoke`` field keys).
        spy = _spy_for({"mock-llm": json.dumps({"summary": "all good"})})
        result = run_mirror(_SRC_SUCCESS, filename="e2e_p8.chord", spy=spy)
        self.assertEqual(result.status, "terminated")
        terminal = result.accumulated_outputs.get("stage_ScenaOutputs")
        self.assertEqual(terminal, {"result": "all good"})

    def test_e2e_p8_negative_wrong_form_reference_fails_loud(self) -> None:
        # PM-15 negative complement: persona results are FIELD-keyed in the
        # WS-3 binding model; a persona-name-keyed reference fails loud and
        # never publishes a value (recorded structural finding 4).
        spy = _spy_for({"mock-llm": json.dumps({"summary": "x"})})
        result = run_mirror(_SRC_WRONG_FORM, filename="e2e_p8n.chord", spy=spy)
        self.assertEqual(result.status, "terminated")
        error = _first_error(result)
        self.assertEqual(error.get("code"), "binding.reference.unresolved_path")
        # The declared output never publishes a successful value.
        self.assertIsNone(result.accumulated_outputs.get("stage_ScenaOutputs"))

    def test_e2e_p9_canonical_result_json_round_trip(self) -> None:
        # E2E-P9 / PM-16: the canonical result serialises to typed JSON and
        # round-trips; the structured envelope and declared outputs preserve
        # types through the canonical serialisation contract.
        #
        # Recorded qualification (structural finding 3): literal-CLI
        # presentation is unreachable while ``run_chord.py`` is XM8-pinned
        # and constructs ``DefaultStageExecutor`` without a ``persona_executor``;
        # this serialisation evidence is the canonical result surface, NOT an
        # R5 end-user claim.
        spy = _spy_for({"mock-llm": json.dumps({"summary": "all good", "score": 0.75})})
        result = run_mirror(_SRC_SUCCESS, filename="e2e_p9.chord", spy=spy)
        payload = _serialise(result)
        round_tripped = json.loads(payload)
        self.assertEqual(json.dumps(round_tripped, sort_keys=True), payload)
        invoke = round_tripped["accumulated_outputs"]["stage_Invoke"]
        self.assertIsInstance(invoke["structured"]["content"]["score"], float)
        self.assertEqual(invoke["structured"]["content"]["score"], 0.75)
        self.assertEqual(invoke["structured"]["status"], "success")
        terminal = round_tripped["accumulated_outputs"]["stage_ScenaOutputs"]
        self.assertEqual(terminal, {"result": "all good"})

    def test_e2e_p10_replay_determinism(self) -> None:
        # E2E-P10 / PM-17 / PA-20: two identical canonical executions produce
        # identical canonical serialisations (determinism and replay within
        # the existing contract).
        serialisations = []
        provenances = []
        for index in range(2):
            spy = _spy_for(
                {"mock-llm": json.dumps({"summary": "all good", "score": 0.75})}
            )
            result = run_mirror(
                _SRC_SUCCESS, filename=f"e2e_p10_{index}.chord", spy=spy
            )
            serialisations.append(_serialise(result))
            provenances.append(_provenances(result))
        self.assertEqual(serialisations[0], serialisations[1])
        self.assertEqual(provenances[0], provenances[1])


if __name__ == "__main__":
    unittest.main()
