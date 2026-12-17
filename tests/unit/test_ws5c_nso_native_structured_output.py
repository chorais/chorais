"""WS5-C native structured output (Option B) deterministic conformance.

Commission AUTHORITY-CHORAIS-MVP-ER-01-WS5C-NATIVE-STRUCTURED-OUTPUT-
IMPLEMENTATION-01, under parents AUTHORITY-CHORAIS-MVP-ER-01-WS5C-LIVE-
STRUCTURED-OUTPUT-CORRECTIVE-ASSESSMENT-01 (Option B ADOPTED), WS5-C-LIVE-
GENERATION-ROBUSTNESS-01 (temperature NOT the blocker) and WS5-C-EXECUTION-
MEMORY-DETERMINISM-01 (generation nondeterminism permitted; no replay
mechanism introduced).

Scope: provider-native structured output on the in-process provider request
path. Permitted surfaces (Document 1 §4): ``persona_executor.py`` (pinned;
translation + native-format carriage) and the existing Ollama adapter
(``ollama_llm.py``, unpinned; additive wire ``format`` mapping). The Ollama
transport is verified pass-through, not modified. CIET validation, strict
parsing, schema-less ``opaque_text``, governance admission and the frozen
``ProviderRequest``/``ProviderSignal`` structures are preserved.

These tests evidence NSO-01..NSO-24 on the deterministic mock transport.
Live-model conformance (LIVE-NSO-01..15) is SEPARATELY identified and can
never be satisfied here; a mock response cannot satisfy the live gates.

Evidence route: the canonical ``run_chord`` mirror pipeline and the
request-recording executor subclass shared with the accepted WS5-A/WS5-C
harnesses; wire-level capture uses the real ``OllamaLLMProviderBackend``
with an injectable transport.
"""

from __future__ import annotations

import json
import unittest
from dataclasses import is_dataclass
from datetime import datetime, timezone

from tests.unit.test_ws5a_persona_e2e import (
    _first_error,
    _narrow_allowlist,
    _provenances,
    _spy_for,
    _serialise,
    run_mirror,
)
from tests.unit.test_ws5c_schema_carriage import (
    _OK_RESEARCH_OUTPUT,
    _RESEARCH_SCHEMA_BODY,
    _TWO_SCHEMA_SRC,
    _persona_src,
)

from chorais.providers.mock_provider import MockProviderAdapter
from chorais.providers.models import ProviderRequest, ProviderSignal
from chorais.providers.ollama_llm import OllamaLLMProviderBackend
from chorais.providers.registry import ProviderRegistry
from chorais.runtime.errors import TypedProviderError
from chorais.runtime.persona_executor import PersonaExecutor

# ---------------------------------------------------------------------------
# Recording executor (authorised additive test apparatus, shared pattern)
# ---------------------------------------------------------------------------

from tests.unit.test_ws5c_schema_carriage import _RequestRecordingExecutor


def _recorder_for(outputs: dict[str, str]) -> _RequestRecordingExecutor:
    registry = ProviderRegistry()
    for name, output in outputs.items():
        registry.register(
            name, MockProviderAdapter(default_output=output), identity_version="1.0"
        )
    return _RequestRecordingExecutor(registry)


# ---------------------------------------------------------------------------
# Expected native formats (NSO-D2 translation contract)
# ---------------------------------------------------------------------------

_RESEARCH_NATIVE_FORMAT = {
    "type": "object",
    "properties": {
        "score": {"type": "number"},
        "summary": {"type": "string"},
        "tags": {"type": "array"},
    },
    "required": ["score", "summary"],
}

_REVIEW_NATIVE_FORMAT = {
    "type": "object",
    "properties": {
        "approved": {"type": "boolean"},
        "verdict": {"type": "string"},
    },
    "required": ["approved", "verdict"],
}


def _run_native(output: str, source=None):
    return run_mirror(
        source if source is not None else _persona_src(_RESEARCH_SCHEMA_BODY),
        spy=_spy_for({"mock-llm": output}),
    )


