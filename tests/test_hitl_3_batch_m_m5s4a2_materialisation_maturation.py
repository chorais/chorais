"""HITL-3 Batch M — M.5.4.A-2 validation: materialisation maturation.

Validation area of the M.5.4.A-2 mandate (prompt capture only — NO provider
execution, NO OLLAMA usage, NO remote execution). Proves, over the approved
M.5.4.A corpus (16 non-cluster stdlib personas x Q1..Q10), that the amended
materialisation layer projects REALISED cognition state rather than only the
declared specification:

- AC-A2-1: the rendered prompt now carries the REALISED EXECUTION STATE
  section (evaluated behaviour state incl. triggered_modes, effective
  weights, memory snapshot) — computed surfaces that the M.5.4.A baseline
  renderer discarded.
- AC-A2-2: personas continue to differentiate — the declared cognition (the
  accepted differentiation carrier) is byte-stable against the accepted
  M.5.4.A baseline corpus. NOTE (M.5.4.D-1 re-baselining): specification
  byte-stability is now COGNITION-SCOPED — per the D-1 single-sourcing
  repair (F-4/F-8) the declared IO surfaces are carried exactly once, by
  the derived IO CONTRACT, and their verbatim duplicates no longer appear
  in the specification config view; full-section byte equality with the
  baseline therefore no longer holds by design (see
  ``test_persona_cognition_byte_stable_and_io_single_sourced``).
- AC-A2-3: no Chord grammar changes — the ioSchemaField production is
  untouched and no grammar construct is added (mutation-inventory
  corroboration in the implementation report).
- AC-A2-4: EBA-P conformance — the amended surfaces are engine-owned
  capability construction (builder/renderer); no chorais imports exist in
  the cognition boundary modules; the delegated chain remains the
  M.5.3-ratified path (Host executes, Boundary translates, Engine assembles).
- AC-A2-5: no provider execution — the in-process capture backend is the
  only backend; materialisation is hermetic to provider environment
  variables.
- AC-A2-6: runtime metadata classified — infrastructure surfaces
  (execution_id, request_id, routing metadata, provider/model) are absent
  from the prompt body while remaining in the request carriage/artefact
  metadata.
- AC-A2-7: io_schema interpretation documented and exercised — declared
  input/output contracts project with interpreted type expectations
  (advisory per the C-2 ruling); personas declaring no IO surfaces omit the
  section entirely.
- AC-A2-8/AC-A2-9: comparative analysis and the interpretation-value
  hypothesis are evidenced by the companion evidence script
  ``tests/results/HITL-3/Batch-M/m5s4a2-materialisation-maturation.py``;
  this suite validates representative captures in memory.

Area B ruling recorded: the near-inert trigger matcher itself
(``expected_intent == context.user_intent``) is NOT amended — trigger
semantics are behaviour-engine design (cognition redesign is outside
M.5.4.A-2 authority). The maturation is representational: declared and
evaluated behaviour state are now both projected and clearly labelled.
"""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path
from typing import Any

import pytest
from cognition.engine.contracts import (
    ExecutionContext as EngineExecutionContext,
)
from cognition.engine.contracts import (
    GovernanceContext as EngineGovernanceContext,
)
from cognition.engine.contracts import (
    PersonaModel as EnginePersonaModel,
)
from cognition.prompt_builder.persona import PersonaPromptBuilder
from cognition.provider.render import render_text_prompt

REPO = Path(__file__).resolve().parents[1]

# ---------------------------------------------------------------------------
# Shared M.5.4.A harness (repo root ONLY on sys.path — inserting tests/ would
# shadow the production cognition package with tests/cognition)
# ---------------------------------------------------------------------------

_spec = importlib.util.spec_from_file_location(
    "m5s4a_harness",
    REPO / "tests" / "test_hitl_3_batch_m_m5s4a_prompt_materialisation.py",
)
assert _spec is not None and _spec.loader is not None
H = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(H)

QUESTIONS: dict[int, str] = dict(H.QUESTIONS)
PERSONAS = sorted(H.EXPECTED_PERSONAS)
BASELINE_MATERIALISATIONS = (
    REPO / "tests" / "results" / "HITL-3" / "Batch-M" / "materialisations"
)

