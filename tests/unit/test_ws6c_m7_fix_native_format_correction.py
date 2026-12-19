"""WS6-C M7-FIX — narrow WS5-C native-format correction conformance.

Corrective instrument: AUTHORITY-CHORAIS-MVP-ER-01-WS6C-M7-CORRECTIVE-
DISPOSITION-01 (Option A SELECTED — narrow certified-surface exception for
``chorais/runtime/persona_executor.py``, region ``_io_schema_to_native_format``
plus the minimum directly associated prompt-format construction), under the
M7 commission checklist and the M1..M6 Authority checkpoint dispositions.

The M7 live evidence demonstrated that the existing WS5-C native-output
contract constrained an authored multiple-output persona to a SINGLE JSON
object, structurally blocking live R-28 multiple-document materialisation
(runtime R-28 support accepted at M4; full unit suite 10,923 green). The
correction is bounded: an explicitly authored
``io_schema.outputs.multiplicity: "multiple"`` declaration selects an
array-compatible native representation (document array whose element schema
is the per-document object constraint) and the matching prompt-side
instruction. Single-output behaviour is byte-identical (FIX-C02).

These tests evidence FIX-C01..FIX-C06 and FIX-C08 on the deterministic mock
transport and the real Ollama adapter with an injectable transport. FIX-C04
and FIX-C05 are additionally evidenced by the unchanged M4 suite
(``test_ws6c_r28_multiple_outputs.py``) rerun in the targeted regression;
FIX-C07's no-repair/no-fallback contract is evidenced by the M4 strict-parse
suite plus the determinism assertions here. FIX-C09 is the targeted
regression run itself; FIX-C10 is the interim XM8 drift ledger entry.

No transport, Registry, governance, consensus-engine, response-repair or
single-output schema change occurs. WS6-C closure remains AUTHORITY-RESERVED.
"""

from __future__ import annotations

import hashlib
import json
import unittest
from pathlib import Path

from tests.unit.test_ws5c_nso_native_structured_output import (
    _RESEARCH_NATIVE_FORMAT,
    _WireCaptureTransport,
)
from tests.unit.test_ws5c_schema_carriage import (
    _OK_RESEARCH_OUTPUT,
    _RESEARCH_SCHEMA_BODY,
    _persona_src,
)
from tests.unit.test_ws5c_schema_carriage import _RequestRecordingExecutor
from tests.unit.test_ws5a_persona_e2e import _spy_for, run_mirror

from chorais.providers.ollama_llm import OllamaLLMProviderBackend
from chorais.providers.models import ProviderRequest, ProviderSignal
from chorais.runtime.persona_executor import PersonaExecutor

_REPO_ROOT = Path(__file__).resolve().parents[2]

# ---------------------------------------------------------------------------
# Recorded post-M7 baseline digests (interim XM8 drift ledger, M7 section;
# corrective disposition §3/C08: no transport or governance modification).
# ---------------------------------------------------------------------------

