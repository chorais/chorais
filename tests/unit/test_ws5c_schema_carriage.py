"""WS5-C persona io_schema carriage and structured cognition conformance.

Commission AUTHORITY-CHORAIS-MVP-ER-01-WS5C-CERTIFIED-SURFACE-AND-LIVE-
EXECUTION-IMPLEMENTATION-01, under parent instruments
AUTHORITY-CHORAIS-MVP-ER-01-WS5C-OPENING-ACCEPTANCE-AND-IMPLEMENTATION-
DIRECTION-01 (D-3 strict parsing RETAINED; D-4 opaque_text RETAINED) and
AUTHORITY-CHORAIS-MVP-ER-01-WS5C-IMPLEMENTATION-READINESS-ACCEPTANCE-01.

Scope: the single permitted certified surface is
``chorais/runtime/persona_executor.py`` (io_schema carriage only). These
tests evidence WS5-C1..C5, C7..C9 and SC-01..SC-10 on the deterministic
mock transport. Live-provider evidence (WS5-C6, LIVE-01..15) is
SEPARATELY identified and can never be satisfied here.

Evidence route: canonical ``run_chord`` mirror pipeline (shared with the
accepted WS5-A e2e harness) with the sole permitted difference being the
authorised ``persona_executor`` injection; request-carriage scenarios use
an authorised recording subclass of ``PersonaExecutor``.
"""

from __future__ import annotations

import json
import unittest

from tests.unit.test_ws5a_persona_e2e import (
    _first_error,
    _narrow_allowlist,
    _provenances,
    _spy_for,
    run_mirror,
)

from chord.ir.types import MapIR, PersonaIR, StringIR
from chorais.providers.mock_provider import MockProviderAdapter
from chorais.providers.registry import ProviderRegistry
from chorais.runtime.errors import PersonaExecutionError
from chorais.runtime.persona_executor import PersonaExecutor

# ---------------------------------------------------------------------------
# Authored schemas (SC-01..SC-04: two independent persona schemas with
# different required and optional fields)
# ---------------------------------------------------------------------------

