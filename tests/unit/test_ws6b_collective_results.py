"""WS6-B collective-result conformance battery.

Commission AUTHORITY-CHORAIS-MVP-ER-01-WS6B-COLLECTIVE-RESULTS-AND-DECISION-
SEMANTICS-01 and certified-surface disposition AUTHORITY-CHORAIS-MVP-ER-01-
WS6B-CERTIFIED-SURFACE-PAUSE-AND-IMPLEMENTATION-DIRECTION-01.

The battery establishes the WS6-B acceptance population over the accepted
WS6-A canonical authored-cluster pathway with the bounded S1 additive
enrichment (``chorais/runtime/stage_executor.py`` — the sole behavioural
certified surface):

* B-G01..B-G06/B-G10 — typed collective-result envelope: WS6-A keys preserved
  verbatim, additive enrichment keys (``selected``/``dissent``/``multiplicity``),
  typed selected-value preservation (the downstream stage receives the actual
  CIET-validated value, never a stringified approximation), complete member
  contribution carriage, deterministic first_non_empty attribution (never
  consensus — O-R10/pause #5), non-selected preservation, explicit all-empty
  failure.
* B-G07/B-G08/B-CS04 — honest dissent representation: dissent is NEVER
  fabricated; non-selection, provider failure and governance refusal are each
  classified as NOT dissent; the absence of dissent evidence is never
  represented as unanimous agreement.
* B-G11/B-G12/B-CS03 — generic WS-3 downstream consumption through the
  accepted five-root binding vocabulary (no cluster namespace, no second
  resolver), CLI JSON type integrity, typed selected fields surviving
  downstream consumption.
* B-G13 — R-28 output multiplicity (WS6-C M4 UPDATE, M3 disposition §5): the
  former fail-closed pre-dispatch limitation is superseded by cardinality-
  validated admission; a successful envelope classifies as
  ``single_output_materialisation`` when every succeeded member materialised
  one document, and as ``cardinality_validated_materialisation`` when any
  member materialised an authored multiple-output document set.
  ``MultiplicityViolation`` machinery is never represented as enforcing
  authored cluster multiplicity (runtime-local cardinality validation only).
* B-G14 — governance and ceilings unchanged: refusal attribution, pre-dispatch
  ceiling enforcement, no prohibited member execution.
* B-G15/COL-B11 — member-level EMR accepted-output journalling unchanged; no
  collective-output record; no journal shape change.
* COL-B03/B12 and §13 negative paths — missing member, invalid member
  identity, failed member, governance refusal, all-empty arbitration, invalid
  collective field reference, unsupported output multiplicity, ceiling
  exceedance, invalid schema. Every failure remains attributable; no negative
  path silently produces a successful collective result.

Unsupported decision procedure (§13): NOT testable — the runtime hardcodes
``first_non_empty`` with no authorable decision-procedure key (recorded as a
limitation in WS6B-I-D11; no synthetic contract introduced).

Evidence classes per test (commission §8 / WS6B-AP-D7): each test class
records its class in its docstring — canonical-CLI (literal pinned bootstrap),
canonical-mirror (the accepted ``run_chord`` pipeline with the sole permitted
injection), component (hand-built dispatch rows), mock (deterministic mock
provider). A weaker class never satisfies a stronger requirement; LIVE-B01..08
are exercised separately by the WS6-B live runner.
"""

from __future__ import annotations

import json
import unittest
from dataclasses import replace
from pathlib import Path

from chord.ir.effective_builder import (
    AUTHORED_PERSONA_ARGUMENT_KEY,
    AUTHORED_CLUSTER_ARGUMENT_KEY,
)
from tests.unit.test_ws5a_persona_dispatch import _Stub, _persona_context
from tests.unit.test_ws5a_persona_e2e import _spy_for
from tests.unit.test_ws5a_persona_e2e import run_mirror as run_e2e_mirror
from tests.unit.test_ws5b_p4_e2e import (
    _narrow_allowlist,
    _ws5b_p4_registry,
)
from tests.unit.test_ws5b_p4_e2e import run_mirror as run_p4_mirror
from tests.unit.test_ws6a_cluster_dispatch import (
    _DispatchCountingExecutor,
    _error_code,
    _error_metadata,
    _persona_row,
    _cluster_row,
    _read_fixture,
    _registry,
    _run_cli_json,
    _run_cluster,
    _stage_end_metadata,
    _stage_executor,
    _hand_cluster_plan,
)
from chorais.providers.mock_provider import MockProviderAdapter
from chorais.providers.registry import ProviderRegistry
from chorais.runtime.accepted_output_journal import journals_for_execution_id
from chorais.runtime.admissibility import (
    OperatorRuntimeOverrides,
    ProviderCapabilityEnvelope,
    RuntimeAuditMetadata,
    RuntimeCeilings,
    RuntimeGovernanceEnvelope,
    ScenaRuntimeOverrides,
    WorkspaceRuntimeDefaults,
)
from chorais.runtime.governance_provider_pipe_contract import (
    RUNTIME_GOVERNANCE_SCHEMA_VERSION,
)
from chorais.runtime.persona_executor import PersonaExecutor
from chorais.runtime.runtime_classes import RuntimeState

FIXTURE_DIR = Path("tests/fixtures/cluster")
FIXTURE_THREE_MEMBER = "ws6b_cluster_three_member.chord"
FIXTURE_DOWNSTREAM = "ws6b_cluster_downstream.chord"
FIXTURE_TYPED_DOWNSTREAM = "ws6b_cluster_typed_downstream.chord"
FIXTURE_TYPED = "ws6b_cluster_typed.chord"
FIXTURE_DISSENT = "ws6b_cluster_dissent_field.chord"
FIXTURE_ALL_EMPTY = "ws6b_cluster_all_empty.chord"
FIXTURE_MULTIPLICITY = "ws6b_cluster_multiplicity_unsupported.chord"
FIXTURE_REFUSAL = "ws6a_cluster_refusal.chord"