_BASELINE_DIGESTS = {
    "chorais/providers/ollama_llm.py": "2b0b0e3f6ddfeb75de8fc0444dd04aa24e49988f6a61233a987dc1151d8921a5",
    # Interim drift attribution (2026-12-18): stage_executor.py drifted from
    # the post-M7 baseline 765b3518ce15408097451f59fc0c5fb3b372b589993574b451221ec6c33587c6
    # through the additive WS6-D D1 institutional-identity _ws6d_* methods
    # (AUTHORITY-CHORAIS-MVP-ER-01-WS6D-CERTIFIED-IMPLEMENTATION-AND-MILESTONE-EXECUTION-COMMISSION-01;
    # D1 checkpoint accepted, evidence
    # tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS6D-D1-INSTITUTIONAL-IDENTITY-IMPLEMENTATION-REPORT-01.md),
    # and further through the WS6-D D2-L3 binding-events splice on stage
    # success (AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-CONSOLIDATED-LANGUAGE-
    # IMPLEMENTATION-AND-PARSER-REGENERATION-COMMISSION-02 §8: binding_resolved
    # evidence events now propagate on the success path, required by the
    # F-L3-45..47 provenance fixtures; evidence
    # tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS6D-D2-COMM02-L3-TYPED-EXPRESSIONS-AND-IMMUTABLE-BINDINGS-REPORT-01.md).
    # Transport and governance surfaces are unchanged; the splice only
    # prepends already-produced binding evidence events to result.events.
    #
    # Interim drift attribution (2026-12-18, D2-L4): stage_executor.py
    # drifted again from the D2-L3 baseline 25e475ff… through the additive
    # conditional-execution pre-pass (COMMISSION-02 §§9–11: conditional
    # condition evaluation/typing/journalling before any row executes,
    # Boolean-only admissibility gate, selected-branch row carriage under
    # the reserved __conditional_rows__ key, strict all-branch EBC-1A
    # invocation-kind scan and the synthetic tool_ids fallback skip; same
    # milestone evidence as the F-C01..F-C32 fixtures). No transport or
    # governance modification: the pre-pass only stages rows/events before
    # the existing sequential invocation machinery runs.
    # Consolidated re-pin (2026-12-19, DEC-3 of AUTHORITY-CHORAIS-MVP-ER-01-WS6D-XM8-
    # CONSOLIDATED-REFREEZE-AND-STALE-PIN-PRESERVATION-AUTHORITY-01): the prior pin
    # 2d4385db… was the D2-L4 close value; the surface moved through the checkpoint-
    # accepted WS6-D D4a/D4b/D5/D6 chain (ledger D4A-1 → D4B-1 → D5-1 → D6-1) to the
    # final D7-close digest below, now also the XM8 manifest pin (405-member freeze).
    "chorais/runtime/stage_executor.py": "a283bce4b10d60fca1bb880bb95942efde4b052b285508e7590b3c674fb57d65",
    "chorais/runtime/structured_consumption.py": "2e010eb140030c926289a76d953bd87c66c34012c18a21614e8411025befd0d6",
    # Consolidated re-pin (2026-12-19, DEC-3, preservation instrument as above): the
    # prior pin d3f6394a… was the pre-D1 baseline; the surface moved through the
    # checkpoint-accepted D4b/D6 chain (ledger D4B-3 → D6-5, including the accepted
    # D6 write-boundary isolation correction Q-D6-3) to the final D7-close digest.
    "chorais/runtime/accepted_output_journal.py": "0269b66be35c789a7f2999b40b52cd36845538d306536838b29d538bd2ab532b",
    # Consolidated re-pin (2026-12-19, DEC-3, preservation instrument as above): the
    # prior pin 6ae005a0… was the post-M7 baseline; the surface drifted at the D6
    # institutional-provenance record extension (ledger D6-2, checkpoint-accepted).
    "chorais/runtime/replay_contract.py": "7dfacc7d9b260a4a15e814542d8b1f9981fbe5bd142e8d49a51f6b45deb5ba17",
    # Consolidated re-pin (2026-12-19, DEC-3, preservation instrument as above): the
    # prior pin a73b397d… was the post-M7 baseline; the surface drifted at the D6
    # replay-harness consumption wiring (ledger D6-3, checkpoint-accepted).
    "chorais/runtime/replay_harness.py": "20583ffe61de055196ce760aee4a533dba64632eda82c4b285222799a7896578",
    "chorais/runtime/parallel_coordinator.py": "59cb23b7ad3465ef74910b4a477862881f558b5f45355a8667a81991c2ea650f",
    "cognition/consensus/engine.py": "e0ce4ec98128bff9a734b0b7ef1618c6f0823654f2796b39fdc698acdf31738f",
}

# The M7 live multiple-output persona declaration (fixture
# tests/fixtures/cluster/ws6c_cluster_live.chord Explorer contract shape):
# io_multiplicity bounds are runtime-carried; the native-format translator
# detects multiple mode from the io_schema declaration alone.
_MULTIPLE_SCHEMA_BODY = (
    "io_schema {\n"
    "  outputs {\n"
    "    type: \"persona_output_list\"\n"
    "    multiplicity: \"multiple\"\n"
    "\n"
    "    fields {\n"
    "      verdict: \"string\"\n"
    "      argument: \"string\"\n"
    "      branch_id: \"string\"\n"
    "    }\n"
    "  }\n"
    "}"
)

_MULTIPLE_DOCS = [
    {"verdict": "approve", "argument": "branch one", "branch_id": "b-0"},
    {"verdict": "approve", "argument": "branch two", "branch_id": "b-1"},
]

