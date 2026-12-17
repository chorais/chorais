"""WS6-C M4 — R-28 multiple-output materialisation conformance.

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS6C-CERTIFIED-IMPLEMENTATION-AND-
MILESTONE-EXECUTION-COMMISSION-01 (§11, Milestone M4) under the accepted
design instruments (WS6C-DES-D07/D08; M3 Authority checkpoint disposition §5,
which supersedes the former WS6-B fail-closed pre-dispatch limitation).

Covers the M4 checklist: authored minimum/maximum cardinality enforcement;
multiple typed output documents materialised through the runtime-local Option
R contract (parse order defines document order); strict per-document parsing;
per-document CIET validation through the existing ``IOValidator``; stable
zero-based ordering; ``{member_id, output_index}`` attribution on every
alias-view document; explicit failures for cardinality violation, per-
document parse failure and per-document schema violation; no partial silent
acceptance; publication through the ratified M3 alias-view contract; existing
single-output behaviour unchanged (single-output clusters still classify
``single_output_materialisation``); the legacy ``io_multiplicity``-only
declaration keeps its accepted single-output behaviour (recorded M4
determination: the materialisation mode is authored by
``io_schema.outputs.multiplicity``; ``io_multiplicity.outputs`` must agree
when both are declared).

The DivergentExplorer and OutcomeReviewer fixtures carry the stdlib
``standard_library/clusters/divergent_explorer`` and
``standard_library/clusters/outcome_reviewer`` output contracts (io_schema
and io_multiplicity blocks replicated verbatim onto local fixture personas;
M4 checklist mandatory demos).

Evidence classes (WS6B precedent): canonical-mirror (the accepted
``run_chord`` pipeline with the sole permitted persona-executor injection)
and component (hand-built dispatch rows over the canonical dispatch). A
weaker class never satisfies a stronger requirement.
"""

from __future__ import annotations

import json
import unittest

from tests.unit.test_ws5a_persona_dispatch import _Stub, _persona_context
from tests.unit.test_ws5a_persona_e2e import _spy_for, PersonaExecutor
from tests.unit.test_ws5a_persona_e2e import run_mirror as run_e2e_mirror
from tests.unit.test_ws6a_cluster_dispatch import (
    _cluster_row,
    _error_code,
    _error_metadata,
    _persona_row,
    _registry,
    _run_cluster,
    _stage_executor,
)
from tests.unit.test_ws6c_alias_binding import (
    _ArgsSpyPersonaExecutor,
    _aliased_persona_row,
    _cluster_provenance,
    _args_spy_for,
)
from chorais.providers.adapter import (
    ProviderAdapter,
    ProviderRequest,
    ProviderResponse,
)
from chorais.providers.models import ProviderBackendCapabilities
from chorais.providers.registry import ProviderRegistry
from chorais.runtime.runtime_classes import RuntimeState
from chord.ir.effective_builder import AUTHORED_PERSONA_ARGUMENT_KEY

_MOCK_REGISTRY_NAME = "mock-llm"


class _PerPersonaAdapter(ProviderAdapter):
    """Deterministic test adapter selecting the response output by persona
    name (mixed-member clusters need distinct payloads per member; the
    component route shares one provider across the whole stage)."""

    def __init__(self, outputs_by_persona: dict[str, str]) -> None:
        self.outputs_by_persona = outputs_by_persona

    def capabilities(self) -> ProviderBackendCapabilities:
        return ProviderBackendCapabilities(metadata={"provider": "per-persona"})

    def invoke(
        self, request: ProviderRequest, context: object | None = None
    ) -> ProviderResponse:
        persona = (request.metadata or {}).get("persona") or {}
        name = str(persona.get("name") or "")
        if name not in self.outputs_by_persona:
            raise AssertionError(f"no scripted output for persona {name!r}")
        return ProviderResponse(
            provider_name=request.provider_name,
            model_name=request.model_name,
            output_text=self.outputs_by_persona[name],
            metadata={"provider": "per-persona"},
        )


def _mirror_error_code(result) -> str:
    """First canonical-error code from a mirror-route ``RuntimeResult``.

    The mirror route surfaces errors through ``canonical_errors``; the
    component route (``_error_code`` from the WS6A helpers) reads
    ``StageResult.errors``. The two accessors are deliberately distinct.
    """
    errors = result.canonical_errors or []
    first = errors[0]
    assert isinstance(first, dict), type(first)
    return str(first.get("code"))

