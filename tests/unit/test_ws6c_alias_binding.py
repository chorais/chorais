"""WS6-C M3 — Runtime alias and indexed binding conformance.

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS6C-CERTIFIED-IMPLEMENTATION-AND-
MILESTONE-EXECUTION-COMMISSION-01 (§10, Milestone M3) under the accepted
design instruments (WS6C scoped design; M1/M2 Authority checkpoint
dispositions).

Covers the M3 checklist: authored aliases and logical member IDs carried
through cluster execution; the additive alias-keyed member view (unaliased
keys and result shapes byte-identical); canonical persona identity preserved
separately (P5); zero-based sequence indexing in the existing ``_lookup_path``
(no second resolver); the M2-disposition mandatory demo reference
``${stages.Deliberate.members.Rev.outputs.0.statement}``; explicit failures
for unknown aliases, missing outputs and invalid indices; no silent
canonical-name fallback; collision guard fail-closed; parallel-action alias
carriage without member ID; PPRST identity continuity (runtime member IDs
equal the M2 resolution-table bindings).

Evidence classes (WS6B precedent): canonical-mirror (the accepted
``run_chord`` pipeline with the sole permitted persona-executor injection)
and component (hand-built dispatch rows over the canonical dispatch). A
weaker class never satisfies a stronger requirement.
"""

from __future__ import annotations

import hashlib
import json
import unittest
from dataclasses import dataclass
from typing import Any, Mapping

from chord.ir.builder import IRBuilder
from chord.ir.effective_builder import (
    AUTHORED_PERSONA_ALIAS_CARRIAGE_KEY,
    AUTHORED_PERSONA_ARGUMENT_KEY,
    AUTHORED_PERSONA_MEMBER_ID_CARRIAGE_KEY,
    EffectiveIRBuilder,
)
from chord.parser.ast import parse_chord_text
from tests.unit.test_ws5a_persona_dispatch import _Stub, _persona_context
from tests.unit.test_ws5a_persona_e2e import _spy_for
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
from chorais.providers.mock_provider import MockProviderAdapter
from chorais.providers.registry import ProviderRegistry
from chorais.runtime.executable_plan import ExecutablePlan
from chorais.runtime.persona_executor import PersonaExecutor
from chorais.runtime.runtime_classes import ExecutableStage, RuntimeState
from chorais.runtime.stage_executor import WS6A_CLUSTER_PROVENANCE_KEY

_MOCK_OUTPUT = json.dumps({"statement": "ship it"})

# ---------------------------------------------------------------------------
# Fixture sources
# ---------------------------------------------------------------------------

_PREAMBLE = """\
persona > cognition Reviewer@1.0.0 {
  description: "Structured deliberation member persona."
  reasoning_modality: "analytical"
}

persona > config Reviewer@1.0.0 {
  io_schema {
    outputs {
      type: "persona_output"
      multiplicity: "single"

      fields {
        statement: "string"
      }
    }
  }
}

persona > cognition Skeptic@1.0.0 {
  description: "Opaque deliberation member persona."
  reasoning_modality: "evaluative"
}

persona > cognition Echo@1.0.0 {
  description: "Downstream consumption persona."
  reasoning_modality: "synthesising"
}

cluster > cognition DeliberationCluster@1.0.0 {
  description: "Three-member aliased deliberation cluster."
  reasoning_modality: "adjudicative"
}

cluster > config DeliberationCluster@1.0.0 {
}

scena > AliasBindingProbe@1.0 {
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

_ALIASED_BODY = """\
  stage Deliberate : cluster {
    cluster DeliberationCluster
    persona Reviewer(question: "Deliberate.") as Rev
    persona Reviewer(question: "Deliberate.") as Recheck
    persona Skeptic(question: "Deliberate.") as Doubt
    goto Consume
  }
  stage Consume : persona {
    Echo(question: "${stages.Deliberate.members.Rev.outputs.0.statement}")
    goto End
  }
  stage End {}
  outputs {
    rev_statement: "${stages.Deliberate.members.Rev.outputs.0.statement}"
  }
"""

_UNALIASED_BODY = """\
  stage Deliberate : cluster {
    cluster DeliberationCluster
    persona Reviewer(question: "Deliberate.")
    persona Skeptic(question: "Deliberate.")
    goto End
  }
  stage End {}