SECTION_HEADERS = (
    "PERSONA SPECIFICATION:",
    "REALISED EXECUTION STATE:",
    "IO CONTRACT:",
    "TASK CONTEXT:",
)

INFRASTRUCTURE_SURFACES = (
    '"execution_id"',
    '"request_id"',
    '"routing_metadata"',
    '"provider"',
    '"model"',
)


@pytest.fixture()
def _admission_log(tmp_path: Any, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        "chorais.execution.admission_runtime._ADMISSION_LOG_PATH",
        tmp_path / "admission-m5s4a2.md",
    )


def _sections(prompt: str) -> dict[str, str]:
    """Split a rendered A-2 prompt into its named sections."""
    found: dict[str, str] = {}
    for header in SECTION_HEADERS:
        if header not in prompt:
            continue
        start = prompt.index(header) + len(header)
        nxt = len(prompt)
        for other in SECTION_HEADERS:
            idx = prompt.find(other, start)
            if idx != -1:
                nxt = min(nxt, idx)
        user_idx = prompt.find("\nUSER:\n", start)
        if user_idx != -1:
            nxt = min(nxt, user_idx)
        found[header] = prompt[start:nxt].strip()
    return found


def _section_json(section: str) -> str:
    """Extract the JSON block of a section that may carry a prose preamble."""
    brace = section.index("{")
    return section[brace:]


# ---------------------------------------------------------------------------
# AC-A2-1 — realised cognition state is projected
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("question_no", (1, 6, 10))
def test_realised_execution_state_is_projected(
    _admission_log: None, question_no: int
) -> None:
    record = H._capture_uncached("analyst", question_no)
    prompt = record["prompt"]
    sections = _sections(prompt)

    assert "REALISED EXECUTION STATE:" in sections
    realisation = json.loads(_section_json(sections["REALISED EXECUTION STATE:"]))

    # Area A: computed effective weights (incl. dynamic biases the declared
    # persona does not declare) are now observable.
    assert "effective_weights" in realisation
    assert "intent_bias" in realisation["effective_weights"]
    assert "risk_bias" in realisation["effective_weights"]

    # Area A: the allocated memory snapshot (realised memory surface).
    assert "memory_snapshot" in realisation
    assert "state" in realisation["memory_snapshot"]

    # Area B: evaluated behaviour state — declared vs evaluated, both present.
    behaviour = realisation["behaviour_state"]
    assert "active_modes" in behaviour and "triggered_modes" in behaviour
    assert behaviour["intent"] == record["question"]

    # The baseline renderer discarded all three surfaces; the persona
    # section alone cannot carry them (declared cognition + non-IO config
    # only under M.5.4.D-1 single-sourcing).
    persona_section = sections["PERSONA SPECIFICATION:"]
    assert '"effective_weights"' not in persona_section
    assert '"memory_snapshot"' not in persona_section


def test_declared_vs_evaluated_behaviour_labels_present(_admission_log: None) -> None:
    """Area B: the prompt states the declared/evaluated distinction."""
    record = H._capture_uncached("analyst", 1)
    assert (
        "behaviour_state.active_modes are the persona's declared modes" in record["prompt"]
    )
    assert (
        "behaviour_state.triggered_modes are the modes the behaviour "
        "engine evaluated as triggered for this execution." in record["prompt"]
    )