# ---------------------------------------------------------------------------
# Fixture sources — stdlib DivergentExplorer / OutcomeReviewer output contracts
# ---------------------------------------------------------------------------

_PREAMBLE = """\
persona > cognition DivergentExplorer@1.0.0 {
  description: "Local fixture persona carrying the stdlib DivergentExplorer output contract."
  reasoning_modality: "analytical"
}

persona > config DivergentExplorer@1.0.0 {
  io_multiplicity {
    inputs: "single"
    outputs: "multiple"
    constraints {
      min_outputs: 2
      max_outputs: 3
    }
  }

  io_schema {
    outputs {
      type: "persona_output_list"
      multiplicity: "multiple"

      fields {
        argument: "string"
        branch_origin: "string"
        source_persona: "string"
        source_index: "integer"
        branch_id: "string"
      }
    }
  }
}

persona > cognition OutcomeReviewer@1.0.0 {
  description: "Local fixture persona carrying the stdlib OutcomeReviewer output contract."
  reasoning_modality: "evaluative"
}

persona > config OutcomeReviewer@1.0.0 {
  io_multiplicity {
    inputs: "single"
    outputs: "multiple"
    constraints {
      min_outputs: 1
      max_outputs: 12
    }
  }

  io_schema {
    outputs {
      type: "filtered_output"
      multiplicity: "multiple"

      fields {
        argument: "string"
        source_persona: "string"
        quality_score: "float"
        relevance_score: "float"
      }
    }
  }
}

persona > cognition Echo@1.0.0 {
  description: "Downstream consumption persona."
  reasoning_modality: "synthesising"
}

cluster > cognition DeliberationCluster@1.0.0 {
  description: "Two-member multiple-output deliberation cluster."
  reasoning_modality: "adjudicative"
}

cluster > config DeliberationCluster@1.0.0 {
}

scena > R28Probe@1.0 {
  providers {
    mock-llm: {
      provider_id: "mock-llm"
      model: "mock-model"
    }
  }
@@SCENA_BODY@@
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
"""


def _source(body: str) -> str:
    return _PREAMBLE.replace("@@SCENA_BODY@@", body)


_CLUSTER_EXPLORE_BODY = """\
  stage Deliberate : cluster {
    cluster DeliberationCluster
    persona DivergentExplorer(topic: "Explore.") as Explore
    goto Consume
  }
  stage Consume : persona {
    Echo(question: "${stages.Deliberate.members.Explore.outputs.1.argument}")
    goto End
  }
  stage End {}
  outputs {
    second_argument: "${stages.Deliberate.members.Explore.outputs.1.argument}"
  }
"""

_CLUSTER_REVIEW_BODY = """\
  stage Deliberate : cluster {
    cluster DeliberationCluster
    persona OutcomeReviewer(topic: "Review.") as Reviewer
    goto End
  }
  stage End {}
  outputs {
    first_quality: "${stages.Deliberate.members.Reviewer.outputs.0.quality_score}"
  }
"""

_CLUSTER_BELOW_MIN_BODY = """\
  stage Deliberate : cluster {
    cluster DeliberationCluster
    persona DivergentExplorer(topic: "Explore.") as Explore
    goto End
  }
  stage End {}
"""

# DivergentExplorer documents — array form (the stdlib max branch is 3).
_EXPLORE_DOCS = [
    {
        "argument": "widen search",
        "branch_origin": "root",
        "source_persona": "DivergentExplorer",
        "source_index": 0,
        "branch_id": "b-0",
    },
    {
        "argument": "invert assumption",
        "branch_origin": "root",
        "source_persona": "DivergentExplorer",
        "source_index": 1,
        "branch_id": "b-1",
    },
]

# OutcomeReviewer documents — concatenated form with typed float fields.
_REVIEW_DOCS = [
    {
        "argument": "keep branch 0",
        "source_persona": "DivergentExplorer",
        "quality_score": 0.75,
        "relevance_score": 0.9,
    },
    {
        "argument": "drop branch 1",
        "source_persona": "DivergentExplorer",
        "quality_score": 0.25,
        "relevance_score": 0.4,
    },
]


def _docs_text(docs: list[dict]) -> str:
    return "\n".join(json.dumps(doc) for doc in docs)