WS6A_ENVELOPE_KEYS = (
    "arbitration", "cluster", "members", "output", "selected_persona",
)
WS6B_ENVELOPE_KEYS = ("selected", "dissent", "multiplicity")

_TYPED_DOC = json.dumps(
    {
        "summary": "typed deliberation",
        "confidence": 0.9,
        "retries": 2,
        "ok": True,
        "tags": ["a", "b"],
        "meta": {"k": "v"},
    }
)


def _persona_carriage(target: str, config: dict | None = None) -> dict:
    return {
        "kind": "persona",
        "target": target,
        "arguments": {
            AUTHORED_PERSONA_ARGUMENT_KEY: {
                "name": target,
                "version": "1.0.0",
                "cognition": {},
                "config": dict(config or {}),
            }
        },
    }


def _cluster_provenance(result) -> dict:
    """First stage_end ``cluster_provenance`` metadata from a mirror trace."""
    for event in result.trace:
        metadata = event.get("metadata") or {}
        if event.get("event_kind") == "stage_end" and "cluster_provenance" in metadata:
            return metadata["cluster_provenance"]
    raise AssertionError("no cluster_provenance in mirror trace")


def _error_codes(result) -> list[str]:
    return [
        str(error.get("code"))
        for error in (result.canonical_errors or [])
    ]


# ---------------------------------------------------------------------------
# COL-B02/B10 — canonical CLI, three-member arbitration + envelope (B-G02..06)
# ---------------------------------------------------------------------------


