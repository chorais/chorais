"""WS6-D D6: Institutional Provenance, Source-of-Origin Chains and
Collective Replay-Harness Integration.

Governing instruments:

- AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D6-INSTITUTIONAL-PROVENANCE-AND-REPLAY-IMPLEMENTATION-PLAN-01
- WS6-D D5 Authority Checkpoint Disposition (Q-D5-7 obligation)

Acceptance populations exercised here:

- D6-01..D6-18 (institutional provenance and replay acceptance gates)
- D6-ORIGIN01..ORIGIN12 (source-of-origin provenance gates)
- OR-F01..OR-F12 (executable provenance fixtures)
- RP-01..RP-08 (mandatory replay-harness consumption fixtures)
- Journal/chain component contracts (A-class, B-class)

Known qualification (recorded, never claimed away): the authored execution
pathway never delivers ``binding_resolved``/``tool_result`` stage events to
the collective journalling boundary (probe-verified: ``stage_events`` is
empty at the boundary), so OR-F02/OR-F03 exercise the event-driven
prior-stage/tool origin construction as COMPONENT evidence alongside the
authored end-to-end scenario (which asserts the explicit absence).
"""

from __future__ import annotations

import copy
import json
import unittest
from collections import Counter
from dataclasses import replace
from types import SimpleNamespace

from tests.runtime_validation.fixtures.runtime_governance_x588 import (
    base_effective_ir,
    base_rge,
)
from tests.unit.test_emr_replay_reuse import (
    _baseline_provenance,
    _component_journal,
    _context,
    _diagnostic_codes,
)
from tests.unit.test_ws5a_persona_e2e import run_mirror
from tests.unit.test_ws6d_d4a_weighted_agreement import (
    _EXPLORER_BODY,
    _THREE_MEMBER_BODY,
    _TWO_MEMBER_BODY,
    _collective_decision,
    _decision_config,
    _doc,
    _docs_text,
    _source,
    _stage_outputs,
    _weighted_config,
    _weighted_equal_voice,
    _weighting,
)
from tests.unit.test_ws6d_d4b_cce_integration import (
    _AUTHORISED_CCE,
    _EV_MAJORITY,
    _PROJECTION_VERDICT,
    _both,
    _cce_only,
    _sdoc,
)
from tests.unit.test_ws6d_d5_multiround_deliberation import (
    _ARB_THREE_MEMBER_BODY,
    _CHAIR_TWO_MEMBER_BODY,
    _RoundRoutedPersonaExecutor,
    _appointed_arbiter,
    _arbiter_payload,
    _bounded,
    _chairman,
)

from chorais.runtime.accepted_output_journal import (
    AcceptedOutputJournal,
    CollectiveOutcomeRecord,
    JournalConflictError,
    _digest,
    _provenance_chain_digest,
    journals_for_execution_id,
    release_execution,
)
from chorais.runtime.institutional_provenance import (
    INSTITUTIONAL_PROVENANCE_SCHEMA_VERSION,
    build_institutional_provenance_chain,
    chain_digest,
    classify_absence,
    node_ids_by_kind,
    trace_backward,
    trace_forward,
    validate_chain,
    verify_chain_digest,
)
from chorais.runtime.replay_contract import (
    AcceptedOutputCarriage,
    AcceptedOutputSelection,
    CollectiveOutcomeSelection,
    ReplayFailureType,
    ReplayMismatchDomain,
    ScenaOutcome,
)
from chorais.runtime.replay_harness import (
    DEFAULT_REPLAY_ARTIFACT_REGISTRY,
    replay_scena,
)


# ---------------------------------------------------------------------------
# Shared module helpers
# ---------------------------------------------------------------------------

def _minimal_outcome(**overrides):
    """A minimal valid ``ws6d-collective-outcome`` payload."""
    outcome = {
        "schema_version": "ws6d-collective-outcome:1.0",
        "decision_status": "DECIDED",
        "decision": {"reached": True, "value_present": True},
        "resolution": {
            "strategy": "highest_rank_to_typed_decision",
            "result": "resolved",
        },
    }
    outcome.update(overrides)
    return outcome


def _minimal_round_provenance() -> dict:
    return {
        "evaluations": {
            "cce": {"evaluated": False},
            "equal_voice": {"evaluated": False},
        }
    }


def _minimal_cluster_provenance() -> dict:
    return {
        "cluster": {"name": "C", "version": "1.0.0"},
        "source": "authored",
        "member_statuses": {},
    }


def _minimal_chain(
    execution_id="trace:CompExec",
    stage_id="stage_Deliberate",
    decision_mode="both",
    outcome=None,
):
    return build_institutional_provenance_chain(
        execution_id=execution_id,
        stage_id=stage_id,
        decision_mode=decision_mode,
        outcome=outcome if outcome is not None else _minimal_outcome(),
        round_provenance=_minimal_round_provenance(),
        cluster_provenance=_minimal_cluster_provenance(),
        member_records=[],
    )


def _outcome_record(
    execution_id="trace:CompExec",
    stage_id="stage_Deliberate",
    decision_mode="both",
    outcome=None,
    chain=None,
    record_version=1,
):
    outcome = outcome if outcome is not None else _minimal_outcome()
    if chain is None:
        chain = _minimal_chain(
            execution_id=execution_id,
            stage_id=stage_id,
            decision_mode=decision_mode,
            outcome=outcome,
        )
    return CollectiveOutcomeRecord(
        execution_id=execution_id,
        stage_id=stage_id,
        decision_mode=decision_mode,
        outcome_digest=_digest(outcome),
        outcome=outcome,
        round_provenance=_minimal_round_provenance(),
        record_version=record_version,
        provenance=chain,
        provenance_digest=chain_digest(chain),
    )


def _fake_member_record(
    member_id="Analyst",
    invocation_index=0,
    output_index=0,
    persona_name="Analyst",
    persona_version="1.0.0",
    provider="mock-llm",
    model="mock-model",
    governance="ungoverned",
    materialisation="structured",
    output_digest="d" * 64,
    authored_alias=None,
):
    return SimpleNamespace(
        member_id=member_id,
        invocation_index=invocation_index,
        output_index=output_index,
        persona_name=persona_name,
        persona_version=persona_version,
        provider=provider,
        model=model,
        governance=governance,
        materialisation=materialisation,
        output_digest=output_digest,
        authored_alias=authored_alias,
    )


def _node_by_id(chain, node_id):
    for node in chain["nodes"]:
        if node["id"] == node_id:
            return node
    raise AssertionError(f"node {node_id!r} not present in chain")


def _edges_from(chain, source, relation=None):
    return [
        edge
        for edge in chain["edges"]
        if edge["from"] == source
        and (relation is None or edge["relation"] == relation)
    ]


def _edges_to(chain, target, relation=None):
    return [
        edge
        for edge in chain["edges"]
        if edge["to"] == target
        and (relation is None or edge["relation"] == relation)
    ]


def _assert_valid_chain(test, record):
    """D6 provenance integrity assertion: the record's chain validates and
    its recorded digest verifies under the accepted convention."""
    test.assertIsNotNone(record.provenance)
    test.assertEqual(
        record.provenance.get("schema_version"),
        INSTITUTIONAL_PROVENANCE_SCHEMA_VERSION,
    )
    test.assertEqual(validate_chain(record.provenance), [])
    test.assertTrue(verify_chain_digest(record.provenance, record.provenance_digest))
    test.assertEqual(chain_digest(record.provenance), record.provenance_digest)


# ---------------------------------------------------------------------------
# OR-F02 authored source: prior-stage reference consumed by the cluster
# ---------------------------------------------------------------------------