def _mirror_outputs(spy_outputs: dict[str, str]) -> _ArgsSpyPersonaExecutor:
    return _args_spy_for(spy_outputs)


# ---------------------------------------------------------------------------
# Mirror route — stdlib contract demos and alias-indexed binding
# ---------------------------------------------------------------------------


class TestR28DivergentExplorerMirror(unittest.TestCase):
    """Mandatory demo 1: the stdlib DivergentExplorer output contract
    materialises an array-form multiple-output document set with authored
    cardinality [2, 3], alias attribution and alias-indexed downstream
    binding through the existing WS-3 resolver."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.spy = _mirror_outputs(
            {_MOCK_REGISTRY_NAME: json.dumps(_EXPLORE_DOCS)}
        )
        cls.result = run_e2e_mirror(
            _source(_CLUSTER_EXPLORE_BODY),
            filename="ws6c_r28_divergent_explorer.chord",
            spy=cls.spy,
        )
        cls.envelope = cls.result.accumulated_outputs["stage_Deliberate"]

    def test_mirror_terminates_with_two_materialised_outputs(self) -> None:
        self.assertEqual(self.result.status, "terminated")
        self.assertEqual(self.result.canonical_errors, [])
        base = self.envelope["members"]["DivergentExplorer"]
        self.assertEqual(base["status"], "succeeded")
        self.assertEqual(base["output_count"], 2)
        structured = base["outputs"]["structured"]
        self.assertEqual(structured["output_count"], 2)
        self.assertEqual(structured["content"], _EXPLORE_DOCS)
        self.assertEqual(
            structured["multiplicity"],
            {
                "mode": "multiple",
                "min_outputs": 2,
                "max_outputs": 3,
                "materialised": 2,
            },
        )

    def test_alias_view_documents_carry_indexed_identity(self) -> None:
        view = self.envelope["members"]["Explore"]
        self.assertEqual(view["authored_alias"], "Explore")
        member_id = view["member_id"]
        self.assertTrue(str(member_id).startswith("member:"))
        outputs = view["outputs"]
        self.assertEqual(len(outputs), 2)
        for index, doc in enumerate(outputs):
            self.assertEqual(
                doc["output_identity"],
                {"member_id": member_id, "output_index": index},
            )
            self.assertIn("argument", doc)

    def test_alias_indexed_downstream_binding(self) -> None:
        # ``outputs.1`` binds the SECOND materialised document through the
        # existing zero-based WS-3 sequence indexing — never document 0.
        scena_outputs = self.result.accumulated_outputs["stage_ScenaOutputs"]
        self.assertEqual(scena_outputs["second_argument"], "invert assumption")
        consume_args = self.spy.captured[1][1]
        self.assertEqual(
            consume_args.get("question"),
            "invert assumption",
        )

    def test_cluster_classification_and_attribution(self) -> None:
        multiplicity = self.envelope["multiplicity"]
        self.assertEqual(
            multiplicity["classification"],
            "cardinality_validated_materialisation",
        )
        self.assertEqual(multiplicity["unsupported_member_declarations"], [])
        member_id = self.envelope["members"]["Explore"]["member_id"]
        self.assertEqual(
            multiplicity["multiple_output_members"],
            [
                {
                    "output_key": "DivergentExplorer",
                    "authored_alias": "Explore",
                    "member_id": member_id,
                    "output_count": 2,
                }
            ],
        )
        provenance = _cluster_provenance(self.result)
        self.assertEqual(
            provenance["multiplicity"],
            "cardinality_validated_materialisation",
        )


class TestR28OutcomeReviewerMirror(unittest.TestCase):
    """Mandatory demo 2: the stdlib OutcomeReviewer output contract
    materialises a concatenated-form multiple-output document set with typed
    float preservation and alias-indexed typed field binding."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.spy = _mirror_outputs(
            {_MOCK_REGISTRY_NAME: _docs_text(_REVIEW_DOCS)}
        )
        cls.result = run_e2e_mirror(
            _source(_CLUSTER_REVIEW_BODY),
            filename="ws6c_r28_outcome_reviewer.chord",
            spy=cls.spy,
        )
        cls.envelope = cls.result.accumulated_outputs["stage_Deliberate"]

    def test_mirror_terminates_with_concatenated_documents(self) -> None:
        self.assertEqual(self.result.status, "terminated")
        self.assertEqual(self.result.canonical_errors, [])
        structured = self.envelope["members"]["OutcomeReviewer"]["outputs"][
            "structured"
        ]
        self.assertEqual(structured["output_count"], 2)
        self.assertEqual(structured["content"], _REVIEW_DOCS)
        self.assertEqual(
            structured["multiplicity"],
            {
                "mode": "multiple",
                "min_outputs": 1,
                "max_outputs": 12,
                "materialised": 2,
            },
        )

    def test_typed_float_values_preserved(self) -> None:
        structured = self.envelope["members"]["OutcomeReviewer"]["outputs"][
            "structured"
        ]
        self.assertIsInstance(structured["content"][0]["quality_score"], float)
        self.assertIsInstance(structured["content"][1]["relevance_score"], float)

    def test_alias_indexed_typed_field_binding(self) -> None:
        scena_outputs = self.result.accumulated_outputs["stage_ScenaOutputs"]
        self.assertEqual(scena_outputs["first_quality"], 0.75)