_RESEARCH_SCHEMA_BODY = (
    "io_schema {\n"
    "  outputs {\n"
    '    type: "single"\n'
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

_REVIEW_SCHEMA_BODY = (
    "io_schema {\n"
    "  outputs {\n"
    '    type: "single"\n'
    "    fields {\n"
    '      verdict: "string"\n'
    '      approved: "boolean"\n'
    "    }\n"
    "  }\n"
    "}"
)

_RESEARCH_SCHEMA = {
    "outputs": {
        "type": "single",
        "fields": {
            "summary": "string",
            "score": "number",
            "tags": {"type": "list", "required": False},
        },
    }
}

_OK_RESEARCH_OUTPUT = json.dumps(
    {"summary": "all good", "score": 0.75, "tags": ["a"], "extra": "kept"}
)


def _persona_src(config_body: str, outputs_block: str = "") -> str:
    declared = f"\n  outputs {{\n{outputs_block}\n  }}\n" if outputs_block else ""
    return f"""
persona > cognition Analyst@1.0.0 {{
  description: "Deterministic conformance persona."
  reasoning_modality: "analytical"
}}

persona > config Analyst@1.0.0 {{
{config_body}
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
  }}{declared}
  run {{
    chorus: PatternChorus@1.0.0
  }}
}}

chorus > PatternChorus@1.0.0 {{}}
"""


_TWO_SCHEMA_SRC = f"""
persona > cognition Analyst@1.0.0 {{
  description: "Deterministic research persona."
  reasoning_modality: "analytical"
}}

persona > config Analyst@1.0.0 {{
{_RESEARCH_SCHEMA_BODY}
}}

persona > cognition Reviewer@1.0.0 {{
  description: "Deterministic review persona."
  reasoning_modality: "evaluative"
}}

persona > config Reviewer@1.0.0 {{
{_REVIEW_SCHEMA_BODY}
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
    goto Review
  }}
  stage Review : persona {{
    Reviewer(text: "hi")
    goto End
  }}
  stage End {{
  }}
  outputs {{
    analysis: "${{stages.Invoke.structured.content.summary}}"
    review: "${{stages.Review.structured.content.verdict}}"
  }}
  run {{
    chorus: PatternChorus@1.0.0
  }}
}}

chorus > PatternChorus@1.0.0 {{}}
"""


# ---------------------------------------------------------------------------
# Request-recording executor (authorised additive test apparatus)
# ---------------------------------------------------------------------------


class _RequestRecordingExecutor(PersonaExecutor):
    """Records the internal request payload and the built ProviderRequest.

    Subclassing keeps every accepted contract method intact; only the
    request-construction boundary is observed, never altered.
    """

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.request_payloads: list[dict] = []
        self.provider_requests: list = []

    def _to_provider_request(self, provider_name, model_name, request_payload):
        self.request_payloads.append(request_payload)
        request = super()._to_provider_request(provider_name, model_name, request_payload)
        self.provider_requests.append(request)
        return request


def _recorder_for(outputs: dict[str, str]) -> _RequestRecordingExecutor:
    registry = ProviderRegistry()
    for name, output in outputs.items():
        registry.register(
            name, MockProviderAdapter(default_output=output), identity_version="1.0"
        )
    return _RequestRecordingExecutor(registry)


def _schema_json(io_schema: dict) -> str:
    return json.dumps(io_schema, sort_keys=True, separators=(",", ":"))


def _run_with_output(output: str, source: str | None = None):
    """Run the research-schema composition with a deterministic mock output."""
    return run_mirror(
        source if source is not None else _persona_src(_RESEARCH_SCHEMA_BODY),
        spy=_spy_for({"mock-llm": output}),
    )


class WS5CRequestCarriageConformance(unittest.TestCase):
    """WS5-C1..C2 + SC-08: authored schema reaches the provider request
    boundary as a plain mapping with a prompt-side instruction."""

    def test_normalize_request_carries_authored_io_schema(self) -> None:
        # WS5-C1: the authored io_schema is extracted from the dispatched
        # PersonaIR fields and carried through _normalize_request as a plain
        # mapping (the canonical lowering delivers plain primitives; the
        # value_ir_to_python codec covers any residual ValueIR trees).
        executor = _recorder_for({"mock-llm": _OK_RESEARCH_OUTPUT})
        result = run_mirror(_persona_src(_RESEARCH_SCHEMA_BODY), spy=executor)
        self.assertEqual(result.status, "terminated")
        self.assertEqual(len(executor.request_payloads), 1)
        payload = executor.request_payloads[0]
        self.assertEqual(payload["io_schema"], _RESEARCH_SCHEMA)

    def test_provider_request_carries_instruction_and_metadata(self) -> None:
        # WS5-C2: the provider-facing output-format instruction is appended
        # to the prompt (prompt-side only) and the schema is preserved in the
        # provenance metadata; parameters and wire payload shape unchanged.
        executor = _recorder_for({"mock-llm": _OK_RESEARCH_OUTPUT})
        result = run_mirror(_persona_src(_RESEARCH_SCHEMA_BODY), spy=executor)
        self.assertEqual(result.status, "terminated")
        request = executor.provider_requests[0]
        self.assertIn("single JSON object", request.signal.text)
        self.assertIn(_schema_json(_RESEARCH_SCHEMA), request.signal.text)
        self.assertEqual(request.metadata.get("io_schema"), _RESEARCH_SCHEMA)
        self.assertEqual(request.signal.metadata.get("io_schema"), _RESEARCH_SCHEMA)
        self.assertIn("temperature", request.parameters)
        self.assertIn("max_tokens", request.parameters)

    def test_schemaless_persona_has_no_instruction_and_no_metadata_key(self) -> None:
        # D-4 / PM-18 parity: a schema-less persona produces NO output-format
        # instruction and NO io_schema metadata key; the opaque_text fallback
        # contract is byte-identical to the accepted WS5-A behaviour.
        executor = _recorder_for({"mock-llm": "PLAIN OPAQUE TEXT"})
        result = run_mirror(_persona_src(""), spy=executor)
        self.assertEqual(result.status, "terminated")
        self.assertEqual(result.accumulated_outputs["stage_Invoke"]["output"], "PLAIN OPAQUE TEXT")
        self.assertNotIn("structured", result.accumulated_outputs["stage_Invoke"])
        payload = executor.request_payloads[0]
        self.assertIsNone(payload["io_schema"])
        request = executor.provider_requests[0]
        self.assertNotIn("single JSON object", request.signal.text)
        self.assertNotIn("io_schema", request.metadata)
        self.assertNotIn("io_schema", request.signal.metadata)

    def test_prompt_and_metadata_are_deterministic_across_runs(self) -> None:
        # WS5-C8 (replay/determinism): identical compositions produce
        # byte-identical prompts and io_schema metadata.
        prompts: list[str] = []
        metas: list[str] = []
        for _ in range(2):
            executor = _recorder_for({"mock-llm": _OK_RESEARCH_OUTPUT})
            run_mirror(_persona_src(_RESEARCH_SCHEMA_BODY), spy=executor)
            prompts.append(executor.provider_requests[0].signal.text)
            metas.append(_schema_json(executor.provider_requests[0].metadata["io_schema"]))
        self.assertEqual(prompts[0], prompts[1])
        self.assertEqual(metas[0], metas[1])

    def test_malformed_io_schema_fails_loud_at_carriage(self) -> None:
        # Fail-closed parity with the accepted WS5-A declared-schema guard:
        # a malformed declared schema never reaches provider dispatch. The
        # canonical lowering rejects this shape at parse time, so the
        # executor boundary is exercised directly (hand-built PersonaIR).
        persona_ir = PersonaIR(
            name="Analyst",
            version="1.0.0",
            cognition={},
            config={"io_schema": StringIR(value="not-a-mapping")},
        )
        executor = _recorder_for({"mock-llm": _OK_RESEARCH_OUTPUT})
        with self.assertRaises(PersonaExecutionError):
            executor._extract_io_schema(persona_ir)
        self.assertEqual(executor.provider_requests, [])

    def test_value_ir_schema_tree_is_normalised(self) -> None:
        # WS5-A normalisation semantics: a ValueIR io_schema tree (as carried
        # verbatim by the lowering carriage) converts through the accepted
        # value_ir_to_python codec with structure and types preserved.
        persona_ir = PersonaIR(
            name="Analyst",
            version="1.0.0",
            cognition={},
            config={
                "io_schema": MapIR(
                    entries={
                        "outputs": MapIR(
                            entries={
                                "fields": MapIR(
                                    entries={"summary": StringIR(value="string")}
                                )
                            }
                        )
                    }
                )
            },
        )
        executor = _recorder_for({"mock-llm": _OK_RESEARCH_OUTPUT})
        extracted = executor._extract_io_schema(persona_ir)
        self.assertEqual(extracted, {"outputs": {"fields": {"summary": "string"}}})


class WS5CMaterialisationConformance(unittest.TestCase):
    """WS5-C3..C5, C7, C9 + SC-05..SC-07, SC-09: strict parsing retained,
    schema-specific validation, canonical publication."""

    def test_fenced_response_still_fails_explicitly(self) -> None:
        # D-3: strict JSON parsing is RETAINED. A Markdown-fenced response
        # continues to fail with the existing parse-failure classification;
        # no fence-tolerant parsing is authorised.
        fenced = "```json\n" + _OK_RESEARCH_OUTPUT + "\n```"
        result = _run_with_output(fenced)
        self.assertEqual(result.status, "error")
        error = _first_error(result)
        self.assertEqual(error["code"], "runtime.stage.persona_output_parse_failed")
        metadata = error["metadata"]
        self.assertEqual(metadata.get("reason"), "invalid_json")
        self.assertFalse(result.accumulated_outputs.get("stage_Invoke"))

    def test_wrong_type_fails_validation(self) -> None:
        # SC-05: a declared-type mismatch is an explicit validation failure.
        result = _run_with_output(json.dumps({"summary": "ok", "score": "high"}))
        self.assertEqual(result.status, "error")
        error = _first_error(result)
        self.assertEqual(error["code"], "runtime.stage.persona_output_schema_failed")
        self.assertEqual(error["metadata"].get("reason"), "schema_violation")

    def test_missing_required_field_fails_validation(self) -> None:
        # SC-06: a declared required field absent from the response fails.
        result = _run_with_output(json.dumps({"score": 0.5}))
        self.assertEqual(result.status, "error")
        error = _first_error(result)
        self.assertEqual(error["code"], "runtime.stage.persona_output_schema_failed")
        self.assertEqual(error["metadata"].get("reason"), "constraint_violation")

    def test_two_personas_independent_schemas(self) -> None:
        # WS5-C4 / SC-01..04 / SC-07 / SC-08 / E2E-C2: two independently
        # defined persona schemas validate independently through the common
        # materialisation boundary; typed content is preserved per schema;
        # declared composition outputs publish each schema's field.
        output = json.dumps(
            {
                "summary": "research done",
                "score": 0.9,
                "tags": ["a", "b"],
                "verdict": "pass",
                "approved": True,
            }
        )
        result = run_mirror(
            _TWO_SCHEMA_SRC,
            filename="ws5c_two_schemas.chord",
            spy=_spy_for({"mock-llm": output}),
        )
        self.assertEqual(result.status, "terminated")
        analyst_structured = result.accumulated_outputs["stage_Invoke"]["structured"]
        reviewer_structured = result.accumulated_outputs["stage_Review"]["structured"]
        # Schema identity attribution (SC-08): the common source marker with
        # persona-specific declarations; no leakage between configurations.
        self.assertEqual(
            analyst_structured["persona"], {"name": "Analyst", "version": "1.0.0"}
        )
        self.assertEqual(
            reviewer_structured["persona"], {"name": "Reviewer", "version": "1.0.0"}
        )
        self.assertEqual(
            analyst_structured["schema"]["declared_fields"], ["score", "summary", "tags"]
        )
        self.assertEqual(
            reviewer_structured["schema"]["declared_fields"], ["approved", "verdict"]
        )
        self.assertEqual(
            analyst_structured["schema"]["source"], "authored_persona_config_io_schema"
        )
        self.assertEqual(
            reviewer_structured["schema"]["source"],
            analyst_structured["schema"]["source"],
        )
        self.assertNotEqual(
            analyst_structured["schema"]["type_tokens"],
            reviewer_structured["schema"]["type_tokens"],
        )
        # Typed content preservation (SC-05/SC-10).
        self.assertIsInstance(analyst_structured["content"]["score"], float)
        self.assertIsInstance(analyst_structured["content"]["tags"], list)
        self.assertIsInstance(reviewer_structured["content"]["approved"], bool)
        # Declared composition outputs: per-schema field consumption (SC-09).
        terminal = result.accumulated_outputs.get("stage_ScenaOutputs") or {}
        self.assertEqual(terminal, {"analysis": "research done", "review": "pass"})
        # Both authored identities appear in provenance, in execution order.
        provs = _provenances(result)
        self.assertEqual(len(provs), 2)
        self.assertEqual(provs[0]["persona"], {"name": "Analyst", "version": "1.0.0"})
        self.assertEqual(provs[1]["persona"], {"name": "Reviewer", "version": "1.0.0"})

    def test_governance_refusal_prevents_provider_request(self) -> None:
        # WS5-C9 / E2E-C4: governance admission refuses the persona BEFORE
        # any provider request is constructed; the schema carriage cannot
        # bypass admission and no successful output is published.
        executor = _recorder_for({"mock-llm": _OK_RESEARCH_OUTPUT})
        result = run_mirror(
            _persona_src(_RESEARCH_SCHEMA_BODY),
            spy=executor,
            persona_context_override=_narrow_allowlist,
        )
        self.assertEqual(result.status, "error")
        error = _first_error(result)
        self.assertEqual(error["metadata"].get("admission_code"), "X9.E002")
        self.assertIs(error["metadata"].get("refused_before_provider_execution"), True)
        self.assertEqual(executor.provider_requests, [])

    def test_structured_output_publishes_through_declared_outputs(self) -> None:
        # WS5-C7 / SC-09: the validated structured result remains consumable
        # through the accepted generic WS-3 binding contract (declared
        # composition output referencing the structured envelope field).
        result = run_mirror(
            _persona_src(
                _RESEARCH_SCHEMA_BODY,
                'result: "${stages.Invoke.structured.content.summary}"',
            ),
            filename="ws5c_declared_output.chord",
            spy=_spy_for({"mock-llm": _OK_RESEARCH_OUTPUT}),
        )
        self.assertEqual(result.status, "terminated")
        terminal = result.accumulated_outputs.get("stage_ScenaOutputs") or {}
        self.assertEqual(terminal, {"result": "all good"})


if __name__ == "__main__":
    unittest.main()