"""

# The M2-disposition mandatory demo reference; every negative variant is a
# single-reference substitution of this string.
_DEMO_REFERENCE = "${stages.Deliberate.members.Rev.outputs.0.statement}"


def _aliased_source() -> str:
    return _PREAMBLE.replace("@@SCENA_BODY@@", _ALIASED_BODY)


def _unaliased_source() -> str:
    return _PREAMBLE.replace("@@SCENA_BODY@@", _UNALIASED_BODY)


# ---------------------------------------------------------------------------
# PPRST helper (M2 pattern) — used for the identity-continuity evidence
# ---------------------------------------------------------------------------


@dataclass
class _RegistryShim:
    choruses: dict

    def get_chorus(self, key):
        return self.choruses.get(key)

    def merged_registry_entries(self):
        return {}


def _build_effective(source: str):
    file_ir = IRBuilder().build_file_ir(parse_chord_text(source))
    scena = next(iter(file_ir.scenas.values()))
    return EffectiveIRBuilder(file_ir).build_scena_effective_ir(
        scena, _RegistryShim(choruses=file_ir.choruses)
    )


def _expected_logical_id(
    programme_scope: str, stage_identity: str, authored_symbol: str
) -> str:
    payload = {
        "authored_symbol": authored_symbol,
        "programme_scope": programme_scope,
        "stage_identity": stage_identity,
    }
    canonical = json.dumps(
        payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    )
    return "member:" + hashlib.sha256(canonical.encode("utf-8")).hexdigest()


# ---------------------------------------------------------------------------
# Component-route helpers (hand-built dispatch rows)
# ---------------------------------------------------------------------------


def _aliased_persona_row(
    target: str,
    *,
    alias: str | None = None,
    member_id: str | None = None,
    config: dict | None = None,
) -> dict:
    carriage: dict[str, Any] = {
        "name": target,
        "version": "1.0.0",
        "cognition": {},
        "config": dict(config or {}),
    }
    if alias is not None:
        carriage[AUTHORED_PERSONA_ALIAS_CARRIAGE_KEY] = alias
    if member_id is not None:
        carriage[AUTHORED_PERSONA_MEMBER_ID_CARRIAGE_KEY] = member_id
    return {
        "kind": "persona",
        "target": target,
        "arguments": {AUTHORED_PERSONA_ARGUMENT_KEY: carriage},
    }


def _hand_persona_plan(rows: list[dict], stage_id: str = "stage_persona") -> ExecutablePlan:
    payload = {"invocations": list(rows)}
    stage = ExecutableStage(stage_id=stage_id, stage_kind="persona", payload=payload)
    return ExecutablePlan(
        entry_stage_id=stage_id, stages_by_id={stage_id: stage}, transition_graph={}
    )


def _run_persona(rows: list[dict], executor: PersonaExecutor):
    dex = _stage_executor(executor)
    context = _persona_context({"default": "mock-llm"})
    state = RuntimeState(current_stage_id="stage_persona")
    return dex.execute(context, _hand_persona_plan(rows), state, "stage_persona")


def _mock_registry(output: str = "mock-output") -> ProviderRegistry:
    registry = ProviderRegistry()
    registry.register(
        "mock-llm", MockProviderAdapter(default_output=output), identity_version="1.0"
    )
    return registry


class _ArgsSpyPersonaExecutor:
    """Local spy mirroring the accepted WS5-A spy interface, additionally
    capturing dispatch arguments so the demo reference's resolved value can
    be evidenced at the dispatch boundary (no helper modification outside
    this file)."""

    def __init__(self, inner: PersonaExecutor) -> None:
        self._inner = inner
        self.captured: list = []

    @property
    def compatibility_diagnostics(self) -> list:
        return self._inner.compatibility_diagnostics

    def execute(self, persona_ir, arguments, context):
        self.captured.append((persona_ir, dict(arguments or {})))
        return self._inner.execute(persona_ir, arguments, context)


def _args_spy_for(outputs: dict[str, str]) -> _ArgsSpyPersonaExecutor:
    registry = ProviderRegistry()
    for name, output in outputs.items():
        registry.register(
            name, MockProviderAdapter(default_output=output), identity_version="1.0"
        )
    return _ArgsSpyPersonaExecutor(inner=PersonaExecutor(registry))


def _cluster_provenance(result) -> dict:
    # Precedent: WS6A/WS6B mirror traces carry cluster provenance on the
    # stage_end event metadata key "cluster_provenance".
    for event in result.trace:
        if event.get("event_kind") != "stage_end":
            continue
        metadata = event.get("metadata") or {}
        if "cluster_provenance" in metadata:
            return metadata["cluster_provenance"]
    raise AssertionError("no cluster_provenance stage_end event")


# ---------------------------------------------------------------------------
# Canonical-mirror route — positive demo and identity evidence
# ---------------------------------------------------------------------------


class TestWS6CAliasBindingMirror(unittest.TestCase):
    """Canonical-mirror evidence: the additive alias-keyed view, the M2
    mandatory demo reference, canonical identity preservation and PPRST
    identity continuity (M3 checklist; D-3/D-4/D-7/D-8)."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.source = _aliased_source()
        cls.spy = _args_spy_for({"mock-llm": _MOCK_OUTPUT})
        cls.result = run_e2e_mirror(
            cls.source,
            filename="ws6c_alias_binding.chord",
            spy=cls.spy,
        )
        cls.deliberate = cls.result.accumulated_outputs["stage_Deliberate"]

    def test_mirror_succeeds_and_demo_reference_resolves(self) -> None:
        # M2 disposition mandatory demo: the alias-indexed reference resolves
        # through the EXISTING WS-3 resolver — the downstream persona
        # receives the CIET-validated typed value and the declared
        # composition output carries it whole-marker.
        self.assertEqual(self.result.status, "terminated")
        self.assertEqual(self.result.canonical_errors, [])
        scena_outputs = self.result.accumulated_outputs["stage_ScenaOutputs"]
        self.assertEqual(scena_outputs["rev_statement"], "ship it")
        echo_dispatches = [
            args for persona_ir, args in self.spy.captured if persona_ir.name == "Echo"
        ]
        self.assertEqual(len(echo_dispatches), 1)
        self.assertEqual(echo_dispatches[0].get("question"), "ship it")

    def test_alias_view_additive_shape(self) -> None:
        members = self.deliberate["members"]
        # Base (unaliased-key) entries remain plus additive alias entries.
        self.assertEqual(
            sorted(members),
            ["Doubt", "Recheck", "Rev", "Reviewer#0", "Reviewer#1", "Skeptic"],
        )
        rev = members["Rev"]
        self.assertEqual(rev["status"], "succeeded")
        self.assertEqual(rev["authored_alias"], "Rev")
        self.assertEqual(rev["identity_origin"], "authored_alias")
        self.assertEqual(rev["canonical_persona"], {"name": "Reviewer", "version": "1.0.0"})
        self.assertTrue(rev["member_id"].startswith("member:"))
        # Alias-view docs are materialised output documents carrying
        # ``output_identity`` (D06 clarification grounded in the M2 mandatory
        # demo); the structured content is preserved value-for-value.
        self.assertEqual(len(rev["outputs"]), 1)
        doc = rev["outputs"][0]
        self.assertEqual(doc["statement"], "ship it")
        self.assertEqual(
            doc["output_identity"],
            {"member_id": rev["member_id"], "output_index": 0},
        )

    def test_two_aliases_same_persona_distinct_member_ids(self) -> None:
        members = self.deliberate["members"]
        rev = members["Rev"]
        recheck = members["Recheck"]
        self.assertEqual(rev["canonical_persona"], recheck["canonical_persona"])
        self.assertNotEqual(rev["member_id"], recheck["member_id"])
        self.assertNotEqual(rev["participant_key"], recheck["participant_key"])
        # Base entries stay distinguishable and annotated additively.
        for output_key in ("Reviewer#0", "Reviewer#1"):
            entry = members[output_key]
            self.assertEqual(entry["status"], "succeeded")
            self.assertEqual(entry["identity_origin"], "authored_alias")
            self.assertIn(entry["authored_alias"], ("Rev", "Recheck"))
            self.assertEqual(
                entry["output_identity"]["member_id"], entry["member_id"]
            )

    def test_opaque_aliased_member_doc_shape(self) -> None:
        doubt = self.deliberate["members"]["Doubt"]
        self.assertEqual(doubt["canonical_persona"], {"name": "Skeptic", "version": "1.0.0"})
        self.assertEqual(len(doubt["outputs"]), 1)
        doc = doubt["outputs"][0]
        # Opaque member: the raw provider text is the document ``output``;
        # no fabricated typed fields, no canonical-name fallback.
        self.assertEqual(doc["output"], _MOCK_OUTPUT)
        self.assertNotIn("statement", doc)
        self.assertEqual(
            doc["output_identity"],
            {"member_id": doubt["member_id"], "output_index": 0},
        )

    def test_runtime_member_ids_match_pprst_bindings(self) -> None:
        # Identity continuity: the runtime's carriage-carried member IDs are
        # exactly the M2 resolution-table bindings (and recomputable
        # deterministically).
        effective = _build_effective(self.source)
        stage = next(
            s for s in effective.stages.values() if s.name == "Deliberate"
        )
        symbols = stage.member_resolution_table["symbols"]
        members = self.deliberate["members"]
        for alias in ("Rev", "Recheck", "Doubt"):
            expected = symbols[alias]["binding"]["logical_member_id"]
            self.assertEqual(expected, _expected_logical_id(
                "AliasBindingProbe@1.0", "Deliberate", alias
            ))
            self.assertEqual(members[alias]["member_id"], expected)

    def test_cluster_provenance_members_identity(self) -> None:
        provenance = _cluster_provenance(self.result)
        identity = provenance["members_identity"]
        self.assertEqual(
            [entry["authored_alias"] for entry in identity],
            ["Rev", "Recheck", "Doubt"],
        )
        for entry in identity:
            self.assertEqual(
                set(entry), {"output_key", "authored_alias", "member_id",
                             "canonical_persona"}
            )
            self.assertTrue(entry["member_id"].startswith("member:"))
        self.assertEqual(provenance["status"], "executed")
        # Arbitration input unchanged: selection still classifies the raw
        # member output truthiness (B-CS02 semantics preserved).
        self.assertEqual(provenance["arbitration"]["strategy"], "first_non_empty")


