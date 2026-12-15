"""WS5-A SF-3(b) corrective literal-CLI conformance (COR-01..COR-18 / SF4-T1..T8).

Disposition AUTHORITY-CHORAIS-MVP-ER-01-WS5A-P5-STRUCTURAL-FINDINGS-AND-
CORRECTIVE-DIRECTION-01: the narrow bootstrap correction (D-5, SF-3(b)) wires
the existing ``PersonaExecutor`` into ``DefaultStageExecutor`` in
``chord/bootstrap/run_chord.py`` (the only newly authorised surface), and
PA-16 may be recommended for PASS only after successful literal-CLI
conformance (D-6, SF-4). This module demonstrates that conformance through the
canonical ``chord.cli`` entry point — actual Chord execution, not component
tests.

Scope notes:
- Personas are opaque-text (no io_schema) except the COR-10 differential,
  whose declared io_schema reaches the materialiser through the SAME
  carriage; the deterministic bootstrap mock output is not JSON, so the
  structured attempt fails loud ``runtime.stage.persona_output_parse_failed``
  (PM-03 fail-closed) — the differential itself evidences that authored
  cognition configuration was carried and consumed (COR-10 / PA-03).
- Governance refusal cannot be triggered by authored Chord syntax (SF-1
  authorability limitation): COR-08 / SF4-T8 is demonstrated at MIRROR level
  via the authorised ``persona_executor`` injection harness
  (tests/unit/test_ws5a_persona_e2e.py), whose refusal evidence
  (X9.E002, refused-before-provider-execution) is established there.
- Authored persona arguments resolve through the canonical WS-3 marker
  contract (``_ws3a_resolve_authored_container`` — the SAME resolver used by
  tool/prompt stages; no second resolver, no new syntax, no grammar change).
- Level-S parallel persona execution is NOT authorised (WS5-B unopened); the
  sequential two-persona chain exercises single-persona dispatch only.
"""

from __future__ import annotations

import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from chord.cli import main as cli_main

from tests.unit.test_ws5a_persona_e2e import (
    _narrow_allowlist,
    _provenances,
    _spy_for,
    run_mirror,
)

FIXTURE_DOWNSTREAM = (
    Path(__file__).resolve().parent.parent
    / "fixtures"
    / "persona"
    / "ws5a_persona_cli_downstream.chord"
)
FIXTURE_MISSING_FIELD = (
    Path(__file__).resolve().parent.parent
    / "fixtures"
    / "persona"
    / "ws5a_persona_cli_missing_field.chord"
)

# Structured (io_schema) persona — COR-10 carriage differential. The declared
# io_schema is authored cognition configuration; the bootstrap mock output is
# not JSON, so structured materialisation fails loud (PM-03).
_SRC_STRUCTURED = """\
persona > cognition Analyst@1.0.0 {
  description: "Structured carriage persona."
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

scena > Probe@1.0.0 {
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
    analyst_output: "${stages.Invoke.structured.content.summary}"
  }
  run {
    chorus: Suite@1.0
  }
}

chorus > Suite@1.0 {
  assemblies {
    main Main@1.0
  }
}

assembly Main@1.0 {}

profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}

chorus > PatternChorus@1.0.0 {}
"""

# SF4-T6 wrong-form reference inside authored persona ARGUMENTS: the
# persona-name-keyed form is not the accepted field-keyed WS-3 model and must
# fail loud at argument resolution, never reaching provider execution.
_SRC_WRONG_FORM = """\
persona > cognition Analyst@1.0.0 {
  description: "Deterministic conformance persona."
  reasoning_modality: "analytical"
}

persona > cognition Reviewer@1.0.0 {
  description: "Deterministic downstream review persona."
  reasoning_modality: "evaluative"
}

scena > Probe@1.0.0 {
  providers {
    mock-llm: {
      provider_id: "mock-llm"
      model: "mock-model"
    }
  }
  stage Invoke : persona {
    Analyst(question: "hi")
    goto Consume
  }
  stage Consume : persona {
    Reviewer(question: "${stages.stage_Invoke.Analyst.output}")
    goto End
  }
  stage End {
  }
  outputs {
    reviewer_output: "${stages.Consume.output}"
  }
  run {
    chorus: Suite@1.0
  }
}

chorus > Suite@1.0 {
  assemblies {
    main Main@1.0
  }
}

assembly Main@1.0 {}

profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}

chorus > PatternChorus@1.0.0 {}
"""

