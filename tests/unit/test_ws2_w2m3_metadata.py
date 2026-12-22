"""W2-M3 strategy and weight metadata realisation — commission test-matrix suite.

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS2-M3-STRATEGY-AND-WEIGHT-METADATA-
IMPLEMENTATION-COMMISSION-01. Companion matrix: 28 minimum cases.

In-suite coverage (matrix cases G01..G06, D01..D06, C01..C04, I01..I03 = 24
tests plus subtests). Matrix cases I04 (zero-call recorded replay) is
dispositioned by SUBSTITUTION in WS2-W2M3-D3: the W2-M3 diff touches only
scena_executor/assembly_executor/cluster_executor carriage and admission
code — the accepted-output journal and replay path is untouched, and the
WS-7 zero-call replay regression population is executed as part of R03/R05
(see D5). Matrix cases R01..R06 and P01..P02 are suite-execution and
recording-integrity obligations dispositioned with evidence in WS2-W2M3-D5
and WS2-W2M3-D7, as in W2-M1/W2-M2.

Binding distinctions asserted (commission AC-01 — never conflated):
- Declared strategy: any ``strategy`` key in a managed-path cluster
  declaration is UNSUPPORTED — the managed cluster path has no declared
  strategy vocabulary; its coordinator join and first_non_empty arbitration
  are runtime-internal contracts. A declared strategy is carried into the IR
  (metadata realisation) but fails typed at execution admission.
- Declared member weight: inert metadata, carried verbatim (no
  normalisation, redistribution, fabricated equal weights, or voting
  authority) and attributed in ``arbitration_metadata["declared_weights"]``
  ONLY when declared (absent declaration → absent key, never empty).
- Runtime arbitration: ``first_non_empty`` over sorted successful members —
  unchanged; a declared weight must never change the selected result.
- Governed agreement (WS6-C) / consensus (WS6-D): untouched in this diff.
- Attribution metadata: member→weight association is a pure function of the
  IR, so completion order can never change ownership (C01/C02).

Discipline: real route only (no fake ClusterExecutor in any integration
test); controlled barrier/event gating for concurrency proofs (never
sleeps-as-assertions); stable fields compared byte-identically against the
sequential oracle extended with the declared_weights key.
"""

from __future__ import annotations

import threading
import unittest
from typing import Any

from chord.ir.types import ClusterIR, ListIR, MapIR, NumberIR, StringIR
from chorais.execution.mock_engine import MockProviderBackend
from chorais.execution.types import ExecutionContext
from chorais.runtime.assembly_executor import AssemblyExecutor
from chorais.runtime.cluster_executor import ClusterExecutor, ClusterRoutingError
from chorais.runtime.errors import PersonaExecutionError, PersonaSafetyError
from chorais.runtime.persona_executor import PersonaExecutor
from chorais.runtime.scena_executor import ScenaExecutor
from tests.unit.test_ws2_w2m1_cognition_carriage import _make_node
from tests.unit.test_ws2_w2m2_fanout import (
    _ThreeMemberMembers,
    _W2M2FanoutHub,
    _cluster_ir_with_members,
    _gated_backend,
    _register_population,
    _sequential_cluster_execute,
    _texts_for,
)

TWO_MEMBERS = {"Analyst": ("model.a", "from-analyst"), "Critic": ("model.b", "from-critic")}
TWO_MEMBER_REFS = ["Analyst@1.0", "Critic@1.0"]

# The five arbitration-metadata keys that pre-date W2-M3 (W2-M2 accepted schema).
BASE_METADATA_KEYS = {
    "strategy",
    "selected_persona",
    "attempted_personas",
    "successful_personas",
    "failed_personas",
}


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------


def _weighted_cluster_ir(
    members: list[str],
    weights: dict[str, Any] | None = None,
    strategy: str | None = None,
) -> ClusterIR:
    """Executor-level IR with declared metadata (already in ValueIR form)."""
    cognition: dict[str, Any] = {"persona_ids": ListIR([StringIR(ref) for ref in members])}
    if weights is not None:
        cognition["weights"] = MapIR(entries={str(k): NumberIR(v) for k, v in sorted(weights.items())})
    if strategy is not None:
        cognition["strategy"] = StringIR(strategy)
    return ClusterIR(name="ReviewCluster", version="1.0", cognition=cognition, config={}, profile="major")


def _raw_cluster_ir(extra: dict[str, Any]) -> ClusterIR:
    """Executor-level IR with raw ValueIR extras (malformed-shape fixtures)."""
    cognition: dict[str, Any] = {"persona_ids": ListIR([StringIR(ref) for ref in TWO_MEMBER_REFS])}
    cognition.update(extra)
    return ClusterIR(name="ReviewCluster", version="1.0", cognition=cognition, config={}, profile="major")