class TestWS6BCanonicalCLIThreeMember(unittest.TestCase):
    """Canonical-CLI evidence: authored three-member cluster through the
    pinned bootstrap (COL-B02, COL-B10; B-G01..B-G06, B-CS02)."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.payload = _run_cli_json(FIXTURE_DIR / FIXTURE_THREE_MEMBER)

    def _envelope(self) -> dict:
        acc = self.payload["accumulated_outputs"]
        return acc["stage_Deliberate"]

    def test_col_b02_envelope_additive_over_ws6a(self) -> None:
        # B-G01: the accepted WS6-A key set is preserved verbatim; the WS6-B
        # enrichment is strictly additive.
        self.assertEqual(self.payload["status"], "terminated")
        self.assertEqual(self.payload.get("canonical_errors"), [])
        envelope = self._envelope()
        for key in WS6A_ENVELOPE_KEYS:
            self.assertIn(key, envelope)
        for key in WS6B_ENVELOPE_KEYS:
            self.assertIn(key, envelope)
        self.assertEqual(envelope["output"], "mock-output")

    def test_col_b10_deterministic_arbitration_unchanged(self) -> None:
        # COL-B10 / B-CS02 / B-G05: first_non_empty semantics are UNCHANGED —
        # members_considered is sorted participant-key order, so Alpha
        # (authored second) is selected over the first-authored Zeta; the
        # classification stays deterministic_minimal_arbitration (never
        # consensus/voting/synthesis — B-G16).
        arbitration = self._envelope()["arbitration"]
        self.assertEqual(arbitration["strategy"], "first_non_empty")
        self.assertEqual(
            arbitration["classification"], "deterministic_minimal_arbitration"
        )
        self.assertEqual(
            arbitration["members_considered"],
            ["persona:Alpha#1", "persona:Mid#2", "persona:Zeta#0"],
        )
        self.assertEqual(arbitration["failed_members"], [])
        self.assertEqual(arbitration["refused_members"], [])
        self.assertEqual(arbitration["selected_participant"], "persona:Alpha#1")
        self.assertEqual(arbitration["selected_output_key"], "Alpha")

    def test_bg02_cluster_identity_preserved(self) -> None:
        # B-G02: authored cluster identity survives into the envelope.
        envelope = self._envelope()
        self.assertEqual(envelope["cluster"], {"name": "TrioCluster", "version": "1.0.0"})
        self.assertEqual(
            envelope["selected_persona"], {"name": "Alpha", "version": "1.0.0"}
        )

    def test_bg03_member_contributions_attributable(self) -> None:
        # B-G03: every member stays attributable with its authored persona
        # identity and its own output payload.
        members = self._envelope()["members"]
        self.assertEqual(sorted(members), ["Alpha", "Mid", "Zeta"])
        for name, participant_key in (
            ("Alpha", "persona:Alpha#1"),
            ("Mid", "persona:Mid#2"),
            ("Zeta", "persona:Zeta#0"),
        ):
            entry = members[name]
            self.assertEqual(entry["participant_key"], participant_key)
            self.assertEqual(entry["status"], "succeeded")
            self.assertEqual(
                entry["outputs"]["persona"], {"name": name, "version": "1.0.0"}
            )
            self.assertEqual(entry["outputs"]["output"], "mock-output")

    def test_bg06_non_selected_contributions_preserved(self) -> None:
        # B-G06: non-selected contributions are fully preserved (not discarded)
        # and recorded as explicitly non-selected.
        envelope = self._envelope()
        selected = envelope["selected"]
        self.assertEqual(selected["participant_key"], "persona:Alpha#1")
        self.assertEqual(selected["output_key"], "Alpha")
        self.assertEqual(selected["non_selected"], ["Mid", "Zeta"])
        for name in ("Mid", "Zeta"):
            entry = envelope["members"][name]
            self.assertEqual(entry["status"], "succeeded")
            self.assertEqual(entry["outputs"]["output"], "mock-output")

    def test_bg05_typed_selected_value_plain_string(self) -> None:
        # B-G04 (plain variant): a non-structured selection preserves the raw
        # provider string as the selected value, honestly typed (typed=False,
        # value_type "string") — never a fabricated structure.
        selected = self._envelope()["selected"]
        self.assertEqual(selected["value"], "mock-output")
        self.assertIsInstance(selected["value"], str)
        self.assertEqual(selected["value_type"], "string")
        self.assertFalse(selected["typed"])
        self.assertEqual(selected["persona"], {"name": "Alpha", "version": "1.0.0"})

    def test_bg07_dissent_honest_absence(self) -> None:
        # B-G07 / B-CS04: dissent is not fabricated. available=False,
        # mechanism=None, empty evidence; non-selection is classified as NOT
        # dissent; the note never claims unanimity.
        dissent = self._envelope()["dissent"]
        self.assertFalse(dissent["available"])
        self.assertIsNone(dissent["mechanism"])
        self.assertEqual(dissent["evidence"], [])
        self.assertIn("not unanimous agreement", dissent["note"])
        self.assertEqual(
            dissent["not_dissent"]["non_selected_members"], ["Mid", "Zeta"]
        )
        self.assertEqual(dissent["not_dissent"]["failed_members"], [])
        self.assertEqual(dissent["not_dissent"]["refused_members"], [])

    def test_bg13_multiplicity_single_classification(self) -> None:
        # B-G13: a successful envelope classifies single-output materialisation
        # with no unsupported declarations (all members declare none).
        multiplicity = self._envelope()["multiplicity"]
        self.assertEqual(multiplicity["classification"], "single_output_materialisation")
        self.assertEqual(multiplicity["unsupported_member_declarations"], [])

    def test_bg16_no_consensus_or_voting_keys(self) -> None:
        # B-G16 (structural): the enrichment introduces no consensus/voting/
        # veto semantics anywhere in the published envelope.
        envelope = self._envelope()
        blob = json.dumps(envelope, sort_keys=True).lower()
        for forbidden in ("consensus", "voting", "quorum_vote", "veto_block"):
            self.assertNotIn(forbidden, blob)

    def test_col_b02_declared_ws3_outputs(self) -> None:
        # COL-B02/B08 (declared outputs): the composition outputs resolve the
        # selected value, selected identity and the additive non_selected list
        # through the accepted generic WS-3 contract.
        outputs = self.payload["outputs"]
        self.assertEqual(outputs["result"], "mock-output")
        self.assertEqual(outputs["selected"], "Alpha")
        self.assertEqual(outputs["non_selected"], ["Mid", "Zeta"])
        self.assertIsInstance(outputs["non_selected"], list)


# ---------------------------------------------------------------------------
# COL-B07/B08 — canonical CLI, downstream consumption of the collective result
# ---------------------------------------------------------------------------


class TestWS6BCanonicalCLIDownstream(unittest.TestCase):
    """Canonical-CLI evidence: a downstream persona stage consumes the
    selected collective value through the accepted WS-3 reference contract
    (COL-B07, COL-B08; B-G11, B-G12)."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.payload = _run_cli_json(FIXTURE_DIR / FIXTURE_DOWNSTREAM)

    def test_col_b07_selected_value_consumed_downstream(self) -> None:
        # The Consume stage executed after the cluster stage and the declared
        # composition outputs carry the selected collective value.
        self.assertEqual(self.payload["status"], "terminated")
        self.assertEqual(self.payload.get("canonical_errors"), [])
        outputs = self.payload["outputs"]
        self.assertEqual(outputs["selected_value"], "mock-output")
        self.assertEqual(outputs["downstream_output"], "mock-output")
        acc = self.payload["accumulated_outputs"]
        consume = acc["stage_Consume"]
        self.assertEqual(consume["persona"], {"name": "Echo", "version": "1.0.0"})
        self.assertEqual(consume["output"], "mock-output")

    def test_col_b08_cli_json_types_preserved(self) -> None:
        # B-G12 / COL-B08: the CLI JSON payload preserves the envelope's types
        # — boolean dissent.available, string arbitration.strategy, string
        # value_type, and the non_selected LIST (not a stringified array).
        outputs = self.payload["outputs"]
        self.assertIs(outputs["dissent_available"], False)
        self.assertIsInstance(outputs["dissent_available"], bool)
        self.assertEqual(outputs["arbitration_strategy"], "first_non_empty")
        self.assertEqual(outputs["selected_value_type"], "string")
        self.assertEqual(outputs["non_selected"], ["Skeptic"])
        self.assertIsInstance(outputs["non_selected"], list)

    def test_bg11_generic_ws3_whole_marker_paths(self) -> None:
        # B-G11: the additive envelope keys are consumed through the EXISTING
        # generic stages.<stage>.<path> vocabulary — no cluster-specific
        # namespace, no second resolver.
        envelope = self.payload["accumulated_outputs"]["stage_Deliberate"]
        self.assertEqual(
            self.payload["outputs"]["dissent_available"],
            envelope["dissent"]["available"],
        )
        self.assertEqual(
            self.payload["outputs"]["arbitration_strategy"],
            envelope["arbitration"]["strategy"],
        )
        self.assertEqual(
            self.payload["outputs"]["selected_value_type"],
            envelope["selected"]["value_type"],
        )
        self.assertEqual(
            self.payload["outputs"]["non_selected"],
            envelope["selected"]["non_selected"],
        )


# ---------------------------------------------------------------------------
# B-G04/B-CS03 — canonical mirror, typed selected value + downstream survival
# ---------------------------------------------------------------------------