_OR_F02_BODY = """\
persona > cognition Seed@1.0.0 {
  description: "WS6-D D6 upstream seed persona."
  reasoning_modality: "analytical"
}

persona > config Seed@1.0.0 {
  io_schema {
    outputs {
      fields {
        summary: "string"
      }
    }
  }
}

persona > cognition Analyst@1.0.0 {
  description: "WS6-D D6 provenance persona (first seat)."
  reasoning_modality: "analytical"
}

persona > config Analyst@1.0.0 {
  io_schema {
    outputs {
      fields {
        verdict: "string"
        dissent: "list"
      }
    }
  }
}

persona > cognition Skeptic@1.0.0 {
  description: "WS6-D D6 provenance persona (second seat)."
  reasoning_modality: "evaluative"
}

persona > config Skeptic@1.0.0 {
  io_schema {
    outputs {
      fields {
        verdict: "string"
        dissent: "list"
      }
    }
  }
}

cluster > cognition DeliberationCluster@1.0.0 {
  description: "WS6-D D6 provenance cluster."
  reasoning_modality: "adjudicative"
}

cluster > config DeliberationCluster@1.0.0 {
@@DECISION@@
}

scena > D6OR02@1.0 {
  providers {
    mock-llm: {
      provider_id: "mock-llm"
      model: "mock-model"
    }
  }
  stage Prepare : persona {
    Seed(question: "seed")
    goto Deliberate
  }
  stage Deliberate : cluster {
    cluster DeliberationCluster
    persona Analyst(question: "${stages.Prepare.structured.content.summary}")
    persona Skeptic(question: "assess")
    goto End
  }
  stage End {}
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

_OR_F02_SOURCE = _OR_F02_BODY.replace(
    "@@DECISION@@",
    _decision_config(_weighted_config(("Analyst: 1", "Skeptic: 1"))),
)


# ---------------------------------------------------------------------------
# Journal cleanup (execution-scoped journals only; component journals are
# constructed directly and need no release)
# ---------------------------------------------------------------------------

class _D6JournalCleanupMixin:
    """Release every execution journal created by a test (EMJ-S07 contract)
    and provide the shared D6 run/journal/outcome helpers."""

    def setUp(self) -> None:
        super().setUp()
        self._scena_ids: list[str] = []
        self._last_spy: _RoundRoutedPersonaExecutor | None = None
        self._registry_snapshot: tuple[dict, dict] | None = None

    def run_scena(
        self,
        scena_id: str,
        body: str,
        decision: str,
        outputs: dict,
        *,
        refuse=(),
        refuse_from_round=None,
    ):
        self._scena_ids.append(scena_id)
        self._last_spy = _RoundRoutedPersonaExecutor(
            outputs,
            refuse=refuse,
            refuse_from_round=refuse_from_round,
        )
        return run_mirror(
            _source(scena_id, body, decision=decision),
            filename=f"{scena_id.lower()}.chord",
            spy=self._last_spy,
        )

    def journal_for(self, scena_id: str) -> AcceptedOutputJournal:
        journals = journals_for_execution_id(f"trace:{scena_id}")
        self.assertEqual(
            len(journals), 1, f"expected exactly one journal for trace:{scena_id}"
        )
        return journals[0]

    def first_outcome(self, scena_id: str, decision_mode=None) -> CollectiveOutcomeRecord:
        journal = self.journal_for(scena_id)
        records = journal.collective_outcomes()
        self.assertEqual(
            len(records), 1, f"expected exactly one collective record for {scena_id}"
        )
        record = records[0]
        if decision_mode is not None:
            self.assertEqual(record.decision_mode, decision_mode)
        return record

    def tearDown(self) -> None:
        for scena_id in self._scena_ids:
            release_execution(f"trace:{scena_id}")
        self._scena_ids.clear()
        super().tearDown()


# ===========================================================================
# A-class: journal provenance contract (D6-01, D6-12..D6-14 component layer)
# ===========================================================================

class TestWs6dD6JournalProvenanceContract(unittest.TestCase):
    """CollectiveOutcomeRecord provenance carriage contract (component)."""

    def test_a01_write_verify_and_digest_convention(self) -> None:
        """A1/D6-01: a provenance-carrying collective record writes, reads
        back and verifies — record_version 1, provenance_digest equals the
        chain_digest convention AND the chain's self-describing integrity
        digest, outcome_digest equals the canonical payload digest."""
        journal = AcceptedOutputJournal("trace:D6A1")
        record = _outcome_record(execution_id="trace:D6A1")
        self.assertEqual(record.record_version, 1)
        stored = journal.record_collective_outcome(record)
        self.assertEqual(stored.execution_id, "trace:D6A1")
        self.assertEqual(stored.stage_id, "stage_Deliberate")
        self.assertEqual(stored.decision_mode, "both")
        self.assertEqual(stored.outcome_digest, _digest(record.outcome))
        self.assertEqual(
            stored.provenance_digest,
            chain_digest(record.provenance),
        )
        self.assertEqual(
            record.provenance["integrity"]["digest"],
            chain_digest(record.provenance),
        )
        self.assertTrue(journal.verify_collective_outcome_integrity(stored))
        found = journal.lookup_collective_outcome("stage_Deliberate", "both")
        self.assertIsNotNone(found)
        self.assertEqual(found.outcome_digest, record.outcome_digest)
        self.assertEqual(found.provenance_digest, record.provenance_digest)
        all_records = journal.collective_outcomes()
        self.assertEqual(len(all_records), 1)

    def test_a02_provenance_without_digest_fails(self) -> None:
        """A2: provenance without a provenance_digest is rejected as a
        mandatory-field violation at write time."""
        journal = AcceptedOutputJournal("trace:D6A2")
        record = _outcome_record(execution_id="trace:D6A2")
        broken = replace(record, provenance_digest=None)
        with self.assertRaises(ValueError) as ctx:
            journal.record_collective_outcome(broken)
        self.assertIn("mandatory", str(ctx.exception))

    def test_a03_wrong_provenance_digest_fails(self) -> None:
        """A3: a provenance_digest that does not match the carried chain is
        rejected at write time (never accepted on trust)."""
        journal = AcceptedOutputJournal("trace:D6A3")
        record = _outcome_record(execution_id="trace:D6A3")
        broken = replace(record, provenance_digest="a" * 64)
        with self.assertRaises(ValueError):
            journal.record_collective_outcome(broken)

    def test_a04_duplicate_and_conflict_contract(self) -> None:
        """A4/D6-14: an identical duplicate is idempotent; the same identity
        with a differing outcome digest or a differing provenance digest is
        a loud JournalConflictError — never a silent overwrite."""
        journal = AcceptedOutputJournal("trace:D6A4")
        record = _outcome_record(execution_id="trace:D6A4")
        first = journal.record_collective_outcome(record)
        second = journal.record_collective_outcome(record)
        self.assertEqual(first.outcome_digest, second.outcome_digest)
        self.assertEqual(first.provenance_digest, second.provenance_digest)
        # Differing OUTCOME under the same identity conflicts.
        other_outcome = _minimal_outcome(decision_status="VETOED")
        other_record = _outcome_record(
            execution_id="trace:D6A4", outcome=other_outcome
        )
        with self.assertRaises(JournalConflictError):
            journal.record_collective_outcome(other_record)
        # Differing PROVENANCE under the same identity conflicts. The variant
        # chain still passes write-time verification because the digest
        # convention strips the (stale) self-describing integrity block.
        modified_chain = copy.deepcopy(record.provenance)
        modified_chain["nodes"][0]["mutation_marker"] = "x"
        conflict_record = CollectiveOutcomeRecord(
            execution_id="trace:D6A4",
            stage_id="stage_Deliberate",
            decision_mode="both",
            outcome_digest=record.outcome_digest,
            outcome=dict(record.outcome),
            round_provenance=dict(record.round_provenance),
            provenance=modified_chain,
            provenance_digest=chain_digest(modified_chain),
        )
        self.assertEqual(
            _provenance_chain_digest(modified_chain), chain_digest(modified_chain)
        )
        with self.assertRaises(JournalConflictError):
            journal.record_collective_outcome(conflict_record)

    def test_a05_tamper_detection_split(self) -> None:
        """A5/D6-12: payload tampering fails journal integrity; an
        integrity-block-ONLY tamper still passes the journal digest check
        (the block is stripped by the convention) but fails the chain
        digest verification — the two layers are independently attributed."""
        journal = AcceptedOutputJournal("trace:D6A5")
        record = _outcome_record(execution_id="trace:D6A5")
        journal.record_collective_outcome(record)
        key = ("trace:D6A5", "stage_Deliberate", "both")
        # Payload tamper (digest no longer matches).
        journal._collective_outcomes[key] = replace(
            record, outcome={**record.outcome, "decision_status": "VETOED"}
        )
        self.assertFalse(journal.verify_collective_outcome_integrity(record))
        # Integrity-block-only tamper.
        tampered_chain = {
            **record.provenance,
            "integrity": {"algorithm": "sha256", "digest": "f" * 64},
        }
        journal._collective_outcomes[key] = replace(
            record, provenance=tampered_chain
        )
        self.assertTrue(journal.verify_collective_outcome_integrity(record))
        self.assertFalse(
            verify_chain_digest(tampered_chain, record.provenance_digest)
        )

    def test_a06_deep_copy_isolation(self) -> None:
        """A6: mutating a returned record's payload or chain — or the
        caller's original — never reaches the stored record (EMJ-S05
        isolation, extended to provenance)."""
        journal = AcceptedOutputJournal("trace:D6A6")
        record = _outcome_record(execution_id="trace:D6A6")
        stored = journal.record_collective_outcome(record)
        stored.outcome["decision_status"] = "MUTATED"
        stored.provenance["nodes"][0]["id"] = "MUTATED"
        record.outcome["decision_status"] = "CALLER_MUTATED"
        refetched = journal.lookup_collective_outcome("stage_Deliberate", "both")
        self.assertEqual(refetched.outcome["decision_status"], "DECIDED")
        self.assertNotEqual(refetched.provenance["nodes"][0]["id"], "MUTATED")
        self.assertTrue(journal.verify_collective_outcome_integrity(refetched))

    def test_a07_missing_record_fails_explicitly(self) -> None:
        """A7/D6-13: a missing record verifies False and looks up None —
        absence is explicit, never fabricated."""
        journal = AcceptedOutputJournal("trace:D6A7")
        record = _outcome_record(execution_id="trace:D6A7")
        self.assertFalse(journal.verify_collective_outcome_integrity(record))
        self.assertIsNone(journal.lookup_collective_outcome("stage_Deliberate", "both"))

    def test_a08_legacy_record_without_provenance(self) -> None:
        """A8/D6-15 (component layer): a pre-D6 record with provenance=None
        remains valid and verifiable — no mandatory institutional fields are
        imposed on legacy records."""
        journal = AcceptedOutputJournal("trace:D6A8")
        outcome = _minimal_outcome()
        record = CollectiveOutcomeRecord(
            execution_id="trace:D6A8",
            stage_id="stage_Deliberate",
            decision_mode="both",
            outcome_digest=_digest(outcome),
            outcome=outcome,
            round_provenance=_minimal_round_provenance(),
        )
        stored = journal.record_collective_outcome(record)
        self.assertIsNone(stored.provenance)
        self.assertIsNone(stored.provenance_digest)
        self.assertTrue(journal.verify_collective_outcome_integrity(stored))

    def test_a09_execution_scope_guard(self) -> None:
        """A9: a record whose execution identity does not match the
        journal's scope is rejected before any other check."""
        journal = AcceptedOutputJournal("trace:D6A9")
        record = _outcome_record(execution_id="trace:OtherExecution")
        with self.assertRaises(ValueError) as ctx:
            journal.record_collective_outcome(record)
        self.assertIn("execution identity mismatch", str(ctx.exception))