def _register_weighted_cluster(
    hub: _W2M2FanoutHub,
    name: str,
    version: str,
    members: dict[str, tuple[str, str]],
    weights: dict[str, Any] | None = None,
    strategy: str | None = None,
) -> None:
    """Register a declared cluster payload with optional weights/strategy keys.

    Personas must already be registered (e.g. via ``_register_population``).
    """
    payload: dict[str, Any] = {
        "persona_ids": [f"{member}@1.0" for member in members],
        "cognition": {"consensus": "none"},
    }
    if weights is not None:
        payload["weights"] = dict(weights)
    if strategy is not None:
        payload["strategy"] = strategy
    hub.clusters.register_cluster_payload(name, version, payload)


def _weighted_population(hub: _W2M2FanoutHub, weights: dict[str, Any], strategy: str | None = None) -> None:
    """Two-member population plus a WeightedCluster@1.0 declaration over them."""
    _register_population(hub, members=dict(TWO_MEMBERS))
    _register_weighted_cluster(hub, "WeightedCluster", "1.0", TWO_MEMBERS, weights=weights, strategy=strategy)


class _GovDeniedExecutor(PersonaExecutor):
    """Persona executor refusing the named members pre-dispatch (D05 fixture)."""

    def __init__(self, inner_hub: Any, denied: set[str]) -> None:
        super().__init__(inner_hub)
        self._denied = denied

    def execute(self, persona_ir: Any, arguments: Any, context: Any) -> Any:
        if persona_ir.name in self._denied:
            raise PersonaSafetyError("pre_dispatch", ["gov-denied:test-envelope"])
        return super().execute(persona_ir, arguments, context)


# ---------------------------------------------------------------------------
# Reconstruction carriage — scena and assembly (LP-1/LP-2)
# ---------------------------------------------------------------------------


class TestDeclarationReconstructionCarriage(unittest.TestCase):
    """Declared weights/strategy survive IR reconstruction without fabrication."""

    def test_scena_resolve_carries_declared_weights_and_strategy(self) -> None:
        # G01/G04 partial: the scena stage resolver carries declared top-level
        # weights and strategy verbatim into ClusterIR.cognition.
        hub = _W2M2FanoutHub()
        _weighted_population(hub, weights={"Analyst@1.0": 1, "Critic@1.0": 2}, strategy="weighted_vote")
        executor = ScenaExecutor(hub)

        cluster_ir = executor._resolve_stage_cluster("WeightedCluster@1.0")

        self.assertEqual(cluster_ir.name, "WeightedCluster")
        self.assertEqual(cluster_ir.version, "1.0")
        weights_ir = cluster_ir.cognition["weights"]
        self.assertIsInstance(weights_ir, MapIR)
        self.assertEqual(
            {key: entry.value for key, entry in weights_ir.entries.items()},
            {"Analyst@1.0": 1, "Critic@1.0": 2},
        )
        self.assertEqual(cluster_ir.cognition["strategy"], StringIR("weighted_vote"))
        # Declared member list preserved alongside the metadata keys.
        persona_ids = cluster_ir.cognition["persona_ids"]
        self.assertIsInstance(persona_ids, ListIR)
        self.assertEqual([item.value for item in persona_ids.items], TWO_MEMBER_REFS)
        self.assertEqual(cluster_ir.cognition["consensus"], StringIR("none"))

    def test_declared_cognition_wins_collision_over_top_level_key(self) -> None:
        # Declared cognition block wins collision (setdefault precedence),
        # matching the established persona_ids carriage convention.
        hub = _W2M2FanoutHub()
        _register_population(hub, members=dict(TWO_MEMBERS))
        hub.clusters.register_cluster_payload(
            "CollidingCluster",
            "1.0",
            {
                "persona_ids": TWO_MEMBER_REFS,
                "cognition": {"consensus": "none", "weights": {"declared": 9}, "strategy": "declared"},
                "weights": {"top": 1},
                "strategy": "top",
            },
        )
        executor = ScenaExecutor(hub)

        cluster_ir = executor._resolve_stage_cluster("CollidingCluster@1.0")

        self.assertEqual(
            {key: entry.value for key, entry in cluster_ir.cognition["weights"].entries.items()},
            {"declared": 9},
        )
        self.assertEqual(cluster_ir.cognition["strategy"], StringIR("declared"))

    def test_no_declared_metadata_leaves_ir_key_free(self) -> None:
        # D03 partial: absent declaration fabricates nothing — the IR carries
        # no weights/strategy key at all (absence, not an empty mapping).
        hub = _W2M2FanoutHub()
        _register_population(hub, members=dict(TWO_MEMBERS))
        executor = ScenaExecutor(hub)

        cluster_ir = executor._resolve_stage_cluster("ReviewCluster@1.0")

        self.assertEqual(set(cluster_ir.cognition), {"persona_ids", "consensus"})
        self.assertNotIn("weights", cluster_ir.cognition)
        self.assertNotIn("strategy", cluster_ir.cognition)

    def test_assembly_build_cluster_ir_carries_declared_weights(self) -> None:
        # LP-2: the assembly cluster route carries declared weights verbatim,
        # and the reconstructed IR attributes them through the real executor.
        hub = _W2M2FanoutHub()
        _weighted_population(hub, weights={"Analyst@1.0": 1, "Critic@1.0": 2}, strategy="weighted_vote")
        persona_executor = PersonaExecutor(hub)
        executor = AssemblyExecutor(persona_executor, ClusterExecutor(persona_executor))
        node = _make_node("n1", "WeightedCluster@1.0", provider=None, model=None)

        cluster_ir = executor._build_cluster_ir(node)

        weights_ir = cluster_ir.cognition["weights"]
        self.assertIsInstance(weights_ir, MapIR)
        self.assertEqual(
            {key: entry.value for key, entry in weights_ir.entries.items()},
            {"Analyst@1.0": 1, "Critic@1.0": 2},
        )
        self.assertEqual(cluster_ir.cognition["strategy"], StringIR("weighted_vote"))

        # Strategy carriage through assembly is asserted by construction only
        # (any declared strategy is typed-rejected at execution admission by
        # design — see TestAdmissionDisposition), so attribution runs on the
        # equivalent weights-only IR through the real executor route.
        result = ClusterExecutor(persona_executor).execute(
            _weighted_cluster_ir(TWO_MEMBER_REFS, weights={"Analyst@1.0": 1, "Critic@1.0": 2}),
            "input",
            ExecutionContext(),
        )
        self.assertEqual(result.arbitration_metadata["declared_weights"], {"Analyst@1.0": 1, "Critic@1.0": 2})