# Mirror-level refusal source (COR-08 / SF4-T8): sequential persona chain; the
# narrow-allowlist governance override refuses the FIRST persona before
# provider execution, so the downstream stage can never consume a successful
# value. Mirror harness syntax (no profile block; chord_to_scena direct).
_SRC_MIRROR_REFUSAL = """\
persona > cognition Analyst@1.0.0 {
  description: "Deterministic conformance persona."
  reasoning_modality: "analytical"
}

persona > cognition Reviewer@1.0.0 {
  description: "Deterministic downstream review persona."
  reasoning_modality: "evaluative"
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
    goto Consume
  }
  stage Consume : persona {
    Reviewer(question: "${stages.Invoke.output}")
    goto End
  }
  stage End {
  }
  outputs {
    analyst_output: "${stages.Invoke.output}"
    reviewer_output: "${stages.Consume.output}"
  }
  run {
    chorus: PatternChorus@1.0.0
  }
}

chorus > PatternChorus@1.0.0 {}
"""


# ---------------------------------------------------------------------------
# Literal-CLI helpers
# ---------------------------------------------------------------------------


def _run_cli_json(path: str | Path) -> dict:
    """Actual canonical CLI execution; returns the parsed result JSON.

    ``main()`` returns 0 even for runtime-terminated-with-errors runs, so all
    assertions are made on the returned canonical payload, never on rc alone.
    """
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        cli_main(["--output-format", "json", "run", str(path)])
    return json.loads(out.getvalue())


def _run_cli_default_presentation(path: str | Path) -> str:
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        cli_main(["run", str(path)])
    return out.getvalue()


@contextlib.contextmanager
def _temp_chord(source: str):
    with tempfile.TemporaryDirectory() as td:
        path = Path(td) / "probe.chord"
        path.write_text(source, encoding="utf-8")
        yield path


def _cli_provenances(payload: dict) -> list[dict]:
    entries: list[dict] = []
    for event in payload.get("trace") or []:
        metadata = event.get("metadata") or {}
        if isinstance(metadata, dict) and metadata.get("persona_provenance"):
            entries.append(metadata["persona_provenance"])
    return entries


def _error_codes(payload: dict) -> list[str]:
    return [
        str(error.get("code"))
        for error in (payload.get("canonical_errors") or [])
    ]


# ---------------------------------------------------------------------------
# COR conformance through the literal CLI
# ---------------------------------------------------------------------------