# ===========================================================================
# B-class: chain builder component contract (ORIGIN gates, component layer)
# ===========================================================================

class TestWs6dD6ChainBuilder(unittest.TestCase):
    """build_institutional_provenance_chain component contract."""

    def test_b01_minimal_chain_exact_shape(self) -> None:
        """B1/D6-01/ORIGIN04/05: the minimal chain (no member records) has
        the exact six-node origin/governance/evaluation/outcome skeleton,
        three edges, validates cleanly and carries a self-verifying digest.
        The outcome node preserves decision-mode, resolution and decision
        provenance; the authored-cluster origin preserves cluster identity."""
        chain = _minimal_chain()
        self.assertEqual(
            {node["id"] for node in chain["nodes"]},
            {
                "origin:calling-scena",
                "origin:authored-cluster",
                "governance:member-admission",
                "evaluation:cce",
                "evaluation:equal_voice",
                "outcome:stage_Deliberate:both",
            },
        )
        self.assertEqual(
            {(e["from"], e["to"], e["relation"]) for e in chain["edges"]},
            {
                ("origin:calling-scena", "origin:authored-cluster", "produced"),
                ("evaluation:cce", "outcome:stage_Deliberate:both", "contributed_to"),
                (
                    "evaluation:equal_voice",
                    "outcome:stage_Deliberate:both",
                    "contributed_to",
                ),
            },
        )
        self.assertEqual(validate_chain(chain), [])
        self.assertTrue(verify_chain_digest(chain, chain_digest(chain)))
        outcome_node = _node_by_id(chain, "outcome:stage_Deliberate:both")
        self.assertEqual(outcome_node["kind"], "decision_outcome")
        self.assertEqual(outcome_node["decision_status"], "DECIDED")
        self.assertEqual(outcome_node["decision_mode"], "both")
        self.assertEqual(outcome_node["execution_id"], "trace:CompExec")
        self.assertEqual(outcome_node["stage_id"], "stage_Deliberate")
        self.assertEqual(
            outcome_node["resolution_strategy"], "highest_rank_to_typed_decision"
        )
        self.assertTrue(outcome_node["decision_reached"])
        self.assertTrue(outcome_node["value_present"])
        authored = _node_by_id(chain, "origin:authored-cluster")
        self.assertEqual(authored["cluster_name"], "C")
        self.assertEqual(authored["cluster_version"], "1.0.0")
        self.assertEqual(authored["source"], "authored")
        governance = _node_by_id(chain, "governance:member-admission")
        self.assertEqual(governance["member_statuses"], {})

    def test_b02_validation_rejections(self) -> None:
        """B2/D6-12: every structural violation is explicitly rejected —
        unknown schema version, duplicate node ids, unknown kinds, unknown
        evidence classes, unknown relations, dangling edges, cycles and
        absence nodes that over-claim availability."""
        base = _minimal_chain()
        cases = {
            "schema_version": ({**base, "schema_version": "bogus-schema"}, "schema_version"),
            "duplicate node id": (
                {**base, "nodes": [*base["nodes"], dict(base["nodes"][0])]},
                "duplicate node id",
            ),
            "unknown kind": (
                {
                    **base,
                    "nodes": [
                        *base["nodes"][1:],
                        {**base["nodes"][0], "kind": "speculative_kind"},
                    ],
                },
                "unknown kind",
            ),
            "unknown evidence_class": (
                {
                    **base,
                    "nodes": [
                        *base["nodes"][1:],
                        {**base["nodes"][0], "evidence_class": "speculative"},
                    ],
                },
                "unknown evidence_class",
            ),
            "unknown relation": (
                {
                    **base,
                    "edges": [
                        *base["edges"][1:],
                        {**base["edges"][0], "relation": "bogus_relation"},
                    ],
                },
                "unknown relation",
            ),
            "dangling edge": (
                {
                    **base,
                    "edges": [
                        *base["edges"][1:],
                        {**base["edges"][0], "from": "node:does-not-exist"},
                    ],
                },
                "unknown source node",
            ),
            "cyclic reference": (
                {
                    **base,
                    "edges": [
                        *base["edges"],
                        {
                            "from": "origin:authored-cluster",
                            "to": "origin:calling-scena",
                            "relation": "produced",
                        },
                    ],
                },
                "cyclic reference",
            ),
            "absence over-claim": (
                {
                    **base,
                    "nodes": [
                        *base["nodes"],
                        {
                            **classify_absence(
                                kind="source_absence",
                                member_id="Skeptic",
                                reason="refused",
                            ),
                            "evidence_class": "observed",
                        },
                    ],
                },
                "must carry the unavailable",
            ),
        }
        for label, (chain, expected) in cases.items():
            with self.subTest(case=label):
                violations = validate_chain(chain)
                self.assertTrue(violations, f"expected a violation for {label}")
                self.assertTrue(
                    any(expected in violation for violation in violations),
                    f"{label}: {violations}",
                )

    def test_b03_traces_and_participation(self) -> None:
        """B3/ORIGIN06/08-11: a single-member chain with both evaluations
        evaluated supports forward tracing from the provider origin to the
        outcome, backward tracing from the outcome to every origin EXCEPT the
        registry definition identity (downstream definition evidence, never
        claim origin — §3.2), an empty forward trace from the outcome, kind
        queries and provider/model attribution where the record evidences it."""
        chain = build_institutional_provenance_chain(
            execution_id="trace:D6B3",
            stage_id="stage_Deliberate",
            decision_mode="both",
            outcome=_minimal_outcome(
                agreement={
                    "procedure": "weighted_majority",
                    "agreement_threshold": 0.5,
                    "weighting_policy": "explicit_member_weights",
                    "dissent_ratio": 0.0,
                    "veto_status": "none",
                }
            ),
            round_provenance={
                "evaluations": {
                    "cce": {"evaluated": True},
                    "equal_voice": {"evaluated": True},
                }
            },
            cluster_provenance=_minimal_cluster_provenance(),
            member_records=[_fake_member_record()],
        )
        self.assertEqual(len(chain["nodes"]), 9)
        self.assertEqual(validate_chain(chain), [])
        self.assertTrue(verify_chain_digest(chain, chain_digest(chain)))
        # Forward from the provider response reaches the contribution, both
        # evaluations, the registry definition identity and the outcome.
        self.assertEqual(
            trace_forward(chain, "provider-response:0:0"),
            [
                "contribution:Analyst:0:0",
                "evaluation:cce",
                "evaluation:equal_voice",
                "outcome:stage_Deliberate:both",
                "registry-object:Analyst:1.0.0",
            ],
        )
        # ORIGIN06: provider/model attribution is recorded where evidenced —
        # the fake record carries both, so both node classes carry them.
        provider_node = _node_by_id(chain, "provider-response:0:0")
        self.assertEqual(provider_node["provider"], "mock-llm")
        self.assertEqual(provider_node["model"], "mock-model")
        contribution = _node_by_id(chain, "contribution:Analyst:0:0")
        self.assertEqual(contribution["provider"], "mock-llm")
        self.assertEqual(contribution["model"], "mock-model")
        # The recorded outcome is terminal: nothing downstream of it.
        self.assertEqual(trace_forward(chain, "outcome:stage_Deliberate:both"), [])
        # Backward from the outcome reaches every evidencing node EXCEPT the
        # registry definition identity (downstream of the contribution via
        # resolved_from, so backward traversal never reaches it).
        self.assertEqual(
            trace_backward(chain, "outcome:stage_Deliberate:both"),
            [
                "contribution:Analyst:0:0",
                "evaluation:cce",
                "evaluation:equal_voice",
                "governance:member-admission",
                "origin:authored-cluster",
                "origin:calling-scena",
                "provider-response:0:0",
            ],
        )
        self.assertEqual(
            node_ids_by_kind(chain, "member_output"), ["contribution:Analyst:0:0"]
        )
        self.assertEqual(
            node_ids_by_kind(chain, "provider_response"), ["provider-response:0:0"]
        )
        self.assertEqual(
            node_ids_by_kind(chain, "governance_decision"),
            ["governance:member-admission"],
        )
        ev_node = _node_by_id(chain, "evaluation:equal_voice")
        self.assertEqual(ev_node["procedure"], "weighted_majority")
        self.assertEqual(ev_node["weighting_policy"], "explicit_member_weights")
        self.assertEqual(ev_node["dissent_ratio"], 0.0)
        self.assertEqual(ev_node["veto_status"], "none")

    def test_b04_classify_absence(self) -> None:
        """B4/ORIGIN12: absence nodes are explicitly classified as
        unavailable evidence with member- or reason-derived identity, never
        fabricated sources; unknown kinds are rejected; a valid absence node
        embeds into a validating chain."""
        node = classify_absence(
            kind="source_absence", member_id="Skeptic", reason="refused"
        )
        self.assertEqual(node["id"], "absence:Skeptic")
        self.assertEqual(node["kind"], "source_absence")
        self.assertEqual(node["evidence_class"], "unavailable")
        reason_node = classify_absence(
            kind="source_absence", member_id=None, reason="no_evidence"
        )
        self.assertEqual(reason_node["id"], "absence:no_evidence")
        with self.assertRaises(ValueError):
            classify_absence(kind="bogus_kind", member_id="x", reason="y")
        chain = _minimal_chain()
        chain["nodes"].append(node)
        self.assertEqual(validate_chain(chain), [])