# ---------------------------------------------------------------------------
# Admission disposition — typed rejection before any member dispatch
# ---------------------------------------------------------------------------


class TestAdmissionDisposition(unittest.TestCase):
    """D01/D02/D04/D05/D06: typed dispositions, zero member effects on rejection."""

    def test_declared_strategy_typed_failure_before_any_dispatch(self) -> None:
        # D01: ANY declared strategy (including the runtime-internal
        # first_non_empty literal) fails typed at admission — before routing
        # and dispatch, so zero member/provider effects occur (Q4-aligned).
        hub = _W2M2FanoutHub()
        _register_population(hub, members=dict(TWO_MEMBERS))
        executor = ClusterExecutor(PersonaExecutor(hub))
        for strategy in ("weighted_vote", "first_non_empty"):
            with self.subTest(strategy=strategy):
                cluster_ir = _weighted_cluster_ir(TWO_MEMBER_REFS, strategy=strategy)
                with self.assertRaises(ClusterRoutingError) as caught:
                    executor.execute(cluster_ir, "input", ExecutionContext())
                self.assertIn("unsupported execution strategy", str(caught.exception))
                self.assertIn(strategy, str(caught.exception))
        self.assertEqual(hub.backend.calls, [])

    def test_malformed_weights_typed_failure_before_any_dispatch(self) -> None:
        # D02: a non-mapping weights declaration fails typed (the
        # member-to-weight association contract is the mapping shape); zero
        # member effects.
        hub = _W2M2FanoutHub()
        _register_population(hub, members=dict(TWO_MEMBERS))
        executor = ClusterExecutor(PersonaExecutor(hub))
        for malformed in (ListIR([StringIR("Analyst@1.0")]), StringIR("Analyst@1.0=3")):
            with self.subTest(shape=type(malformed).__name__):
                cluster_ir = _raw_cluster_ir({"weights": malformed})
                with self.assertRaises(ClusterRoutingError) as caught:
                    executor.execute(cluster_ir, "input", ExecutionContext())
                self.assertIn("malformed weights", str(caught.exception))
                self.assertIn(type(malformed).__name__, str(caught.exception))
        self.assertEqual(hub.backend.calls, [])

    def test_undeclared_metadata_fabricates_nothing(self) -> None:
        # D03: absent declaration → declared_weights key ABSENT (never an
        # empty mapping, never invented defaults); metadata schema unchanged.
        hub = _W2M2FanoutHub()
        _register_population(hub, members=dict(TWO_MEMBERS))
        executor = ClusterExecutor(PersonaExecutor(hub))
        cluster_ir = _cluster_ir_with_members(TWO_MEMBER_REFS)

        result = executor.execute(cluster_ir, "input", ExecutionContext())

        self.assertNotIn("declared_weights", result.arbitration_metadata)
        self.assertEqual(set(result.arbitration_metadata), BASE_METADATA_KEYS)
        self.assertEqual(result.arbitration_metadata["selected_persona"], "Analyst@1.0")

    def test_ambiguous_cluster_target_does_not_silently_select_metadata(self) -> None:
        # D04: a bare cluster name with multiple declared versions fails
        # typed (ambiguous) — no version is silently selected, hence no
        # metadata is silently attributed.
        hub = _W2M2FanoutHub()
        _register_population(hub, members=dict(TWO_MEMBERS))
        _register_weighted_cluster(hub, "WeightedCluster", "1.0", TWO_MEMBERS, weights={"Analyst@1.0": 1})
        _register_weighted_cluster(hub, "WeightedCluster", "2.0", TWO_MEMBERS, weights={"Critic@1.0": 9})
        executor = ScenaExecutor(hub)

        with self.assertRaises(ClusterRoutingError) as caught:
            executor._resolve_stage_cluster("WeightedCluster")

        self.assertIn("ambiguous", str(caught.exception))
        self.assertIn("WeightedCluster@1.0", str(caught.exception))
        self.assertIn("WeightedCluster@2.0", str(caught.exception))
        self.assertEqual(hub.backend.calls, [])

    def test_governance_refusal_surfaces_with_declared_weights(self) -> None:
        # D05(a): governance refusal precedence is preserved — the declared
        # weights (here favouring the DENIED member) neither override the
        # refusal nor change selection; refusal is attributable and the
        # denied member's provider is never invoked; weights still attributed.
        hub = _W2M2FanoutHub()
        _weighted_population(hub, weights={"Analyst@1.0": 100, "Critic@1.0": 1})
        executor = ClusterExecutor(_GovDeniedExecutor(hub, {"Analyst"}))
        cluster_ir = _weighted_cluster_ir(TWO_MEMBER_REFS, weights={"Analyst@1.0": 100, "Critic@1.0": 1})

        result = executor.execute(cluster_ir, "input", ExecutionContext())

        invoked = {call["model"] for call in hub.backend.calls}
        self.assertNotIn("model.a", invoked)
        self.assertIn("model.b", invoked)
        self.assertEqual(result.output, "from-critic")
        self.assertEqual(result.arbitration_metadata["failed_personas"], ["Analyst@1.0"])
        self.assertEqual(
            result.arbitration_metadata["declared_weights"], {"Analyst@1.0": 100, "Critic@1.0": 1}
        )
        self.assertIn("gov-denied:test-envelope", result.safety_violations)

    def test_declared_strategy_rejection_precedes_all_member_execution(self) -> None:
        # D05(b): a declared strategy is rejected at admission — before
        # routing and before ANY member (including governance-allowed
        # members) executes. Zero provider effects.
        hub = _W2M2FanoutHub()
        _weighted_population(hub, weights={"Analyst@1.0": 1, "Critic@1.0": 2})
        executor = ClusterExecutor(_GovDeniedExecutor(hub, set()))
        cluster_ir = _weighted_cluster_ir(TWO_MEMBER_REFS, weights={"Analyst@1.0": 1}, strategy="weighted_vote")

        with self.assertRaises(ClusterRoutingError) as caught:
            executor.execute(cluster_ir, "input", ExecutionContext())

        self.assertIn("unsupported execution strategy", str(caught.exception))
        self.assertEqual(hub.backend.calls, [])

    def test_no_implicit_voting_consensus_or_weighted_authority(self) -> None:
        # D06: declared weights never create voting/consensus/quorum
        # authority — metadata keys are exactly the W2-M2 schema plus
        # declared_weights, and selection remains first_non_empty over
        # sorted members (NOT the highest weight).
        hub = _W2M2FanoutHub()
        _weighted_population(hub, weights={"Analyst@1.0": 1, "Critic@1.0": 100})
        executor = ClusterExecutor(PersonaExecutor(hub))
        cluster_ir = _weighted_cluster_ir(TWO_MEMBER_REFS, weights={"Analyst@1.0": 1, "Critic@1.0": 100})

        result = executor.execute(cluster_ir, "input", ExecutionContext())

        self.assertEqual(
            set(result.arbitration_metadata), BASE_METADATA_KEYS | {"declared_weights"}
        )
        for forbidden in ("votes", "quorum", "consensus_decision", "weighted_majority", "agreement"):
            self.assertNotIn(forbidden, result.arbitration_metadata)
        # Weights favour Critic 100:1 — first_non_empty still selects Analyst.
        self.assertEqual(result.arbitration_metadata["selected_persona"], "Analyst@1.0")
        self.assertEqual(result.output, "from-analyst")