class WS5ASf3bLiteralCliConformance(unittest.TestCase):
    """COR gates exercised through actual canonical Chord execution."""

    def test_cor04_sf4t1_sf4t2_persona_chain_executes_via_literal_cli(self) -> None:
        # COR-04 / SF4-T1 / SF4-T2: authored personas execute through the real
        # CLI, sequentially (Invoke -> Consume), with attributable stage
        # results available through the WS-3 stage mapping.
        payload = _run_cli_json(FIXTURE_DOWNSTREAM)
        self.assertEqual(payload.get("status"), "terminated")
        self.assertEqual(payload.get("termination_reason"), "normal_no_transitions")
        self.assertEqual(payload.get("canonical_errors"), [])
        acc = payload["accumulated_outputs"]
        self.assertIn("stage_Invoke", acc)
        self.assertIn("stage_Consume", acc)
        # Sequential execution evidence: the mock provider records the
        # cumulative invocation count, so Consume ran AFTER Invoke.
        self.assertEqual(acc["stage_Invoke"]["provider_metadata"]["invocation_count"], 1)
        self.assertEqual(acc["stage_Consume"]["provider_metadata"]["invocation_count"], 2)
        self.assertEqual(payload.get("final_stage_id"), "stage_ScenaOutputs")

    def test_cor05_cor06_provider_reaches_cognition_identity_attributable(self) -> None:
        # COR-05 / COR-06 / PR-10: the declared provider reaches cognition and
        # the ACTUAL provider identity is attributable. The provider metadata
        # honestly records the mock backend ("mock"), while the provenance
        # records the declared provider id resolved from the scena binding
        # ("mock-llm") — the literal "default" alias never appears as a
        # provider identity (PR-04).
        payload = _run_cli_json(FIXTURE_DOWNSTREAM)
        acc = payload["accumulated_outputs"]
        self.assertEqual(acc["stage_Invoke"]["provider_metadata"]["provider"], "mock")
        self.assertEqual(acc["stage_Consume"]["provider_metadata"]["provider"], "mock")
        provs = _cli_provenances(payload)
        self.assertEqual(len(provs), 2)
        for provenance in provs:
            self.assertEqual(provenance.get("provider"), "mock-llm")
            self.assertEqual(provenance.get("source"), "authored_chord_persona")
            self.assertEqual(provenance.get("status"), "executed")

    def test_cor09_authored_persona_identity_version_preserved(self) -> None:
        # COR-09 / PA-02: authored name and version survive lowering and
        # dispatch unchanged; no synthetic default persona is substituted.
        payload = _run_cli_json(FIXTURE_DOWNSTREAM)
        acc = payload["accumulated_outputs"]
        self.assertEqual(
            acc["stage_Invoke"]["persona"], {"name": "Analyst", "version": "1.0.0"}
        )
        self.assertEqual(
            acc["stage_Consume"]["persona"], {"name": "Reviewer", "version": "1.0.0"}
        )
        provs = _cli_provenances(payload)
        self.assertEqual(provs[0]["persona"], {"name": "Analyst", "version": "1.0.0"})
        self.assertEqual(provs[1]["persona"], {"name": "Reviewer", "version": "1.0.0"})

    def test_cor10_cognition_config_carriage_differential(self) -> None:
        # COR-10 / PA-03: authored cognition configuration is carried and
        # CONSUMED on the literal CLI path. Differential: a schema-less
        # persona materialises opaque_text (no ``structured`` key, no parse
        # attempt), while a persona declaring an io_schema drives structured
        # materialisation — the bootstrap mock output is not JSON, so the
        # attempt fails loud (PM-03) with NO successful output published.
        opaque = _run_cli_json(FIXTURE_DOWNSTREAM)
        self.assertEqual(opaque["status"], "terminated")
        for stage_id in ("stage_Invoke", "stage_Consume"):
            self.assertNotIn("structured", opaque["accumulated_outputs"][stage_id])
        provs = _cli_provenances(opaque)
        self.assertEqual(provs[0]["materialisation"], "opaque_text")

        with _temp_chord(_SRC_STRUCTURED) as path:
            structured = _run_cli_json(path)
        self.assertEqual(structured["status"], "error")
        self.assertIn("runtime.stage.persona_output_parse_failed", _error_codes(structured))
        first = structured["canonical_errors"][0]
        self.assertEqual(first["metadata"]["reason"], "invalid_json")
        self.assertEqual(first["metadata"]["persona"], "Analyst@1.0.0")
        # No successful value is published for the failed materialisation.
        self.assertNotIn("stage_Invoke", structured["accumulated_outputs"])
        self.assertIsNone(structured.get("outputs") or None)

    def test_cor11_sf4t3_generic_ws3_binding_shape(self) -> None:
        # COR-11 / SF4-T3 / PA-15: persona results enter the GENERIC WS-3
        # stage binding model — field-keyed {output, persona, provider_metadata}
        # under the plain stage key. No persona-specific namespace is present.
        payload = _run_cli_json(FIXTURE_DOWNSTREAM)
        acc = payload["accumulated_outputs"]
        for stage_id in ("stage_Invoke", "stage_Consume"):
            self.assertEqual(
                sorted(acc[stage_id]),
                ["output", "persona", "provider_metadata"],
            )
        # Declared composition outputs resolve from the same generic model.
        self.assertEqual(
            acc["stage_ScenaOutputs"],
            {"analyst_output": "mock-output", "reviewer_output": "mock-output"},
        )

    def test_cor12_sf4t4_sf4t5_downstream_consumption_declared_outputs(self) -> None:
        # COR-12 / SF4-T4 / SF4-T5 / PA-16: the downstream persona consumed
        # the upstream persona result through the accepted WS-3 field-keyed
        # reference inside its authored ARGUMENTS, and the declared
        # composition outputs present both results. The positive half of the
        # resolution differential (the negative halves are the missing-field
        # and wrong-form tests below).
        payload = _run_cli_json(FIXTURE_DOWNSTREAM)
        self.assertEqual(payload["status"], "terminated")
        self.assertEqual(
            payload.get("outputs"),
            {"analyst_output": "mock-output", "reviewer_output": "mock-output"},
        )
        self.assertIsNone(payload.get("outputs_failures"))

    def test_cor13_cli_default_and_json_presentation_parity(self) -> None:
        # COR-13: the canonical CLI result presentation is conformant in both
        # the default and explicit JSON modes (identical canonical payload),
        # and the persona outputs appear in the presented contract.
        default_out = _run_cli_default_presentation(FIXTURE_DOWNSTREAM)
        json_out = _run_cli_json(FIXTURE_DOWNSTREAM)
        self.assertEqual(json.loads(default_out), json_out)
        self.assertIn("stage_Invoke", json_out["accumulated_outputs"])
        self.assertIn("stage_Consume", json_out["accumulated_outputs"])
        self.assertEqual(
            json_out["accumulated_outputs"]["stage_Invoke"]["output"], "mock-output"
        )

    def test_cor15_determinism_two_runs_byte_identical(self) -> None:
        # COR-15 / E2E-P10 / PA-20: two identical CLI executions produce
        # byte-identical canonical JSON (determinism within the existing
        # replay contract).
        first = _run_cli_default_presentation(FIXTURE_DOWNSTREAM)
        second = _run_cli_default_presentation(FIXTURE_DOWNSTREAM)
        self.assertEqual(first, second)
        parsed = json.loads(first)
        self.assertEqual(parsed["status"], "terminated")
        self.assertEqual(parsed["canonical_errors"], [])

    def test_sf4t6_wrong_form_argument_reference_fails_loud(self) -> None:
        # SF4-T6: the persona-name-keyed reference form is not the accepted
        # WS-3 field-keyed model. Inside authored persona ARGUMENTS the
        # unresolvable marker fails loud at argument resolution — the
        # downstream persona never dispatches and no value publishes.
        with _temp_chord(_SRC_WRONG_FORM) as path:
            payload = _run_cli_json(path)
        self.assertEqual(payload["status"], "error")
        self.assertIn("binding.reference.unresolved_path", _error_codes(payload))
        first = payload["canonical_errors"][0]
        self.assertEqual(first["metadata"]["reference"], "stages.stage_Invoke.Analyst.output")
        self.assertNotIn("stage_Consume", payload["accumulated_outputs"])
        self.assertNotIn("stage_ScenaOutputs", payload["accumulated_outputs"])

    def test_sf4t7_missing_field_argument_reference_fails_loud(self) -> None:
        # SF4-T7: an unresolvable field-keyed reference inside authored
        # persona arguments fails loud (binding.reference.unresolved_path);
        # the marker is never silently serialised into the persona
        # invocation, and no successful output is published.
        payload = _run_cli_json(FIXTURE_MISSING_FIELD)
        self.assertEqual(payload["status"], "error")
        self.assertIn("binding.reference.unresolved_path", _error_codes(payload))
        first = payload["canonical_errors"][0]
        self.assertEqual(
            first["metadata"]["reference"], "stages.Invoke.nonexistent_field"
        )
        self.assertEqual(first["metadata"]["stage_id"], "stage_Consume")
        # The refused resolution prevented downstream persona dispatch.
        self.assertNotIn("stage_Consume", payload["accumulated_outputs"])
        self.assertNotIn("stage_ScenaOutputs", payload["accumulated_outputs"])
        self.assertIsNone(payload.get("outputs") or None)

    def test_cor08_sf4t8_refusal_prevents_downstream_consumption(self) -> None:
        # COR-08 / SF4-T8 (mirror level; see module docstring): governance
        # refusal of the FIRST persona (X9.E002, refused before provider
        # execution) terminates the chain, so the downstream persona can
        # never consume a successful value.
        spy = _spy_for({"mock-llm": "FROM-MOCK"})
        result = run_mirror(
            _SRC_MIRROR_REFUSAL,
            filename="sf4t8_refusal.chord",
            spy=spy,
            persona_context_override=_narrow_allowlist,
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.termination_reason, "unhandled_error")
        errors = result.canonical_errors or []
        self.assertTrue(errors)
        first = errors[0]
        self.assertEqual(first.get("code"), "runtime.stage.persona_execution_failed")
        metadata = first.get("metadata") or {}
        self.assertEqual(metadata.get("admission_code"), "X9.E002")
        self.assertIs(metadata.get("refused_before_provider_execution"), True)
        acc = result.accumulated_outputs
        # The downstream stage never ran: no successful value was consumed.
        self.assertNotIn("stage_Consume", acc)
        self.assertNotIn("stage_ScenaOutputs", acc)
        provs = _provenances(result)
        self.assertEqual(provs[0]["status"], "refused")
        self.assertNotIn("materialisation", provs[0])


if __name__ == "__main__":
    unittest.main()