class TestWS6BMirrorTypedResults(unittest.TestCase):
    """Canonical-mirror evidence (deterministic mock): typed selected-value
    preservation and downstream typed-field survival (B-G01/B-G04/B-G10;
    COL-B01 typed variant; B-CS03)."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.result = run_e2e_mirror(
            _read_fixture(FIXTURE_TYPED),
            filename=FIXTURE_TYPED,
            spy=_spy_for({"mock-llm": _TYPED_DOC}),
        )

    def _envelope(self) -> dict:
        return self.result.accumulated_outputs["stage_Deliberate"]

    def test_bg04_typed_selected_value_object(self) -> None:
        # B-G04: the selected member's CIET-validated structured content is
        # preserved as the actual typed object — value_type "object",
        # typed=True — while the raw provider string remains the stage output
        # presentation and the arbitration selection input (B-CS02).
        self.assertEqual(self.result.status, "terminated")
        self.assertEqual(self.result.canonical_errors, [])
        envelope = self._envelope()
        selected = envelope["selected"]
        self.assertEqual(
            selected["value"],
            {
                "summary": "typed deliberation",
                "confidence": 0.9,
                "retries": 2,
                "ok": True,
                "tags": ["a", "b"],
                "meta": {"k": "v"},
            },
        )
        self.assertEqual(selected["value_type"], "object")
        self.assertTrue(selected["typed"])
        self.assertEqual(selected["participant_key"], "persona:AlphaTyped#0")
        self.assertEqual(selected["output_key"], "AlphaTyped")
        self.assertEqual(selected["persona"], {"name": "AlphaTyped", "version": "1.0.0"})
        self.assertEqual(selected["non_selected"], ["ZetaEcho"])
        # The raw string is NOT the selected typed value — the downstream
        # surface receives the structured object, not a stringified
        # approximation (certified-surface disposition §5.2).
        self.assertNotEqual(selected["value"], envelope["output"])
        self.assertEqual(envelope["output"], _TYPED_DOC)

    def test_bg04_typed_field_types_intact(self) -> None:
        # Every supported type token survives into the selected value with its
        # authored type (B-G10): string/number/integer/boolean/array/object.
        content = self._envelope()["selected"]["value"]
        self.assertIsInstance(content["summary"], str)
        self.assertIsInstance(content["confidence"], float)
        self.assertIsInstance(content["retries"], int)
        self.assertIsInstance(content["ok"], bool)
        self.assertIsInstance(content["tags"], list)
        self.assertIsInstance(content["meta"], dict)

    def test_bg01_envelope_structure_additive(self) -> None:
        # B-G01: the full envelope shape — WS6-A keys + additive enrichment —
        # and member entries carry the structured payload.
        envelope = self._envelope()
        for key in WS6A_ENVELOPE_KEYS + WS6B_ENVELOPE_KEYS:
            self.assertIn(key, envelope)
        alpha = envelope["members"]["AlphaTyped"]
        self.assertEqual(alpha["status"], "succeeded")
        structured = alpha["outputs"]["structured"]
        self.assertEqual(structured["status"], "success")
        self.assertEqual(
            structured["schema"]["type_tokens"],
            {
                "confidence": "float",
                "meta": "object",
                "ok": "boolean",
                "retries": "int",
                "summary": "string",
                "tags": "list",
            },
        )
        zeta = envelope["members"]["ZetaEcho"]
        self.assertEqual(zeta["status"], "succeeded")
        self.assertNotIn("structured", zeta["outputs"])
        self.assertEqual(zeta["outputs"]["output"], _TYPED_DOC)

    def test_bg05_decision_attribution_reaches_provenance(self) -> None:
        # B-G05: decision-procedure attribution rides the stage_end
        # cluster_provenance metadata unchanged.
        provenance = _cluster_provenance(self.result)
        self.assertEqual(provenance["status"], "executed")
        self.assertEqual(provenance["source"], "authored_chord_cluster")
        self.assertEqual(
            provenance["arbitration"], self._envelope()["arbitration"]
        )
        self.assertEqual(provenance["selected_persona"], {"name": "AlphaTyped", "version": "1.0.0"})
        self.assertEqual(
            provenance["member_statuses"],
            {"AlphaTyped": "succeeded", "ZetaEcho": "succeeded"},
        )
        self.assertEqual(
            provenance["multiplicity"], "single_output_materialisation"
        )

    def test_bg16_no_consensus_wiring(self) -> None:
        # B-G16 (structural + documented): the envelope carries no consensus or
        # voting machinery, and dissent.mechanism is None — the consensus
        # engine remains unwired (O-R10, pause #5).
        envelope = self._envelope()
        self.assertIsNone(envelope["dissent"]["mechanism"])
        blob = json.dumps(envelope, sort_keys=True).lower()
        for forbidden in ("consensus", "voting", "veto_block"):
            self.assertNotIn(forbidden, blob)


class TestWS6BMirrorTypedDownstream(unittest.TestCase):
    """Canonical-mirror evidence: a typed selected FIELD is consumed by a
    downstream persona stage through the accepted WS-3 walk (B-CS03;
    COL-B07 typed variant; B-G11)."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.result = run_e2e_mirror(
            _read_fixture(FIXTURE_TYPED_DOWNSTREAM),
            filename=FIXTURE_TYPED_DOWNSTREAM,
            spy=_spy_for(
                {"mock-llm": json.dumps({"summary": "typed deliberation", "confidence": 0.9})}
            ),
        )

    def test_bcs03_typed_fields_survive_downstream(self) -> None:
        # The downstream composition outputs receive the actual typed fields of
        # the selected object: a string field, a FLOAT field (typed carriage,
        # never a stringified approximation), the boolean typed flag and the
        # member participant key through members.<key> traversal.
        self.assertEqual(self.result.status, "terminated")
        self.assertEqual(self.result.canonical_errors, [])
        outputs = self.result.accumulated_outputs["stage_ScenaOutputs"]
        self.assertEqual(outputs["selected_summary"], "typed deliberation")
        self.assertIsInstance(outputs["selected_summary"], str)
        self.assertEqual(outputs["selected_confidence"], 0.9)
        self.assertIsInstance(outputs["selected_confidence"], float)
        self.assertIs(outputs["selected_typed"], True)
        self.assertEqual(outputs["member_participant_key"], "persona:AlphaTyped#0")

    def test_bcs03_downstream_stage_executed(self) -> None:
        # The consuming persona stage executed with its authored identity.
        consume = self.result.accumulated_outputs["stage_Consume"]
        self.assertEqual(consume["persona"], {"name": "Echo", "version": "1.0.0"})
        provenance = _cluster_provenance(self.result)
        self.assertEqual(provenance["status"], "executed")