# ---------------------------------------------------------------------------
# Golden attribution — verbatim weights, provenance, arbitration unchanged
# ---------------------------------------------------------------------------


class TestWeightAttributionGolden(unittest.TestCase):
    """G01/G02/G03/G05/G06: verbatim, deterministic, arbitration-neutral."""

    def test_g01_single_member_weights_attributed(self) -> None:
        hub = _W2M2FanoutHub()
        _register_population(hub, members={"Analyst": ("model.a", "from-analyst")})
        _register_weighted_cluster(
            hub, "WeightedCluster", "1.0", {"Analyst": ("model.a", "from-analyst")}, weights={"Analyst@1.0": 3}
        )
        executor = ClusterExecutor(PersonaExecutor(hub))
        cluster_ir = _weighted_cluster_ir(["Analyst@1.0"], weights={"Analyst@1.0": 3})

        result = executor.execute(cluster_ir, "input", ExecutionContext())

        self.assertEqual(result.output, "from-analyst")
        self.assertEqual(result.arbitration_metadata["declared_weights"], {"Analyst@1.0": 3})
        self.assertEqual(result.arbitration_metadata["selected_persona"], "Analyst@1.0")

    def test_g02_member_association_verbatim_exact_numeric_representation(self) -> None:
        # G02: declared member→weight association preserved verbatim in
        # sorted declared-key order; int stays int, float stays float — no
        # normalisation, no redistribution.
        hub = _W2M2FanoutHub()
        _register_population(hub, members=dict(_ThreeMemberMembers.MEMBERS))
        executor = ClusterExecutor(PersonaExecutor(hub))
        cluster_ir = _weighted_cluster_ir(
            [f"{name}@1.0" for name in _ThreeMemberMembers.MEMBERS],
            weights={"Alpha@1.0": 1, "Beta@1.0": 1.5, "Gamma@1.0": 2},
        )

        result = executor.execute(cluster_ir, "input", ExecutionContext())

        self.assertEqual(
            result.arbitration_metadata["declared_weights"],
            {"Alpha@1.0": 1, "Beta@1.0": 1.5, "Gamma@1.0": 2},
        )
        self.assertIs(type(result.arbitration_metadata["declared_weights"]["Alpha@1.0"]), int)
        self.assertIs(type(result.arbitration_metadata["declared_weights"]["Beta@1.0"]), float)
        # Sorted declared-key order, independent of registration order.
        self.assertEqual(
            list(result.arbitration_metadata["declared_weights"]),
            ["Alpha@1.0", "Beta@1.0", "Gamma@1.0"],
        )
        self.assertEqual(result.arbitration_metadata["selected_persona"], "Alpha@1.0")
        self.assertEqual(result.output, "from-alpha")

    def test_g03_partial_weights_no_fabricated_equal_weights(self) -> None:
        # G03: only the declared subset is attributed — no fabricated equal
        # weights for undeclared members; selection unchanged.
        hub = _W2M2FanoutHub()
        _register_population(hub, members=dict(TWO_MEMBERS))
        executor = ClusterExecutor(PersonaExecutor(hub))
        cluster_ir = _weighted_cluster_ir(TWO_MEMBER_REFS, weights={"Critic@1.0": 3})

        result = executor.execute(cluster_ir, "input", ExecutionContext())

        self.assertEqual(result.arbitration_metadata["declared_weights"], {"Critic@1.0": 3})
        self.assertNotIn("Analyst@1.0", result.arbitration_metadata["declared_weights"])
        self.assertEqual(result.arbitration_metadata["selected_persona"], "Analyst@1.0")
        self.assertEqual(result.output, "from-analyst")

    def test_g05_versioned_declaration_retains_provenance(self) -> None:
        # G05: a versioned declaration retains its resolved version and
        # provenance through the scena resolver and the real executor route.
        hub = _W2M2FanoutHub()
        _register_population(hub, members=dict(TWO_MEMBERS))
        _register_weighted_cluster(hub, "WeightedCluster", "2.0", TWO_MEMBERS, weights={"Analyst@1.0": 1, "Critic@1.0": 2})
        executor = ScenaExecutor(hub)

        cluster_ir = executor._resolve_stage_cluster("WeightedCluster@2.0")

        self.assertEqual(cluster_ir.version, "2.0")
        self.assertEqual(
            {key: entry.value for key, entry in cluster_ir.cognition["weights"].entries.items()},
            {"Analyst@1.0": 1, "Critic@1.0": 2},
        )

        result = ClusterExecutor(PersonaExecutor(hub)).execute(cluster_ir, "input", ExecutionContext())
        self.assertEqual(result.arbitration_metadata["declared_weights"], {"Analyst@1.0": 1, "Critic@1.0": 2})
        self.assertEqual(result.arbitration_metadata["selected_persona"], "Analyst@1.0")

    def test_g06_weights_do_not_change_first_non_empty_selection(self) -> None:
        # G06 (AC-06): weights favouring the LATER sorted member leave the
        # first_non_empty result byte-identical to the undeclared run except
        # for the added declared_weights key.
        hub_plain = _W2M2FanoutHub()
        _register_population(hub_plain, members=dict(TWO_MEMBERS))
        plain = ClusterExecutor(PersonaExecutor(hub_plain)).execute(
            _cluster_ir_with_members(TWO_MEMBER_REFS), "input", ExecutionContext()
        )

        hub = _W2M2FanoutHub()
        _weighted_population(hub, weights={"Analyst@1.0": 1, "Critic@1.0": 100})
        weighted = ClusterExecutor(PersonaExecutor(hub)).execute(
            _weighted_cluster_ir(TWO_MEMBER_REFS, weights={"Analyst@1.0": 1, "Critic@1.0": 100}),
            "input",
            ExecutionContext(),
        )

        self.assertEqual(weighted.output, plain.output)
        self.assertEqual(weighted.arbitration_metadata["selected_persona"], plain.arbitration_metadata["selected_persona"])
        metadata_without_weights = dict(weighted.arbitration_metadata)
        del metadata_without_weights["declared_weights"]
        self.assertEqual(metadata_without_weights, plain.arbitration_metadata)
        self.assertEqual(weighted.logs, plain.logs)

    def test_declared_string_weight_carried_verbatim_not_coerced(self) -> None:
        # A declared non-numeric weight value is rendered verbatim (no
        # numeric coercion, no fabrication) — source-grounded carriage.
        hub = _W2M2FanoutHub()
        _register_population(hub, members=dict(TWO_MEMBERS))
        hub.clusters.register_cluster_payload(
            "WeightedCluster",
            "1.0",
            {"persona_ids": TWO_MEMBER_REFS, "cognition": {"consensus": "none"}, "weights": {"Analyst@1.0": "heavy"}},
        )
        executor = ScenaExecutor(hub)
        cluster_ir = executor._resolve_stage_cluster("WeightedCluster@1.0")

        result = ClusterExecutor(PersonaExecutor(hub)).execute(cluster_ir, "input", ExecutionContext())

        self.assertEqual(result.arbitration_metadata["declared_weights"], {"Analyst@1.0": "heavy"})