# Expected array representation: the element schema is EXACTLY the object
# constraint the legacy single path would have produced for the same fields.
_EXPECTED_MULTIPLE_NATIVE_FORMAT = {
    "type": "array",
    "items": {
        "type": "object",
        "properties": {
            "argument": {"type": "string"},
            "branch_id": {"type": "string"},
            "verdict": {"type": "string"},
        },
        "required": ["argument", "branch_id", "verdict"],
    },
}

_LEGACY_SINGLE_INSTRUCTION = (
    "\n\nYou must respond with a single JSON object and no other text."
    " The response must conform exactly to this authored output schema"
    " (fields marked required must be present): "
)

# The explicit ``multiplicity: "single"`` translator equivalence with the
# absent-key legacy path is asserted directly on the translator
# (TestFixC02.test_explicit_single_multiplicity_same_as_absent); the mirror
# route reuses the proven NSO research body so the executed persona contract
# matches the recorded single-output baseline.


def _recorder_for(outputs: dict[str, str]) -> _RequestRecordingExecutor:
    from chorais.providers.mock_provider import MockProviderAdapter
    from chorais.providers.registry import ProviderRegistry

    registry = ProviderRegistry()
    for name, output in outputs.items():
        registry.register(
            name, MockProviderAdapter(default_output=output), identity_version="1.0"
        )
    return _RequestRecordingExecutor(registry)


def _sha256(path: str) -> str:
    return hashlib.sha256((_REPO_ROOT / path).read_bytes()).hexdigest()


def _adapter_request(parameters: dict | None = None) -> ProviderRequest:
    return ProviderRequest(
        provider_name="ollama",
        model_name="gemma4:12b",
        signal=ProviderSignal(
            text="hi",
            metadata={},
            source="user",
            timestamp=__import__("datetime").datetime.now(
                __import__("datetime").timezone.utc
            ),
        ),
        parameters=dict(parameters or {"temperature": 0.0, "max_tokens": 64}),
        metadata={},
    )


# ---------------------------------------------------------------------------
# FIX-C01 — multiple-output declarations correctly identified
# ---------------------------------------------------------------------------


class TestFixC01MultipleDeclarationDetection(unittest.TestCase):
    def test_translator_returns_array_representation(self) -> None:
        fmt, notes = PersonaExecutor._io_schema_to_native_format(
            {"outputs": {"multiplicity": "multiple", "fields": {"verdict": "string"}}}
        )
        self.assertEqual(
            fmt,
            {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {"verdict": {"type": "string"}},
                    "required": ["verdict"],
                },
            },
        )
        self.assertEqual(len(notes), 1)
        self.assertIn("multiple-output mode", notes[0])
        self.assertIn("document array", notes[0])

    def test_mirror_request_carries_array_format_and_array_instruction(self) -> None:
        executor = _recorder_for({"mock-llm": json.dumps(_MULTIPLE_DOCS)})
        result = run_mirror(
            _persona_src(_MULTIPLE_SCHEMA_BODY),
            filename="ws6c_fix_multiple_native.chord",
            spy=executor,
        )
        self.assertEqual(result.status, "terminated")
        request = executor.provider_requests[0]
        self.assertEqual(
            request.parameters.get("format"), _EXPECTED_MULTIPLE_NATIVE_FORMAT
        )
        prompt = request.signal.text
        self.assertIn(
            "You must respond with a JSON array of output documents and no other text.",
            prompt,
        )
        self.assertIn("fields marked required must be present in every document", prompt)
        self.assertNotIn("single JSON object", prompt)
        self.assertEqual(request.metadata.get("io_schema_native_format"), True)
        notes = request.metadata.get("io_schema_native_notes")
        self.assertIsInstance(notes, list)
        self.assertTrue(any("multiple-output mode" in note for note in notes))

    def test_live_fixture_contract_shape_translates(self) -> None:
        # The M7 live fixture Explorer contract shape (verdict/argument/
        # branch_id, multiplicity multiple) translates to the array form.
        fmt, notes = PersonaExecutor._io_schema_to_native_format(
            {"outputs": {"multiplicity": "multiple", "fields": {
                "verdict": "string", "argument": "string", "branch_id": "string"}}}
        )
        self.assertEqual(fmt, _EXPECTED_MULTIPLE_NATIVE_FORMAT)
        self.assertEqual(len(notes), 1)

    def test_element_schema_is_exactly_the_legacy_object_constraint(self) -> None:
        single_fmt, _ = PersonaExecutor._io_schema_to_native_format(
            {"outputs": {"fields": {"verdict": "string", "argument": "string"}}}
        )
        multiple_fmt, _ = PersonaExecutor._io_schema_to_native_format(
            {"outputs": {"multiplicity": "multiple", "fields": {"verdict": "string", "argument": "string"}}}
        )
        self.assertEqual(multiple_fmt["items"], single_fmt)