# ---------------------------------------------------------------------------
# COL-B06 — canonical mirror, dissent-bearing member (never fabricated)
# ---------------------------------------------------------------------------


class TestWS6BMirrorDissentField(unittest.TestCase):
    """Canonical-mirror evidence: a member contribution CARRYING authored
    dissent data preserves it at member level while the envelope records
    dissent as NOT available — dissent is never fabricated, never inferred
    (COL-B06; B-G07/B-G08; B-CS04)."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.result = run_e2e_mirror(
            _read_fixture(FIXTURE_DISSENT),
            filename=FIXTURE_DISSENT,
            spy=_spy_for(
                {
                    "mock-llm": json.dumps(
                        {"verdict": "proceed", "dissent": ["objection to assumption-2"]}
                    )
                }
            ),
        )

    def test_col_b06_member_dissent_data_preserved(self) -> None:
        # The member's CIET-validated contribution preserves the authored
        # dissent list verbatim (contribution preservation, not suppression).
        self.assertEqual(self.result.status, "terminated")
        envelope = self.result.accumulated_outputs["stage_Deliberate"]
        content = envelope["members"]["DissentProbe"]["outputs"]["structured"]["content"]
        self.assertEqual(content["dissent"], ["objection to assumption-2"])
        self.assertEqual(content["verdict"], "proceed")
        # The selected typed value carries the same authored data.
        self.assertEqual(
            envelope["selected"]["value"]["dissent"], ["objection to assumption-2"]
        )

    def test_col_b06_dissent_never_fabricated(self) -> None:
        # B-CS04: the member's dissent BEARING data does NOT flip the envelope's
        # dissent record — there is no wired dissent-generation mechanism, so
        # available stays False, evidence stays empty, mechanism stays None.
        dissent = self.result.accumulated_outputs["stage_Deliberate"]["dissent"]
        self.assertFalse(dissent["available"])
        self.assertIsNone(dissent["mechanism"])
        self.assertEqual(dissent["evidence"], [])
        self.assertIn("not unanimous agreement", dissent["note"])
        self.assertEqual(dissent["not_dissent"]["non_selected_members"], [])


# ---------------------------------------------------------------------------
# COL-B05 — canonical mirror, all-empty arbitration fails explicitly
# ---------------------------------------------------------------------------


class TestWS6BMirrorAllEmpty(unittest.TestCase):
    """Canonical-mirror evidence: an all-empty succeeded population fails
    loudly (COL-B05; B-G10) — an empty selected value is never published."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.result = run_e2e_mirror(
            _read_fixture(FIXTURE_ALL_EMPTY),
            filename=FIXTURE_ALL_EMPTY,
            spy=_spy_for({"mock-llm": ""}),
        )

    def test_col_b05_all_empty_fails_explicitly(self) -> None:
        self.assertEqual(self.result.status, "error")
        self.assertEqual(
            _error_codes(self.result), ["runtime.stage.cluster_arbitration_empty"]
        )
        error = self.result.canonical_errors[0]
        self.assertEqual(error["metadata"]["cluster"], "EmptyCluster@1.0.0")
        self.assertEqual(
            error["metadata"]["member_statuses"],
            {"AlphaEmpty": "succeeded", "BetaEmpty": "succeeded"},
        )

    def test_col_b05_provenance_records_empty_arbitration(self) -> None:
        provenance = _cluster_provenance(self.result)
        self.assertEqual(provenance["status"], "arbitration_empty")
        self.assertEqual(provenance["source"], "authored_chord_cluster")
        arbitration = provenance["arbitration"]
        self.assertEqual(arbitration["strategy"], "first_non_empty")
        self.assertEqual(
            arbitration["members_considered"],
            ["persona:AlphaEmpty#0", "persona:BetaEmpty#1"],
        )
        self.assertIsNone(arbitration["selected_participant"])
        self.assertIsNone(arbitration["selected_output_key"])


# ---------------------------------------------------------------------------
# COL-B09/B-G13 — canonical mirror, R-28 cardinality-validated multiplicity
# (WS6-C M4 UPDATE: the former fail-closed pre-dispatch gate is superseded by
# the M3 disposition §5 cardinality-validated admission; this fixture now
# exercises the admitted multiple-output pathway)
# ---------------------------------------------------------------------------