# ---------------------------------------------------------------------------
# Wire-capture transport (real adapter, injectable transport — NSO-06)
# ---------------------------------------------------------------------------


class _WireCaptureTransport:
    def __init__(self, response: str = '{"summary": "ok"}'):
        self.payloads: list[dict] = []
        self._response = response

    def __call__(self, payload: dict) -> dict:
        self.payloads.append(payload)
        return {"response": self._response}


def _adapter_request(
    parameters: dict | None = None,
    metadata: dict | None = None,
    model: str = "gemma4:12b",
) -> ProviderRequest:
    return ProviderRequest(
        provider_name="ollama",
        model_name=model,
        signal=ProviderSignal(
            text="hi",
            metadata=dict(metadata or {}),
            source="user",
            timestamp=datetime.now(timezone.utc),
        ),
        parameters=dict(parameters or {"temperature": 0.0, "max_tokens": 64}),
        metadata=dict(metadata or {}),
    )


class NSOTranslationConformance(unittest.TestCase):
    """NSO-02..NSO-05: the authored io_schema translates faithfully; the
    enforced-parity contract (exactly CIET-enforced semantics) holds."""

    def test_nso02_research_schema_translates(self) -> None:
        fmt, notes = PersonaExecutor._io_schema_to_native_format(
            {
                "outputs": {
                    "type": "single",
                    "fields": {
                        "summary": "string",
                        "score": "number",
                        "tags": {"type": "list", "required": False},
                    },
                }
            }
        )
        self.assertEqual(fmt, _RESEARCH_NATIVE_FORMAT)
        self.assertEqual(notes, [])

    def test_nso03_required_semantics_preserved(self) -> None:
        # String-token declaration implies required (accepted WS5-A contract);
        # map-rule carries the authored flag.
        fmt, _ = PersonaExecutor._io_schema_to_native_format(
            {"outputs": {"fields": {"a": "string", "b": {"type": "string", "required": False}}}}
        )
        self.assertEqual(fmt["required"], ["a"])

    def test_nso04_optional_fields_not_required(self) -> None:
        fmt, _ = PersonaExecutor._io_schema_to_native_format(
            {"outputs": {"fields": {"a": {"type": "int", "required": False}}}}
        )
        self.assertEqual(fmt["properties"]["a"], {"type": "integer"})
        self.assertEqual(fmt["required"], [])

    def test_nso05_type_preservation(self) -> None:
        fmt, _ = PersonaExecutor._io_schema_to_native_format(
            {
                "outputs": {
                    "fields": {
                        "s": "string",
                        "n": "float",
                        "i": "int",
                        "b": "bool",
                        "o": "object",
                        "l": "list",
                        "z": "null",
                    }
                }
            }
        )
        self.assertEqual(
            fmt["properties"],
            {
                "b": {"type": "boolean"},
                "i": {"type": "integer"},
                "l": {"type": "array"},
                "n": {"type": "number"},
                "o": {"type": "object"},
                "s": {"type": "string"},
                "z": {"type": "null"},
            },
        )

    def test_list_element_constraint_stays_declarative_only(self) -> None:
        # Enforced parity: CIET does not enforce element types, so the native
        # format must not either; the constraint is recorded as a note.
        fmt, notes = PersonaExecutor._io_schema_to_native_format(
            {"outputs": {"fields": {"tags": "list<string>"}}}
        )
        self.assertEqual(fmt["properties"]["tags"], {"type": "array"})
        self.assertEqual(len(notes), 1)
        self.assertIn("declarative-only", notes[0])

    def test_unknown_rule_keys_recorded_never_forwarded(self) -> None:
        fmt, notes = PersonaExecutor._io_schema_to_native_format(
            {
                "outputs": {
                    "fields": {
                        "a": {"type": "string", "pattern": "^x", "minLength": 2}
                    }
                }
            }
        )
        self.assertEqual(fmt["properties"]["a"], {"type": "string"})
        self.assertEqual(len(notes), 1)
        self.assertIn("'minLength', 'pattern'", notes[0])
        self.assertNotIn("pattern", fmt["properties"]["a"])

    def test_no_additionalproperties_or_items_emitted(self) -> None:
        # The native format is neither stronger nor weaker than CIET.
        fmt, _ = PersonaExecutor._io_schema_to_native_format(
            {"outputs": {"fields": {"a": "string", "l": "list"}}}
        )
        self.assertNotIn("additionalProperties", fmt)
        self.assertNotIn("items", fmt["properties"]["l"])

    def test_unsupported_type_token_excluded_with_note(self) -> None:
        # Final WS5-C design (NSO-22 parity): an unrepresentable type token is
        # EXCLUDED from the native format with an explicit note — never
        # forwarded, never guessed. CIET validation remains the sole
        # enforcement post-hoc under the accepted WS5-A verbatim token
        # semantics, so the accepted WS5-A conformance population is preserved
        # exactly (a fail-closed raise here regressed an accepted WS5-A
        # dispatch test and was rejected).
        fmt, notes = PersonaExecutor._io_schema_to_native_format(
            {"outputs": {"fields": {"a": "weirdtype"}}}
        )
        self.assertNotIn("a", fmt["properties"])
        self.assertNotIn("a", fmt["required"])
        self.assertEqual(len(notes), 1)
        self.assertIn("'a'", notes[0])
        self.assertIn("excluded", notes[0])
        self.assertIn("CIET validation remains the sole", notes[0])

    def test_empty_type_token_excluded_with_note(self) -> None:
        # The empty token (map-rule with no ``type``) is treated identically:
        # excluded from the native format, recorded, left to CIET.
        fmt, notes = PersonaExecutor._io_schema_to_native_format(
            {"outputs": {"fields": {"a": {"required": True}}}}
        )
        self.assertNotIn("a", fmt["properties"])
        self.assertNotIn("a", fmt["required"])
        self.assertEqual(len(notes), 1)
        self.assertIn("'a'", notes[0])
        self.assertIn("excluded", notes[0])

    def test_malformed_shapes_fail_closed(self) -> None:
        with self.assertRaises(Exception):
            PersonaExecutor._io_schema_to_native_format({"outputs": "not-a-mapping"})
        with self.assertRaises(Exception):
            PersonaExecutor._io_schema_to_native_format({"outputs": {"fields": [1]}})
        with self.assertRaises(Exception):
            PersonaExecutor._io_schema_to_native_format(
                {"outputs": {"fields": {"a": 42}}}
            )

    def test_vacuous_schema_translates(self) -> None:
        # The accepted WS5-A preparation treats a declared-but-vacuous schema
        # as valid; the native format carries it honestly.
        fmt, notes = PersonaExecutor._io_schema_to_native_format({"outputs": {}})
        self.assertEqual(fmt, {"type": "object", "properties": {}, "required": []})
        self.assertEqual(notes, [])

    def test_translation_is_deterministic(self) -> None:
        schema = {
            "outputs": {
                "fields": {
                    "z": "string",
                    "a": {"type": "int", "required": False},
                    "m": {"type": "string", "extra": 1},
                }
            }
        }
        first = PersonaExecutor._io_schema_to_native_format(schema)
        second = PersonaExecutor._io_schema_to_native_format(schema)
        self.assertEqual(json.dumps(first, sort_keys=True), json.dumps(second, sort_keys=True))