# ===========================================================================
# OR-F01..OR-F12: authored provenance fixtures (D6-01..D6-08, ORIGIN gates)
# ===========================================================================

class TestWs6dD6InstitutionalProvenance(_D6JournalCleanupMixin, unittest.TestCase):
    """Authored end-to-end provenance fixtures."""

    def test_or_f01_both_decided_full_chain(self) -> None:
        """OR-F01/D6-01/06/07/ORIGIN04/09: a three-member Both-mode DECIDED
        outcome produces a 15-node/21-edge chain with contributions, provider
        responses, registry identities, governance admission, BOTH
        evaluations and the recorded outcome; the calling Scena consumes the
        typed outcome (D6-16) and the record verifies end-to-end."""
        result = self.run_scena(
            "D6OR01",
            _THREE_MEMBER_BODY,
            _both(_EV_MAJORITY, _AUTHORISED_CCE, _PROJECTION_VERDICT),
            {
                "Analyst": _sdoc("ship", 0.9),
                "Skeptic": _sdoc("ship", 0.8),
                "Echo": _sdoc("hold", 0.2),
            },
        )
        self.assertEqual(result.status, "terminated")
        # D6-16: the typed collective outcome is addressable by the caller.
        self.assertEqual(
            _stage_outputs(result)["collective_outcome"]["decision_status"],
            "DECIDED",
        )
        record = self.first_outcome("D6OR01", decision_mode="both")
        self.assertEqual(record.outcome["decision_status"], "DECIDED")
        self.assertEqual(record.outcome["decision"]["value"], "ship")
        _assert_valid_chain(self, record)
        chain = record.provenance
        self.assertEqual(len(chain["nodes"]), 15)
        self.assertEqual(len(chain["edges"]), 21)
        self.assertEqual(
            Counter(node["kind"] for node in chain["nodes"]),
            Counter(
                {
                    "member_output": 3,
                    "provider_response": 3,
                    "registry_object": 3,
                    "evaluation": 2,
                    "governance_decision": 1,
                    "authored_chord_input": 1,
                    "calling_scena_input": 1,
                    "decision_outcome": 1,
                }
            ),
        )
        self.assertEqual(
            Counter(edge["relation"] for edge in chain["edges"]),
            Counter(
                {
                    "evaluated": 6,
                    "produced": 4,
                    "resolved_from": 3,
                    "governed": 3,
                    "consumed": 3,
                    "contributed_to": 2,
                }
            ),
        )
        # Registry nodes are downstream DEFINITION identity: backward tracing
        # from the outcome excludes them and forward tracing from them is
        # empty (a Registry object never establishes claim origin — §3.2).
        backward = trace_backward(chain, "outcome:stage_Deliberate:both")
        # 15 nodes − 3 downstream registry definition nodes − the outcome
        # itself = 11 reachable evidence nodes.
        self.assertEqual(len(backward), 11)
        self.assertFalse(
            [node_id for node_id in backward if node_id.startswith("registry-object:")]
        )
        self.assertEqual(
            trace_forward(chain, "registry-object:Analyst:1.0.0"), []
        )

    def test_or_f02_prior_stage_origin(self) -> None:
        """OR-F02/ORIGIN01/02: a prior-stage output consumed by a cluster
        member. QUALIFICATION (recorded): the authored pathway never delivers
        binding_resolved events to the collective boundary (probe evidence:
        stage_events is empty), so the authored half asserts the explicit
        ABSENCE of prior-stage nodes and the event-driven construction is
        evidenced at component level with a synthetic binding_resolved."""
        self._scena_ids.append("D6OR02")
        self._last_spy = _RoundRoutedPersonaExecutor(
            {
                "Seed": json.dumps({"summary": "seed text"}),
                "Analyst": _doc("ship"),
                "Skeptic": _doc("hold"),
            }
        )
        result = run_mirror(_OR_F02_SOURCE, filename="d6or02.chord", spy=self._last_spy)
        self.assertEqual(result.status, "terminated")
        record = self.first_outcome("D6OR02", decision_mode="equal_voice")
        _assert_valid_chain(self, record)
        # Authored half: no prior-stage node reaches the boundary.
        self.assertEqual(
            node_ids_by_kind(record.provenance, "prior_stage_output"), []
        )
        # Component half: a binding_resolved event yields an attributable
        # prior-stage origin consumed by the linked member invocation.
        chain = build_institutional_provenance_chain(
            execution_id="trace:D6OR02C",
            stage_id="stage_Deliberate",
            decision_mode="equal_voice",
            outcome=_minimal_outcome(),
            round_provenance=_minimal_round_provenance(),
            cluster_provenance=_minimal_cluster_provenance(),
            member_records=[_fake_member_record(invocation_index=0)],
            stage_events=[
                {
                    "event_kind": "binding_resolved",
                    "metadata": {
                        "reference": "stages.Prepare.result",
                        "root": "stages",
                        "invocation_index": 0,
                        "identity_source": "plan",
                        "authored_stage_ref": "Prepare",
                        "plan_stage_id": "stage_Prepare",
                    },
                }
            ],
        )
        self.assertEqual(validate_chain(chain), [])
        prior_ids = node_ids_by_kind(chain, "prior_stage_output")
        self.assertEqual(prior_ids, ["prior-stage-output:stages.Prepare.result"])
        prior_node = _node_by_id(chain, "prior-stage-output:stages.Prepare.result")
        self.assertEqual(prior_node["reference"], "stages.Prepare.result")
        self.assertEqual(prior_node["identity_mapping"]["identity_source"], "plan")
        self.assertEqual(
            _edges_from(
                chain, "prior-stage-output:stages.Prepare.result", "consumed"
            ),
            [{"from": "prior-stage-output:stages.Prepare.result", "to": "contribution:Analyst:0:0", "relation": "consumed"}],
        )

    def test_or_f03_tool_origin(self) -> None:
        """OR-F03/ORIGIN01/02 (component): a tool_result event produces an
        attributable tool-origin node consumed by the member invocation."""
        chain = build_institutional_provenance_chain(
            execution_id="trace:D6OR03",
            stage_id="stage_Deliberate",
            decision_mode="both",
            outcome=_minimal_outcome(),
            round_provenance=_minimal_round_provenance(),
            cluster_provenance=_minimal_cluster_provenance(),
            member_records=[_fake_member_record(invocation_index=0)],
            stage_events=[
                {
                    "event_kind": "tool_result",
                    "metadata": {"tool_id": "search", "invocation_index": 0},
                }
            ],
        )
        self.assertEqual(validate_chain(chain), [])
        self.assertEqual(
            node_ids_by_kind(chain, "tool_output"), ["tool-output:search:0"]
        )
        tool_node = _node_by_id(chain, "tool-output:search:0")
        self.assertEqual(tool_node["tool_id"], "search")
        self.assertEqual(
            _edges_from(chain, "tool-output:search:0", "produced"),
            [
                {
                    "from": "tool-output:search:0",
                    "to": "contribution:Analyst:0:0",
                    "relation": "produced",
                }
            ],
        )

    def test_or_f04_provider_attribution(self) -> None:
        """OR-F04/ORIGIN03/04/06/12: a weighted Equal-Voice decided outcome
        carries provider attribution on both the provider-response and
        contribution nodes, per-document output digests and stable
        accepted-output origin references. The dispatch pathway of this
        fixture evidences no model identity, so the chain records NO model —
        attribution is never fabricated (ORIGIN06 is evidenced where the
        record carries it, at component level in B3)."""
        result = self.run_scena(
            "D6OR04",
            _TWO_MEMBER_BODY,
            _weighted_config(("Analyst: 1", "Skeptic: 1")),
            {"Analyst": _doc("ship"), "Skeptic": _doc("ship", ["minor"])},
        )
        self.assertEqual(result.status, "terminated")
        record = self.first_outcome("D6OR04", decision_mode="equal_voice")
        self.assertEqual(record.outcome["decision_status"], "DECIDED")
        _assert_valid_chain(self, record)
        chain = record.provenance
        provider_nodes = [
            _node_by_id(chain, node_id)
            for node_id in node_ids_by_kind(chain, "provider_response")
        ]
        self.assertEqual(len(provider_nodes), 2)
        for node in provider_nodes:
            self.assertEqual(node["provider"], "mock-llm")
            self.assertNotIn("model", node)
            self.assertEqual(len(node["output_digest"]), 64)
        contributions = [
            _node_by_id(chain, node_id)
            for node_id in node_ids_by_kind(chain, "member_output")
        ]
        self.assertEqual(len(contributions), 2)
        for node in contributions:
            self.assertIn(node["persona_name"], ("Analyst", "Skeptic"))
            self.assertEqual(node["persona_version"], "1.0.0")
            self.assertEqual(node["provider"], "mock-llm")
            self.assertNotIn("model", node)
            self.assertTrue(node["origin_reference"].startswith("accepted-output:"))
        digests = {node["output_digest"] for node in contributions}
        self.assertEqual(len(digests), 2)

    def test_or_f05_multi_output_member(self) -> None:
        """OR-F05/ORIGIN07: a multi-document member produces DISTINCT
        attributable contributions per output index — separate digests,
        separate origin references, separate provider responses — without
        multiplying the member's single participation unit (INV-M1)."""
        result = self.run_scena(
            "D6OR05",
            _EXPLORER_BODY,
            _weighted_config(("Explorer: 2", "Analyst: 1")),
            {
                # _docs_text takes RAW document dicts (the accepted R-28
                # carriage serialises them itself); distinct dissent lists
                # give distinct per-document digests under one verdict.
                "Explorer": _docs_text(
                    [{"verdict": "ship", "dissent": []},
                     {"verdict": "ship", "dissent": ["minor"]}]
                ),
                "Analyst": _doc("ship"),
            },
        )
        self.assertEqual(result.status, "terminated")
        record = self.first_outcome("D6OR05", decision_mode="equal_voice")
        self.assertEqual(record.outcome["decision_status"], "DECIDED")
        _assert_valid_chain(self, record)
        chain = record.provenance
        explorer_ids = node_ids_by_kind(chain, "member_output")
        self.assertIn("contribution:Explorer:1:0", explorer_ids)
        self.assertIn("contribution:Explorer:1:1", explorer_ids)
        first = _node_by_id(chain, "contribution:Explorer:1:0")
        second = _node_by_id(chain, "contribution:Explorer:1:1")
        self.assertEqual(first["output_index"], 0)
        self.assertEqual(second["output_index"], 1)
        self.assertNotEqual(first["output_digest"], second["output_digest"])
        self.assertTrue(first["origin_reference"].endswith(":0"))
        self.assertTrue(second["origin_reference"].endswith(":1"))
        self.assertIn("provider-response:1:0", node_ids_by_kind(chain, "provider_response"))
        self.assertIn("provider-response:1:1", node_ids_by_kind(chain, "provider_response"))
        # Both documents participate in the equal-voice evaluation evidence.
        self.assertEqual(
            len(_edges_from(chain, "contribution:Explorer:1:0", "evaluated")), 1
        )
        self.assertEqual(
            len(_edges_from(chain, "contribution:Explorer:1:1", "evaluated")), 1
        )
        self.assertEqual(
            len(_edges_to(chain, "contribution:Explorer:1:0", "governed")), 1
        )
        self.assertEqual(
            len(_edges_to(chain, "contribution:Explorer:1:1", "governed")), 1
        )

    def test_or_f06_round_identity_and_revision(self) -> None:
        """OR-F06/D6-02/03/ORIGIN05: a two-round bounded deliberation
        preserves zero-based round identity, records the member revision as a
        NEW attributable node linked by ``revised_from`` (the earlier
        evidence is immutable), links each round's participating
        contributions by evidence-derived pairing and keeps the static
        member's digest reproducible across rounds."""
        result = self.run_scena(
            "D6OR06",
            _TWO_MEMBER_BODY,
            _collective_decision(
                'mode: "equal_voice"',
                _weighted_equal_voice(_weighting("Analyst: 1", "Skeptic: 1")),
                _bounded(3),
            ),
            {
                "Analyst": _doc("hold"),
                "Skeptic": [_doc("ship"), _doc("hold")],
            },
        )
        self.assertEqual(result.status, "terminated")
        record = self.first_outcome("D6OR06", decision_mode="equal_voice")
        self.assertEqual(record.outcome["decision_status"], "DECIDED")
        deliberation = record.outcome["deliberation"]
        self.assertEqual(deliberation["rounds_executed"], 2)
        _assert_valid_chain(self, record)
        chain = record.provenance
        self.assertEqual(
            node_ids_by_kind(chain, "deliberation_round"), ["round:0", "round:1"]
        )
        round_0 = _node_by_id(chain, "round:0")
        round_1 = _node_by_id(chain, "round:1")
        self.assertEqual(round_0["round_index"], 0)
        self.assertEqual(round_0["decision_status"], "DEADLOCK")
        self.assertEqual(round_1["round_index"], 1)
        self.assertEqual(round_1["decision_status"], "DECIDED")
        # Revision attribution: distinct per-round contributions per member,
        # linked later -> earlier by revised_from; the Skeptic revision carries
        # a distinct digest while the static Analyst digest is reproducible.
        analyst_ids = [
            node_id
            for node_id in node_ids_by_kind(chain, "member_output")
            if node_id.startswith("contribution:Analyst:")
        ]
        skeptic_ids = [
            node_id
            for node_id in node_ids_by_kind(chain, "member_output")
            if node_id.startswith("contribution:Skeptic:")
        ]
        self.assertEqual(len(analyst_ids), 2)
        self.assertEqual(len(skeptic_ids), 2)
        digests = {
            node_id: _node_by_id(chain, node_id)["output_digest"]
            for node_id in analyst_ids + skeptic_ids
        }
        self.assertEqual(digests[analyst_ids[0]], digests[analyst_ids[1]])
        self.assertNotEqual(digests[skeptic_ids[0]], digests[skeptic_ids[1]])
        for member_ids in (analyst_ids, skeptic_ids):
            revisions = [
                edge
                for edge in chain["edges"]
                if edge["relation"] == "revised_from"
                and edge["from"] in member_ids
                and edge["to"] in member_ids
            ]
            self.assertEqual(len(revisions), 1, member_ids)
        # Round participation: every member's per-round contribution links to
        # its recorded round (two members x two rounds).
        for round_id in ("round:0", "round:1"):
            self.assertEqual(len(_edges_to(chain, round_id, "evaluated")), 2)
            self.assertEqual(len(_edges_from(chain, round_id, "contributed_to")), 1)

    def test_or_f07_cce_ranking_transformation(self) -> None:
        """OR-F07/D6-06/07/ORIGIN08/09: a CCE-Only decision preserves the
        ranking-to-decision transformation — the cce evaluation is evaluated,
        contributions link to it, the equal_voice evaluation is explicitly
        NOT evaluated, and the outcome node attributes the ranking strategy
        as the decision procedure (ranking evidence, decision authority)."""
        result = self.run_scena(
            "D6OR07",
            _TWO_MEMBER_BODY,
            _cce_only(),
            {"Analyst": _sdoc("ship", 0.9), "Skeptic": _sdoc("hold", 0.2)},
        )
        self.assertEqual(result.status, "terminated")
        record = self.first_outcome("D6OR07", decision_mode="cce_only")
        self.assertEqual(record.outcome["decision_status"], "DECIDED")
        _assert_valid_chain(self, record)
        chain = record.provenance
        cce_node = _node_by_id(chain, "evaluation:cce")
        self.assertTrue(cce_node["evaluated"])
        ev_node = _node_by_id(chain, "evaluation:equal_voice")
        self.assertFalse(ev_node["evaluated"])
        self.assertEqual(
            len(_edges_to(chain, "evaluation:cce", "evaluated")), 2
        )
        self.assertEqual(
            len(_edges_to(chain, "evaluation:equal_voice", "evaluated")), 0
        )
        outcome_node = _node_by_id(chain, "outcome:stage_Deliberate:cce_only")
        self.assertEqual(
            outcome_node["resolution_strategy"], "highest_rank_to_typed_decision"
        )
        self.assertEqual(outcome_node["decision_mode"], "cce_only")

    def test_or_f08_deadlock_non_convergence_provenance(self) -> None:
        """OR-F08/D6-08: a weighted 50/50 DEADLOCK is a valid recorded
        collective outcome whose chain preserves the equal-voice agreement
        evidence (procedure, threshold, weighting policy, dissent, veto) and
        the unresolved reason — no fabricated decision value anywhere."""
        result = self.run_scena(
            "D6OR08",
            _TWO_MEMBER_BODY,
            _weighted_config(("Analyst: 1", "Skeptic: 1")),
            {"Analyst": _doc("ship"), "Skeptic": _doc("hold")},
        )
        self.assertEqual(result.status, "terminated")
        record = self.first_outcome("D6OR08", decision_mode="equal_voice")
        self.assertEqual(record.outcome["decision_status"], "DEADLOCK")
        self.assertFalse(record.outcome["decision"]["reached"])
        self.assertNotIn("value", record.outcome["decision"])
        _assert_valid_chain(self, record)
        chain = record.provenance
        ev_node = _node_by_id(chain, "evaluation:equal_voice")
        self.assertTrue(ev_node["evaluated"])
        self.assertEqual(ev_node["procedure"], "weighted_majority")
        self.assertIn("agreement_threshold", ev_node)
        self.assertEqual(ev_node["weighting_policy"], "explicit_member_weights")
        self.assertIn("dissent_ratio", ev_node)
        self.assertIn("veto_status", ev_node)
        outcome_node = _node_by_id(chain, "outcome:stage_Deliberate:equal_voice")
        self.assertEqual(outcome_node["decision_status"], "DEADLOCK")
        self.assertEqual(outcome_node["reason_code"], "equal_voice_tie")
        self.assertFalse(outcome_node["decision_reached"])
        self.assertFalse(outcome_node["value_present"])
        self.assertEqual(outcome_node["resolution_result"], "unresolved")
        # Single evaluation: no deliberation rounds are recorded.
        self.assertEqual(node_ids_by_kind(chain, "deliberation_round"), [])

    def test_or_f09_chairman_procedural_provenance(self) -> None:
        """OR-F09/D6-04/ORIGIN09: a Chairman's procedural convening is
        attributable — the chairman node carries the authored alias and the
        manage_rounds authority, convenes exactly the continuation round and
        never round 0."""
        result = self.run_scena(
            "D6OR09",
            _CHAIR_TWO_MEMBER_BODY,
            _collective_decision(
                'mode: "equal_voice"',
                _weighted_equal_voice(_weighting("Chair: 2", "Skeptic: 2")),
                _chairman(),
                _bounded(2),
            ),
            {"Analyst": _doc("ship"), "Skeptic": _doc("hold")},
        )
        self.assertEqual(result.status, "terminated")
        record = self.first_outcome("D6OR09", decision_mode="equal_voice")
        self.assertEqual(record.outcome["decision_status"], "CEILING_EXCEEDED")
        _assert_valid_chain(self, record)
        chain = record.provenance
        chairman_ids = node_ids_by_kind(chain, "chairman_action")
        self.assertEqual(chairman_ids, ["chairman:Chair"])
        chairman = _node_by_id(chain, "chairman:Chair")
        self.assertEqual(chairman["authored_alias"], "Chair")
        self.assertEqual(chairman["authority"], "manage_rounds")
        self.assertEqual(chairman["rounds_convened"], [1])
        self.assertEqual(
            _edges_from(chain, "chairman:Chair", "convened"),
            [{"from": "chairman:Chair", "to": "round:1", "relation": "convened"}],
        )
        self.assertEqual(len(_edges_from(chain, "chairman:Chair", "adjudicated")), 0)

    def test_or_f10_arbiter_adjudication_provenance(self) -> None:
        """OR-F10/D6-05/ORIGIN09: an appointed Arbiter's adjudication is
        attributable — appointment identity, authorised conflict permission,
        typed value, recorded rationale and the adjudicated edge to the
        outcome; the deciding round is preserved as MODEL_CONFLICT."""
        result = self.run_scena(
            "D6OR10",
            _ARB_THREE_MEMBER_BODY,
            _collective_decision(
                'mode: "both"',
                _EV_MAJORITY,
                _AUTHORISED_CCE,
                _PROJECTION_VERDICT,
                _appointed_arbiter("resolve_model_conflict"),
            ),
            {
                "Analyst": _sdoc("hold", 0.9),
                "Skeptic": _sdoc("ship", 0.2),
                "Echo": _arbiter_payload(
                    "ship",
                    0.1,
                    rationale="the equal-voice majority verdict stands",
                ),
            },
        )
        self.assertEqual(result.status, "terminated")
        record = self.first_outcome("D6OR10", decision_mode="both")
        self.assertEqual(record.outcome["decision_status"], "DECIDED")
        _assert_valid_chain(self, record)
        chain = record.provenance
        arbiter_ids = node_ids_by_kind(chain, "arbiter_action")
        self.assertEqual(arbiter_ids, ["arbiter:Arb"])
        arbiter = _node_by_id(chain, "arbiter:Arb")
        self.assertEqual(arbiter["authored_alias"], "Arb")
        self.assertEqual(arbiter["authority"], "resolve_conflict")
        self.assertEqual(arbiter["value_type"], "string")
        self.assertEqual(
            arbiter["rationale"], "the equal-voice majority verdict stands"
        )
        self.assertEqual(
            _edges_from(chain, "arbiter:Arb", "adjudicated"),
            [
                {
                    "from": "arbiter:Arb",
                    "to": "outcome:stage_Deliberate:both",
                    "relation": "adjudicated",
                }
            ],
        )
        round_0 = _node_by_id(chain, "round:0")
        self.assertEqual(round_0["decision_status"], "MODEL_CONFLICT")
        self.assertEqual(round_0["termination"], "arbiter_adjudication")
        self.assertEqual(
            len(_edges_from(chain, "chairman:Chair", "convened")), 0
        )

    def test_or_f11_backward_source_trace(self) -> None:
        """OR-F11/ORIGIN10/11: the accepted chain answers the provenance
        questions in BOTH directions — backward from the outcome reaches the
        originating contributions and provider/authoring evidence, and
        forward from a contribution node reaches both the registry definition
        identity and the outcome (a registry node itself is terminal: it
        never establishes claim origin — §3.2)."""
        result = self.run_scena(
            "D6OR11",
            _TWO_MEMBER_BODY,
            _both(_EV_MAJORITY, _AUTHORISED_CCE, _PROJECTION_VERDICT),
            {"Analyst": _sdoc("ship", 0.9), "Skeptic": _sdoc("hold", 0.2)},
        )
        self.assertEqual(result.status, "terminated")
        record = self.first_outcome("D6OR11", decision_mode="both")
        _assert_valid_chain(self, record)
        chain = record.provenance
        backward = trace_backward(chain, "outcome:stage_Deliberate:both")
        self.assertIn("origin:calling-scena", backward)
        self.assertIn("origin:authored-cluster", backward)
        self.assertTrue(
            any(node_id.startswith("contribution:Analyst:") for node_id in backward)
        )
        self.assertTrue(
            any(node_id.startswith("provider-response:") for node_id in backward)
        )
        registry_ids = node_ids_by_kind(chain, "registry_object")
        self.assertEqual(len(registry_ids), 2)
        # Forward from a CONTRIBUTION reaches the registry definition identity
        # and the outcome; the registry node itself is terminal (definition
        # identity, never claim origin).
        contribution_ids = [
            node_id
            for node_id in backward
            if node_id.startswith("contribution:Analyst:")
        ]
        self.assertEqual(len(contribution_ids), 1)
        forward = trace_forward(chain, contribution_ids[0])
        self.assertIn("outcome:stage_Deliberate:both", forward)
        self.assertIn(registry_ids[0], forward)
        self.assertEqual(trace_forward(chain, registry_ids[0]), [])
        # Backward trace NEVER claims the registry as claim origin.
        self.assertNotIn(registry_ids[0], backward)
        self.assertNotIn(registry_ids[1], backward)

    def test_or_f12_refusal_absence_explicit(self) -> None:
        """OR-F12/ORIGIN12: a governance-refused member with no accepted
        output produces an explicit source_absence node (unavailable
        evidence, no_accepted_output_record classification) governed by the
        admission decision — never a fabricated origin."""
        result = self.run_scena(
            "D6OR12",
            _TWO_MEMBER_BODY,
            _weighted_config(("Analyst: 1", "Skeptic: 1")),
            {"Analyst": _doc("ship"), "Skeptic": _doc("hold")},
            refuse=("Skeptic",),
        )
        self.assertEqual(result.status, "terminated")
        record = self.first_outcome("D6OR12", decision_mode="equal_voice")
        self.assertEqual(record.outcome["decision_status"], "DECIDED")
        _assert_valid_chain(self, record)
        chain = record.provenance
        absence_ids = node_ids_by_kind(chain, "source_absence")
        self.assertEqual(absence_ids, ["absence:Skeptic"])
        absence = _node_by_id(chain, "absence:Skeptic")
        self.assertEqual(absence["evidence_class"], "unavailable")
        self.assertEqual(absence["member_alias"], "Skeptic")
        self.assertEqual(absence["status"], "refused")
        self.assertEqual(absence["classification"], "no_accepted_output_record")
        self.assertEqual(
            _edges_to(chain, "absence:Skeptic", "governed"),
            [
                {
                    "from": "governance:member-admission",
                    "to": "absence:Skeptic",
                    "relation": "governed",
                }
            ],
        )
        # The refused member produced no contribution evidence.
        self.assertFalse(
            [
                node_id
                for node_id in node_ids_by_kind(chain, "member_output")
                if node_id.startswith("contribution:Skeptic:")
            ]
        )