class TestWS6BMirrorMultiplicity(unittest.TestCase):
    """Canonical-mirror evidence: a member declaring
    ``io_schema.outputs.multiplicity: "multiple"`` without authored cardinality
    constraints is ADMITTED under WS6-C M4 (R-28 Option R, default bounds
    min_outputs=1, unbounded maximum). The mock provider returns one valid
    document, so the member materialises a one-document set and the collective
    envelope classifies ``cardinality_validated_materialisation`` (M3
    disposition §5 supersedes the former pre-dispatch rejection).

    The former fail-closed pre-dispatch evidence
    (``runtime.stage.authored_cluster_output_multiplicity_unsupported``) is
    preserved in the WS6-B historical record; this class is its M4 successor.
    Full multiple-output conformance (cardinality bounds, per-document
    validation, negative paths, alias-indexed binding) is established by
    tests/unit/test_ws6c_r28_multiple_outputs.py.
    """

    @classmethod
    def setUpClass(cls) -> None:
        cls.spy = _spy_for({"mock-llm": json.dumps({"finding": "x"})})
        cls.result = run_e2e_mirror(
            _read_fixture(FIXTURE_MULTIPLICITY),
            filename=FIXTURE_MULTIPLICITY,
            spy=cls.spy,
        )

    def test_col_b09_multiple_output_member_admitted_and_materialised(self) -> None:
        # M4 admission: the formerly-unsupported declaration now executes and
        # materialises the ordered one-document set produced by the provider.
        self.assertEqual(self.result.status, "terminated")
        self.assertEqual(self.result.canonical_errors, [])
        envelope = self.result.accumulated_outputs["stage_Deliberate"]
        member = envelope["members"]["ManyOut"]
        self.assertEqual(member["status"], "succeeded")
        structured = member["outputs"]["structured"]
        self.assertEqual(structured["output_count"], 1)
        self.assertEqual(
            structured["content"], [{"finding": "x"}]
        )
        self.assertEqual(
            structured["multiplicity"],
            {
                "mode": "multiple",
                "min_outputs": 1,
                "max_outputs": None,
                "materialised": 1,
            },
        )

    def test_col_b09_classification_is_cardinality_validated(self) -> None:
        # B-G13 successor: a cluster whose member materialised under multiple
        # mode classifies cardinality-validated materialisation.
        for event in self.result.trace:
            if event.get("event_kind") == "stage_end":
                metadata = event.get("metadata") or {}
                if "cluster_provenance" in metadata:
                    self.assertEqual(
                        metadata["cluster_provenance"]["multiplicity"],
                        "cardinality_validated_materialisation",
                    )
                    break
        else:
            self.fail("no cluster_provenance stage_end event")

    def test_col_b09_envelope_multiplicity_evidence(self) -> None:
        envelope = self.result.accumulated_outputs["stage_Deliberate"]
        multiplicity = envelope["multiplicity"]
        self.assertEqual(
            multiplicity["classification"], "cardinality_validated_materialisation"
        )
        self.assertEqual(multiplicity["unsupported_member_declarations"], [])
        self.assertEqual(
            multiplicity["multiple_output_members"],
            [
                {
                    "output_key": "ManyOut",
                    "output_count": 1,
                }
            ],
        )

    def test_col_b09_single_member_dispatch(self) -> None:
        # Exactly one member dispatch reached the provider site (admission
        # replaced the pre-dispatch rejection).
        self.assertEqual(len(self.spy.captured), 1)

    def test_col_b09_no_synthetic_outputs(self) -> None:
        # No synthetic multiple-document population was introduced: the
        # admitted member materialised exactly the authored document set
        # (one document here) and nothing beyond it — the base outputs entry
        # and the alias view agree on the materialised count.
        envelope = self.result.accumulated_outputs["stage_Deliberate"]
        member = envelope["members"]["ManyOut"]
        structured = member["outputs"]["structured"]
        self.assertEqual(structured["output_count"], 1)
        self.assertEqual(len(structured["content"]), 1)
        # Only the many-outputs member exists; no fabricated extra member
        # rows or documents appear in the envelope.
        self.assertEqual(sorted(envelope["members"]), ["ManyOut"])
        self.assertEqual(
            envelope["multiplicity"]["multiple_output_members"][0]["output_count"],
            1,
        )


# ---------------------------------------------------------------------------
# COL-B03/COL-B04 — canonical mirror, failed member + governance refusal
# ---------------------------------------------------------------------------