# ---------------------------------------------------------------------------
# AC-A2-2 — persona differentiation preserved (cognition-scoped byte
# stability under M.5.4.D-1 single-sourcing)
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "persona,question_no",
    [("analyst", 1), ("ethicist", 6), ("researcher", 3), ("red_team_operator", 9)],
)
def test_persona_cognition_byte_stable_and_io_single_sourced(
    _admission_log: None, persona: str, question_no: int
) -> None:
    """D-1 re-baselining of the A-2 byte-stability check (F-4/F-8).

    The accepted A-2 corpus carried the declared IO surfaces twice — verbatim
    in the specification config AND re-interpreted in the IO CONTRACT
    (accepted finding F-8). Under M.5.4.D-1 the specification config view
    drops those verbatim duplicates, so full-section byte equality with the
    baseline no longer holds BY DESIGN. What must remain byte-stable is the
    differentiation carrier: the declared cognition. The IO surfaces must
    appear exactly once, in the IO CONTRACT (asserted here and corpus-wide
    by the D-1 companion suite).
    """
    baseline_path = (
        BASELINE_MATERIALISATIONS
        / f"prompts.{question_no}"
        / persona
        / "prompt.txt"
    )
    assert baseline_path.exists(), f"accepted baseline corpus missing: {baseline_path}"
    baseline_prompt = baseline_path.read_text(encoding="utf-8")

    # Baseline format: one JSON block between the scaffold and USER.
    baseline_block = baseline_prompt.split("itself.\n\n", 1)[1].split("\n\nUSER:", 1)[0]
    baseline_cognition = json.dumps(
        json.loads(baseline_block)["persona"]["cognition"],
        sort_keys=True,
        indent=2,
        ensure_ascii=True,
    )

    record = H._capture_uncached(persona, question_no)
    sections = _sections(record["prompt"])
    spec_payload = json.loads(sections["PERSONA SPECIFICATION:"])
    assert (
        json.dumps(
            spec_payload["persona"]["cognition"],
            sort_keys=True,
            indent=2,
            ensure_ascii=True,
        )
        == baseline_cognition
    )

    # F-8 dedup: the declared IO surfaces are absent from the specification
    # section — the IO CONTRACT is their single carriage.
    for surface in (
        '"io_schema"',
        '"io_multiplicity"',
        '"metadata_requirements"',
        '"required_output_fields"',
    ):
        assert surface not in sections["PERSONA SPECIFICATION:"]


# ---------------------------------------------------------------------------
# AC-A2-3 — grammar untouched (production sanity)
# ---------------------------------------------------------------------------


def test_chord_grammar_io_schema_production_unchanged() -> None:
    grammar = (REPO / "chord" / "grammar" / "Chord.g4").read_text(encoding="utf-8")
    assert "ioSchemaField" in grammar
    assert "IO_SCHEMA" in grammar


# ---------------------------------------------------------------------------
# AC-A2-4 — EBA-P conformance (engine-owned surfaces, no boundary crossing)
# ---------------------------------------------------------------------------


def test_amended_engine_surfaces_import_no_chorais() -> None:
    for module_path in (
        REPO / "cognition" / "prompt_builder" / "persona.py",
        REPO / "cognition" / "provider" / "render.py",
    ):
        source = module_path.read_text(encoding="utf-8")
        assert "import chorais" not in source
        assert "from chorais" not in source


@pytest.mark.parametrize("question_no", (1, 10))
def test_delegated_chain_unchanged(_admission_log: None, question_no: int) -> None:
    record = H._capture_uncached("analyst", question_no)
    assert record["delegated"] is True
    assert record["actor_echo"] == "analyst@1.0.0"
    assert record["safety_violations"] == []
    assert record["carriage"]["delegation_counter"] == 1


# ---------------------------------------------------------------------------
# AC-A2-5 — hermetic to provider execution
# ---------------------------------------------------------------------------