# ---------------------------------------------------------------------------
# Mirror route — negative paths (fail closed, no partial acceptance)
# ---------------------------------------------------------------------------


class TestR28CardinalityNegativeMirror(unittest.TestCase):
    """Below-minimum materialisation fails the whole cluster closed: the
    canonical arbitration fails explicitly with the failed member
    attributed, and no partial output set is ever accepted. Member-level
    error detail is evidenced at the component route (WS6B precedent: a
    failed member inside an arbitration-empty cluster surfaces as
    ``cluster_arbitration_empty`` at the canonical boundary)."""

    @classmethod
    def setUpClass(cls) -> None:
        # One document against an authored minimum of 2.
        cls.spy = _mirror_outputs(
            {_MOCK_REGISTRY_NAME: json.dumps(_EXPLORE_DOCS[0])}
        )
        cls.result = run_e2e_mirror(
            _source(_CLUSTER_BELOW_MIN_BODY),
            filename="ws6c_r28_below_min.chord",
            spy=cls.spy,
        )

    def test_cluster_fails_closed_with_failed_member(self) -> None:
        self.assertEqual(self.result.status, "error")
        self.assertEqual(
            _mirror_error_code(self.result),
            "runtime.stage.cluster_arbitration_empty",
        )
        error = dict(self.result.canonical_errors[0])
        self.assertEqual(
            error["metadata"]["member_statuses"],
            {"DivergentExplorer": "failed"},
        )

    def test_member_cardinality_code_attributed(self) -> None:
        # The member-level cardinality classification is recorded at its own
        # attribution site as an ``error_raised`` trace event (B-G08/B-G13
        # precedent: refusal/failure attribution stays member-local).
        events = [
            event
            for event in self.result.trace
            if event.get("event_kind") == "error_raised"
            and (event.get("metadata") or {}).get("code")
            == "runtime.stage.persona_output_cardinality_failed"
        ]
        self.assertEqual(len(events), 1)
        metadata = events[0]["metadata"]
        self.assertEqual(
            metadata["participant_key"], "persona:DivergentExplorer#0"
        )

    def test_no_partial_acceptance(self) -> None:
        # The single valid document is never partially accepted: arbitration
        # considered no members and selected nothing.
        provenance = _cluster_provenance(self.result)
        self.assertEqual(provenance["status"], "arbitration_empty")
        self.assertEqual(
            provenance["arbitration"]["failed_members"],
            ["DivergentExplorer"],
        )
        self.assertEqual(provenance["arbitration"]["members_considered"], [])
        self.assertIsNone(provenance["arbitration"]["selected_participant"])


class TestR28PerDocumentNegativeMirror(unittest.TestCase):
    """Per-document strictness fails the whole cluster closed at the
    canonical boundary; the offending output index is evidenced at the
    component route (TestR28MaterialisationNegativeComponent)."""

    def test_trailing_prose_after_documents_fails_cluster_closed(self) -> None:
        payload = _docs_text(_EXPLORE_DOCS) + "\nSome trailing prose."
        result = run_e2e_mirror(
            _source(_CLUSTER_BELOW_MIN_BODY),
            filename="ws6c_r28_trailing.chord",
            spy=_mirror_outputs({_MOCK_REGISTRY_NAME: payload}),
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _mirror_error_code(result),
            "runtime.stage.cluster_arbitration_empty",
        )
        error = dict(result.canonical_errors[0])
        self.assertEqual(
            error["metadata"]["member_statuses"],
            {"DivergentExplorer": "failed"},
        )
        events = [
            event
            for event in result.trace
            if event.get("event_kind") == "error_raised"
            and (event.get("metadata") or {}).get("code")
            == "runtime.stage.persona_output_parse_failed"
        ]
        self.assertEqual(len(events), 1)
        provenance = _cluster_provenance(result)
        self.assertEqual(provenance["arbitration"]["members_considered"], [])


