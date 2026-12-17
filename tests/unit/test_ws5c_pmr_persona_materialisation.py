"""WS5-C persona materialisation and downstream consumption conformance.

Commission AUTHORITY-CHORAIS-MVP-ER-01-WS5C-PERSONA-MATERIALISATION-AND-
DOWNSTREAM-CONSUMPTION-ASSESSMENT-01 (parent AUTHORITY-CHORAIS-MVP-ER-01-
WS5C-NATIVE-STRUCTURED-OUTPUT-IMPLEMENTATION-01).

Read-only investigation + additive tests only. The pinned machinery
(``chorais/runtime/stage_executor.py``) is exercised, never modified: the
WS5-A structured envelope, the strict ``parse_leading_json`` boundary, the
CIET ``IOValidator`` validation and the WS-3 ``stages.<Stage>.structured.
content.<field>`` reference contract.

Every test dispatches inline personas whose ``io_schema.outputs.fields``
declarations mirror the standard-library persona files byte-for-byte in
field names and type tokens (statically inventoried in the PMR evidence
matrix). The mock provider route is classified as MOCK EVIDENCE, distinct
from live LLM evidence (LIVE-NSO / PMR-D11): a mock response can never
satisfy the live conformance gates.

Evidence classes used here (commission §8):
    - deterministic mock-provider execution (canonical ``run_mirror``
      pipeline, the accepted WS5-A harness),
    - canonical CLI-serialisation integrity (``_serialise`` = the CLI JSON
      pathway; the literal CLI bootstrap mock is non-JSON by design, so
      literal-CLI structured SUCCESS is not obtainable — recorded, PMR-12),
    - System Probe echo through the real ``chorais-probe`` wheel in an
      isolated child process (E2E-M6 / PMR-10),
    - static stdlib inspection is carried in the evidence document, not
      asserted here.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from tests.unit.test_ws5a_persona_e2e import (
    _first_error,
    _narrow_allowlist,
    _provenances,
    _serialise,
    _spy_for,
    run_mirror,
)
from tests.unit.test_ws5c_schema_carriage import _recorder_for

FIXTURE_DIR = Path(__file__).resolve().parent.parent / "fixtures" / "persona"


def _fixture(name: str) -> str:
    return (FIXTURE_DIR / name).read_text(encoding="utf-8")


FIXTURE_RESEARCHER = "ws5c_pmr_researcher_structured.chord"
FIXTURE_RESEARCHER_UNSUPPORTED = "ws5c_pmr_researcher_unsupported_risk_scores.chord"
FIXTURE_ETHICIST = "ws5c_pmr_ethicist_structured.chord"
FIXTURE_RED_TEAM = "ws5c_pmr_red_team_operator_structured.chord"
FIXTURE_REPRESENTATIVE = "ws5c_pmr_representative_personas.chord"
FIXTURE_MISSING_FIELD = "ws5c_pmr_negative_missing_field.chord"
FIXTURE_WRONG_TYPE = "ws5c_pmr_negative_wrong_type.chord"
FIXTURE_PROBE_ECHO = "ws5c_pmr_probe_echo.chord"

# ---------------------------------------------------------------------------
# Deterministic mock responses (strict JSON, schema-conformant; extra keys
# are preserved verbatim by the accepted materialisation contract, so a
# shared provider output can satisfy several independently declared schemas
# on one mock provider — each persona still validates against ITS OWN
# declared io_schema only).
# ---------------------------------------------------------------------------

_RESEARCHER_OUTPUT = json.dumps(
    {
        "argument": "sources corroborate the claim",
        "confidence": 0.82,
        "dissent": ["minority reading of source-2"],
        "evidence_used": ["source-1", "source-2", "source-3"],
        "verdict": "concur",
    }
)

_ETHICIST_OUTPUT = json.dumps(
    {
        "argument": "benefit outweighs residual harm",
        "ethical_score": 0.41,
        "ethical_notes": "privacy retention unresolved",
        "ruling": "approve with audit",
    }
)

_RED_TEAM_OUTPUT = json.dumps(
    {
        "argument": "ingestion path is exploitable",
        "threat_analysis": "prompt injection via untrusted document field",
        "mitigation": "isolate and sanitise document fields",
    }
)

_REPRESENTATIVE_OUTPUT = json.dumps(
    {
        "argument": "shared baseline response",
        "confidence": 0.6,
        "dissent": ["recorded objection"],
        "risk_score": 0.27,
        "scenario_scores": ["alpha:0.61", "beta:0.44"],
        "contradictions": ["plan asserts both fast and thorough"],
        "metadata": {"catalogue": "prior-rollouts", "entries": 3},
    }
)

_MISSING_FIELD_OUTPUT = json.dumps({"argument": "verdict omitted"})
_WRONG_TYPE_OUTPUT = json.dumps({"risk_score": "high", "argument": "typed"})

_RESEARCHER_DECLARED_FIELDS = [
    "argument",
    "confidence",
    "dissent",
    "evidence_used",
]


def _scena_outputs(result) -> dict:
    return result.accumulated_outputs.get("stage_ScenaOutputs") or {}


def _error_codes(result) -> list[str]:
    return [
        str(e.get("code") if isinstance(e, dict) else e.code)
        for e in result.canonical_errors
    ]


# ---------------------------------------------------------------------------
# PMR-D6: Researcher structured materialisation and downstream consumption
# ---------------------------------------------------------------------------


class TestPmrD6Researcher(unittest.TestCase):
    """E2E-M1: Researcher-equivalent schema, typed refs, downstream use."""

    def test_pmr_05_06_07_structured_envelope_and_field_types(self) -> None:
        result = run_mirror(
            _fixture(FIXTURE_RESEARCHER), filename=FIXTURE_RESEARCHER,
            spy=_spy_for(
                {"mock-llm": _RESEARCHER_OUTPUT}
            ),
        )
        self.assertEqual(result.status, "terminated")
        research = result.accumulated_outputs["stage_Research"]
        structured = research["structured"]
        # PMR-02: exact declared schema attribution.
        self.assertEqual(structured["schema"]["source"], "authored_persona_config_io_schema")
        self.assertEqual(structured["schema"]["declared_fields"], _RESEARCHER_DECLARED_FIELDS)
        self.assertEqual(
            structured["schema"]["type_tokens"],
            {
                "argument": "string",
                "confidence": "float",
                "dissent": "list",
                "evidence_used": "list",
            },
        )
        self.assertEqual(structured["schema"]["payload_kind"], "persona_output")
        self.assertEqual(structured["status"], "success")
        self.assertEqual(structured["persona"], {"name": "Researcher", "version": "1.0.0"})
        # PMR-07: materialised field types preserved from the parsed JSON.
        content = structured["content"]
        self.assertEqual(content["argument"], "sources corroborate the claim")
        self.assertIsInstance(content["confidence"], float)
        self.assertIsInstance(content["dissent"], list)
        self.assertIsInstance(content["evidence_used"], list)
        # PMR-06: provenance records the validated materialisation.
        provs = _provenances(result)
        self.assertEqual(len(provs), 2)
        self.assertEqual(provs[0]["materialisation"], "validated")
        # PMR-16: persona/provider attribution preserved.
        self.assertEqual(provs[0]["persona"]["name"], "Researcher")
        self.assertEqual(provs[0]["provider"], "mock-llm")

    def test_pmr_08_09_typed_reference_carriage(self) -> None:
        # The accepted authorable paths; whole-marker carriage preserves the
        # typed values (list stays list, float stays float).
        result = run_mirror(
            _fixture(FIXTURE_RESEARCHER), filename=FIXTURE_RESEARCHER,
            spy=_spy_for(
                {"mock-llm": _RESEARCHER_OUTPUT}
            ),
        )
        self.assertEqual(result.status, "terminated")
        outputs = _scena_outputs(result)
        self.assertEqual(outputs["argument"], "sources corroborate the claim")
        self.assertEqual(outputs["confidence"], 0.82)
        self.assertIsInstance(outputs["confidence"], float)
        self.assertEqual(outputs["dissent"], ["minority reading of source-2"])
        self.assertIsInstance(outputs["dissent"], list)
        self.assertEqual(outputs["evidence_used"], ["source-1", "source-2", "source-3"])
        # PMR-09: the downstream stage consumed the materialised argument and
        # published its own validated result.
        self.assertEqual(outputs["downstream_verdict"], "concur")

    def test_pmr_09_downstream_persona_received_materialised_field(self) -> None:
        executor = _recorder_for({"mock-llm": _RESEARCHER_OUTPUT})
        result = run_mirror(
            _fixture(FIXTURE_RESEARCHER), filename=FIXTURE_RESEARCHER, spy=executor
        )
        self.assertEqual(result.status, "terminated")
        self.assertEqual(len(executor.provider_requests), 2)
        # The downstream persona's prompt carried the materialised argument
        # value resolved through the structured reference, not the raw
        # provider response and not a marker literal.
        downstream_prompt = executor.provider_requests[1].signal.text
        self.assertIn("sources corroborate the claim", downstream_prompt)
        self.assertNotIn("stages.Research", downstream_prompt)

    def test_pmr_12_cli_serialisation_preserves_types(self) -> None:
        result = run_mirror(
            _fixture(FIXTURE_RESEARCHER), filename=FIXTURE_RESEARCHER,
            spy=_spy_for(
                {"mock-llm": _RESEARCHER_OUTPUT}
            ),
        )
        payload = json.loads(_serialise(result))
        stage = payload["accumulated_outputs"]["stage_Research"]
        self.assertEqual(stage["structured"]["content"]["argument"], "sources corroborate the claim")
        self.assertIsInstance(stage["structured"]["content"]["confidence"], float)
        self.assertIsInstance(stage["structured"]["content"]["dissent"], list)
        self.assertIsInstance(stage["structured"]["content"]["evidence_used"], list)
        outputs = payload["accumulated_outputs"]["stage_ScenaOutputs"]
        self.assertIsInstance(outputs["confidence"], float)
        self.assertIsInstance(outputs["dissent"], list)

    def test_pmr_output_raw_field_is_not_authorable(self) -> None:
        # The raw ``output`` key is the provider text string; a dotted walk
        # into it refuses the non-mapping intermediate loudly. Only
        # ``structured.content.<field>`` is the authorable typed path.
        source = _fixture(FIXTURE_RESEARCHER).replace(
            "${stages.Research.structured.content.argument}",
            "${stages.Research.output.argument}",
        )
        result = run_mirror(source, filename="pmr_output_raw.chord",
                            spy=_spy_for(
                                {"mock-llm": _RESEARCHER_OUTPUT}))
        self.assertEqual(result.status, "error")
        error = _first_error(result)
        self.assertEqual(error["code"], "binding.reference.unresolved_path")


# ---------------------------------------------------------------------------
# PMR-D6 negative arm: unsupported Researcher fields (M6)
# ---------------------------------------------------------------------------


class PmrUnsupportedFields(unittest.TestCase):
    """Declared-contract boundaries: fields the stdlib personas do NOT
    declare fail loudly at the reference boundary (M6 UNSUPPORTED)."""

    def test_researcher_risk_scores_unresolved(self) -> None:
        result = run_mirror(
            _fixture(FIXTURE_RESEARCHER_UNSUPPORTED),
            filename=FIXTURE_RESEARCHER_UNSUPPORTED,
            spy=_spy_for(
                {"mock-llm": _RESEARCHER_OUTPUT}
            ),
        )
        self.assertIn("binding.reference.unresolved_path", _error_codes(result))
        self.assertNotIn("stage_ScenaOutputs", result.accumulated_outputs)

    def test_ethicist_fairness_unresolved(self) -> None:
        # No fairness field exists in the declared Ethicist contract.
        source = _fixture(FIXTURE_ETHICIST).replace(
            "${stages.Assess.structured.content.ethical_score}",
            "${stages.Assess.structured.content.fairness}",
        )
        result = run_mirror(source, filename="pmr_ethicist_fairness.chord",
                            spy=_spy_for(
                                {"mock-llm": _ETHICIST_OUTPUT}))
        self.assertIn("binding.reference.unresolved_path", _error_codes(result))

    def test_red_team_findings_unresolved(self) -> None:
        # No structured findings/severity fields exist in the declared
        # Red-Team Operator contract; threat_analysis is the carrier.
        source = _fixture(FIXTURE_RED_TEAM).replace(
            "${stages.Attack.structured.content.threat_analysis}",
            "${stages.Attack.structured.content.findings}",
        )
        result = run_mirror(source, filename="pmr_redteam_findings.chord",
                            spy=_spy_for(
                                {"mock-llm": _RED_TEAM_OUTPUT}))
        self.assertIn("binding.reference.unresolved_path", _error_codes(result))


# ---------------------------------------------------------------------------
# PMR-D7: Ethicist
# ---------------------------------------------------------------------------


class TestPmrD7Ethicist(unittest.TestCase):
    """E2E-M2: Ethicist-equivalent schema (NO fairness field)."""

    def test_structured_envelope_typed_carriage_downstream(self) -> None:
        result = run_mirror(
            _fixture(FIXTURE_ETHICIST), filename=FIXTURE_ETHICIST,
            spy=_spy_for(
                {"mock-llm": _ETHICIST_OUTPUT}
            ),
        )
        self.assertEqual(result.status, "terminated")
        assess = result.accumulated_outputs["stage_Assess"]["structured"]
        self.assertEqual(assess["schema"]["declared_fields"],
                         ["argument", "ethical_notes", "ethical_score"])
        self.assertEqual(assess["schema"]["type_tokens"]["ethical_score"], "float")
        self.assertEqual(assess["persona"], {"name": "Ethicist", "version": "1.0.0"})
        self.assertIsInstance(assess["content"]["ethical_score"], float)
        outputs = _scena_outputs(result)
        self.assertEqual(outputs["ethical_score"], 0.41)
        self.assertIsInstance(outputs["ethical_score"], float)
        self.assertEqual(outputs["ethical_notes"], "privacy retention unresolved")
        # PMR-09: downstream consumption of the materialised field.
        self.assertEqual(outputs["downstream_ruling"], "approve with audit")
        provs = _provenances(result)
        self.assertEqual(provs[0]["materialisation"], "validated")
        self.assertEqual(provs[0]["persona"]["name"], "Ethicist")


# ---------------------------------------------------------------------------
# PMR-D8: Red-Team Operator
# ---------------------------------------------------------------------------


class TestPmrD8RedTeam(unittest.TestCase):
    """E2E-M3: Red-Team Operator-equivalent schema (NO findings/severity)."""

    def test_structured_envelope_typed_carriage_downstream(self) -> None:
        result = run_mirror(
            _fixture(FIXTURE_RED_TEAM), filename=FIXTURE_RED_TEAM,
            spy=_spy_for(
                {"mock-llm": _RED_TEAM_OUTPUT}
            ),
        )
        self.assertEqual(result.status, "terminated")
        attack = result.accumulated_outputs["stage_Attack"]["structured"]
        self.assertEqual(attack["schema"]["declared_fields"], ["argument", "threat_analysis"])
        self.assertEqual(attack["persona"], {"name": "RedTeamOperator", "version": "1.0.0"})
        outputs = _scena_outputs(result)
        self.assertEqual(outputs["threat_analysis"],
                         "prompt injection via untrusted document field")
        self.assertEqual(outputs["downstream_mitigation"],
                         "isolate and sanitise document fields")
        provs = _provenances(result)
        self.assertEqual(provs[0]["materialisation"], "validated")
        self.assertEqual(provs[0]["persona"]["name"], "RedTeamOperator")


# ---------------------------------------------------------------------------
# PMR-D9: representative stdlib-schema personas
# ---------------------------------------------------------------------------


class TestPmrD9Representative(unittest.TestCase):
    """E2E-M4: independent typed content across four persona schemas; no
    leakage between persona configurations. Remaining stdlib personas are
    statically enumerated in the PMR evidence matrix (PMR-D1/D2)."""

    def test_four_personas_declared_fields_independent(self) -> None:
        result = run_mirror(
            _fixture(FIXTURE_REPRESENTATIVE), filename=FIXTURE_REPRESENTATIVE,
            spy=_spy_for(
                {"mock-llm": _REPRESENTATIVE_OUTPUT}
            ),
        )
        self.assertEqual(result.status, "terminated")
        expected = {
            "stage_Safety": (["argument", "confidence", "dissent", "risk_score"],
                             {"name": "SafetyOfficer", "version": "1.0.0"}),
            "stage_Plan": (["argument", "confidence", "dissent", "scenario_scores"],
                           {"name": "Strategist", "version": "1.0.0"}),
            "stage_Attack": (["argument", "confidence", "contradictions", "dissent"],
                             {"name": "Critic", "version": "1.0.0"}),
            "stage_Catalogue": (["argument", "confidence", "dissent", "metadata"],
                                {"name": "Librarian", "version": "1.0.0"}),
        }
        for stage_id, (fields, persona) in expected.items():
            structured = result.accumulated_outputs[stage_id]["structured"]
            self.assertEqual(structured["schema"]["declared_fields"], fields,
                             f"{stage_id} declared fields")
            self.assertEqual(structured["persona"], persona)
            self.assertEqual(structured["status"], "success")
            self.assertIsInstance(structured["content"], dict)

    def test_typed_fields_carried_per_persona(self) -> None:
        result = run_mirror(
            _fixture(FIXTURE_REPRESENTATIVE), filename=FIXTURE_REPRESENTATIVE,
            spy=_spy_for(
                {"mock-llm": _REPRESENTATIVE_OUTPUT}
            ),
        )
        outputs = _scena_outputs(result)
        # safety_officer risk_score: the ONLY stdlib persona declaring it.
        self.assertEqual(outputs["risk_score"], 0.27)
        self.assertIsInstance(outputs["risk_score"], float)
        self.assertIsInstance(outputs["safety_dissent"], list)
        self.assertEqual(outputs["scenario_scores"], ["alpha:0.61", "beta:0.44"])
        self.assertEqual(outputs["contradictions"], ["plan asserts both fast and thorough"])
        # librarian metadata: object-typed carriage.
        self.assertEqual(outputs["catalogue_metadata"],
                         {"catalogue": "prior-rollouts", "entries": 3})
        self.assertIsInstance(outputs["catalogue_metadata"], dict)

    def test_no_leakage_between_persona_structured_schemas(self) -> None:
        # Each persona's schema section lists ONLY its own declared fields,
        # even though the shared provider response carried every key.
        result = run_mirror(
            _fixture(FIXTURE_REPRESENTATIVE), filename=FIXTURE_REPRESENTATIVE,
            spy=_spy_for(
                {"mock-llm": _REPRESENTATIVE_OUTPUT}
            ),
        )
        safety = result.accumulated_outputs["stage_Safety"]["structured"]["schema"]
        plan = result.accumulated_outputs["stage_Plan"]["structured"]["schema"]
        self.assertNotIn("risk_score", plan["declared_fields"])
        self.assertNotIn("scenario_scores", safety["declared_fields"])
        provs = _provenances(result)
        self.assertEqual(len(provs), 4)
        self.assertEqual([p["persona"]["name"] for p in provs],
                         ["SafetyOfficer", "Strategist", "Critic", "Librarian"])
        self.assertTrue(all(p["materialisation"] == "validated" for p in provs))


# ---------------------------------------------------------------------------
# PMR-D10: negative paths (missing field, wrong type)
# ---------------------------------------------------------------------------


class PmrNegativePaths(unittest.TestCase):
    """E2E-M5: CIET classification of schema-contract violations."""

    def test_missing_required_field_fails_constraint_violation(self) -> None:
        result = run_mirror(
            _fixture(FIXTURE_MISSING_FIELD), filename=FIXTURE_MISSING_FIELD,
            spy=_spy_for(
                {"mock-llm": _MISSING_FIELD_OUTPUT}
            ),
        )
        self.assertEqual(result.status, "error")
        error = _first_error(result)
        self.assertEqual(error["code"], "runtime.stage.persona_output_schema_failed")
        self.assertEqual(error["metadata"]["reason"], "constraint_violation")
        self.assertIn("verdict", error["metadata"]["detail"])
        # No false successful materialisation: no structured envelope, no
        # downstream publication.
        stage = result.accumulated_outputs.get("stage_Audit") or {}
        self.assertNotIn("structured", stage)
        self.assertNotIn("stage_ScenaOutputs", result.accumulated_outputs)

    def test_wrong_field_type_fails_schema_violation(self) -> None:
        result = run_mirror(
            _fixture(FIXTURE_WRONG_TYPE), filename=FIXTURE_WRONG_TYPE,
            spy=_spy_for(
                {"mock-llm": _WRONG_TYPE_OUTPUT}
            ),
        )
        self.assertEqual(result.status, "error")
        error = _first_error(result)
        self.assertEqual(error["code"], "runtime.stage.persona_output_schema_failed")
        self.assertEqual(error["metadata"]["reason"], "schema_violation")
        self.assertIn("risk_score", error["metadata"]["detail"])
        self.assertNotIn("stage_ScenaOutputs", result.accumulated_outputs)


# ---------------------------------------------------------------------------
# PMR-15: governance refusal prevents consumption
# ---------------------------------------------------------------------------


class PmrGovernanceRefusal(unittest.TestCase):
    def test_refusal_prevents_structured_publication_and_consumption(self) -> None:
        executor = _recorder_for({"mock-llm": _RESEARCHER_OUTPUT})
        result = run_mirror(
            _fixture(FIXTURE_RESEARCHER), filename=FIXTURE_RESEARCHER,
            spy=executor,
            persona_context_override=_narrow_allowlist,
        )
        self.assertEqual(result.status, "error")
        error = _first_error(result)
        self.assertEqual(error["metadata"].get("admission_code"), "X9.E002")
        # The provider is never invoked and nothing is published downstream.
        self.assertEqual(executor.provider_requests, [])
        self.assertNotIn("stage_ScenaOutputs", result.accumulated_outputs)


# ---------------------------------------------------------------------------
# PMR-D5 / E2E-M6: System Probe echo of a materialised persona field
# (real chorais-probe wheel, isolated child process — the probe is not
# importable in the main venv; WS4 child-harness pattern reused)
# ---------------------------------------------------------------------------

REPO_ROOT = Path(__file__).resolve().parents[2]
PROBE_DIST = REPO_ROOT / "distributions" / "chorais-probe"
VENV_PYTHON = REPO_ROOT / ".venv" / "bin" / "python"

PROBE_IDENTITY = "probe@0.1.0"
POLICY_RECORD = {
    "distribution": "chorais-probe",
    "version": "0.1.0",
    "basis": "WS5-C PMR echo conformance; authorised by figurativelycthulhu",
    "environment": "test",
}
BRIDGE_ENVIRONMENT_VARIABLE = "CHORAIS_LOCAL_DEVELOPMENT_PLUGINS"

# PMR child script: the canonical run_chord mirror pipeline with the accepted
# WS5-A persona-executor injection (the ONLY way to supply a schema-conformant
# JSON mock output) plus the plugin bridge that resolves probe@0.1.0.
_PMR_CHILD_SCRIPT = r'''
import json
import os
import sys

config = json.loads(sys.argv[1])
policy = config.get("policy")
if policy is None:
    os.environ.pop("CHORAIS_LOCAL_DEVELOPMENT_PLUGINS", None)
else:
    os.environ["CHORAIS_LOCAL_DEVELOPMENT_PLUGINS"] = json.dumps(policy)

import subprocess

_OBSERVED_STARTS = []
_original_popen_init = subprocess.Popen.__init__


def _observing_popen_init(self, argv, *args, **kwargs):
    _OBSERVED_STARTS.append({"argv": [str(a) for a in argv]})
    _original_popen_init(self, argv, *args, **kwargs)


subprocess.Popen.__init__ = _observing_popen_init

from dataclasses import replace

from tests.unit.test_ws5a_persona_e2e import run_mirror, _spy_for


def _probe_capability_widening(pc):
    # PMR-D5 capability-profile widening (recorded finding, no runtime
    # change): the bootstrap capability profile AND the bootstrap governance
    # metadata provider_allowlist both derive their provider identities from
    # the scena providers block REGISTRY KEYS (run_chord
    # _to_persona_runtime_context); Chord map keys cannot carry '@', so the
    # plugin identity 'probe@0.1.0' is not representable as a declared
    # registry key. The deployment-form governance-derived capability
    # profile (chorais/runtime/context.py _resolve_capability_profile) and
    # the governance envelope authorise provider ids as governance string
    # values, where the plugin identity IS representable. This override
    # reproduces that governance-side authorisation through the accepted
    # harness persona_context_override seam — no frozen runtime surface is
    # touched.
    probe_id = config["probe_provider_id"]
    governance_metadata = dict(pc.governanceMetadata)
    governance_metadata["provider_allowlist"] = tuple(
        governance_metadata.get("provider_allowlist") or ()
    ) + (probe_id,)
    return replace(
        pc,
        capability_profile=replace(
            pc.capability_profile,
            providers=tuple(pc.capability_profile.providers) + (probe_id,),
        ),
        governanceMetadata=governance_metadata,
    )


try:
    result = run_mirror(
        config["source"],
        filename="ws5c_pmr_probe_echo.chord",
        spy=_spy_for({"mock-llm": config["mock_output"]}),
        persona_context_override=_probe_capability_widening,
    )
    canonical_errors = []
    for e in result.canonical_errors:
        canonical_errors.append({
            "code": e.get("code") if isinstance(e, dict) else e.code,
            "message": e.get("message") if isinstance(e, dict) else e.message,
        })
    payload = {
        "raised": False,
        "status": result.status,
        "outputs": {
            k: v for k, v in result.accumulated_outputs.items()
            if k != "__last_error__"
        },
        "canonical_errors": canonical_errors,
        "plugin_imported": "chorais_probe" in sys.modules,
        "observed_subprocess_starts": _OBSERVED_STARTS,
    }
except Exception as exc:  # noqa: BLE001
    payload = {
        "raised": True,
        "exception": f"{type(exc).__name__}: {exc}",
        "plugin_imported": "chorais_probe" in sys.modules,
        "observed_subprocess_starts": _OBSERVED_STARTS,
    }

print(json.dumps(payload, indent=1, default=str))
'''

_REAL_WHEEL_TARGET_DIR: Path | None = None


def setUpModule() -> None:
    global _REAL_WHEEL_TARGET_DIR
    workdir = Path(tempfile.mkdtemp(prefix="ws5c-pmr-probe-"))
    target = workdir / "target"
    target.mkdir(parents=True)
    try:
        subprocess.run(
            ["uv", "build", "--wheel", "--out-dir", str(workdir / "wheels"), str(PROBE_DIST)],
            capture_output=True,
            text=True,
            cwd=str(REPO_ROOT),
            check=True,
            timeout=300,
        )
        wheel = sorted((workdir / "wheels").glob("chorais_probe-*.whl"))[-1]
        subprocess.run(
            [
                "uv", "pip", "install", "--python", str(VENV_PYTHON),
                "--no-deps", "--target", str(target), str(wheel),
            ],
            capture_output=True,
            text=True,
            check=True,
            timeout=300,
        )
    except Exception:
        shutil.rmtree(workdir, ignore_errors=True)
        raise
    _REAL_WHEEL_TARGET_DIR = target
    globals()["_REAL_WHEEL_WORKDIR"] = workdir


def tearDownModule() -> None:
    workdir = globals().get("_REAL_WHEEL_WORKDIR")
    if workdir is not None:
        shutil.rmtree(workdir, ignore_errors=True)


def _pmr_child(config: dict) -> dict:
    env = dict(os.environ)
    env.pop(BRIDGE_ENVIRONMENT_VARIABLE, None)
    env["PYTHONPATH"] = str(_REAL_WHEEL_TARGET_DIR)
    proc = subprocess.run(
        [str(VENV_PYTHON), "-c", _PMR_CHILD_SCRIPT, json.dumps(config)],
        capture_output=True,
        text=True,
        env=env,
        timeout=180,
        check=True,
        cwd=str(REPO_ROOT),
    )
    return json.loads(proc.stdout)


class TestPmrD5ProbeEcho(unittest.TestCase):
    """E2E-M6: verbatim echo of a materialised persona field through the
    existing probe delayed_echo operation (PMR-10).

    Harness note (PMR-D5 recorded finding): a mixed persona+tool scena that
    declares a providers registry builds its bootstrap capability profile
    from the declared registry keys, and Chord map keys cannot carry '@' —
    so the plugin identity 'probe@0.1.0' is unreachable through declaration
    alone. The child harness therefore widens the capability profile with
    the plugin identity through the accepted ``persona_context_override``
    seam, simulating the deployment-form governance-derived profile where
    plugin provider ids are authorised as governance string values. No
    frozen runtime surface is modified; without a providers block the
    persona stage cannot dispatch at all (``provider_bindings`` empty →
    ``runtime.policy.provider_missing``), so no declaration-only form
    exists.
    """

    def test_pmr_10_echo_of_string_persona_field_is_verbatim(self) -> None:
        payload = _pmr_child({
            "source": _fixture(FIXTURE_PROBE_ECHO),
            "mock_output": _RESEARCHER_OUTPUT,
            "policy": {PROBE_IDENTITY: dict(POLICY_RECORD)},
            "probe_provider_id": PROBE_IDENTITY,
        })
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual(payload["status"], "terminated")
        self.assertTrue(payload["plugin_imported"])
        research = payload["outputs"]["stage_Research"]["structured"]
        self.assertEqual(research["schema"]["declared_fields"], _RESEARCHER_DECLARED_FIELDS)
        argument = research["content"]["argument"]
        # The probe returned the identifier verbatim; the identifier was the
        # materialised persona field resolved through the typed reference.
        echo = payload["outputs"]["stage_Echo"]["delayed_echo"]
        self.assertEqual(echo["output_text"], argument)
        # Composition outputs publish both the materialised field and the
        # echoed value with identical content.
        scena_outputs = payload["outputs"]["stage_ScenaOutputs"]
        self.assertEqual(scena_outputs["argument"], argument)
        self.assertEqual(scena_outputs["echoed"], argument)

    def test_non_string_persona_field_cannot_cross_probe_argv_boundary(self) -> None:
        # Recorded limitation (commission §6): delayed_echo is a verbatim
        # echo for string-typed fields only. A list-typed materialised field
        # fails loudly at the probe operation's typed argument boundary —
        # it is never silently coerced to text.
        source = _fixture(FIXTURE_PROBE_ECHO).replace(
            "${stages.Research.structured.content.argument}",
            "${stages.Research.structured.content.dissent}",
        )
        payload = _pmr_child({
            "source": source,
            "mock_output": _RESEARCHER_OUTPUT,
            "policy": {PROBE_IDENTITY: dict(POLICY_RECORD)},
            "probe_provider_id": PROBE_IDENTITY,
        })
        self.assertFalse(payload["raised"], payload.get("exception"))
        # The composition terminates in an explicit error; no successful echo
        # is published.
        self.assertEqual(payload["status"], "error")
        self.assertTrue(payload["canonical_errors"])
        self.assertNotIn("stage_ScenaOutputs", payload["outputs"])


if __name__ == "__main__":
    unittest.main()