# ---------------------------------------------------------------------------
# Concurrency schedules — completion-order independence (barrier-controlled)
# ---------------------------------------------------------------------------


class TestConcurrencySchedulesW2M3(unittest.TestCase):
    """C01..C04: completion order never changes metadata ownership."""

    def test_c01_completion_inversion_preserves_weight_association(self) -> None:
        # C01: Critic completes BEFORE Analyst; each member keeps its
        # declared weight and the projection stays in sorted declared order.
        side_effect, completions = _gated_backend(["model.b", "model.a"], _texts_for(TWO_MEMBERS))
        hub = _W2M2FanoutHub(backend=MockProviderBackend(side_effect=side_effect))
        _register_population(hub, members=dict(TWO_MEMBERS))
        executor = ClusterExecutor(PersonaExecutor(hub))
        cluster_ir = _weighted_cluster_ir(TWO_MEMBER_REFS, weights={"Analyst@1.0": 1, "Critic@1.0": 2})

        result = executor.execute(cluster_ir, "input", ExecutionContext())

        self.assertEqual(completions, ["model.b", "model.a"])
        self.assertEqual(
            result.arbitration_metadata["declared_weights"], {"Analyst@1.0": 1, "Critic@1.0": 2}
        )
        self.assertEqual(
            list(result.arbitration_metadata["declared_weights"]), ["Analyst@1.0", "Critic@1.0"]
        )
        self.assertEqual(result.arbitration_metadata["selected_persona"], "Analyst@1.0")

    def test_c02_repeated_runs_identical_projection_under_permutations(self) -> None:
        # C02: repeated runs (including gated completion-order inversions)
        # produce an identical stable declared_weights projection — a pure
        # function of the IR.
        expected = {"Alpha@1.0": 1, "Beta@1.0": 1.5, "Gamma@1.0": 2}
        members = dict(_ThreeMemberMembers.MEMBERS)
        cluster_ir = _weighted_cluster_ir(
            [f"{name}@1.0" for name in members], weights=dict(expected)
        )
        projections: list[dict[str, Any]] = []
        for _ in range(3):
            hub = _W2M2FanoutHub()
            _register_population(hub, members=dict(members))
            result = ClusterExecutor(PersonaExecutor(hub)).execute(cluster_ir, "input", ExecutionContext())
            projections.append(dict(result.arbitration_metadata["declared_weights"]))
        # NOTE: the three-member population's models are model.a/model.c/model.d
        # (Beta maps to model.c) — gated orders must use only invoked models.
        for order in (("model.c", "model.a", "model.d"), ("model.d", "model.c", "model.a")):
            with self.subTest(order=order):
                side_effect, completions = _gated_backend(list(order), _texts_for(members))
                hub = _W2M2FanoutHub(backend=MockProviderBackend(side_effect=side_effect))
                _register_population(hub, members=dict(members))
                result = ClusterExecutor(PersonaExecutor(hub)).execute(cluster_ir, "input", ExecutionContext())
                self.assertEqual(completions, list(order))
                projections.append(dict(result.arbitration_metadata["declared_weights"]))
        for projection in projections:
            self.assertEqual(projection, expected)

    def test_c03_worker_isolation_preserves_metadata_ownership(self) -> None:
        # C03: worker contexts stay isolated (no cross-member probe leakage at
        # dispatch), merge-back lands both probes, and each member retains its
        # declared weight through concurrent execution.
        observations: list[Any] = []
        lock = threading.Lock()

        def side_effect(model: str, args: dict, context: Any) -> Any:
            probe = f"probe_{model}"
            other = "probe_model.b" if model == "model.a" else "probe_model.a"
            with lock:
                observations.append(context.metadata.get(other))
            context.metadata[probe] = True
            return {"text": f"from-{model}"}

        hub = _W2M2FanoutHub(backend=MockProviderBackend(side_effect=side_effect))
        _register_population(hub, members=dict(TWO_MEMBERS))
        executor = ClusterExecutor(PersonaExecutor(hub))
        cluster_ir = _weighted_cluster_ir(TWO_MEMBER_REFS, weights={"Analyst@1.0": 1, "Critic@1.0": 2})
        context = ExecutionContext()

        result = executor.execute(cluster_ir, "input", context)

        self.assertEqual(sorted(result.persona_results), ["Analyst@1.0", "Critic@1.0"])
        self.assertEqual(observations, [None, None])
        self.assertIn("probe_model.a", context.metadata)
        self.assertIn("probe_model.b", context.metadata)
        self.assertEqual(
            result.arbitration_metadata["declared_weights"], {"Analyst@1.0": 1, "Critic@1.0": 2}
        )

    def test_c04_bounded_fanout_effective_with_declared_weights(self) -> None:
        # C04: real concurrent overlap (threading.Barrier(2)) with declared
        # weights — a serial member loop breaks the barrier and fails the
        # test; the existing bounded fan-out remains effective.
        barrier = threading.Barrier(2, timeout=5)
        declared_texts = {"model.a": "from-analyst", "model.b": "from-critic"}

        def side_effect(model: str, args: dict, context: Any) -> Any:
            barrier.wait()
            return {"text": declared_texts[model]}

        hub = _W2M2FanoutHub(backend=MockProviderBackend(side_effect=side_effect))
        _register_population(hub, members=dict(TWO_MEMBERS))
        executor = ClusterExecutor(PersonaExecutor(hub))
        cluster_ir = _weighted_cluster_ir(TWO_MEMBER_REFS, weights={"Analyst@1.0": 1, "Critic@1.0": 2})

        result = executor.execute(cluster_ir, "input", ExecutionContext())

        executed_models = {call["model"] for call in hub.backend.calls}
        self.assertEqual(executed_models, {"model.a", "model.b"})
        self.assertEqual(result.output, "from-analyst")
        self.assertEqual(
            result.arbitration_metadata["declared_weights"], {"Analyst@1.0": 1, "Critic@1.0": 2}
        )