class TestR28MaterialisationNegativeComponent(unittest.TestCase):
    """Component-route evidence for the full member-level failure metadata:
    cardinality violation reasons and bounds, per-document parse failure
    indices and per-document CIET failure indices (persona path: the
    materialisation failure fails the stage with its full metadata)."""

    def test_below_minimum_fails_with_bounds(self) -> None:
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
        self.assertEqual(metadata["persona"], "Explorer@1.0.0")

    def test_above_maximum_fails_with_actual_count(self) -> None:
        third = dict(_EXPLORE_DOCS[0])
        third["branch_id"] = "b-2"
        fourth = dict(_EXPLORE_DOCS[0])
        fourth["branch_id"] = "b-3"
        result = _run_persona_stage(
            _MULTIPLE_CONFIG, _docs_text(_EXPLORE_DOCS + [third, fourth])
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _error_code(result),
            "runtime.stage.persona_output_cardinality_failed",
        )
        metadata = _error_metadata(result)
        self.assertEqual(metadata["actual_count"], 4)
        self.assertEqual(metadata["max_outputs"], 3)

    def test_trailing_prose_fails_with_document_index(self) -> None:
        payload = _docs_text(_EXPLORE_DOCS) + "\nSome trailing prose."
        result = _run_persona_stage(_MULTIPLE_CONFIG, payload)
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _error_code(result), "runtime.stage.persona_output_parse_failed"
        )
        metadata = _error_metadata(result)
        self.assertEqual(metadata["reason"], "invalid_document_json")
        self.assertEqual(metadata["output_index"], 2)

    def test_per_document_schema_violation_fails_with_index(self) -> None:
        # Second document declares branch_id as a JSON number where the
        # authored schema requires a string: document 1 fails CIET.
        bad_second = dict(_EXPLORE_DOCS[1])
        bad_second["branch_id"] = 7
        result = _run_persona_stage(
            _MULTIPLE_CONFIG, _docs_text([_EXPLORE_DOCS[0], bad_second])
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _error_code(result), "runtime.stage.persona_output_schema_failed"
        )
        metadata = _error_metadata(result)
        self.assertEqual(metadata["output_index"], 1)
        self.assertEqual(metadata["output_count"], 2)

    def test_non_object_array_element_fails_with_index(self) -> None:
        result = _run_persona_stage(
            _MULTIPLE_CONFIG, json.dumps([_EXPLORE_DOCS[0], "not-an-object"])
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _error_code(result), "runtime.stage.persona_output_parse_failed"
        )
        metadata = _error_metadata(result)
        self.assertEqual(metadata["reason"], "document_not_object")
        self.assertEqual(metadata["output_index"], 1)

    def test_trailing_content_after_array_fails_with_reason(self) -> None:
        result = _run_persona_stage(
            _MULTIPLE_CONFIG, json.dumps(_EXPLORE_DOCS) + "\ntrailing"
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _error_code(result), "runtime.stage.persona_output_parse_failed"
        )
        metadata = _error_metadata(result)
        self.assertEqual(
            metadata["reason"], "trailing_content_after_document_array"
        )


# ---------------------------------------------------------------------------
# Component route — materialisation contract details
# ---------------------------------------------------------------------------


_MULTIPLE_CONFIG = {
    "io_multiplicity": {
        "inputs": "single",
        "outputs": "multiple",
        "constraints": {"min_outputs": 2, "max_outputs": 3},
    },
    "io_schema": {
        "outputs": {
            "type": "persona_output_list",
            "multiplicity": "multiple",
            "fields": {"argument": "string", "branch_id": "string"},
        }
    },
}