# ---------------------------------------------------------------------------
# FIX-C02 — single-output native-format behaviour byte-compatible
# ---------------------------------------------------------------------------


class TestFixC02SingleOutputByteCompatibility(unittest.TestCase):
    def test_translator_single_output_literals_unchanged(self) -> None:
        # NSO-D2 accepted translation contract literals (no multiplicity key).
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

    def test_explicit_single_multiplicity_same_as_absent(self) -> None:
        absent_fmt, absent_notes = PersonaExecutor._io_schema_to_native_format(
            {"outputs": {"fields": {"a": "string"}}}
        )
        explicit_fmt, explicit_notes = PersonaExecutor._io_schema_to_native_format(
            {"outputs": {"multiplicity": "single", "fields": {"a": "string"}}}
        )
        self.assertEqual(absent_fmt, explicit_fmt)
        self.assertEqual(absent_notes, explicit_notes)

    def test_single_output_request_prompt_byte_identical_to_legacy(self) -> None:
        executor = _recorder_for({"mock-llm": _OK_RESEARCH_OUTPUT})
        result = run_mirror(
            _persona_src(_RESEARCH_SCHEMA_BODY),
            filename="ws6c_fix_single_native.chord",
            spy=executor,
        )
        self.assertEqual(result.status, "terminated")
        prompt = executor.provider_requests[0].signal.text
        self.assertIn(_LEGACY_SINGLE_INSTRUCTION, prompt)
        self.assertNotIn("JSON array of output documents", prompt)

    def test_single_output_request_format_is_object_schema(self) -> None:
        executor = _recorder_for({"mock-llm": _OK_RESEARCH_OUTPUT})
        result = run_mirror(
            _persona_src(_RESEARCH_SCHEMA_BODY),
            filename="ws6c_fix_single_native2.chord",
            spy=executor,
        )
        self.assertEqual(result.status, "terminated")
        request = executor.provider_requests[0]
        fmt = request.parameters.get("format")
        self.assertEqual(fmt["type"], "object")
        self.assertNotIn("items", fmt)
        # No array-representation note on the single path.
        self.assertNotIn("io_schema_native_notes", request.metadata)

    def test_nso22_prompt_side_instruction_retained(self) -> None:
        # Accepted WS5-C NSO-22 belt-and-braces contract unchanged.
        executor = _recorder_for({"mock-llm": _OK_RESEARCH_OUTPUT})
        run_mirror(_persona_src(_RESEARCH_SCHEMA_BODY), spy=executor)
        self.assertIn("single JSON object", executor.provider_requests[0].signal.text)


# ---------------------------------------------------------------------------
# FIX-C03 — multiple-output native representation permits ≥2 documents
# ---------------------------------------------------------------------------


class TestFixC03ArrayRepresentationPermitsMultipleDocuments(unittest.TestCase):
    def test_no_provider_side_cardinality_bound_emitted(self) -> None:
        # Authored cardinality stays runtime-enforced (accepted M4 taxonomy,
        # FIX-C04); the native representation expresses no minItems/maxItems
        # and therefore permits any document count the provider returns.
        fmt, _ = PersonaExecutor._io_schema_to_native_format(
            {"outputs": {"multiplicity": "multiple", "fields": {"verdict": "string"}}}
        )
        self.assertNotIn("minItems", json.dumps(fmt))
        self.assertNotIn("maxItems", json.dumps(fmt))

    def test_array_format_reaches_ollama_wire_payload(self) -> None:
        # Real adapter, injectable transport: the array representation passes
        # the existing wire ``format`` mapping unchanged (no transport edit).
        transport = _WireCaptureTransport(response=json.dumps(_MULTIPLE_DOCS))
        backend = OllamaLLMProviderBackend(transport=transport)
        backend.invoke(
            _adapter_request(
                parameters={
                    "temperature": 0.0,
                    "max_tokens": 64,
                    "format": _EXPECTED_MULTIPLE_NATIVE_FORMAT,
                }
            )
        )
        self.assertEqual(len(transport.payloads), 1)
        self.assertEqual(
            transport.payloads[0].get("format"), _EXPECTED_MULTIPLE_NATIVE_FORMAT
        )
        for key in ("model", "prompt", "stream", "options"):
            self.assertIn(key, transport.payloads[0])

    def test_multiple_mode_live_contract_materialises_two_documents(self) -> None:
        executor = _recorder_for({"mock-llm": json.dumps(_MULTIPLE_DOCS)})
        result = run_mirror(
            _persona_src(_MULTIPLE_SCHEMA_BODY),
            filename="ws6c_fix_multiple_materialise.chord",
            spy=executor,
        )
        self.assertEqual(result.status, "terminated")
        structured = result.accumulated_outputs["stage_Invoke"]["structured"]
        self.assertEqual(structured["multiplicity"]["mode"], "multiple")
        content = structured["content"]
        self.assertIsInstance(content, list)
        self.assertEqual(len(content), 2)
        self.assertEqual(content[1]["branch_id"], "b-1")