# ---------------------------------------------------------------------------
# Real-route integration (no fake ClusterExecutor anywhere)
# ---------------------------------------------------------------------------


class TestScenaRealRouteIntegration(unittest.TestCase):
    """I01..I03: real managed Scena→Cluster→Persona→Registry→provider route."""

    @staticmethod
    def _spec(run_id: str, cluster_ref: str) -> dict[str, Any]:
        return {
            "run_id": run_id,
            "steps": [
                {
                    "id": "c1",
                    "kind": "cluster",
                    "cluster": cluster_ref,
                    "prompt": "review",
                    "output_name": "out",
                }
            ],
        }

    def test_i01_real_route_metadata_carriage_two_hop(self) -> None:
        # I01: real scena cluster stage over a declared weighted cluster.
        # Hop 1: payload → IR via the real stage resolver (weights carried).
        # Hop 2: the same IR through the real ClusterExecutor attributes
        # declared_weights. Both declared members execute via the real route.
        hub = _W2M2FanoutHub()
        _weighted_population(hub, weights={"Analyst@1.0": 1, "Critic@1.0": 2})
        executor = ScenaExecutor(hub)

        result = executor.execute_spec(self._spec("run-w2m3-i01", "WeightedCluster@1.0"), initial_context={"variables": {}})

        self.assertEqual(result.status, "success")
        node_result = result.node_results["c1"]
        self.assertEqual(node_result.status, "success")
        self.assertEqual(node_result.output, "from-analyst")
        executed_models = {call["model"] for call in hub.backend.calls}
        self.assertEqual(executed_models, {"model.a", "model.b"})
        messages = " ".join(str(diag.get("message", "")) for diag in node_result.diagnostics)
        self.assertIn("cluster.persona.execute.ok persona=Analyst@1.0", messages)
        self.assertIn("cluster.persona.execute.ok persona=Critic@1.0", messages)

        # Hop 1 (payload → IR): the declared weights are carried by the
        # resolver the scena stage actually used.
        cluster_ir = executor._resolve_stage_cluster("WeightedCluster@1.0")
        self.assertEqual(
            {key: entry.value for key, entry in cluster_ir.cognition["weights"].entries.items()},
            {"Analyst@1.0": 1, "Critic@1.0": 2},
        )
        # Hop 2 (same IR → real executor): attribution through the real route.
        attributed = ClusterExecutor(PersonaExecutor(hub)).execute(cluster_ir, "review", ExecutionContext())
        self.assertEqual(attributed.arbitration_metadata["declared_weights"], {"Analyst@1.0": 1, "Critic@1.0": 2})

    def test_i02_real_route_arbitration_unchanged_under_declared_weights(self) -> None:
        # I02: through the real managed route, weights favouring the later
        # sorted member do NOT change selection — first_non_empty preserved.
        hub = _W2M2FanoutHub()
        _weighted_population(hub, weights={"Analyst@1.0": 1, "Critic@1.0": 100})
        executor = ScenaExecutor(hub)

        result = executor.execute_spec(self._spec("run-w2m3-i02", "WeightedCluster@1.0"), initial_context={"variables": {}})

        self.assertEqual(result.status, "success")
        node_result = result.node_results["c1"]
        self.assertEqual(node_result.status, "success")
        self.assertEqual(node_result.output, "from-analyst")
        executed_models = {call["model"] for call in hub.backend.calls}
        self.assertEqual(executed_models, {"model.a", "model.b"})
        messages = " ".join(str(diag.get("message", "")) for diag in node_result.diagnostics)
        self.assertIn("cluster.persona.execute.ok persona=Analyst@1.0", messages)
        self.assertIn("cluster.persona.execute.ok persona=Critic@1.0", messages)

    def test_i03_real_route_declared_strategy_typed_failure_zero_provider_effects(self) -> None:
        # I03: a declared strategy fails typed through the FULL real managed
        # route — the node fails with the canonical typed payload and ZERO
        # provider invocations occur anywhere in the route.
        hub = _W2M2FanoutHub()
        _weighted_population(hub, weights={"Analyst@1.0": 1, "Critic@1.0": 2}, strategy="weighted_vote")
        executor = ScenaExecutor(hub)

        result = executor.execute_spec(self._spec("run-w2m3-i03", "WeightedCluster@1.0"), initial_context={"variables": {}})

        self.assertEqual(result.status, "failed")
        node_result = result.node_results["c1"]
        self.assertEqual(node_result.status, "failed")
        messages = " ".join(str(diag.get("message", "")) for diag in node_result.diagnostics)
        self.assertIn("unsupported execution strategy", messages)
        self.assertIn("weighted_vote", messages)
        self.assertEqual(hub.backend.calls, [])


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