def _run_persona_stage(config: dict, output: str):
    from tests.unit.test_ws5a_persona_e2e import PersonaExecutor
    from chorais.providers.registry import ProviderRegistry
    from chorais.providers.mock_provider import MockProviderAdapter

    registry = ProviderRegistry()
    registry.register(
        _MOCK_REGISTRY_NAME,
        MockProviderAdapter(default_output=output),
        identity_version="1.0",
    )
    dex = _stage_executor(PersonaExecutor(registry))
    context = _persona_context({"default": _MOCK_REGISTRY_NAME})
    state = RuntimeState(current_stage_id="stage_persona")
    row = _aliased_persona_row("Explorer", alias="Explore", config=dict(config))
    from tests.unit.test_ws6c_alias_binding import _hand_persona_plan

    return dex.execute(
        context, _hand_persona_plan([row]), state, "stage_persona"
    )


class TestR28MaterialisationComponent(unittest.TestCase):
    """Component evidence over the canonical persona-path dispatch: document-
    set parse forms, cardinality defaults, declaration validation and the
    legacy io_multiplicity-only determination."""

    def test_array_form_materialises(self) -> None:
        result = _run_persona_stage(
            _MULTIPLE_CONFIG, json.dumps(_EXPLORE_DOCS)
        )
        self.assertEqual(result.status, "success")
        structured = result.outputs["structured"]
        self.assertEqual(structured["content"], _EXPLORE_DOCS)
        self.assertEqual(structured["output_count"], 2)
        self.assertEqual(structured["trailing_prose"], False)

    def test_concatenated_form_materialises(self) -> None:
        result = _run_persona_stage(
            _MULTIPLE_CONFIG, _docs_text(_EXPLORE_DOCS)
        )
        self.assertEqual(result.status, "success")
        structured = result.outputs["structured"]
        self.assertEqual(structured["content"], _EXPLORE_DOCS)

    def test_default_cardinality_admits_single_document(self) -> None:
        # Recorded M4 determination: multiple mode without authored
        # constraints defaults to min_outputs = 1 with no maximum.
        config = {
            "io_schema": {
                "outputs": {
                    "type": "persona_output",
                    "multiplicity": "multiple",
                    "fields": {"finding": "string"},
                }
            }
        }
        result = _run_persona_stage(config, json.dumps({"finding": "x"}))
        self.assertEqual(result.status, "success")
        structured = result.outputs["structured"]
        self.assertEqual(
            structured["multiplicity"],
            {"mode": "multiple", "min_outputs": 1, "max_outputs": None,
             "materialised": 1},
        )

    def test_legacy_io_multiplicity_only_stays_single(self) -> None:
        # Recorded M4 determination: the materialisation mode is authored by
        # io_schema.outputs.multiplicity; a persona declaring only the CIET
        # io_multiplicity vocabulary keeps its accepted single-output
        # behaviour (existing authoring never regresses).
        config = {
            "io_multiplicity": {"inputs": "single", "outputs": "single"},
            "io_schema": {
                "outputs": {
                    "type": "persona_output",
                    "fields": {"finding": "string"},
                }
            },
        }
        result = _run_persona_stage(config, json.dumps({"finding": "x"}))
        self.assertEqual(result.status, "success")
        structured = result.outputs["structured"]
        self.assertIsInstance(structured["content"], dict)
        self.assertNotIn("multiplicity", structured)

    def test_disagreement_fails_pre_dispatch(self) -> None:
        config = {
            "io_multiplicity": {"outputs": "single"},
            "io_schema": {
                "outputs": {
                    "type": "persona_output",
                    "multiplicity": "multiple",
                    "fields": {"finding": "string"},
                }
            },
        }
        result = _run_persona_stage(config, json.dumps({"finding": "x"}))
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _error_code(result),
            "runtime.stage.authored_io_schema_invalid",
        )

    def test_invalid_mode_token_fails_pre_dispatch(self) -> None:
        config = {
            "io_schema": {
                "outputs": {
                    "type": "persona_output",
                    "multiplicity": "many",
                    "fields": {"finding": "string"},
                }
            }
        }
        result = _run_persona_stage(config, json.dumps({"finding": "x"}))
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _error_code(result),
            "runtime.stage.authored_io_schema_invalid",
        )

    def test_min_exceeds_max_fails_pre_dispatch(self) -> None:
        config = {
            "io_multiplicity": {
                "outputs": "multiple",
                "constraints": {"min_outputs": 3, "max_outputs": 2},
            },
            "io_schema": {
                "outputs": {
                    "type": "persona_output",
                    "multiplicity": "multiple",
                    "fields": {"finding": "string"},
                }
            },
        }
        result = _run_persona_stage(config, json.dumps({"finding": "x"}))
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _error_code(result),
            "runtime.stage.authored_io_schema_invalid",
        )

    def test_non_integer_constraint_fails_pre_dispatch(self) -> None:
        config = {
            "io_multiplicity": {
                "outputs": "multiple",
                "constraints": {"min_outputs": "two"},
            },
            "io_schema": {
                "outputs": {
                    "type": "persona_output",
                    "multiplicity": "multiple",
                    "fields": {"finding": "string"},
                }
            },
        }
        result = _run_persona_stage(config, json.dumps({"finding": "x"}))
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _error_code(result),
            "runtime.stage.authored_io_schema_invalid",
        )

    def test_boolean_constraint_rejected(self) -> None:
        config = {
            "io_multiplicity": {
                "outputs": "multiple",
                "constraints": {"max_outputs": True},
            },
            "io_schema": {
                "outputs": {
                    "type": "persona_output",
                    "multiplicity": "multiple",
                    "fields": {"finding": "string"},
                }
            },
        }
        result = _run_persona_stage(config, json.dumps({"finding": "x"}))
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _error_code(result),
            "runtime.stage.authored_io_schema_invalid",
        )