class NSORequestCarriageConformance(unittest.TestCase):
    """NSO-01, NSO-06..NSO-08, NSO-17, NSO-20, NSO-22: the translated schema
    reaches the provider request and the Ollama wire payload; frozen request
    structures, schema-less parity and provenance attribution preserved."""

    def test_nso01_schema_reaches_provider_boundary(self) -> None:
        executor = _recorder_for({"mock-llm": _OK_RESEARCH_OUTPUT})
        result = run_mirror(_persona_src(_RESEARCH_SCHEMA_BODY), spy=executor)
        self.assertEqual(result.status, "terminated")
        request = executor.provider_requests[0]
        self.assertEqual(request.parameters.get("format"), _RESEARCH_NATIVE_FORMAT)

    def test_nso06_wire_payload_carries_format(self) -> None:
        transport = _WireCaptureTransport()
        backend = OllamaLLMProviderBackend(transport=transport)
        response = backend.invoke(
            _adapter_request(
                parameters={
                    "temperature": 0.0,
                    "max_tokens": 64,
                    "format": dict(_RESEARCH_NATIVE_FORMAT),
                }
            )
        )
        self.assertEqual(len(transport.payloads), 1)
        payload = transport.payloads[0]
        self.assertEqual(payload.get("format"), _RESEARCH_NATIVE_FORMAT)
        # The accepted wire keys are unchanged; format is additive.
        for key in ("model", "prompt", "stream", "options"):
            self.assertIn(key, payload)
        self.assertEqual(response.metadata.get("structured_output_requested"), True)

    def test_nso06_invalid_format_fails_closed_before_transport(self) -> None:
        transport = _WireCaptureTransport()
        backend = OllamaLLMProviderBackend(transport=transport)
        with self.assertRaises(TypedProviderError):
            backend.invoke(_adapter_request(parameters={"format": "not-a-mapping"}))
        self.assertEqual(transport.payloads, [])

    def test_nso07_frozen_request_contract_preserved(self) -> None:
        # No ProviderRequest/ProviderSignal field or type change: the dataclass
        # shape is untouched and the open mappings carry the additive keys.
        executor = _recorder_for({"mock-llm": _OK_RESEARCH_OUTPUT})
        run_mirror(_persona_src(_RESEARCH_SCHEMA_BODY), spy=executor)
        request = executor.provider_requests[0]
        self.assertTrue(is_dataclass(request) or hasattr(request, "__dataclass_fields__"))
        for field in ("provider_name", "model_name", "signal", "parameters", "metadata"):
            self.assertTrue(hasattr(request, field))

    def test_nso08_provider_identity_attributable(self) -> None:
        executor = _recorder_for({"mock-llm": _OK_RESEARCH_OUTPUT})
        run_mirror(_persona_src(_RESEARCH_SCHEMA_BODY), spy=executor)
        request = executor.provider_requests[0]
        self.assertEqual(request.provider_name, "mock-llm")
        # The mock registry resolves the declared model to its registry
        # identity; the resolved model name is carried verbatim (never None).
        self.assertTrue(request.model_name)
        self.assertEqual(request.model_name, "default")

    def test_nso17_schemaless_wire_and_request_parity(self) -> None:
        # Schema-less persona: parameters stay exactly {temperature,
        # max_tokens}; no io_schema metadata keys; the adapter wire payload
        # carries NO format key (byte-identical opaque_text contract).
        executor = _recorder_for({"mock-llm": "PLAIN OPAQUE TEXT"})
        result = run_mirror(_persona_src(""), spy=executor)
        self.assertEqual(result.status, "terminated")
        request = executor.provider_requests[0]
        self.assertEqual(
            sorted(request.parameters.keys()), ["max_tokens", "temperature"]
        )
        self.assertNotIn("io_schema", request.metadata)
        self.assertNotIn("io_schema_native_format", request.metadata)
        transport = _WireCaptureTransport()
        backend = OllamaLLMProviderBackend(transport=transport)
        response = backend.invoke(_adapter_request())
        self.assertNotIn("format", transport.payloads[0])
        self.assertNotIn("structured_output_requested", response.metadata)

    def test_nso20_native_provenance_attributable(self) -> None:
        executor = _recorder_for({"mock-llm": _OK_RESEARCH_OUTPUT})
        run_mirror(_persona_src(_RESEARCH_SCHEMA_BODY), spy=executor)
        request = executor.provider_requests[0]
        # Original authored schema preserved for post-hoc CIET validation.
        self.assertIn("io_schema", request.metadata)
        self.assertIn("io_schema", request.signal.metadata)
        self.assertEqual(request.metadata.get("io_schema_native_format"), True)
        self.assertNotIn("io_schema_native_notes", request.metadata)
        # Provider/model attribution rides the request identity.
        self.assertEqual(request.provider_name, "mock-llm")

    def test_nso20_notes_recorded_when_declarative_only(self) -> None:
        source = _persona_src(
            "io_schema {\n  outputs {\n    fields {\n"
            "      tags: \"list<string>\"\n"
            "    }\n  }\n}"
        )
        executor = _recorder_for({"mock-llm": json.dumps({"tags": ["x"]})})
        result = run_mirror(source, spy=executor)
        self.assertEqual(result.status, "terminated")
        request = executor.provider_requests[0]
        self.assertEqual(request.metadata.get("io_schema_native_format"), True)
        notes = request.metadata.get("io_schema_native_notes")
        self.assertEqual(len(notes), 1)
        self.assertIn("declarative-only", notes[0])
        self.assertEqual(
            request.parameters.get("format"),
            {"type": "object", "properties": {"tags": {"type": "array"}}, "required": ["tags"]},
        )

    def test_nso22_prompt_side_instruction_retained(self) -> None:
        # W5C-1 behaviour preserved additively: the prompt-side instruction
        # remains; native format is an additional provider-facing mechanism.
        executor = _recorder_for({"mock-llm": _OK_RESEARCH_OUTPUT})
        run_mirror(_persona_src(_RESEARCH_SCHEMA_BODY), spy=executor)
        self.assertIn("single JSON object", executor.provider_requests[0].signal.text)