# ---------------------------------------------------------------------------
# FIX-C04 — authored cardinality remains enforced
# ---------------------------------------------------------------------------


class TestFixC04CardinalityStillEnforced(unittest.TestCase):
    def test_below_minimum_multiple_output_fails_explicitly(self) -> None:
        # Runtime-local cardinality enforcement is unchanged by the native-
        # format amendment: a single document against the M4 min-2 contract
        # fails with the accepted M4 taxonomy and bounds metadata. The mirror
        # route surfaces the same member failure as cluster_arbitration_empty
        # (per the M4 suite); the component route exposes the cardinality
        # code directly, so it is used here. The M4 suite re-runs the full
        # minimum/maximum matrix in the targeted regression.
        from tests.unit.test_ws6a_cluster_dispatch import (
            _error_code,
            _error_metadata,
        )
        from tests.unit.test_ws6c_r28_multiple_outputs import (
            _EXPLORE_DOCS,
            _MULTIPLE_CONFIG,
            _run_persona_stage,
        )

        result = _run_persona_stage(
            _MULTIPLE_CONFIG, json.dumps(_EXPLORE_DOCS[0])
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _error_code(result),
            "runtime.stage.persona_output_cardinality_failed",
        )
        metadata = _error_metadata(result)
        self.assertEqual(metadata["reason"], "cardinality_violation")
        self.assertEqual(metadata["min_outputs"], 2)
        self.assertEqual(metadata["max_outputs"], 3)
        self.assertEqual(metadata["actual_count"], 1)


# ---------------------------------------------------------------------------
# FIX-C05/C06 — strict parsing + CIET validation effective; explicit failures
# ---------------------------------------------------------------------------


class TestFixC05C06StrictValidationAndExplicitFailure(unittest.TestCase):
    def test_malformed_document_array_fails_closed(self) -> None:
        from tests.unit.test_ws6c_r28_multiple_outputs import (
            _MULTIPLE_CONFIG,
            _docs_text,
        )
        from tests.unit.test_ws6c_r28_multiple_outputs import _run_persona_stage

        from tests.unit.test_ws6a_cluster_dispatch import _error_code

        bad = [{"verdict": "approve", "argument": "x", "branch_id": "b-0"}, "not-an-object"]
        result = _run_persona_stage(_MULTIPLE_CONFIG, json.dumps(bad))
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _error_code(result), "runtime.stage.persona_output_parse_failed"
        )

    def test_trailing_content_after_array_fails_closed(self) -> None:
        from tests.unit.test_ws6c_r28_multiple_outputs import (
            _MULTIPLE_CONFIG,
            _run_persona_stage,
        )

        from tests.unit.test_ws6a_cluster_dispatch import _error_code

        payload = json.dumps(_MULTIPLE_DOCS) + "\ntrailing"
        result = _run_persona_stage(_MULTIPLE_CONFIG, payload)
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _error_code(result), "runtime.stage.persona_output_parse_failed"
        )

    def test_per_document_ciet_validation_fails_whole_invocation(self) -> None:
        from tests.unit.test_ws6c_r28_multiple_outputs import (
            _MULTIPLE_CONFIG,
            _docs_text,
            _run_persona_stage,
        )

        from tests.unit.test_ws6a_cluster_dispatch import _error_code

        bad_second = [{"verdict": "approve", "argument": "x", "branch_id": "b-0"},
                      {"verdict": "approve", "argument": "y"}]  # argument missing
        result = _run_persona_stage(_MULTIPLE_CONFIG, _docs_text(bad_second))
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _error_code(result), "runtime.stage.persona_output_schema_failed"
        )

    def test_translator_non_string_multiplicity_fails_closed(self) -> None:
        from chorais.runtime.errors import PersonaExecutionError

        with self.assertRaises(PersonaExecutionError):
            PersonaExecutor._io_schema_to_native_format(
                {"outputs": {"multiplicity": 42, "fields": {"a": "string"}}}
            )

    def test_translator_malformed_shapes_fail_closed(self) -> None:
        with self.assertRaises(Exception):
            PersonaExecutor._io_schema_to_native_format({"outputs": "not-a-mapping"})
        with self.assertRaises(Exception):
            PersonaExecutor._io_schema_to_native_format(
                {"outputs": {"multiplicity": "multiple", "fields": {"a": 42}}}
            )