class TestWS6BMirrorFailedMember(unittest.TestCase):
    """Canonical-mirror evidence: a member whose structured output fails strict
    parsing is attributable as FAILED, is classified as NOT dissent, and never
    becomes the selected result (COL-B03; B-G08; §13)."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.result = run_e2e_mirror(
            _read_fixture(FIXTURE_TYPED),
            filename=FIXTURE_TYPED,
            spy=_spy_for({"mock-llm": "definitely-not-json"}),
        )

    def test_col_b03_failed_member_attributable_no_false_selection(self) -> None:
        self.assertEqual(self.result.status, "terminated")
        envelope = self.result.accumulated_outputs["stage_Deliberate"]
        alpha = envelope["members"]["AlphaTyped"]
        self.assertEqual(alpha["status"], "failed")
        self.assertEqual(
            [e["code"] for e in alpha["errors"]],
            ["runtime.stage.persona_output_parse_failed"],
        )
        self.assertEqual(alpha["errors"][0]["metadata"]["persona"], "AlphaTyped@1.0.0")
        # No false selection: the surviving non-empty member is selected.
        self.assertEqual(
            envelope["arbitration"]["selected_participant"], "persona:ZetaEcho#1"
        )
        self.assertEqual(
            envelope["arbitration"]["failed_members"], ["AlphaTyped"]
        )
        self.assertEqual(envelope["arbitration"]["members_considered"], ["persona:ZetaEcho#1"])
        self.assertEqual(
            envelope["selected_persona"], {"name": "ZetaEcho", "version": "1.0.0"}
        )
        self.assertEqual(envelope["selected"]["non_selected"], [])

    def test_col_b03_failure_is_not_dissent(self) -> None:
        # B-G08/B-CS04: provider failure is classified as NOT dissent.
        dissent = self.result.accumulated_outputs["stage_Deliberate"]["dissent"]
        self.assertFalse(dissent["available"])
        self.assertEqual(dissent["evidence"], [])
        self.assertEqual(dissent["not_dissent"]["failed_members"], ["AlphaTyped"])
        self.assertEqual(dissent["not_dissent"]["refused_members"], [])


class TestWS6BMirrorGovernanceRefusal(unittest.TestCase):
    """Canonical-mirror evidence: governance-refused members never execute at
    the provider, never become the selected result, and remain distinguishable
    from dissent and failure (COL-B04; B-G08/B-G14; §13)."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.result = run_p4_mirror(
            _read_fixture(FIXTURE_REFUSAL),
            filename=FIXTURE_REFUSAL,
            persona_executor=PersonaExecutor(_ws5b_p4_registry()),
            persona_context_override=_narrow_allowlist,
        )

    def test_col_b04_refusal_attributable_never_selected(self) -> None:
        self.assertEqual(self.result.status, "error")
        self.assertEqual(
            _error_codes(self.result), ["runtime.stage.cluster_arbitration_empty"]
        )
        error = self.result.canonical_errors[0]
        self.assertEqual(error["metadata"]["cluster"], "DebateCluster@1.0.0")
        self.assertEqual(
            error["metadata"]["member_statuses"],
            {"Analyst": "refused", "Skeptic": "refused"},
        )
        provenance = _cluster_provenance(self.result)
        self.assertEqual(provenance["status"], "arbitration_empty")
        self.assertEqual(provenance["arbitration"]["refused_members"], ["Analyst", "Skeptic"])
        self.assertEqual(provenance["arbitration"]["failed_members"], [])
        self.assertIsNone(provenance["arbitration"]["selected_participant"])

    def test_col_b04_refusal_distinct_from_dissent_and_failure(self) -> None:
        # Governance refusal is recorded per member at its own attribution site
        # (persona-site admission), separate from dissent evidence and from
        # failure attribution — B-G08's mandatory distinction.
        refusal_events = [
            event
            for event in self.result.trace
            if event.get("event_kind") == "error_raised"
            and (event.get("metadata") or {}).get("code")
            == "runtime.stage.persona_execution_failed"
        ]
        self.assertEqual(len(refusal_events), 2)
        attributed = sorted(
            (event.get("metadata") or {}).get("participant_key")
            for event in refusal_events
        )
        self.assertEqual(attributed, ["persona:Analyst#0", "persona:Skeptic#1"])


# ---------------------------------------------------------------------------
# COL-B12/§13 — canonical mirror, invalid collective field reference
# ---------------------------------------------------------------------------