class NSOMaterialisationConformance(unittest.TestCase):
    """NSO-09..NSO-16, NSO-18, NSO-19, NSO-21, NSO-24: strict parsing and
    CIET validation remain binding; failure semantics and publication
    preserved; determinism without a replay mechanism."""

    def test_nso09_10_valid_response_materialises_through_ciet(self) -> None:
        result = _run_native(_OK_RESEARCH_OUTPUT)
        self.assertEqual(result.status, "terminated")
        structured = result.accumulated_outputs["stage_Invoke"]["structured"]
        self.assertEqual(structured["schema"]["source"], "authored_persona_config_io_schema")
        self.assertEqual(structured["content"]["score"], 0.75)
        self.assertIsInstance(structured["content"]["tags"], list)

    def test_nso11_missing_required_field_fails(self) -> None:
        result = _run_native(json.dumps({"score": 0.5}))
        self.assertEqual(result.status, "error")
        error = _first_error(result)
        self.assertEqual(error["code"], "runtime.stage.persona_output_schema_failed")
        self.assertEqual(error["metadata"].get("reason"), "constraint_violation")

    def test_nso12_wrong_type_fails(self) -> None:
        result = _run_native(json.dumps({"summary": "ok", "score": "high"}))
        self.assertEqual(result.status, "error")
        error = _first_error(result)
        self.assertEqual(error["code"], "runtime.stage.persona_output_schema_failed")
        self.assertEqual(error["metadata"].get("reason"), "schema_violation")

    def test_nso13_malformed_json_fails(self) -> None:
        result = _run_native('{"summary": "ok", "score": ')
        self.assertEqual(result.status, "error")
        error = _first_error(result)
        self.assertEqual(error["code"], "runtime.stage.persona_output_parse_failed")
        self.assertEqual(error["metadata"].get("reason"), "invalid_json")

    def test_nso14_fenced_response_rejected(self) -> None:
        fenced = "```json\n" + _OK_RESEARCH_OUTPUT + "\n```"
        result = _run_native(fenced)
        self.assertEqual(result.status, "error")
        error = _first_error(result)
        self.assertEqual(error["code"], "runtime.stage.persona_output_parse_failed")

    def test_nso15_schema_wrapper_mirroring_rejected(self) -> None:
        # The llama3.1 failure class: the model mirrors the schema-conforming
        # object inside a wrapper. Strict parsing succeeds but the top-level
        # object does not declare the required fields — CIET fails it loudly;
        # the wrapper is never unwrapped into a successful result.
        wrapped = json.dumps({"result": {"summary": "ok", "score": 0.5}})
        result = _run_native(wrapped)
        self.assertEqual(result.status, "error")
        error = _first_error(result)
        self.assertEqual(error["code"], "runtime.stage.persona_output_schema_failed")
        self.assertEqual(error["metadata"].get("reason"), "constraint_violation")

    def test_nso16_governance_refusal_prevents_request(self) -> None:
        executor = _recorder_for({"mock-llm": _OK_RESEARCH_OUTPUT})
        result = run_mirror(
            _persona_src(_RESEARCH_SCHEMA_BODY),
            spy=executor,
            persona_context_override=_narrow_allowlist,
        )
        self.assertEqual(result.status, "error")
        error = _first_error(result)
        self.assertEqual(error["metadata"].get("admission_code"), "X9.E002")
        self.assertEqual(executor.provider_requests, [])

    def test_nso18_ws3_binding_consumes_validated_result(self) -> None:
        result = run_mirror(
            _persona_src(
                _RESEARCH_SCHEMA_BODY,
                'result: "${stages.Invoke.structured.content.summary}"',
            ),
            spy=_spy_for({"mock-llm": _OK_RESEARCH_OUTPUT}),
        )
        self.assertEqual(result.status, "terminated")
        terminal = result.accumulated_outputs.get("stage_ScenaOutputs") or {}
        self.assertEqual(terminal, {"result": "all good"})

    def test_nso19_cli_json_output_integrity(self) -> None:
        # Canonical serialisation (the CLI JSON pathway) preserves the typed
        # structured content: field names and JSON-compatible types intact.
        result = _run_native(_OK_RESEARCH_OUTPUT)
        payload = json.loads(_serialise(result))
        stage = payload["accumulated_outputs"]["stage_Invoke"]
        self.assertEqual(stage["structured"]["content"]["summary"], "all good")
        self.assertIsInstance(stage["structured"]["content"]["score"], float)
        self.assertIsInstance(stage["structured"]["content"]["tags"], list)

    def test_nso21_deterministic_no_replay_machinery(self) -> None:
        # Identical compositions produce byte-identical native formats; no
        # retry or replay mechanism exists (single adapter invocation per
        # execution; repeated runs are new executions, not replay).
        formats: list[str] = []
        for _ in range(2):
            executor = _recorder_for({"mock-llm": _OK_RESEARCH_OUTPUT})
            run_mirror(_persona_src(_RESEARCH_SCHEMA_BODY), spy=executor)
            fmt = executor.provider_requests[0].parameters.get("format")
            formats.append(json.dumps(fmt, sort_keys=True))
        self.assertEqual(formats[0], formats[1])

    def test_nso24_two_personas_independent_native_schemas(self) -> None:
        # No second materialisation engine: both personas dispatch through the
        # one translation and validate through the one CIET boundary.
        combined = json.dumps(
            {
                "summary": "research done",
                "score": 0.9,
                "tags": ["a"],
                "verdict": "pass",
                "approved": True,
            }
        )
        executor = _recorder_for({"mock-llm": combined})
        result = run_mirror(_TWO_SCHEMA_SRC, filename="ws5c_nso_two.chord", spy=executor)
        self.assertEqual(result.status, "terminated")
        formats = [
            json.dumps(request.parameters.get("format"), sort_keys=True)
            for request in executor.provider_requests
        ]
        self.assertEqual(json.loads(formats[0]), _RESEARCH_NATIVE_FORMAT)
        self.assertEqual(json.loads(formats[1]), _REVIEW_NATIVE_FORMAT)
        self.assertNotEqual(formats[0], formats[1])
        provs = _provenances(result)
        self.assertEqual(len(provs), 2)


if __name__ == "__main__":
    unittest.main()