def test_capture_hermetic_to_provider_environment(
    _admission_log: None, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("OLLAMA_ENDPOINT", "http://localhost:11434/api/generate")
    monkeypatch.setenv("OLLAMA_MODEL", "some-model")
    monkeypatch.setenv("OPENAI_API_KEY", "sk-test-nonfunctional")

    baseline_capture = H._capture_uncached("analyst", 1)

    monkeypatch.setattr(H, "EXECUTION_ID", "exec-m5s4a2-hermetic")
    monkeypatch.setattr(H, "REQUEST_ID", "req-m5s4a2-hermetic")
    hermetic_capture = H._capture_uncached("analyst", 1)

    assert hermetic_capture["prompt"] == baseline_capture["prompt"]


# ---------------------------------------------------------------------------
# AC-A2-6 — runtime metadata classification (infrastructure excluded)
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("persona", ("analyst", "librarian", "chaos_monkey"))
def test_infrastructure_surfaces_absent_from_prompt_body(
    _admission_log: None, persona: str
) -> None:
    record = H._capture_uncached(persona, 2)
    prompt = record["prompt"]

    for surface in INFRASTRUCTURE_SURFACES:
        assert surface not in prompt, (
            f"infrastructure surface {surface} leaked into the prompt body "
            f"for {persona}"
        )

    # The same surfaces remain classified at the boundary: routing is
    # carried on the request (provider/model selection is Host-owned, DP-7)
    # and the delegation carriage still travels with the crossing. The
    # backend-recorded carriage is the delegation envelope surface; the
    # full artefact metadata (execution_id, routing, prompt) remains in the
    # DelegationRequest/artefact layer (classification report, Area C).
    assert record["provider_name"] == H.PROVIDER
    assert record["model_name"] == H.MODEL
    carriage_keys = record["carriage"]["metadata_keys"]
    assert {
        "actor_reference",
        "actor_type",
        "delegation_counter",
        "delegation_identity",
        "governance_contract",
        "query",
    } <= set(carriage_keys)


def test_task_context_carries_cognition_relevant_surfaces_only(
    _admission_log: None,
) -> None:
    record = H._capture_uncached("analyst", 1)
    sections = _sections(record["prompt"])
    context = json.loads(sections["TASK CONTEXT:"])
    assert set(context) == {"input_payload", "risk_level"}


# ---------------------------------------------------------------------------
# AC-A2-7 — io_schema interpretation (advisory expression contract)
# ---------------------------------------------------------------------------


def test_io_contract_projects_declared_surfaces_with_interpretations(
    _admission_log: None,
) -> None:
    record = H._capture_uncached("analyst", 1)
    sections = _sections(record["prompt"])
    io_contract = json.loads(_section_json(sections["IO CONTRACT:"]))

    input_contract = io_contract["input_contract"]
    assert input_contract["payload_kind"] == "cluster_input"
    assert input_contract["multiplicity"] == "single"
    assert input_contract["required_fields"] == ["argument"]
    assert input_contract["optional_fields"] == ["confidence", "evidence"]

    output_contract = io_contract["output_contract"]
    assert output_contract["payload_kind"] == "persona_output"
    assert output_contract["fields"]["argument"] == {
        "declared_type": "string",
        "expectation": "text",
    }
    assert output_contract["fields"]["confidence"] == {
        "declared_type": "float",
        "expectation": "number",
    }
    assert output_contract["fields"]["dissent"] == {
        "declared_type": "list",
        "expectation": "ordered list of items",
    }
    assert output_contract["metadata_expectations"]["include_confidence"] is True

    # D-1 (F-4 repair): metadata_requirements-only keys are no longer dropped
    # by the A-2 primary/fallback derivation — analyst declares these in
    # metadata_requirements and io_schema.outputs.metadata does not declare
    # them.
    assert output_contract["metadata_expectations"]["include_argument_weights"] is False
    assert output_contract["metadata_expectations"]["include_contradiction_map"] is False
    assert output_contract["metadata_expectations"]["include_risk_score"] is False

    # D-1 (F-4): required_output_fields is a distinct declared surface
    # (envelope vocabulary, NOT io_schema.outputs.fields) carried exactly
    # once in the contract — canonical sorted projection (deterministic
    # carriage, consistent with required_fields/optional_fields handling).
    assert io_contract["required_output_fields"] == [
        "input_payload",
        "persona_id",
        "prompt",
    ]

    # D-1 (F-8 dedup): the specification section no longer re-carries the
    # declared IO surfaces; analyst declares only IO config keys, so the
    # remaining non-IO config view is empty.
    spec_payload = json.loads(sections["PERSONA SPECIFICATION:"])
    assert spec_payload["persona"]["config"] == {}
    for surface in (
        '"io_schema"',
        '"io_multiplicity"',
        '"metadata_requirements"',
        '"required_output_fields"',
    ):
        assert surface not in sections["PERSONA SPECIFICATION:"]

    assert io_contract["declared_multiplicity"]["constraints"] == {
        "max_inputs": 1,
        "max_outputs": 1,
    }

    # C-2 advisory framing is part of the projected contract.
    assert (
        "Response conformance is advisory" in record["prompt"]
        and "not deterministically enforced" in record["prompt"]
    )


def test_generic_list_token_interpretation() -> None:
    builder = PersonaPromptBuilder()
    assert (
        builder._interpret_type_token("list<string>")
        == "ordered list of items each conforming to: text"
    )
    assert (
        builder._interpret_type_token("pinned_custom_token")
        == "declared type token 'pinned_custom_token' (advisory; no fixed interpretation)"
    )


def test_io_contract_omitted_when_no_io_surfaces_declared() -> None:
    """A persona declaring none of the IO surfaces omits the section."""
    context = EngineExecutionContext(
        execution_id="exec-a2-min",
        request_id="req-a2-min",
        input_payload={"query": "Q"},
        user_intent="Q",
        risk_level="low",
        cluster_type=None,
        governance=EngineGovernanceContext(
            profile_id="baseline", policy_version="1.0", rights={}
        ),
        determinism_seed="seed-a2",
        routing_metadata={},
    )
    model = EnginePersonaModel(
        persona_id="plain@1.0.0",
        version="1.0.0",
        cognition={"description": "minimal"},
        config={"temperature": 0.2},
    )
    prompt = dict(
        PersonaPromptBuilder().build(
            model=model,
            context=context,
            effective_weights={"base": 1.0},
            behaviour_state={"active_modes": [], "triggered_modes": []},
            memory_snapshot={},
        )
    )
    assert prompt["io_contract"] is None

    # D-1: with no IO contract derived, the specification config view is the
    # declared config verbatim.
    assert prompt["persona"]["config"] == {"temperature": 0.2}

    rendered = render_text_prompt(prompt)
    assert "IO CONTRACT:" not in rendered
    assert "REALISED EXECUTION STATE:" in rendered
    assert "TASK CONTEXT:" in rendered


def test_io_contract_loud_on_mistyped_declared_mapping() -> None:
    from cognition.engine.exceptions import PromptBuildError

    context = EngineExecutionContext(
        execution_id="exec-a2-bad",
        request_id="req-a2-bad",
        input_payload={"query": "Q"},
        user_intent="Q",
        risk_level="low",
        cluster_type=None,
        governance=EngineGovernanceContext(
            profile_id="baseline", policy_version="1.0", rights={}
        ),
        determinism_seed="seed-a2",
        routing_metadata={},
    )
    model = EnginePersonaModel(
        persona_id="broken@1.0.0",
        version="1.0.0",
        cognition={},
        config={"io_schema": "not-a-mapping"},
    )
    with pytest.raises(PromptBuildError, match="io_schema must be a mapping"):
        PersonaPromptBuilder().build(
            model=model,
            context=context,
            effective_weights={},
            behaviour_state={},
            memory_snapshot={},
        )


# ---------------------------------------------------------------------------
# Determinism (A-2 methodology: stronger than baseline)
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("question_no", (1, 7))
def test_prompt_deterministic_across_execution_contexts(
    _admission_log: None, question_no: int
) -> None:
    """Area C corollary: with infrastructure surfaces excluded from the prompt
    body, identical logical inputs produce byte-identical prompts under
    DIFFERENT execution identities (the baseline needed a fixed canonical
    context because execution_id/request_id were embedded)."""
    first = H._capture_uncached("analyst", question_no)

    original_exec, original_req = H.EXECUTION_ID, H.REQUEST_ID
    try:
        H.EXECUTION_ID = f"{original_exec}-alt"
        H.REQUEST_ID = f"{original_req}-alt"
        second = H._capture_uncached("analyst", question_no)
    finally:
        H.EXECUTION_ID, H.REQUEST_ID = original_exec, original_req

    # Identical logical inputs -> byte-identical prompt under DIFFERENT
    # execution identities (infrastructure surfaces are not prompt content).
    assert second["prompt"] == first["prompt"]


def test_prompt_deterministic_repeated_capture(_admission_log: None) -> None:
    first = H._capture_uncached("ethicist", 4)
    second = H._capture_uncached("ethicist", 4)
    assert second["prompt"] == first["prompt"]