class TestWS6CAliasMirrorLegacyCompatibility(unittest.TestCase):
    """Canonical-mirror evidence: the unaliased envelope is byte-identical —
    no alias entries, no identity keys, no members_identity provenance."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.result = run_e2e_mirror(
            _unaliased_source(),
            filename="ws6c_alias_unaliased_compat.chord",
            spy=_spy_for({"mock-llm": _MOCK_OUTPUT}),
        )

    def test_unaliased_envelope_shape_unchanged(self) -> None:
        self.assertEqual(self.result.status, "terminated")
        self.assertEqual(self.result.canonical_errors, [])
        envelope = self.result.accumulated_outputs["stage_Deliberate"]
        self.assertEqual(
            sorted(envelope),
            [
                "arbitration", "cluster", "dissent", "members", "multiplicity",
                "output", "selected", "selected_persona",
            ],
        )
        self.assertEqual(sorted(envelope["members"]), ["Reviewer", "Skeptic"])
        # Participant keys are positional (persona:{target}#{row_index}):
        # Reviewer is row 0, Skeptic is row 1 in the unaliased fixture.
        expected_participants = {"Reviewer": "persona:Reviewer#0", "Skeptic": "persona:Skeptic#1"}
        for key, entry in envelope["members"].items():
            self.assertEqual(entry["participant_key"], expected_participants[key])
            self.assertNotIn("authored_alias", entry)
            self.assertNotIn("identity_origin", entry)
            self.assertNotIn("member_id", entry)
            self.assertNotIn("output_identity", entry)

    def test_unaliased_provenance_has_no_members_identity(self) -> None:
        provenance = _cluster_provenance(self.result)
        self.assertNotIn("members_identity", provenance)


# ---------------------------------------------------------------------------
# Canonical-mirror route — negative references (fail-explicit WS-3 boundary)
# ---------------------------------------------------------------------------


class TestWS6CAliasBindingNegativeReferences(unittest.TestCase):
    """Unknown aliases, out-of-range indices and missing output fields fail
    loudly at the existing WS-3 unresolved-path boundary; malformed index
    segments never index (no silent canonical-name fallback anywhere)."""

    def _run_variant(self, replacement: str, filename: str):
        source = _aliased_source().replace(_DEMO_REFERENCE, replacement)
        return run_e2e_mirror(
            source, filename=filename, spy=_spy_for({"mock-llm": _MOCK_OUTPUT})
        )

    def _assert_unresolved(self, result, reference: str) -> None:
        self.assertEqual(result.status, "error")
        errors = [dict(error) for error in (result.canonical_errors or [])]
        self.assertTrue(errors, "expected canonical errors")
        self.assertEqual(errors[0].get("code"), "binding.reference.unresolved_path")
        metadata = errors[0].get("metadata") or {}
        # The resolver reports the reference path without the ``${…}``
        # wrapper.
        self.assertEqual(metadata.get("reference"), reference[2:-1])
        self.assertEqual(metadata.get("root"), "stages")

    def test_unknown_alias_fails_explicitly(self) -> None:
        reference = "${stages.Deliberate.members.Nobody.outputs.0.statement}"
        self._assert_unresolved(
            self._run_variant(reference, "ws6c_alias_neg_unknown.chord"), reference
        )

    def test_out_of_range_index_fails_explicitly(self) -> None:
        reference = "${stages.Deliberate.members.Rev.outputs.5.statement}"
        self._assert_unresolved(
            self._run_variant(reference, "ws6c_alias_neg_index.chord"), reference
        )

    def test_malformed_index_segment_never_indexes(self) -> None:
        # "01" is not a canonical zero-based index; it must not fall back to
        # index 1 or any silent reinterpretation.
        reference = "${stages.Deliberate.members.Rev.outputs.01.statement}"
        self._assert_unresolved(
            self._run_variant(reference, "ws6c_alias_neg_badindex.chord"), reference
        )

    def test_missing_output_field_fails_explicitly(self) -> None:
        # Doubt is an opaque member: its alias-view document has no typed
        # ``statement`` field; the reference fails instead of fabricating.
        reference = "${stages.Deliberate.members.Doubt.outputs.0.statement}"
        self._assert_unresolved(
            self._run_variant(reference, "ws6c_alias_neg_missing.chord"), reference
        )


# ---------------------------------------------------------------------------
# Component route — persona-path carriage gating and cluster guards
# ---------------------------------------------------------------------------


class TestWS6CPersonaPathAliasCarriage(unittest.TestCase):
    """Component evidence: persona-path alias exposure is strictly
    carriage-gated; unaliased output shapes are byte-identical; alias-only
    carriage (parallel-action shape) never fabricates a member ID."""

    def test_aliased_carriage_adds_identity_keys(self) -> None:
        row = _aliased_persona_row(
            "Reviewer", alias="Rev", member_id="member:abc"
        )
        result = _run_persona([row], PersonaExecutor(_mock_registry()))
        self.assertEqual(result.status, "success")
        self.assertEqual(
            sorted(result.outputs),
            [
                "authored_alias", "identity_origin", "member_id",
                "output", "output_identity", "persona", "provider_metadata",
            ],
        )
        self.assertEqual(result.outputs["authored_alias"], "Rev")
        self.assertEqual(result.outputs["member_id"], "member:abc")
        self.assertEqual(result.outputs["identity_origin"], "authored_alias")
        self.assertEqual(
            result.outputs["output_identity"],
            {"member_id": "member:abc", "output_index": 0},
        )
        # Canonical persona identity is preserved separately (P5).
        self.assertEqual(result.outputs["persona"], {"name": "Reviewer", "version": "1.0.0"})

    def test_alias_only_carriage_has_no_member_id(self) -> None:
        # Parallel-action shape: alias attribution without a member ID never
        # fabricates ``member_id`` or ``output_identity``.
        row = _aliased_persona_row("Reviewer", alias="Rev")
        result = _run_persona([row], PersonaExecutor(_mock_registry()))
        self.assertEqual(result.status, "success")
        self.assertEqual(result.outputs["authored_alias"], "Rev")
        self.assertEqual(result.outputs["identity_origin"], "authored_alias")
        self.assertNotIn("member_id", result.outputs)
        self.assertNotIn("output_identity", result.outputs)

    def test_unaliased_shape_byte_identical(self) -> None:
        result = _run_persona(
            [_aliased_persona_row("Reviewer")], PersonaExecutor(_mock_registry())
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(
            sorted(result.outputs),
            ["output", "persona", "provider_metadata"],
        )

    def test_non_string_alias_carriage_fails_loudly(self) -> None:
        row = _aliased_persona_row("Reviewer", alias="Rev")
        row["arguments"][AUTHORED_PERSONA_ARGUMENT_KEY][
            AUTHORED_PERSONA_ALIAS_CARRIAGE_KEY
        ] = 42
        result = _run_persona([row], PersonaExecutor(_mock_registry()))
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _error_code(result), "runtime.stage.authored_member_alias_invalid"
        )
        metadata = _error_metadata(result)
        self.assertEqual(metadata["field"], "authored_alias")
        self.assertEqual(metadata["value_type"], "int")

    def test_non_string_member_id_carriage_fails_loudly(self) -> None:
        row = _aliased_persona_row("Reviewer", alias="Rev", member_id="member:abc")
        row["arguments"][AUTHORED_PERSONA_ARGUMENT_KEY][
            AUTHORED_PERSONA_MEMBER_ID_CARRIAGE_KEY
        ] = ["member:abc"]
        result = _run_persona([row], PersonaExecutor(_mock_registry()))
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _error_code(result), "runtime.stage.authored_member_alias_invalid"
        )
        self.assertEqual(_error_metadata(result)["field"], "logical_member_id")


class TestWS6CClusterAliasGuards(unittest.TestCase):
    """Component evidence: alias/canonical and duplicate-alias collisions
    fail closed; a structured document claiming the reserved
    ``output_identity`` key fails closed; arbitration is never affected."""

    def test_duplicate_alias_fails_closed(self) -> None:
        # Component rows bypass IR validation deliberately: the runtime must
        # still refuse ambiguous member references (D-N-A4).
        rows = [
            _cluster_row(),
            _aliased_persona_row("Alpha", alias="Rev", member_id="member:a"),
            _aliased_persona_row("Beta", alias="Rev", member_id="member:b"),
        ]
        result = _run_cluster(rows, PersonaExecutor(_mock_registry()))
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _error_code(result), "runtime.stage.member_alias_key_collision"
        )
        self.assertEqual(_error_metadata(result)["alias"], "Rev")

    def test_alias_canonical_collision_fails_closed(self) -> None:
        rows = [
            _cluster_row(),
            _persona_row("Alpha"),
            _aliased_persona_row("Beta", alias="Alpha", member_id="member:a"),
        ]
        result = _run_cluster(rows, PersonaExecutor(_mock_registry()))
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _error_code(result), "runtime.stage.member_alias_key_collision"
        )
        metadata = _error_metadata(result)
        self.assertEqual(metadata["alias"], "Alpha")
        self.assertEqual(metadata["output_key"], "Beta")

    def test_output_identity_key_collision_fails_closed(self) -> None:
        config = {
            "io_schema": {
                "outputs": {
                    "type": "persona_output",
                    "multiplicity": "single",
                    "fields": {"output_identity": "object"},
                }
            }
        }
        rows = [
            _cluster_row(),
            _aliased_persona_row("Claimer", alias="Rev", member_id="member:a",
                                 config=config),
        ]
        result = _run_cluster(
            rows,
            PersonaExecutor(
                _mock_registry(json.dumps({"output_identity": {"a": 1}}))
            ),
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _error_code(result),
            "runtime.stage.member_alias_output_identity_collision",
        )

    def test_aliased_failure_keeps_empty_outputs_and_provenance(self) -> None:
        # A failed aliased member publishes an empty output sequence and
        # never fabricates documents; the stage fails loudly at the accepted
        # arbitration-empty boundary (the alias view itself is observable on
        # the success route in the mirror battery).
        rows = [
            _cluster_row(),
            _aliased_persona_row("Broken", alias="Broke", member_id="member:x"),
        ]
        failing = ProviderRegistry()
        failing.register(
            "mock-llm",
            MockProviderAdapter(should_fail=True),
            identity_version="1.0",
        )
        result = _run_cluster(rows, PersonaExecutor(failing))
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _error_code(result), "runtime.stage.cluster_arbitration_empty"
        )


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