class TestWS6BMirrorNegativeReference(unittest.TestCase):
    """Canonical-mirror evidence: a downstream reference to a missing
    collective field fails loudly at the WS-3 boundary (COL-B12; §13)."""

    def test_col_b12_invalid_collective_reference_fails_loudly(self) -> None:
        source = _read_fixture(FIXTURE_DOWNSTREAM).replace(
            "selected.value", "selected.nonexistent"
        )
        result = run_p4_mirror(
            source,
            filename="ws6b_cluster_downstream_negref.chord",
            persona_executor=PersonaExecutor(_ws5b_p4_registry()),
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(_error_codes(result), ["binding.reference.unresolved_path"])
        error = result.canonical_errors[0]
        self.assertEqual(
            error["metadata"]["reference"], "stages.Deliberate.selected.nonexistent"
        )
        self.assertEqual(error["metadata"]["stage_id"], "stage_Consume")
        self.assertEqual(error["metadata"]["root"], "stages")


# ---------------------------------------------------------------------------
# §13 negative paths — component route, hand-built dispatch rows
# ---------------------------------------------------------------------------


class TestWS6BComponentNegativePaths(unittest.TestCase):
    """Component evidence (hand-built rows over the canonical dispatch):
    missing member carriage, invalid member identity, invalid member schema,
    and pre-dispatch ceiling enforcement (§13; B-G14)."""

    def test_missing_member_carriage_fails_attributably(self) -> None:
        # §13: a member row without its authored persona carriage fails loudly
        # at the shared dispatch — no synthetic identity substitution; the
        # surviving member is still selected and the failure stays attributable.
        no_carriage = {"kind": "persona", "target": "NoCarriage", "arguments": {}}
        result = _run_cluster(
            [_cluster_row(), no_carriage, _persona_carriage("Good")],
            PersonaExecutor(_registry()),
        )
        self.assertEqual(result.status, "success")
        no_carriage_entry = result.outputs["members"]["NoCarriage"]
        self.assertEqual(no_carriage_entry["status"], "failed")
        self.assertEqual(
            [e["code"] for e in no_carriage_entry["errors"]],
            ["runtime.stage.authored_persona_missing"],
        )
        self.assertEqual(
            result.outputs["arbitration"]["failed_members"], ["NoCarriage"]
        )
        self.assertEqual(
            result.outputs["selected"]["participant_key"], "persona:Good#1"
        )

    def test_invalid_member_identity_fails_attributably(self) -> None:
        # §13: an authored carriage without a non-empty name fails loudly.
        bad_identity = _persona_carriage("NoName")
        bad_identity["arguments"][AUTHORED_PERSONA_ARGUMENT_KEY]["name"] = ""
        result = _run_cluster(
            [_cluster_row(), bad_identity, _persona_carriage("Good")],
            PersonaExecutor(_registry()),
        )
        self.assertEqual(result.status, "success")
        entry = result.outputs["members"]["NoName"]
        self.assertEqual(entry["status"], "failed")
        self.assertEqual(
            [e["code"] for e in entry["errors"]],
            ["runtime.stage.authored_persona_invalid"],
        )

    def test_invalid_member_schema_fails_attributably(self) -> None:
        # §13: a malformed authored io_schema field declaration fails the
        # member loudly (authored_io_schema_invalid); the failure is recorded
        # in the arbitration failed population AND classified as NOT dissent.
        bad_schema = _persona_carriage(
            "BadSchema", config={"io_schema": {"outputs": {"fields": {"x": 42}}}}
        )
        result = _run_cluster(
            [_cluster_row(), bad_schema, _persona_carriage("Good")],
            PersonaExecutor(_registry()),
        )
        self.assertEqual(result.status, "success")
        entry = result.outputs["members"]["BadSchema"]
        self.assertEqual(entry["status"], "failed")
        self.assertEqual(
            [e["code"] for e in entry["errors"]],
            ["runtime.stage.authored_io_schema_invalid"],
        )
        self.assertEqual(
            entry["errors"][0]["metadata"]["reason"],
            "io_schema.outputs.fields.x must be a string type token or a mapping rule",
        )
        self.assertEqual(
            result.outputs["arbitration"]["failed_members"], ["BadSchema"]
        )
        dissent = result.outputs["dissent"]
        self.assertFalse(dissent["available"])
        self.assertEqual(dissent["not_dissent"]["failed_members"], ["BadSchema"])

    def test_cluster_ceiling_enforced_before_fanout(self) -> None:
        # B-G14/§13: cluster ceilings are enforced BEFORE member dispatch via
        # the accepted CeilingEvaluationEngine (unchanged); no prohibited
        # member execution occurs.
        rows = [
            _cluster_row(),
            _persona_carriage("Alpha"),
            _persona_carriage("Beta"),
            _persona_carriage("Gamma"),
        ]
        envelope = RuntimeGovernanceEnvelope(
            runtime_version=RUNTIME_GOVERNANCE_SCHEMA_VERSION,
            ceilings=RuntimeCeilings(max_cluster_fanout=2),
            provider_capabilities=ProviderCapabilityEnvelope(),
            workspace_defaults=WorkspaceRuntimeDefaults(),
            scena_overrides=ScenaRuntimeOverrides(),
            operator_overrides=OperatorRuntimeOverrides(),
            audit=RuntimeAuditMetadata(),
        )
        executor = _DispatchCountingExecutor(_registry())
        dex = _stage_executor(executor)
        dex.runtime_governance_envelope = envelope
        context = _persona_context({"default": "mock-llm"})
        state = RuntimeState(current_stage_id="stage_cluster")
        result = dex.execute(
            context, _hand_cluster_plan(rows), state, "stage_cluster"
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _error_code(result), "runtime_ceilings.cluster_fanout_exceeded"
        )
        metadata = _error_metadata(result)
        self.assertEqual(metadata["field"], "max_cluster_fanout")
        self.assertEqual(metadata["expected"], 2)
        self.assertEqual(metadata["actual"], 3)
        self.assertEqual(executor.dispatch_calls, 0)
        self.assertEqual(_stage_end_metadata(result, "cluster_provenance"), [])


# ---------------------------------------------------------------------------
# B-G15/COL-B11 — member-level EMR compatibility (no collective record)
# ---------------------------------------------------------------------------


class TestWS6BEMRCompatibility(unittest.TestCase):
    """Canonical-mirror evidence: member-level accepted-output journalling is
    unchanged by WS6-B (B-G15; COL-B11). No collective-output record and no
    journal record shape change is introduced (§10)."""

    def test_typed_cluster_member_records_unchanged(self) -> None:
        # The journal registry is process-global and accumulates per owner
        # instance across the session (EMR-I Q1), so assertions are scoped to
        # the journals created by THIS run.
        execution_id = "trace:WS6BClusterTyped"
        before = {id(journal) for journal in journals_for_execution_id(execution_id)}
        result = run_e2e_mirror(
            _read_fixture(FIXTURE_TYPED),
            filename=FIXTURE_TYPED,
            spy=_spy_for({"mock-llm": _TYPED_DOC}),
        )
        self.assertEqual(result.status, "terminated")
        journals = [
            journal
            for journal in journals_for_execution_id(execution_id)
            if id(journal) not in before
        ]
        self.assertGreaterEqual(len(journals), 1)
        records = [
            record for journal in journals for record in journal.records()
        ]
        member_records = [
            record for record in records if record.stage_id == "stage_Deliberate"
        ]
        self.assertEqual(len(member_records), 2)
        by_name = {record.persona_name: record for record in member_records}
        self.assertEqual(sorted(by_name), ["AlphaTyped", "ZetaEcho"])
        # Structured member: accepted structured materialisation carrying the
        # validated content document as its value.
        structured = by_name["AlphaTyped"]
        self.assertEqual(structured.materialisation, "structured")
        self.assertEqual(
            structured.value,
            {
                "summary": "typed deliberation",
                "confidence": 0.9,
                "retries": 2,
                "ok": True,
                "tags": ["a", "b"],
                "meta": {"k": "v"},
            },
        )
        self.assertIsNotNone(structured.schema_identity)
        self.assertEqual(structured.provider, "mock-llm")
        self.assertEqual(structured.execution_id, execution_id)
        self.assertEqual(structured.persona_version, "1.0.0")
        self.assertEqual(structured.acceptance, "accepted")
        # Plain member: accepted opaque-text materialisation carrying the raw
        # provider string.
        opaque = by_name["ZetaEcho"]
        self.assertEqual(opaque.materialisation, "opaque_text")
        self.assertEqual(opaque.value, _TYPED_DOC)
        self.assertIsNone(opaque.schema_identity)
        # Indices stay the accepted 1-based per-invocation identity.
        self.assertEqual(
            sorted(record.invocation_index for record in member_records), [1, 2]
        )
        # Boundary (§10): every record is an ordinary member-level
        # accepted-output record — no collective-output record exists.
        for record in records:
            self.assertIn(record.persona_name, ("AlphaTyped", "ZetaEcho"))
            self.assertEqual(record.stage_id, "stage_Deliberate")


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