# ===========================================================================
# RP-01..RP-08: replay-harness consumption (D6-09..D6-15, D6-10/11)
# ===========================================================================

def _collective_reuse_payload(result):
    for diag in result.diagnostics:
        if diag.code != "replay.journal.collective_outcome_reuse":
            continue
        details = diag.details.get("details")
        assert isinstance(details, str), type(details)
        return json.loads(details)
    return None


class TestWs6dD6CollectiveReplay(_D6JournalCleanupMixin, unittest.TestCase):
    """Replay-harness consumption of CollectiveOutcomeRecord (D6-09 is the
    principal gate: journal lookup alone NEVER satisfies it)."""

    def _replay(
        self,
        journal: AcceptedOutputJournal,
        *,
        stage_id="stage_Deliberate",
        decision_mode="both",
        expected_round_count=None,
        context=None,
        provenance=None,
    ):
        context = context if context is not None else _context()
        provenance = provenance if provenance is not None else _baseline_provenance()
        # Snapshot the artifact registry AFTER context construction (its
        # constructor registers) so replay-time rediscovery is detectable.
        self._registry_snapshot = (
            dict(DEFAULT_REPLAY_ARTIFACT_REGISTRY._effective_ir_by_hash),
            dict(DEFAULT_REPLAY_ARTIFACT_REGISTRY._rge_by_hash),
        )
        carriage = AcceptedOutputCarriage(
            journal=journal,
            collective_outcome_selection=CollectiveOutcomeSelection(
                stage_id=stage_id,
                decision_mode=decision_mode,
                expected_round_count=expected_round_count,
            ),
        )
        return replay_scena(context, provenance, accepted_output_carriage=carriage)

    def _assert_registry_unchanged(self) -> None:
        assert self._registry_snapshot is not None
        self.assertEqual(
            dict(DEFAULT_REPLAY_ARTIFACT_REGISTRY._effective_ir_by_hash),
            self._registry_snapshot[0],
        )
        self.assertEqual(
            dict(DEFAULT_REPLAY_ARTIFACT_REGISTRY._rge_by_hash),
            self._registry_snapshot[1],
        )

    def test_rp01_decided_outcome_replayed(self) -> None:
        """RP-01/D6-09/10/11: the replay harness consumes the accepted
        DECIDED Both-mode record, reconstructs the typed outcome and its
        provenance with structural tokens only, emits exactly one
        collective_outcome_reuse operational event, leaves the provider chain
        untouched and makes ZERO provider calls and ZERO Registry
        rediscovery."""
        result = self.run_scena(
            "D6RP01",
            _THREE_MEMBER_BODY,
            _both(_EV_MAJORITY, _AUTHORISED_CCE, _PROJECTION_VERDICT),
            {
                "Analyst": _sdoc("ship", 0.9),
                "Skeptic": _sdoc("ship", 0.8),
                "Echo": _sdoc("hold", 0.2),
            },
        )
        self.assertEqual(result.status, "terminated")
        journal = self.journal_for("D6RP01")
        record = self.first_outcome("D6RP01", decision_mode="both")
        original = _baseline_provenance()
        replay_result, replay_provenance, _ = self._replay(
            journal, provenance=original
        )
        payload = _collective_reuse_payload(replay_result)
        self.assertIsNotNone(payload, "collective reuse diagnostic must be present")
        identity = payload["identity"]
        self.assertEqual(identity["execution_id"], "trace:D6RP01")
        self.assertEqual(identity["stage_id"], "stage_Deliberate")
        self.assertEqual(identity["decision_mode"], "both")
        self.assertEqual(identity["record_version"], 1)
        integrity = payload["integrity"]
        self.assertEqual(integrity["outcome_digest"], record.outcome_digest)
        self.assertEqual(integrity["decision_status"], "DECIDED")
        self.assertEqual(integrity["provenance_digest"], record.provenance_digest)
        evidence = payload["evidence"]
        self.assertIsNone(evidence["round_count"])
        self.assertEqual(
            evidence["evaluated"], {"cce": True, "equal_voice": True}
        )
        provenance_evidence = payload["provenance"]
        self.assertEqual(provenance_evidence["chain_digest"], record.provenance_digest)
        self.assertEqual(provenance_evidence["node_count"], 15)
        self.assertEqual(provenance_evidence["edge_count"], 21)
        flags = payload["flags"]
        self.assertTrue(flags["reuse"])
        self.assertTrue(flags["governance_revalidated"])
        self.assertTrue(flags["admissibility_allowed"])
        self.assertFalse(flags["provider_reinvocation"])
        self.assertFalse(flags["registry_rediscovery"])
        # Structural tokens only: no raw decision values leak.
        self.assertNotIn("ship", json.dumps(payload))
        self.assertNotIn("hold", json.dumps(payload))
        self.assertEqual(replay_result.final_outcome, ScenaOutcome.SUCCESS)
        self.assertTrue(replay_result.trace_overlay.admissibility_decision)
        codes = _diagnostic_codes(replay_result)
        self.assertFalse(
            [code for code in codes if code.startswith("provider.simulated.")],
            "collective replay must not run the provider simulation",
        )
        self.assertEqual(
            [event.reason for event in replay_provenance.provider_chain.events],
            [event.reason for event in original.provider_chain.events],
            "provider chain must remain the ORIGINAL events",
        )
        reuse_events = [
            event
            for event in replay_provenance.operational_chain.events
            if event.kind == "collective_outcome_reuse"
        ]
        self.assertEqual(len(reuse_events), 1)
        self.assertEqual(
            json.loads(reuse_events[0].details)["identity"]["decision_mode"], "both"
        )
        self._assert_registry_unchanged()

    def test_rp02_non_converged_outcome_replayed(self) -> None:
        """RP-02/D6-08/09: a recorded DEADLOCK replays as the SAME typed
        unresolved outcome — no fabricated decision value, unresolved status
        preserved, zero provider calls."""
        result = self.run_scena(
            "D6RP02",
            _TWO_MEMBER_BODY,
            _weighted_config(("Analyst: 1", "Skeptic: 1")),
            {"Analyst": _doc("ship"), "Skeptic": _doc("hold")},
        )
        self.assertEqual(result.status, "terminated")
        journal = self.journal_for("D6RP02")
        record = self.first_outcome("D6RP02", decision_mode="equal_voice")
        self.assertEqual(record.outcome["decision_status"], "DEADLOCK")
        replay_result, _, _ = self._replay(journal, decision_mode="equal_voice")
        payload = _collective_reuse_payload(replay_result)
        self.assertIsNotNone(payload)
        self.assertEqual(payload["integrity"]["decision_status"], "DEADLOCK")
        self.assertEqual(
            payload["evidence"]["evaluated"], {"cce": False, "equal_voice": True}
        )
        self.assertNotIn("ship", json.dumps(payload))
        self.assertNotIn("hold", json.dumps(payload))
        self.assertEqual(replay_result.final_outcome, ScenaOutcome.SUCCESS)
        self.assertTrue(replay_result.trace_overlay.admissibility_decision)
        codes = _diagnostic_codes(replay_result)
        self.assertFalse([code for code in codes if code.startswith("provider.simulated.")])

    def test_rp03_multiround_replay_and_round_mismatch(self) -> None:
        """RP-03/D6-09: a two-round deliberation record replays with the
        exact recorded round count when expected; a wrong expected count and
        a record without round provenance both fail explicitly with the
        recorded round count attributed."""
        result = self.run_scena(
            "D6RP03",
            _TWO_MEMBER_BODY,
            _collective_decision(
                'mode: "equal_voice"',
                _weighted_equal_voice(_weighting("Analyst: 1", "Skeptic: 1")),
                _bounded(3),
            ),
            {
                "Analyst": _doc("hold"),
                "Skeptic": [_doc("ship"), _doc("hold")],
            },
        )
        self.assertEqual(result.status, "terminated")
        journal = self.journal_for("D6RP03")
        record = self.first_outcome("D6RP03", decision_mode="equal_voice")
        self.assertEqual(record.outcome["deliberation"]["rounds_executed"], 2)
        replay_result, _, _ = self._replay(
            journal, decision_mode="equal_voice", expected_round_count=2
        )
        payload = _collective_reuse_payload(replay_result)
        self.assertIsNotNone(payload)
        self.assertEqual(payload["evidence"]["round_count"], 2)
        self.assertEqual(replay_result.final_outcome, ScenaOutcome.SUCCESS)
        # Wrong expectation: explicit round mismatch with recorded count.
        mismatch_result, _, report = self._replay(
            journal, decision_mode="equal_voice", expected_round_count=3
        )
        self.assertEqual(mismatch_result.final_outcome, ScenaOutcome.FAILED)
        self.assertIn(
            "replay.journal.collective_round_mismatch", _diagnostic_codes(mismatch_result)
        )
        self.assertEqual(
            report.mismatches[0].replay_value["code"],
            "replay.journal.collective_round_mismatch",
        )
        self.assertEqual(report.mismatches[0].replay_value["recorded_round_count"], 2)
        # A record without round provenance cannot satisfy ANY expectation.
        single_journal = AcceptedOutputJournal("trace:D6RP03S")
        single_record = _outcome_record(execution_id="trace:D6RP03S")
        single_journal.record_collective_outcome(single_record)
        no_round_result, _, report = self._replay(
            single_journal, decision_mode="both", expected_round_count=1
        )
        self.assertEqual(no_round_result.final_outcome, ScenaOutcome.FAILED)
        self.assertEqual(
            report.mismatches[0].replay_value["recorded_round_count"], None
        )

    def test_rp04_arbiter_outcome_replayed(self) -> None:
        """RP-04/D6-05/09: an Arbiter-adjudicated record replays with the
        typed decision and its institutional evidence reconstructed — no
        Arbiter reinvocation, no raw rationale leak."""
        result = self.run_scena(
            "D6RP04",
            _ARB_THREE_MEMBER_BODY,
            _collective_decision(
                'mode: "both"',
                _EV_MAJORITY,
                _AUTHORISED_CCE,
                _PROJECTION_VERDICT,
                _appointed_arbiter("resolve_model_conflict"),
            ),
            {
                "Analyst": _sdoc("hold", 0.9),
                "Skeptic": _sdoc("ship", 0.2),
                "Echo": _arbiter_payload(
                    "ship",
                    0.1,
                    rationale="the equal-voice majority verdict stands",
                ),
            },
        )
        self.assertEqual(result.status, "terminated")
        journal = self.journal_for("D6RP04")
        record = self.first_outcome("D6RP04", decision_mode="both")
        self.assertEqual(record.outcome["decision_status"], "DECIDED")
        replay_result, replay_provenance, _ = self._replay(journal)
        payload = _collective_reuse_payload(replay_result)
        self.assertIsNotNone(payload)
        self.assertEqual(payload["integrity"]["decision_status"], "DECIDED")
        self.assertTrue(payload["flags"]["reuse"])
        self.assertFalse(payload["flags"]["provider_reinvocation"])
        self.assertNotIn(
            "the equal-voice majority verdict stands", json.dumps(payload)
        )
        self.assertEqual(replay_result.final_outcome, ScenaOutcome.SUCCESS)
        codes = _diagnostic_codes(replay_result)
        self.assertFalse([code for code in codes if code.startswith("provider.simulated.")])
        reuse_events = [
            event
            for event in replay_provenance.operational_chain.events
            if event.kind == "collective_outcome_reuse"
        ]
        self.assertEqual(len(reuse_events), 1)

    def test_rp05_missing_mode_and_stage_mismatch(self) -> None:
        """RP-05/D6-13: an absent record, a decision-mode mismatch and a
        stage mismatch each fail explicitly with the attributable
        classification — no provider fallback, no Registry rediscovery, no
        substitution of a nearby record."""
        # (a) Empty journal: explicit missing-record classification.
        empty_journal = AcceptedOutputJournal("trace:D6EmptyExec")
        missing_result, _, report = self._replay(empty_journal)
        self.assertEqual(missing_result.final_outcome, ScenaOutcome.FAILED)
        self.assertIn(
            "replay.journal.collective_missing_record", _diagnostic_codes(missing_result)
        )
        self.assertEqual(
            report.mismatches[0].replay_value["code"],
            "replay.journal.collective_missing_record",
        )
        self.assertTrue(missing_result.trace_overlay.admissibility_decision)
        self.assertFalse(
            [
                code
                for code in _diagnostic_codes(missing_result)
                if code.startswith("provider.simulated.")
            ]
        )
        # (b) Real equal_voice record selected under the wrong mode.
        result = self.run_scena(
            "D6RP05",
            _TWO_MEMBER_BODY,
            _weighted_config(("Analyst: 1", "Skeptic: 1")),
            {"Analyst": _doc("ship"), "Skeptic": _doc("hold")},
        )
        self.assertEqual(result.status, "terminated")
        journal = self.journal_for("D6RP05")
        mode_result, _, report = self._replay(journal, decision_mode="both")
        self.assertEqual(mode_result.final_outcome, ScenaOutcome.FAILED)
        self.assertIn(
            "replay.journal.collective_mode_mismatch", _diagnostic_codes(mode_result)
        )
        self.assertEqual(
            report.mismatches[0].replay_value["code"],
            "replay.journal.collective_mode_mismatch",
        )
        # (c) Record at a different stage selected under the wrong stage.
        stage_journal = AcceptedOutputJournal("trace:D6RP05Stage")
        stage_record = _outcome_record(
            execution_id="trace:D6RP05Stage", stage_id="stage_OtherStage"
        )
        stage_journal.record_collective_outcome(stage_record)
        stage_result, _, report = self._replay(stage_journal)
        self.assertEqual(stage_result.final_outcome, ScenaOutcome.FAILED)
        self.assertEqual(
            report.mismatches[0].replay_value["code"],
            "replay.journal.collective_stage_mismatch",
        )

    def test_rp06_tampered_records_rejected(self) -> None:
        """RP-06/D6-12: payload tamper and chain tamper fail journal
        integrity; an integrity-block-only tamper fails chain digest
        verification; a digest-consistent schema swap fails the schema check
        — every corruption path is explicitly rejected with no silent
        repair."""
        result = self.run_scena(
            "D6RP06",
            _TWO_MEMBER_BODY,
            _both(_EV_MAJORITY, _AUTHORISED_CCE, _PROJECTION_VERDICT),
            {"Analyst": _sdoc("ship", 0.9), "Skeptic": _sdoc("hold", 0.2)},
        )
        self.assertEqual(result.status, "terminated")
        journal = self.journal_for("D6RP06")
        record = self.first_outcome("D6RP06", decision_mode="both")
        key = (record.execution_id, record.stage_id, record.decision_mode)
        # (a) Payload tamper.
        journal._collective_outcomes[key] = replace(
            record, outcome={**record.outcome, "decision_status": "VETOED"}
        )
        tamper_result, _, report = self._replay(journal)
        self.assertEqual(tamper_result.final_outcome, ScenaOutcome.FAILED)
        self.assertEqual(
            report.mismatches[0].replay_value["code"],
            "replay.journal.collective_integrity_mismatch",
        )
        # (b) Chain node tamper WITHOUT digest recompute.
        tampered_chain = copy.deepcopy(record.provenance)
        tampered_chain["nodes"][0]["id"] = "mutated:node"
        journal._collective_outcomes[key] = replace(
            record, provenance=tampered_chain
        )
        chain_tamper_result, _, report = self._replay(journal)
        self.assertEqual(chain_tamper_result.final_outcome, ScenaOutcome.FAILED)
        self.assertEqual(
            report.mismatches[0].replay_value["code"],
            "replay.journal.collective_integrity_mismatch",
        )
        # (c) Integrity-block-only tamper: journal digest passes, chain
        # verification fails -> provenance invalid.
        journal._collective_outcomes[key] = replace(
            record,
            provenance={
                **record.provenance,
                "integrity": {"algorithm": "sha256", "digest": "f" * 64},
            },
        )
        block_result, _, report = self._replay(journal)
        self.assertEqual(block_result.final_outcome, ScenaOutcome.FAILED)
        self.assertEqual(
            report.mismatches[0].replay_value["code"],
            "replay.journal.collective_provenance_invalid",
        )
        # (d) Digest-consistent schema swap.
        swapped_outcome = {
            **record.outcome,
            "schema_version": "ws6d-collective-outcome:9.9",
        }
        journal._collective_outcomes[key] = replace(
            record,
            outcome=swapped_outcome,
            outcome_digest=_digest(swapped_outcome),
        )
        schema_result, _, report = self._replay(journal)
        self.assertEqual(schema_result.final_outcome, ScenaOutcome.FAILED)
        self.assertEqual(
            report.mismatches[0].replay_value["code"],
            "replay.journal.collective_schema_mismatch",
        )

    def test_rp07_execution_isolation(self) -> None:
        """RP-07: a record whose execution identity does not match the
        replaying journal's scope fails explicitly as an execution-isolation
        mismatch — never silently adopted."""
        result = self.run_scena(
            "D6RP07",
            _TWO_MEMBER_BODY,
            _both(_EV_MAJORITY, _AUTHORISED_CCE, _PROJECTION_VERDICT),
            {"Analyst": _sdoc("ship", 0.9), "Skeptic": _sdoc("hold", 0.2)},
        )
        self.assertEqual(result.status, "terminated")
        journal = self.journal_for("D6RP07")
        record = self.first_outcome("D6RP07", decision_mode="both")
        key = (record.execution_id, record.stage_id, record.decision_mode)
        journal._collective_outcomes[key] = replace(
            record, execution_id="trace:D6Other"
        )
        isolated_result, _, report = self._replay(journal)
        self.assertEqual(isolated_result.final_outcome, ScenaOutcome.FAILED)
        self.assertEqual(
            report.mismatches[0].replay_value["code"],
            "replay.journal.execution_isolation_mismatch",
        )

    def test_rp08_legacy_replay_compatible(self) -> None:
        """RP-08/D6-15: a pre-WS6-D accepted-output record replays through
        the EXISTING accepted-output pathway unchanged — the collective
        replay pathway is not imposed on it, and a carriage with neither
        selection is rejected at construction."""
        journal, record = _component_journal()
        carriage = AcceptedOutputCarriage(
            journal=journal,
            selection=AcceptedOutputSelection(
                stage_id=record.stage_id,
                invocation_index=record.invocation_index,
                persona_name=record.persona_name,
                persona_version=record.persona_version,
                input_hash=record.input_hash,
                schema_identity=record.schema_identity,
            ),
        )
        replay_result, _, _ = replay_scena(
            _context(), _baseline_provenance(), accepted_output_carriage=carriage
        )
        codes = _diagnostic_codes(replay_result)
        self.assertIn("replay.journal.accepted_output_reuse", codes)
        self.assertFalse(
            [code for code in codes if code.startswith("replay.journal.collective_")]
        )
        self.assertEqual(replay_result.final_outcome, ScenaOutcome.SUCCESS)
        with self.assertRaises(ValueError):
            AcceptedOutputCarriage(journal=journal)

    def test_governance_refusal_collective_replay(self) -> None:
        """D6 governance binding: identity drift makes the CURRENT
        governance evaluation refuse the collective-outcome replay — the
        record is NOT consumed, the outcome is a governance-decision failure
        and no reuse is published (existing replay governance remains
        binding)."""
        journal = AcceptedOutputJournal("trace:D6GR")
        record = _outcome_record(execution_id="trace:D6GR")
        journal.record_collective_outcome(record)
        refused_context = _context(
            ownership_reason="owner_inactive", execution_reason="identity_invalid"
        )
        result, _, report = self._replay(journal, context=refused_context)
        codes = _diagnostic_codes(result)
        self.assertIn("replay.journal.governance_refused", codes)
        self.assertNotIn("replay.journal.collective_outcome_reuse", codes)
        self.assertEqual(result.final_outcome, ScenaOutcome.FAILED)
        self.assertEqual(result.trace_overlay.admissibility_decision, False)
        mismatch = report.mismatches[0]
        self.assertEqual(mismatch.domain, ReplayMismatchDomain.GOVERNANCE_DECISION)
        self.assertEqual(
            mismatch.replay_value["failure_type"],
            ReplayFailureType.JOURNAL_REUSE_FAILURE.value,
        )
        # The refusal diagnostic itself carries the structured reuse denial:
        # collective reuse refused, governance revalidated.
        refusal_details = [
            diag.details.get("details")
            for diag in result.diagnostics
            if diag.code == "replay.journal.governance_refused"
        ]
        self.assertEqual(len(refusal_details), 1)
        self.assertIn(
            "collective_outcome_reuse=false;governance_revalidated=true",
            refusal_details[0],
        )


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
