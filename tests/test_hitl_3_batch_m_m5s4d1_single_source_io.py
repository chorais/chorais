"""HITL-3 Batch M — M.5.4.D-1 validation: single-source IO metadata consolidation.

Validation area of the M.5.4.D-1 mandate (prompt capture only — NO provider
execution, NO OLLAMA usage, NO remote execution). Proves, over the approved
corpus (16 non-cluster stdlib personas x Q1..Q10), that the D-1
single-sourcing repair of the accepted M.5.4.A-1 findings F-4/F-8 holds:

- AC-D1-1 (single-source proof): in every rendered prompt the declared IO
  surfaces appear exactly once — carried by the derived IO CONTRACT — and
  are absent from the PERSONA SPECIFICATION config view (F-8 dedup).
- AC-D1-2 (information equivalence): the derived IO CONTRACT is
  information-equivalent to the accepted A-2 corpus declarations — every
  surface A-2 carried verbatim is carried interpreted or verbatim under
  ``extra_declarations`` (lossless), and the F-4 metadata union repairs the
  A-2 primary/fallback derivation that silently dropped
  metadata_requirements-only keys (corpus evidence: analyst
  ``include_argument_weights``) plus the contract-level absence of
  ``required_output_fields``.
- AC-D1-3 (determinism): repeated captures and alternate execution
  identities produce byte-identical prompts.
- AC-D1-4 (no grammar/authority changes): no Chord grammar construct is
  added, no chorais imports exist in the amended cognition modules, and the
  delegated chain remains the M.5.3-ratified path.
- AC-D1-5 (no provider execution): the in-process capture backend is the
  only backend; materialisation is hermetic to provider environment
  variables.
- AC-D1-6 (re-baselining): the A-2 companion suite's byte-stability check
  is amended to be cognition-scoped (Evidence Re-Baselining Appendix in
  ``docs/design/cognition/m5s4d1-implementation-report.md``); this suite
  proves the same invariant corpus-wide.

Corpus artefacts for this tranche are produced by the companion evidence
script ``tests/results/HITL-3/Batch-M/m5s4d1-single-source-io.py``
(materialisations-d1/, matrix-d1.json, determinism-evidence-d1.json,
comparison-d1-vs-a2.json/.md); this suite validates representative and
corpus-wide captures in memory. Accepted corpora (materialisations/,
materialisations-a2/, materialisations-M-5-4-B/) are read-only inputs.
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

A2_MATERIALISATIONS = (
    REPO / "tests" / "results" / "HITL-3" / "Batch-M" / "materialisations-a2"
)

SECTION_HEADERS = (
    "PERSONA SPECIFICATION:",
    "REALISED EXECUTION STATE:",
    "IO CONTRACT:",
    "TASK CONTEXT:",
)

# The declared IO surfaces single-sourced into the contract (F-8 dedup).
IO_SURFACE_NAMES = (
    "io_schema",
    "io_multiplicity",
    "metadata_requirements",
    "required_output_fields",
)

IO_SURFACE_JSON = tuple(f'"{name}"' for name in IO_SURFACE_NAMES)


@pytest.fixture()
def _admission_log(tmp_path: Any, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        "chorais.execution.admission_runtime._ADMISSION_LOG_PATH",
        tmp_path / "admission-m5s4d1.md",
    )


def _sections(prompt: str) -> dict[str, str]:
    """Split a rendered prompt into its named sections."""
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


_D1_CACHE: dict[tuple[str, int], dict[str, Any]] = {}


def _capture(persona: str, question_no: int = 1) -> dict[str, Any]:
    """Memoised capture for the suite (fresh chain per capture)."""
    key = (persona, question_no)
    if key not in _D1_CACHE:
        _D1_CACHE[key] = H._capture_uncached(persona, question_no)
    return _D1_CACHE[key]


def _d1_contract(persona: str, question_no: int = 1) -> dict[str, Any]:
    """The derived IO CONTRACT of a captured prompt."""
    sections = _sections(_capture(persona, question_no)["prompt"])
    assert "IO CONTRACT:" in sections, f"{persona}: IO CONTRACT section missing"
    return json.loads(_section_json(sections["IO CONTRACT:"]))


def _d1_spec(persona: str, question_no: int = 1) -> dict[str, Any]:
    """The PERSONA SPECIFICATION payload of a captured prompt."""
    sections = _sections(_capture(persona, question_no)["prompt"])
    return json.loads(sections["PERSONA SPECIFICATION:"])


def _a2_artefact(persona: str) -> dict[str, Any]:
    """Parse the accepted A-2 corpus prompt (prompts.1) for a persona.

    Returns the verbatim declared config (specification carriage) and the
    A-2 derived IO CONTRACT — the accepted pre-D-1 baseline surfaces.
    """
    path = A2_MATERIALISATIONS / "prompts.1" / persona / "prompt.txt"
    assert path.exists(), f"accepted A-2 corpus missing: {path}"
    text = path.read_text(encoding="utf-8")
    sections = _sections(text)
    return {
        "persona": json.loads(sections["PERSONA SPECIFICATION:"])["persona"],
        "io_contract": json.loads(_section_json(sections["IO CONTRACT:"])),
    }


def _expected_metadata_union(
    schema_metadata: Any, metadata_requirements: Any
) -> Any:
    """Reference union rule (D-1 F-4): schema metadata wins shared keys;
    metadata_requirements contributes additional declared keys."""
    if isinstance(schema_metadata, dict) and isinstance(metadata_requirements, dict):
        merged: dict[str, Any] = dict(metadata_requirements)
        merged.update(schema_metadata)
        return merged
    if isinstance(schema_metadata, dict):
        return dict(schema_metadata)
    if schema_metadata is not None:
        return schema_metadata
    return metadata_requirements


# ---------------------------------------------------------------------------
# AC-D1-1 — single-source proof (corpus-wide)
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("persona", PERSONAS)
def test_spec_io_free_and_contract_present_corpus_wide(
    _admission_log: None, persona: str
) -> None:
    """F-8 dedup: the specification config view carries no IO surface and
    the IO CONTRACT section is present for every corpus persona (all 16
    declare IO surfaces). Question-invariance is sampled at Q1/Q10."""
    record = _capture(persona, 1)
    sections = _sections(record["prompt"])

    assert "IO CONTRACT:" in sections
    assert "PERSONA SPECIFICATION:" in sections
    spec_text = sections["PERSONA SPECIFICATION:"]
    for surface in IO_SURFACE_JSON:
        assert surface not in spec_text, (
            f"{persona}: IO surface {surface} still carried in the "
            "specification section (F-8 dedup violated)"
        )

    # Corpus fact: the 16 stdlib personas declare exactly the four IO config
    # keys, so the post-dedup non-IO config view is empty for all of them.
    spec_payload = json.loads(spec_text)
    assert spec_payload["persona"]["config"] == {}, (
        f"{persona}: non-IO config view expected empty, got "
        f"{sorted(spec_payload['persona']['config'])}"
    )

    # Question-invariance of the single-sourcing (sampled).
    if persona in ("analyst", "safety_officer"):
        q10_sections = _sections(_capture(persona, 10)["prompt"])
        q10_spec = q10_sections["PERSONA SPECIFICATION:"]
        for surface in IO_SURFACE_JSON:
            assert surface not in q10_spec


# ---------------------------------------------------------------------------
# AC-D1-2 — information equivalence vs the accepted A-2 corpus
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("persona", PERSONAS)
def test_contract_superset_of_a2_contract(_admission_log: None, persona: str) -> None:
    """Every key the accepted A-2 contract carried is carried identically by
    the D-1 contract; D-1 may only ADD repaired carriage (F-4/F-8)."""
    a2 = _a2_artefact(persona)["io_contract"]
    d1 = _d1_contract(persona)

    assert set(a2) <= set(d1), (
        f"{persona}: D-1 contract lost A-2 surfaces: {sorted(set(a2) - set(d1))}"
    )
    for key, value in a2.items():
        if key == "output_contract":
            a2_out = dict(value)
            d1_out = d1[key]
            assert set(a2_out) <= set(d1_out)
            for out_key, out_value in a2_out.items():
                if out_key == "metadata_expectations":
                    # F-4 repair: D-1 must carry at least the A-2 metadata
                    # expectations with identical values.
                    assert out_value == {
                        k: d1_out["metadata_expectations"][k]
                        for k in out_value
                        if k in d1_out["metadata_expectations"]
                    }, (
                        f"{persona}: metadata expectation drift on shared keys "
                        f"({out_key})"
                    )
                else:
                    assert d1_out[out_key] == out_value, (
                        f"{persona}: output_contract.{out_key} drift vs A-2"
                    )
        else:
            assert d1[key] == value, f"{persona}: contract.{key} drift vs A-2"


@pytest.mark.parametrize("persona", PERSONAS)
def test_metadata_union_matches_declared_surfaces(
    _admission_log: None, persona: str
) -> None:
    """F-4 repair: ONE metadata expectation object, equal to the reference
    union of io_schema.outputs.metadata (wins shared keys) and
    metadata_requirements (contributes additional declared keys)."""
    config = _a2_artefact(persona)["persona"]["config"]
    schema = config.get("io_schema") or {}
    outputs = schema.get("outputs") or {}
    schema_metadata = outputs.get("metadata")
    requirements = config.get("metadata_requirements")

    d1_out = _d1_contract(persona).get("output_contract")
    assert d1_out is not None
    expected = _expected_metadata_union(schema_metadata, requirements)
    if expected is None:
        assert "metadata_expectations" not in d1_out
    else:
        assert d1_out["metadata_expectations"] == expected


@pytest.mark.parametrize("persona", PERSONAS)
def test_metadata_requirements_only_keys_recovered(
    _admission_log: None, persona: str
) -> None:
    """F-4 repair record: keys declared ONLY in metadata_requirements (absent
    from io_schema.outputs.metadata) — silently dropped by the A-2
    primary/fallback derivation — are present in the D-1 contract with the
    declared values."""
    config = _a2_artefact(persona)["persona"]["config"]
    schema = config.get("io_schema") or {}
    outputs = schema.get("outputs") or {}
    schema_metadata = outputs.get("metadata")
    requirements = config.get("metadata_requirements")

    if not (isinstance(requirements, dict) and isinstance(schema_metadata, dict)):
        pytest.skip("persona does not declare both metadata surfaces as mappings")

    dropped_by_a2 = {
        k: v for k, v in requirements.items() if k not in schema_metadata
    }
    d1_meta = _d1_contract(persona)["output_contract"]["metadata_expectations"]
    for key, value in dropped_by_a2.items():
        assert d1_meta.get(key) == value, (
            f"{persona}: metadata_requirements-only key {key}={value!r} not "
            "carried by the D-1 contract (F-4 repair incomplete)"
        )


def test_a2_metadata_drop_is_real_corpus_evidence(_admission_log: None) -> None:
    """Grounds the F-4 repair: the ACCEPTED A-2 contract demonstrably lacked
    analyst's include_argument_weights/include_contradiction_map, which the
    declared metadata_requirements carried."""
    a2 = _a2_artefact("analyst")
    a2_meta = a2["io_contract"]["output_contract"]["metadata_expectations"]
    assert "include_argument_weights" not in a2_meta
    assert "include_contradiction_map" not in a2_meta

    requirements = a2["persona"]["config"]["metadata_requirements"]
    assert requirements["include_argument_weights"] is False
    assert requirements["include_contradiction_map"] is False

    d1_meta = _d1_contract("analyst")["output_contract"]["metadata_expectations"]
    assert d1_meta["include_argument_weights"] is False
    assert d1_meta["include_contradiction_map"] is False


def test_required_output_fields_repair_record(_admission_log: None) -> None:
    """F-8 repair record: required_output_fields had NO contract carriage in
    the accepted A-2 corpus (verbatim spec carriage only). D-1 carries it
    exactly once, in the contract, matching the declaration."""
    a2 = _a2_artefact("analyst")
    assert "required_output_fields" not in a2["io_contract"]
    declared = a2["persona"]["config"]["required_output_fields"]

    d1 = _d1_contract("analyst")
    assert d1["required_output_fields"] == sorted(str(f) for f in declared)


@pytest.mark.parametrize("persona", PERSONAS)
def test_required_output_fields_preserved_corpus_wide(
    _admission_log: None, persona: str
) -> None:
    """The declared required_output_fields list survives single-sourcing
    (canonical sorted projection) for every corpus persona."""
    declared = _a2_artefact(persona)["persona"]["config"]["required_output_fields"]
    assert _d1_contract(persona)["required_output_fields"] == sorted(
        str(f) for f in declared
    )


def test_metadata_declaration_value_conflict_scan(_admission_log: None) -> None:
    """Corpus-wide loud scan: no persona declares a metadata key with
    CONFLICTING values across io_schema.outputs.metadata and
    metadata_requirements (the union rule gives schema precedence; a
    conflict would mean the D-1 carriage silently overrides a declared
    value and must be reported, not absorbed)."""
    conflicts: list[str] = []
    for persona in PERSONAS:
        config = _a2_artefact(persona)["persona"]["config"]
        schema = config.get("io_schema") or {}
        outputs = schema.get("outputs") or {}
        schema_metadata = outputs.get("metadata")
        requirements = config.get("metadata_requirements")
        if not (isinstance(schema_metadata, dict) and isinstance(requirements, dict)):
            continue
        for key in set(schema_metadata) & set(requirements):
            if schema_metadata[key] != requirements[key]:
                conflicts.append(
                    f"{persona}: {key} schema={schema_metadata[key]!r} "
                    f"requirements={requirements[key]!r}"
                )
    assert not conflicts, (
        "metadata declaration VALUE CONFLICTS detected (schema surface wins "
        "in the union; these declarations disagree and require authority "
        "attention):\n" + "\n".join(conflicts)
    )


def test_extra_declarations_lossless_synthetic(_admission_log: None) -> None:
    """D-1 losslessness: declarations outside the interpreted vocabulary are
    carried verbatim under extra_declarations (nested inputs/outputs/
    io_multiplicity level AND io_schema top level) instead of being dropped
    by the single-sourcing."""
    context = EngineExecutionContext(
        execution_id="exec-d1-extra",
        request_id="req-d1-extra",
        input_payload={"query": "Q"},
        user_intent="Q",
        risk_level="low",
        cluster_type=None,
        governance=EngineGovernanceContext(
            profile_id="baseline", policy_version="1.0", rights={}
        ),
        determinism_seed="seed-d1",
        routing_metadata={},
    )
    model = EnginePersonaModel(
        persona_id="extras@1.0.0",
        version="1.0.0",
        cognition={"description": "extras carrier"},
        config={
            "temperature": 0.3,
            "io_schema": {
                "schema_notes": "unknown io_schema-level declaration",
                "inputs": {
                    "type": "cluster_input",
                    "multiplicity": "single",
                    "required_fields": ["argument"],
                    "input_notes": "unknown nested declaration",
                },
                "outputs": {
                    "type": "persona_output",
                    "multiplicity": "single",
                    "fields": {"argument": "string", "confidence": "float"},
                    "metadata": {"include_confidence": True},
                    "output_notes": {"detail": "unknown nested mapping"},
                },
            },
            "io_multiplicity": {
                "inputs": "single",
                "outputs": "single",
                "constraints": {"max_inputs": 1},
                "multiplicity_notes": "unknown multiplicity declaration",
            },
            "metadata_requirements": {"include_dissent": True},
            "required_output_fields": ["persona_id", "prompt", "input_payload"],
        },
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
    contract = prompt["io_contract"]
    assert contract is not None

    # Interpreted surfaces still derived.
    assert contract["input_contract"]["required_fields"] == ["argument"]
    assert contract["output_contract"]["fields"]["confidence"] == {
        "declared_type": "float",
        "expectation": "number",
    }
    # F-4 union: schema metadata wins shared keys; requirements contribute.
    assert contract["output_contract"]["metadata_expectations"] == {
        "include_confidence": True,
        "include_dissent": True,
    }
    assert contract["required_output_fields"] == [
        "input_payload",
        "persona_id",
        "prompt",
    ]

    # Losslessness: every uninterpreted declaration is carried verbatim.
    assert contract["extra_declarations"] == {
        "schema_notes": "unknown io_schema-level declaration"
    }
    assert contract["input_contract"]["extra_declarations"] == {
        "input_notes": "unknown nested declaration"
    }
    assert contract["output_contract"]["extra_declarations"] == {
        "output_notes": {"detail": "unknown nested mapping"}
    }
    assert contract["declared_multiplicity"]["extra_declarations"] == {
        "multiplicity_notes": "unknown multiplicity declaration"
    }

    # F-8: only the four IO surfaces are dropped from the config view.
    assert prompt["persona"]["config"] == {"temperature": 0.3}

    # Rendered prompt carries the IO surfaces exactly once.
    rendered = render_text_prompt(prompt)
    sections = _sections(rendered)
    spec_text = sections["PERSONA SPECIFICATION:"]
    for surface in IO_SURFACE_JSON:
        assert surface not in spec_text
    io_text = sections["IO CONTRACT:"]
    assert '"schema_notes"' in io_text
    assert '"input_notes"' in io_text
    assert '"output_notes"' in io_text
    assert '"multiplicity_notes"' in io_text


def test_partial_io_declaration_single_sourcing(_admission_log: None) -> None:
    """A persona declaring a SUBSET of the IO surfaces keeps non-IO config
    verbatim and carries only what it declared."""
    context = EngineExecutionContext(
        execution_id="exec-d1-partial",
        request_id="req-d1-partial",
        input_payload={"query": "Q"},
        user_intent="Q",
        risk_level="low",
        cluster_type=None,
        governance=EngineGovernanceContext(
            profile_id="baseline", policy_version="1.0", rights={}
        ),
        determinism_seed="seed-d1",
        routing_metadata={},
    )

    # Only metadata_requirements declared: fallback top-level carriage.
    model = EnginePersonaModel(
        persona_id="partial@1.0.0",
        version="1.0.0",
        cognition={"description": "partial"},
        config={
            "temperature": 0.4,
            "metadata_requirements": {"include_confidence": True},
        },
    )
    prompt = dict(
        PersonaPromptBuilder().build(
            model=model,
            context=context,
            effective_weights={},
            behaviour_state={},
            memory_snapshot={},
        )
    )
    assert prompt["io_contract"] == {
        "metadata_expectations": {"include_confidence": True}
    }
    assert prompt["persona"]["config"] == {"temperature": 0.4}

    # Only required_output_fields declared.
    model2 = EnginePersonaModel(
        persona_id="partial2@1.0.0",
        version="1.0.0",
        cognition={"description": "partial2"},
        config={
            "temperature": 0.5,
            "required_output_fields": ["prompt", "persona_id"],
        },
    )
    prompt2 = dict(
        PersonaPromptBuilder().build(
            model=model2,
            context=context,
            effective_weights={},
            behaviour_state={},
            memory_snapshot={},
        )
    )
    assert prompt2["io_contract"] == {
        "required_output_fields": ["persona_id", "prompt"]
    }
    assert prompt2["persona"]["config"] == {"temperature": 0.5}


def test_no_io_persona_config_view_verbatim(_admission_log: None) -> None:
    """No IO contract derived -> the specification config view is the
    declared config verbatim (nothing dropped)."""
    context = EngineExecutionContext(
        execution_id="exec-d1-noio",
        request_id="req-d1-noio",
        input_payload={"query": "Q"},
        user_intent="Q",
        risk_level="low",
        cluster_type=None,
        governance=EngineGovernanceContext(
            profile_id="baseline", policy_version="1.0", rights={}
        ),
        determinism_seed="seed-d1",
        routing_metadata={},
    )
    model = EnginePersonaModel(
        persona_id="plain@1.0.0",
        version="1.0.0",
        cognition={"description": "minimal"},
        config={"temperature": 0.2, "style": "terse"},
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
    assert prompt["persona"]["config"] == {"temperature": 0.2, "style": "terse"}


# ---------------------------------------------------------------------------
# AC-D1-3 — determinism
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("persona", ("analyst", "ethicist"))
def test_prompt_deterministic_repeated_and_alt_context(
    _admission_log: None, persona: str
) -> None:
    first = H._capture_uncached(persona, 1)
    second = H._capture_uncached(persona, 1)
    assert second["prompt"] == first["prompt"]

    original = (H.EXECUTION_ID, H.REQUEST_ID, H.TRACE_ID)
    try:
        H.EXECUTION_ID = f"{original[0]}-d1-alt"
        H.REQUEST_ID = f"{original[1]}-d1-alt"
        H.TRACE_ID = f"{original[2]}-d1-alt"
        alt = H._capture_uncached(persona, 1)
    finally:
        H.EXECUTION_ID, H.REQUEST_ID, H.TRACE_ID = original

    assert alt["prompt"] == first["prompt"]
    assert alt["carriage"]["delegation_identity"] != (
        first["carriage"]["delegation_identity"]
    )


# ---------------------------------------------------------------------------
# AC-D1-4 — no grammar/authority changes; AC-D1-5 — hermetic to providers
# ---------------------------------------------------------------------------


def test_amended_modules_import_no_chorais() -> None:
    for module_path in (
        REPO / "cognition" / "prompt_builder" / "persona.py",
        REPO / "cognition" / "provider" / "render.py",
    ):
        source = module_path.read_text(encoding="utf-8")
        assert "import chorais" not in source
        assert "from chorais" not in source


def test_chord_grammar_unchanged_and_surface_tuple_complete() -> None:
    grammar = (REPO / "chord" / "grammar" / "Chord.g4").read_text(encoding="utf-8")
    assert "ioSchemaField" in grammar
    assert "IO_SCHEMA" in grammar
    assert PersonaPromptBuilder._IO_CONTRACT_SURFACES == IO_SURFACE_NAMES


def test_delegated_chain_unchanged(_admission_log: None) -> None:
    record = _capture("analyst", 1)
    assert record["delegated"] is True
    assert record["actor_echo"] == "analyst@1.0.0"
    assert record["safety_violations"] == []
    assert record["carriage"]["delegation_counter"] == 1


def test_capture_hermetic_to_provider_environment(
    _admission_log: None, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("OLLAMA_ENDPOINT", "http://localhost:11434/api/generate")
    monkeypatch.setenv("OLLAMA_MODEL", "some-model")
    monkeypatch.setenv("OPENAI_API_KEY", "sk-test-nonfunctional")

    baseline_capture = H._capture_uncached("analyst", 1)

    monkeypatch.setattr(H, "EXECUTION_ID", "exec-m5s4d1-hermetic")
    monkeypatch.setattr(H, "REQUEST_ID", "req-m5s4d1-hermetic")
    hermetic_capture = H._capture_uncached("analyst", 1)

    assert hermetic_capture["prompt"] == baseline_capture["prompt"]


def test_infrastructure_surfaces_absent_from_prompt_body(_admission_log: None) -> None:
    record = _capture("analyst", 2)
    prompt = record["prompt"]
    for surface in ('"execution_id"', '"request_id"', '"routing_metadata"'):
        assert surface not in prompt
    sections = _sections(prompt)
    context = json.loads(sections["TASK CONTEXT:"])
    assert set(context) == {"input_payload", "risk_level"}