# ---------------------------------------------------------------------------
# FIX-C07 — no response repair and no silent representation fallback
# ---------------------------------------------------------------------------


class TestFixC07NoRepairNoSilentFallback(unittest.TestCase):
    def test_multiple_mode_always_array_single_mode_always_object(self) -> None:
        # Deterministic representation selection: multiple mode NEVER yields
        # the single-object schema and single-output schemas NEVER yield the
        # array schema (no silent cross-mode fallback).
        for fields in (
            {"verdict": "string"},
            {"verdict": "string", "a": {"type": "int", "required": False}},
            {"tags": "list<string>"},
        ):
            multiple_fmt, _ = PersonaExecutor._io_schema_to_native_format(
                {"outputs": {"multiplicity": "multiple", "fields": fields}}
            )
            self.assertEqual(multiple_fmt["type"], "array")
            single_fmt, _ = PersonaExecutor._io_schema_to_native_format(
                {"outputs": {"fields": fields}}
            )
            self.assertEqual(single_fmt["type"], "object")

    def test_translation_is_deterministic_in_multiple_mode(self) -> None:
        schema = {
            "outputs": {
                "multiplicity": "multiple",
                "fields": {"z": "string", "a": {"type": "int", "required": False}},
            }
        }
        first = PersonaExecutor._io_schema_to_native_format(schema)
        second = PersonaExecutor._io_schema_to_native_format(schema)
        self.assertEqual(
            json.dumps(first, sort_keys=True), json.dumps(second, sort_keys=True)
        )

    def test_no_repair_of_malformed_multiple_output(self) -> None:
        # The strict-parse contract is unchanged: malformed document sets fail
        # closed (the M4 suite owns the exhaustive matrix; this gate re-checks
        # the representative truncated-array shape).
        from tests.unit.test_ws6a_cluster_dispatch import _error_code
        from tests.unit.test_ws6c_r28_multiple_outputs import _run_persona_stage

        result = _run_persona_stage(
            {"io_schema": {"outputs": {"multiplicity": "multiple",
                                        "fields": {"verdict": "string"}}}},
            '[{"verdict": "approve"',
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _error_code(result), "runtime.stage.persona_output_parse_failed"
        )


# ---------------------------------------------------------------------------
# FIX-C08 — no transport or governance modification (digest assertions)
# ---------------------------------------------------------------------------


class TestFixC08NoTransportOrGovernanceModification(unittest.TestCase):
    def test_exempt_surfaces_byte_identical_to_post_m7_baseline(self) -> None:
        for path, expected in _BASELINE_DIGESTS.items():
            self.assertEqual(
                _sha256(path),
                expected,
                f"{path} changed; transport/governance modification is prohibited",
            )

    def test_persona_executor_amendment_recorded(self) -> None:
        # The newly authorised surface carries its ledgered post-correction
        # digest (pre-correction baseline ad752a54…; M7-FIX ledger entry).
        digest = _sha256("chorais/runtime/persona_executor.py")
        self.assertNotEqual(
            digest,
            "ad752a54302e23c30cfe50288b17a76637cd84051501b6fedffdbf1e0f1b1277",
        )
        self.assertEqual(
            digest,
            "12490bbe2b26517602e197556e3032fcd964138551715b94de3e9205f74be5c7",
        )


if __name__ == "__main__":
    unittest.main()