class TestR28ClusterEnvelopeComponent(unittest.TestCase):
    """Component evidence: cluster-level multiplicity classification and the
    untouched single-output classification."""

    def test_mixed_cluster_classifies_cardinality_validated(self) -> None:
        single_config = {
            "io_schema": {
                "outputs": {
                    "type": "persona_output",
                    "multiplicity": "single",
                    "fields": {"finding": "string"},
                }
            }
        }
        rows = [
            _cluster_row(),
            _aliased_persona_row(
                "Explorer",
                alias="Explore",
                member_id="member:multiple-1",
                config=dict(_MULTIPLE_CONFIG),
            ),
            _aliased_persona_row(
                "Checker",
                alias="Check",
                member_id="member:single-1",
                config=dict(single_config),
            ),
        ]
        explorer_payload = _docs_text(
            [
                {"argument": "a", "branch_id": "b-0"},
                {"argument": "b", "branch_id": "b-1"},
            ]
        )
        checker_payload = json.dumps({"finding": "ok"})
        registry = ProviderRegistry()
        registry.register(
            _MOCK_REGISTRY_NAME,
            _PerPersonaAdapter(
                {"Explorer": explorer_payload, "Checker": checker_payload}
            ),
            identity_version="1.0",
        )
        result = _run_cluster(rows, PersonaExecutor(registry))
        self.assertEqual(result.status, "success")
        envelope = result.outputs
        multiplicity = envelope["multiplicity"]
        self.assertEqual(
            multiplicity["classification"],
            "cardinality_validated_materialisation",
        )
        self.assertEqual(
            multiplicity["multiple_output_members"],
            [
                {
                    "output_key": "Explorer",
                    "authored_alias": "Explore",
                    "member_id": "member:multiple-1",
                    "output_count": 2,
                }
            ],
        )
        # Alias-view documents carry per-index identity.
        explore_view = envelope["members"]["Explore"]
        self.assertEqual(
            [doc["output_identity"]["output_index"] for doc in explore_view["outputs"]],
            [0, 1],
        )
        check_view = envelope["members"]["Check"]
        self.assertEqual(len(check_view["outputs"]), 1)
        self.assertEqual(
            check_view["outputs"][0]["output_identity"]["output_index"], 0
        )

    def test_all_single_cluster_keeps_classification(self) -> None:
        single_config = {
            "io_schema": {
                "outputs": {
                    "type": "persona_output",
                    "multiplicity": "single",
                    "fields": {"finding": "string"},
                }
            }
        }
        rows = [
            _cluster_row(),
            _persona_row(
                "Checker",
                **{
                    AUTHORED_PERSONA_ARGUMENT_KEY: {
                        "name": "Checker",
                        "version": "1.0.0",
                        "cognition": {},
                        "config": dict(single_config),
                    }
                },
            ),
        ]
        result = _run_cluster(
            rows, PersonaExecutor(_registry(json.dumps({"finding": "x"})))
        )
        self.assertEqual(result.status, "success")
        multiplicity = result.outputs["multiplicity"]
        self.assertEqual(
            multiplicity["classification"],
            "single_output_materialisation",
        )
        self.assertEqual(multiplicity["multiple_output_members"], [])


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
