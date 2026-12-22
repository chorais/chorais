"""W2-M2 bounded managed-path fan-out — commission test-matrix suite.

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS2-M2-BOUNDED-MANAGED-FANOUT-IMPLEMENTATION-COMMISSION-01.
Companion: WS2-W2M2-TEST-MATRIX-01.md (34-case matrix).

In-suite coverage (matrix cases G01..G06, D01..D07, C01..C08, I01..I05 = 26
tests). Matrix cases R01..R06 (regression populations) and P01..P02
(preservation/recording) are dispositioned with evidence in the milestone
deliverables WS2-W2M2-D5 (regression ledger) and WS2-W2M2-D7 (recording),
as they are suite-execution and recording-integrity obligations rather than
single in-suite tests — see the deliverables for their PASS dispositions.

Discipline:
- Golden comparisons use a sequential ORACLE (the pre-W2-M2 member loop,
  reproduced test-locally against the same executor primitives) computed on a
  SEPARATE hub so gated/parallel backend calls never pollute the comparison.
  This is a test-local oracle, not a second production executor.
- Stable comparison fields (member keys/sorted ordering, arbitration
  selection, output values, typed error identity, logs, arbitration metadata,
  safety violations) are compared byte-identically. The adjudicated
  variable-field allowlist (W2-M2-D1 §3 decision 8) covers wall-clock
  timestamps, duration and actual completion order; none of those fields is
  compared here.
- Concurrency proofs use controlled barrier/event gating, never sleeps-as-
  assertions; every gated side_effect records the actual completion order.
- Deadline/timeout/drain evidence comes from direct-coordinator tests and the
  patched-join seam only — the managed cluster path hands NO deadlines to the
  coordinator (W2-M2-D1 §3 decision 6: no invented cancellation vocabulary).
"""

from __future__ import annotations

import io
import json
import re
import threading
import time
import unittest
import unittest.mock as mock
from collections import Counter
from contextlib import redirect_stderr, redirect_stdout
from itertools import permutations
from pathlib import Path
from typing import Any

from chord.ir.types import ClusterIR, ListIR, StringIR
from chord.cli import main as chord_cli_main
from chorais.cluster.registry import ClusterRegistry
from chorais.execution.compat import LegacyProviderRegistryShim
from chorais.execution.mock_engine import MockProviderBackend, MockProviderRegistry
from chorais.execution.types import ExecutionContext
from chorais.memory.registry import MemoryRegistry
from chorais.persona.registry import PersonaRegistry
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
from chorais.runtime.cluster_executor import (
    ClusterArbitrationError,
    ClusterExecutionError,
    ClusterExecutor,
    ClusterResult,
    ClusterRoutingError,
)
from chorais.runtime.errors import PersonaExecutionError, PersonaSafetyError
from chorais.runtime.governance_provider_pipe_contract import (
    RUNTIME_GOVERNANCE_SCHEMA_VERSION,
)
from chorais.runtime.parallel_coordinator import (
    JoinResult,
    ParallelCoordinator,
    Participant,
    ParticipantOutcome,
    ParticipantRecord,
    StrategyError,
)
from chorais.runtime.persona_executor import PersonaExecutor, PersonaResult
from chorais.runtime.runtime_classes import RuntimeState
from chorais.runtime.scena_executor import ScenaExecutor
from chorais.safety.registry import SafetyRegistry
from tests.mvp.scena._snapshot_hub_stub import SnapshotAuthorityHubMixin
from tests.unit.test_ws5a_persona_dispatch import _persona_context
from tests.unit.test_ws6a_cluster_dispatch import (
    _cluster_row,
    _DispatchCountingExecutor,
    _error_code,
    _error_metadata,
    _hand_cluster_plan,
    _persona_row,
    _registry,
    _run_cluster,
    _stage_end_metadata,
    _stage_executor,
)

# ---------------------------------------------------------------------------
# Hub and declared population (real route — no fake executors)
# ---------------------------------------------------------------------------


class _W2M2FanoutHub(SnapshotAuthorityHubMixin):
    """Hub backing the REAL managed execution route for W2-M2 tests.

    Real persona/cluster/memory/safety registries, real provider shim over a
    MockProviderRegistry backend. No fake persona or cluster executor is ever
    injected into the managed route (commission AC-08).
    """

    def __init__(self, backend: MockProviderBackend | None = None) -> None:
        self._init_snapshot_state("run-w2m2")
        mock_registry = MockProviderRegistry()
        self.backend = backend or MockProviderBackend(
            response={"text": "echo-default"},
            model_responses={
                "model.a": {"text": "from-analyst"},
                "model.b": {"text": "from-critic"},
            },
        )
        mock_registry.register_backend("echo", self.backend, identity_version="1.0")
        self.providers = LegacyProviderRegistryShim(mock_registry)
        self.memory = MemoryRegistry()
        self.safety = SafetyRegistry()
        self.personas = PersonaRegistry()
        self.clusters = ClusterRegistry()

    def get_provider(self, name: str) -> Any:
        return self.providers.get(name)

    def get_scena(self, run_id: str) -> Any:
        del run_id
        return object()

    def get_registry(self, category: str) -> Any:
        raise KeyError(category)

    def evaluate_scena_execution_envelope(self, **kwargs: Any) -> tuple[dict[str, Any], dict[str, Any]]:
        del kwargs
        return ({"allowed": True}, {"trace": []})

    def get_pipe(self, name: str) -> Any:
        raise KeyError(name)


def _register_population(
    hub: _W2M2FanoutHub,
    members: dict[str, tuple[str, str]] | None = None,
    extra_responses: dict[str, Any] | None = None,
) -> None:
    """Register personas ``{Name: (model, output_text)}`` plus a cluster over them."""
    members = members or {
        "Analyst": ("model.a", "from-analyst"),
        "Critic": ("model.b", "from-critic"),
    }
    for name, (model, text) in members.items():
        hub.personas.register_persona_payload(
            name,
            "1.0",
            {"provider": "echo", "model": model, "cognition": {"role": name.lower()}},
        )
        hub.backend.set_model_response(model, {"text": text})
    hub.clusters.register_cluster_payload(
        "ReviewCluster",
        "1.0",
        {
            "persona_ids": [f"{name}@1.0" for name in members],
            "cognition": {"consensus": "none"},
        },
    )
    if extra_responses:
        for model, text in extra_responses.items():
            hub.backend.set_model_response(model, {"text": text})


def _cluster_ir_with_members(members: list[str]) -> ClusterIR:
    return ClusterIR(
        name="ReviewCluster",
        version="1.0",
        cognition={"persona_ids": ListIR([StringIR(ref) for ref in members])},
        config={},
        profile="major",
    )


def _texts_for(members: dict[str, tuple[str, str]]) -> dict[str, str]:
    """The model→output-text map a registered population produces."""
    return {model: text for model, text in members.values()}


def _gated_backend(
    models_in_order: list[str], texts: dict[str, str] | None = None
) -> tuple[Any, list[str]]:
    """Backend side_effect forcing the given completion order (proof list).

    Member ``i`` blocks until member ``i-1`` has completed (5s cap so a serial
    or broken route FAILS the test instead of hanging). The actual completion
    order is recorded before each successor is released. ``texts`` maps each
    model to the output text the registered population declares (the
    side_effect overrides ``model_responses``, so it must reproduce the same
    texts the sequential oracle would produce).
    """
    declared_texts = texts or {}
    events = {model: threading.Event() for model in models_in_order}
    completions: list[str] = []
    lock = threading.Lock()

    def side_effect(model: str, args: dict, context: Any) -> Any:
        index = models_in_order.index(model)
        if index > 0:
            predecessor = models_in_order[index - 1]
            if not events[predecessor].wait(timeout=5):
                raise AssertionError(
                    f"predecessor {predecessor} did not complete before {model}"
                )
        with lock:
            completions.append(model)
        events[model].set()
        return {"text": declared_texts.get(model, f"from-{model}")}

    return side_effect, completions


def _sequential_cluster_execute(
    executor: ClusterExecutor,
    cluster_ir: ClusterIR,
    input_data: Any,
    context: Any,
) -> ClusterResult:
    """Sequential ORACLE: the pre-W2-M2 member loop (comparison baseline only).

    Reproduces the sequential semantics the W2-M2 contract preserves: sorted
    member order, per-member typed error channels, first_non_empty arbitration
    over successful results, honest arbitration metadata.
    """
    logs: list[str] = []
    executor._initialize_context(cluster_ir, context, logs)
    routed = executor._route_personas(cluster_ir, context)
    logs.append(f"cluster.routing.broadcast count={len(routed)}")
    results: dict[str, PersonaResult] = {}
    errors: dict[str, Exception] = {}
    safety: list[str] = []
    for key in sorted(routed):
        logs.append(f"cluster.persona.execute.start persona={key}")
        try:
            result = executor._persona_executor.execute(routed[key], input_data, context)
        except PersonaSafetyError as exc:
            logs.append(f"cluster.persona.execute.safety_error persona={key}")
            errors[key] = exc
            if exc.violations:
                safety.extend(exc.violations)
        except PersonaExecutionError as exc:
            logs.append(f"cluster.persona.execute.error persona={key}")
            errors[key] = exc
        else:
            logs.append(f"cluster.persona.execute.ok persona={key}")
            results[key] = result
            if result.safety_violations:
                safety.extend(result.safety_violations)
    selected_key, selected_output = executor._arbitrate(results)
    logs.append(f"cluster.arbitration.selected persona={selected_key}")
    return ClusterResult(
        output=selected_output,
        persona_results=results,
        arbitration_metadata={
            "strategy": "first_non_empty",
            "selected_persona": selected_key,
            "attempted_personas": sorted(routed),
            "successful_personas": sorted(results),
            "failed_personas": sorted(errors),
        },
        safety_violations=safety,
        logs=logs,
    )


def _stable_fields(result: ClusterResult) -> dict[str, Any]:
    """The byte-equal stable comparison projection (commission AC-05)."""
    return {
        "logs": list(result.logs),
        "arbitration_metadata": result.arbitration_metadata,
        "member_outputs": {
            key: result.persona_results[key].output
            for key in sorted(result.persona_results)
        },
        "member_result_keys": sorted(result.persona_results),
        "safety_violations": list(result.safety_violations),
        "output": result.output,
    }


def _assert_stable_equivalence(
    test: unittest.TestCase, parallel: ClusterResult, oracle: ClusterResult
) -> None:
    test.assertEqual(_stable_fields(parallel), _stable_fields(oracle))


class _ThreeMemberMembers:
    """Alpha/Beta/Gamma population with distinct models (matrix G02 fixtures)."""

    MEMBERS = {
        "Alpha": ("model.a", "from-alpha"),
        "Beta": ("model.c", "from-beta"),
        "Gamma": ("model.d", "from-gamma"),
    }
    MODELS = ["model.a", "model.c", "model.d"]


# ---------------------------------------------------------------------------
# G — golden deterministic members (sequential oracle equivalence)
# ---------------------------------------------------------------------------


class TestGoldenSequentialEquivalence(unittest.TestCase):
    """G01..G06: parallel output equals the sequential oracle on fixed fixtures."""

    def _oracle(self, members: dict[str, tuple[str, str]]) -> tuple[ClusterExecutor, ClusterIR, ClusterResult]:
        hub = _W2M2FanoutHub()
        _register_population(hub, members=members)
        executor = ClusterExecutor(PersonaExecutor(hub))
        cluster_ir = _cluster_ir_with_members([f"{name}@1.0" for name in members])
        oracle = _sequential_cluster_execute(executor, cluster_ir, "input", ExecutionContext())
        return executor, cluster_ir, oracle

    def _parallel(self, members: dict[str, tuple[str, str]]) -> ClusterResult:
        hub = _W2M2FanoutHub()
        _register_population(hub, members=members)
        executor = ClusterExecutor(PersonaExecutor(hub))
        cluster_ir = _cluster_ir_with_members([f"{name}@1.0" for name in members])
        return executor.execute(cluster_ir, "input", ExecutionContext())

    def test_g01_single_member_matches_sequential_oracle(self) -> None:
        # G01: one member, below any ceiling — same schema, identity, output.
        members = {"Analyst": ("model.a", "from-analyst")}
        executor, cluster_ir, oracle = self._oracle(members)
        hub = _W2M2FanoutHub()
        _register_population(hub, members=members)
        parallel = ClusterExecutor(PersonaExecutor(hub)).execute(
            cluster_ir, "input", ExecutionContext()
        )
        _assert_stable_equivalence(self, parallel, oracle)
        self.assertEqual(parallel.arbitration_metadata["selected_persona"], "Analyst@1.0")
        del executor

    def test_g02_three_members_all_represented_sorted_order(self) -> None:
        # G02: three members A/B/C, distinct nonempty outputs — all members
        # represented, stable sorted-key ordering, same selection as sequential.
        executor, cluster_ir, oracle = self._oracle(dict(_ThreeMemberMembers.MEMBERS))
        hub = _W2M2FanoutHub()
        _register_population(hub, members=dict(_ThreeMemberMembers.MEMBERS))
        parallel = ClusterExecutor(PersonaExecutor(hub)).execute(
            cluster_ir, "input", ExecutionContext()
        )
        del executor
        _assert_stable_equivalence(self, parallel, oracle)
        self.assertEqual(
            parallel.arbitration_metadata["attempted_personas"],
            ["Alpha@1.0", "Beta@1.0", "Gamma@1.0"],
        )
        self.assertEqual(parallel.arbitration_metadata["selected_persona"], "Alpha@1.0")
        self.assertEqual(parallel.output, "from-alpha")

    def test_g03_first_sorted_member_empty_output_arbitration_skips_it(self) -> None:
        # G03: first sorted member empty, second nonempty — selection follows
        # sorted-member semantics, never completion order.
        members = {"Analyst": ("model.a", ""), "Critic": ("model.b", "from-critic")}
        executor, cluster_ir, oracle = self._oracle(members)
        hub = _W2M2FanoutHub()
        _register_population(hub, members=members)
        parallel = ClusterExecutor(PersonaExecutor(hub)).execute(
            cluster_ir, "input", ExecutionContext()
        )
        del executor
        _assert_stable_equivalence(self, parallel, oracle)
        # Both members succeeded (empty output is a success, not a failure)...
        self.assertEqual(
            parallel.arbitration_metadata["successful_personas"],
            ["Analyst@1.0", "Critic@1.0"],
        )
        # ...but arbitration selects the first NON-EMPTY in sorted order.
        self.assertEqual(parallel.arbitration_metadata["selected_persona"], "Critic@1.0")
        self.assertEqual(parallel.output, "from-critic")

    def test_g04_all_outputs_empty_fails_arbitration_like_sequential(self) -> None:
        # G04: all outputs empty — same defined no-selection disposition as the
        # sequential oracle (which raises the identical typed arbitration
        # failure at its own _arbitrate call); no invented consensus.
        members = {"Analyst": ("model.a", ""), "Critic": ("model.b", "")}
        oracle_hub = _W2M2FanoutHub()
        _register_population(oracle_hub, members=members)
        oracle_executor = ClusterExecutor(PersonaExecutor(oracle_hub))
        cluster_ir = _cluster_ir_with_members([f"{name}@1.0" for name in members])
        with self.assertRaises(ClusterArbitrationError) as oracle_caught:
            _sequential_cluster_execute(
                oracle_executor, cluster_ir, "input", ExecutionContext()
            )

        hub = _W2M2FanoutHub()
        _register_population(hub, members=members)
        with self.assertRaises(ClusterArbitrationError) as parallel_caught:
            ClusterExecutor(PersonaExecutor(hub)).execute(
                cluster_ir, "input", ExecutionContext()
            )
        # Identical typed failure identity on both paths (byte-equal message).
        self.assertEqual(str(parallel_caught.exception), str(oracle_caught.exception))
        self.assertIn(
            "Arbitration found no non-empty persona output",
            str(parallel_caught.exception),
        )

    def test_g05_declared_cognition_config_and_identity_preserved(self) -> None:
        # G05: W2-M1 declared cognition/config carriage and member identity are
        # preserved through concurrent execution; version never invented.
        hub = _W2M2FanoutHub()
        _register_population(hub)
        executor = ClusterExecutor(PersonaExecutor(hub))
        cluster_ir = _cluster_ir_with_members(["Analyst@1.0", "Critic@1.0"])

        routed = executor._route_personas(cluster_ir, ExecutionContext())
        self.assertEqual(set(routed), {"Analyst@1.0", "Critic@1.0"})
        self.assertEqual(routed["Analyst@1.0"].cognition["role"], StringIR("analyst"))
        self.assertEqual(routed["Critic@1.0"].cognition["role"], StringIR("critic"))
        self.assertEqual(routed["Analyst@1.0"].version, "1.0")

        result = executor.execute(cluster_ir, "input", ExecutionContext())
        executed_models = {call["model"] for call in hub.backend.calls}
        self.assertEqual(executed_models, {"model.a", "model.b"})
        self.assertEqual(result.arbitration_metadata["attempted_personas"], ["Analyst@1.0", "Critic@1.0"])

    def test_g06_metadata_and_attribution_byte_equal_to_oracle(self) -> None:
        # G06: member metadata and attribution — logs, arbitration metadata,
        # member outputs, safety violations byte-equal vs the sequential oracle.
        executor, cluster_ir, oracle = self._oracle(
            {"Analyst": ("model.a", "from-analyst"), "Critic": ("model.b", "from-critic")}
        )
        hub = _W2M2FanoutHub()
        _register_population(hub)
        parallel = ClusterExecutor(PersonaExecutor(hub)).execute(
            cluster_ir, "input", ExecutionContext()
        )
        del executor
        # Byte-equal stable fields (AC-05 comparison contract, D1 decision 8).
        self.assertEqual(parallel.logs, oracle.logs)
        self.assertEqual(parallel.arbitration_metadata, oracle.arbitration_metadata)
        self.assertEqual(
            {k: v.output for k, v in parallel.persona_results.items()},
            {k: v.output for k, v in oracle.persona_results.items()},
        )
        self.assertEqual(parallel.safety_violations, oracle.safety_violations)
        self.assertEqual(parallel.output, oracle.output)


# ---------------------------------------------------------------------------
# D — dark limits and invalid conditions
# ---------------------------------------------------------------------------


class TestDarkLimitsAndInvalidConditions(unittest.TestCase):
    """D01..D07: ceilings, duplicates, unresolvable targets, refusal, typed errors."""

    def test_d01_fanout_above_runtime_ceiling_typed_refusal_before_dispatch(self) -> None:
        # D01 (WS6-A CLU-A05 contract): the accepted CeilingEvaluationEngine
        # fails the stage closed BEFORE any member dispatch when the authored
        # population exceeds the injected cluster fan-out ceiling.
        rows = [
            _cluster_row(),
            _persona_row("Alpha"),
            _persona_row("Beta"),
            _persona_row("Gamma"),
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
        result = dex.execute(context, _hand_cluster_plan(rows), state, "stage_cluster")
        self.assertEqual(result.status, "error")
        self.assertEqual(_error_code(result), "runtime_ceilings.cluster_fanout_exceeded")
        metadata = _error_metadata(result)
        self.assertEqual(metadata["field"], "max_cluster_fanout")
        self.assertEqual(metadata["expected"], 2)
        self.assertEqual(metadata["actual"], 3)
        self.assertEqual(metadata["cluster_member_count"], 3)
        # No member dispatch occurred beyond the ceiling.
        self.assertEqual(executor.dispatch_calls, 0)
        self.assertEqual(_stage_end_metadata(result, "cluster_provenance"), [])

    def test_d02_ceiling_boundary_exactly_equal_executes(self) -> None:
        # D02: population exactly equal to the ceiling executes — no off-by-one.
        rows = [_cluster_row(), _persona_row("Alpha"), _persona_row("Beta")]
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
        result = dex.execute(context, _hand_cluster_plan(rows), state, "stage_cluster")
        self.assertEqual(result.status, "success")
        self.assertEqual(executor.dispatch_calls, 2)

    def test_d03_duplicate_member_keys_collapse_by_key(self) -> None:
        # D03: duplicate member keys in the declared list collapse by key —
        # each declared member executes exactly once, no silent duplication.
        hub = _W2M2FanoutHub()
        _register_population(hub)
        executor = ClusterExecutor(PersonaExecutor(hub))
        cluster_ir = _cluster_ir_with_members(
            ["Analyst@1.0", "Critic@1.0", "Analyst@1.0"]
        )
        result = executor.execute(cluster_ir, "input", ExecutionContext())
        routed_keys = result.arbitration_metadata["attempted_personas"]
        self.assertEqual(routed_keys, ["Analyst@1.0", "Critic@1.0"])
        models = Counter(call["model"] for call in hub.backend.calls)
        self.assertEqual(models, {"model.a": 1, "model.b": 1})

    def test_d04_unresolvable_member_typed_routing_failure(self) -> None:
        # D04: missing/unresolvable registry target — canonical typed failure,
        # no fabricated member or result.
        hub = _W2M2FanoutHub()
        _register_population(hub)
        executor = ClusterExecutor(PersonaExecutor(hub))
        cluster_ir = _cluster_ir_with_members(["Analyst@1.0", "Ghost@1.0"])
        with self.assertRaises(ClusterRoutingError) as caught:
            executor.execute(cluster_ir, "input", ExecutionContext())
        self.assertIn(
            "Failed to resolve routed persona Ghost@1.0", str(caught.exception)
        )
        self.assertEqual(hub.backend.calls, [])

    def test_d05_governance_refusal_before_dispatch_never_invokes_denied_provider(self) -> None:
        # D05: governance denies one member BEFORE dispatch — the denied
        # member's provider is never invoked, the refusal is attributable, and
        # the surviving member still executes.
        hub = _W2M2FanoutHub()
        _register_population(hub)

        class _GovDeniedExecutor(PersonaExecutor):
            def __init__(self, inner_hub: Any, denied: set[str]) -> None:
                super().__init__(inner_hub)
                self._denied = denied

            def execute(self, persona_ir: Any, arguments: Any, context: Any) -> PersonaResult:
                if persona_ir.name in self._denied:
                    raise PersonaSafetyError(
                        "pre_dispatch", ["gov-denied:test-envelope"]
                    )
                return super().execute(persona_ir, arguments, context)

        executor = ClusterExecutor(_GovDeniedExecutor(hub, {"Analyst"}))
        cluster_ir = _cluster_ir_with_members(["Analyst@1.0", "Critic@1.0"])
        result = executor.execute(cluster_ir, "input", ExecutionContext())

        invoked = {call["model"] for call in hub.backend.calls}
        self.assertNotIn("model.a", invoked)  # denied member never reached provider
        self.assertIn("model.b", invoked)
        self.assertEqual(result.output, "from-critic")
        self.assertEqual(result.arbitration_metadata["failed_personas"], ["Analyst@1.0"])
        self.assertIn("gov-denied:test-envelope", result.safety_violations)
        self.assertIn(
            "cluster.persona.execute.safety_error persona=Analyst@1.0", result.logs
        )

    def test_d06_member_execution_failure_attributed_not_disguised(self) -> None:
        # D06: one member raises a typed persona execution failure — attributed
        # to the correct member, no fabricated collective agreement.
        hub = _W2M2FanoutHub()
        _register_population(hub)

        class _FailingExecutor(PersonaExecutor):
            def __init__(self, inner_hub: Any, failing: set[str]) -> None:
                super().__init__(inner_hub)
                self._failing = failing

            def execute(self, persona_ir: Any, arguments: Any, context: Any) -> PersonaResult:
                if persona_ir.name in self._failing:
                    raise PersonaExecutionError("member routed to a dead provider")
                return super().execute(persona_ir, arguments, context)

        executor = ClusterExecutor(_FailingExecutor(hub, {"Critic"}))
        cluster_ir = _cluster_ir_with_members(["Analyst@1.0", "Critic@1.0"])
        result = executor.execute(cluster_ir, "input", ExecutionContext())

        invoked = {call["model"] for call in hub.backend.calls}
        self.assertEqual(invoked, {"model.a"})  # failing member's provider untouched
        self.assertEqual(result.output, "from-analyst")
        self.assertEqual(result.arbitration_metadata["failed_personas"], ["Critic@1.0"])
        self.assertEqual(result.arbitration_metadata["successful_personas"], ["Analyst@1.0"])
        self.assertIn(
            "cluster.persona.execute.error persona=Critic@1.0", result.logs
        )
        self.assertEqual(result.safety_violations, [])

    def test_d07_invalid_coordinator_option_and_unsafe_context_fail_loudly(self) -> None:
        # D07 (a): unsupported timeout vocabulary on the coordinator fails loud
        # with the canonical StrategyError code — no silent unbounded fallback.
        participant = Participant(
            key="p:one",
            authored_order=0,
            work=lambda: ParticipantOutcome(status="succeeded"),
        )
        with self.assertRaises(StrategyError) as caught:
            ParallelCoordinator().join(
                [participant], strategy="all", timeout_mode="bogus"
            )
        self.assertEqual(caught.exception.code, "runtime.join.invalid_timeout_mode")

        # D07 (b): a context that cannot be safely isolated (slots-only, no
        # clone/dict/dataclass/`__dict__` copy semantics) is refused loudly —
        # never executed with a shared mutable context.
        class _SlotsOnlyContext:
            __slots__ = ("metadata", "logs")

            def __init__(self) -> None:
                self.metadata = {}
                self.logs = []

        hub = _W2M2FanoutHub()
        _register_population(hub)
        executor = ClusterExecutor(PersonaExecutor(hub))
        cluster_ir = _cluster_ir_with_members(["Analyst@1.0", "Critic@1.0"])
        with self.assertRaises(ClusterExecutionError) as isolation_caught:
            executor.execute(cluster_ir, "input", _SlotsOnlyContext())
        self.assertIn(
            "cannot be safely isolated", str(isolation_caught.exception)
        )
        self.assertEqual(hub.backend.calls, [])


# ---------------------------------------------------------------------------
# C — concurrency schedules (barrier-controlled, deterministic proofs)
# ---------------------------------------------------------------------------


class TestConcurrencySchedules(unittest.TestCase):
    """C01..C08: completion-order independence, isolation, deterministic identity."""

    def _two_member_population(self) -> dict[str, tuple[str, str]]:
        return {"Analyst": ("model.a", "from-analyst"), "Critic": ("model.b", "from-critic")}

    def _oracle_for(self, members: dict[str, tuple[str, str]]) -> ClusterResult:
        hub = _W2M2FanoutHub()
        _register_population(hub, members=members)
        executor = ClusterExecutor(PersonaExecutor(hub))
        cluster_ir = _cluster_ir_with_members([f"{name}@1.0" for name in members])
        return _sequential_cluster_execute(executor, cluster_ir, "input", ExecutionContext())

    def test_c01_completion_inversion_preserves_sorted_selection(self) -> None:
        # C01: Critic (model.b) completes BEFORE Analyst (model.a); Analyst
        # sorts first — post-join output order and arbitration still equal the
        # sequential oracle, and selection follows sorted order not completion.
        members = self._two_member_population()
        side_effect, completions = _gated_backend(
            ["model.b", "model.a"], _texts_for(members)
        )
        hub = _W2M2FanoutHub(backend=MockProviderBackend(side_effect=side_effect))
        _register_population(hub, members=members)
        executor = ClusterExecutor(PersonaExecutor(hub))
        cluster_ir = _cluster_ir_with_members(["Analyst@1.0", "Critic@1.0"])

        result = executor.execute(cluster_ir, "input", ExecutionContext())

        # Actual overlap/inversion proof: completion order was b then a.
        self.assertEqual(completions, ["model.b", "model.a"])
        _assert_stable_equivalence(self, result, self._oracle_for(members))
        self.assertEqual(result.arbitration_metadata["selected_persona"], "Analyst@1.0")

    def test_c02_all_completion_permutations_invariant(self) -> None:
        # C02: all 3! completion permutations for Alpha/Beta/Gamma — stable
        # fields byte-equal to the sequential oracle every time.
        members = dict(_ThreeMemberMembers.MEMBERS)
        oracle = self._oracle_for(members)
        cluster_ir = _cluster_ir_with_members([f"{name}@1.0" for name in members])
        for order in permutations(_ThreeMemberMembers.MODELS):
            with self.subTest(order=order):
                side_effect, completions = _gated_backend(
                    list(order), _texts_for(members)
                )
                hub = _W2M2FanoutHub(
                    backend=MockProviderBackend(side_effect=side_effect)
                )
                _register_population(hub, members=members)
                executor = ClusterExecutor(PersonaExecutor(hub))
                result = executor.execute(cluster_ir, "input", ExecutionContext())
                self.assertEqual(completions, list(order))
                _assert_stable_equivalence(self, result, oracle)

    def test_c03_worker_contexts_isolated_no_cross_member_leakage(self) -> None:
        # C03: each worker mutates only its own forked context; no worker ever
        # observes another member's probe at dispatch time (forks pre-date all
        # probes), and merge-back lands both probes on the parent after join.
        members = self._two_member_population()
        observations: list[Any] = []
        lock = threading.Lock()

        def side_effect(model: str, args: dict, context: Any) -> Any:
            probe = f"probe_{model}"
            other = (
                "probe_model.b" if model == "model.a" else "probe_model.a"
            )
            with lock:
                # Observed BEFORE this member writes: must not see the sibling.
                observations.append(context.metadata.get(other))
            context.metadata[probe] = True
            return {"text": f"from-{model}"}

        hub = _W2M2FanoutHub(backend=MockProviderBackend(side_effect=side_effect))
        _register_population(hub, members=members)
        executor = ClusterExecutor(PersonaExecutor(hub))
        cluster_ir = _cluster_ir_with_members(["Analyst@1.0", "Critic@1.0"])
        context = ExecutionContext()

        result = executor.execute(cluster_ir, "input", context)

        self.assertEqual(sorted(result.persona_results), ["Analyst@1.0", "Critic@1.0"])
        self.assertEqual(observations, [None, None])
        self.assertIn("probe_model.a", context.metadata)
        self.assertIn("probe_model.b", context.metadata)

    def test_c04_identity_allocation_deterministic_under_inversion(self) -> None:
        # C04: invocation/member identities are allocated before dispatch and
        # are stable per declared member independent of completion order.
        members = self._two_member_population()
        side_effect, completions = _gated_backend(["model.b", "model.a"])
        hub = _W2M2FanoutHub(backend=MockProviderBackend(side_effect=side_effect))
        _register_population(hub, members=members)
        executor = ClusterExecutor(PersonaExecutor(hub))
        cluster_ir = _cluster_ir_with_members(["Analyst@1.0", "Critic@1.0"])

        real_join = ParallelCoordinator.join
        captured: list[tuple[str, int]] = []

        def spy(coordinator: ParallelCoordinator, participants: list, **kwargs: Any):
            captured.extend((p.key, p.authored_order) for p in participants)
            return real_join(coordinator, participants, **kwargs)

        with mock.patch.object(ParallelCoordinator, "join", spy):
            result = executor.execute(cluster_ir, "input", ExecutionContext())

        self.assertEqual(completions, ["model.b", "model.a"])  # inverted completion
        # Identity allocation: sorted member keys, authored order 0..n —
        # independent of the completion order above.
        self.assertEqual(
            captured,
            [("persona:Analyst@1.0", 0), ("persona:Critic@1.0", 1)],
        )
        self.assertEqual(result.arbitration_metadata["selected_persona"], "Analyst@1.0")

    def test_c05_participant_deadline_classification_bounded(self) -> None:
        # C05: a slow member reaches its deadline while the fast member
        # completes — existing coordinator classification applies. Two
        # source-verified sub-cases (chorais/runtime/parallel_coordinator.py
        # _drain_stragglers passes participant_deadline_s=None, so a
        # participant's OWN deadline yields zero drain grace while a join-level
        # participant_deadline_s keeps the full drain grace):
        # (a) join-level deadline: the slow member completes inside the bounded
        #     drain; its outcome is RECORDED post-join (the effect happened —
        #     never labelled unexecuted), attributed via the canonical timeout
        #     error, and NOT aggregated into the merged output.
        # (b) participant-level deadline: the drain grace is zero by contract
        #     (the participant's own deadline already expired), so the record
        #     preserves uncertainty — outcome None, drain_expired True — never
        #     a fabricated result and never an "unexecuted" claim.
        # (a) — join-level participant_deadline_s.
        invocations: list[str] = []
        lock = threading.Lock()

        def fast_work() -> ParticipantOutcome:
            with lock:
                invocations.append("fast")
            return ParticipantOutcome(status="succeeded", outputs={"k": "fast"})

        def slow_work() -> ParticipantOutcome:
            with lock:
                invocations.append("slow")
            time.sleep(0.5)
            return ParticipantOutcome(status="succeeded", outputs={"k": "slow"})

        participants = [
            Participant(key="p:fast", authored_order=0, work=fast_work),
            Participant(key="p:slow", authored_order=1, work=slow_work),
        ]
        start = time.monotonic()
        join_result = ParallelCoordinator().join(
            participants,
            strategy="all",
            timeout_mode="continue",
            participant_deadline_s=0.3,
        )
        duration = time.monotonic() - start

        records = {record.key: record for record in join_result.records}
        self.assertEqual(records["p:fast"].status, "succeeded")
        self.assertIsNotNone(records["p:fast"].outcome)
        self.assertFalse(records["p:fast"].post_join)
        # Timeout = the WAIT expired, not that the effect never happened: the
        # slow member completed inside the bounded drain and its outcome is
        # recorded as post-join evidence.
        self.assertEqual(records["p:slow"].status, "timeout")
        self.assertIsNotNone(records["p:slow"].outcome)
        self.assertEqual(records["p:slow"].outcome.status, "succeeded")
        self.assertEqual(records["p:slow"].outcome.outputs, {"k": "slow"})
        self.assertTrue(records["p:slow"].post_join)
        self.assertFalse(records["p:slow"].drain_expired)
        # Attribution: the canonical participant-timeout error is recorded for
        # the slow member; the fast output is the only aggregated output (the
        # late-drained slow output is never promoted into the merge).
        timeout_errors = [
            error
            for error in join_result.errors
            if error.get("code") == "runtime.join.participant_timeout"
        ]
        self.assertEqual(len(timeout_errors), 1)
        self.assertEqual(join_result.merged_outputs, {"k": "fast"})
        # Bounded: the join waited only for the slow member's 0.5s completion
        # inside the drain, never the full 5s grace horizon.
        self.assertLess(duration, 4.5)
        # No blind retry: exactly one invocation of each participant.
        self.assertEqual(Counter(invocations), {"fast": 1, "slow": 1})

        # (b) — participant-level deadline_s: zero drain grace by contract.
        invocations_b: list[str] = []

        def slow_work_b() -> ParticipantOutcome:
            invocations_b.append("slow")
            time.sleep(0.5)
            return ParticipantOutcome(status="succeeded", outputs={"k": "slow"})

        participants_b = [
            Participant(key="p:slow", authored_order=0, work=slow_work_b, deadline_s=0.2),
        ]
        join_result_b = ParallelCoordinator().join(
            participants_b, strategy="all", timeout_mode="continue"
        )
        record_b = join_result_b.records[0]
        self.assertEqual(record_b.status, "timeout")
        # Uncertainty preserved: no fabricated outcome, no "unexecuted" claim.
        self.assertIsNone(record_b.outcome)
        self.assertTrue(record_b.post_join)
        self.assertTrue(record_b.drain_expired)
        timeout_errors_b = [
            error
            for error in join_result_b.errors
            if error.get("code") == "runtime.join.participant_timeout"
        ]
        self.assertEqual(len(timeout_errors_b), 1)
        self.assertIn(
            "exceeded its deadline", str(timeout_errors_b[0].get("message", ""))
        )
        self.assertEqual(join_result_b.merged_outputs, {})
        self.assertEqual(invocations_b, ["slow"])

    def test_c06_deferred_cancellation_bounded_drain(self) -> None:
        # C06: first-strategy decision fires on the fast member; the still-
        # running slow member is deferred-cancelled with a bounded drain. The
        # join returns within the drain grace (never the slow member's full
        # duration); the straggler record is 'abandoned' post-join with no
        # outcome (it never completed); no unbounded hang.
        invocations: list[str] = []
        lock = threading.Lock()

        def fast_work() -> ParticipantOutcome:
            with lock:
                invocations.append("fast")
            time.sleep(0.05)
            return ParticipantOutcome(status="succeeded", outputs={"k": "fast"})

        def slow_work() -> ParticipantOutcome:
            with lock:
                invocations.append("slow")
            time.sleep(9.0)
            return ParticipantOutcome(status="succeeded", outputs={"k": "slow"})

        participants = [
            Participant(key="p:fast", authored_order=0, work=fast_work),
            Participant(key="p:slow", authored_order=1, work=slow_work),
        ]
        start = time.monotonic()
        join_result = ParallelCoordinator().join(participants, strategy="first")
        duration = time.monotonic() - start

        records = {record.key: record for record in join_result.records}
        self.assertEqual(records["p:fast"].status, "succeeded")
        # Bounded drain observed: join returned well before the slow member's
        # 9s completion (default drain grace ≈ 5s).
        self.assertLess(duration, 7.0)
        self.assertTrue(records["p:slow"].post_join)
        self.assertTrue(records["p:slow"].drain_expired)
        self.assertEqual(records["p:slow"].status, "abandoned")
        self.assertIsNone(records["p:slow"].outcome)
        self.assertEqual(Counter(invocations), {"fast": 1, "slow": 1})

    def test_c07_effect_completing_after_timeout_is_reported_not_retried(self) -> None:
        # C07 (a): a provider effect that completes DURING the bounded drain
        # after its deadline — the outcome is reported (the effect happened),
        # the invocation happened exactly once, and nothing retried it.
        invocations: list[int] = []
        lock = threading.Lock()

        def slow_work() -> ParticipantOutcome:
            with lock:
                invocations.append(1)
            time.sleep(0.4)
            return ParticipantOutcome(status="succeeded", outputs={"k": "slow"})

        participant = Participant(key="p:slow", authored_order=0, work=slow_work)
        join_result = ParallelCoordinator().join(
            [participant],
            strategy="all",
            timeout_mode="continue",
            participant_deadline_s=0.2,
        )
        record = join_result.records[0]
        self.assertEqual(record.status, "timeout")
        # The external effect DID happen (drained completion): outcome present.
        self.assertIsNotNone(record.outcome)
        self.assertEqual(record.outcome.status, "succeeded")
        self.assertTrue(record.post_join)
        self.assertFalse(record.drain_expired)
        # Nothing was promoted into the merge and the canonical timeout error
        # names the deadline expiry — never an "unexecuted"/"not-run" claim.
        self.assertEqual(join_result.merged_outputs, {})
        timeout_errors = [
            error
            for error in join_result.errors
            if error.get("code") == "runtime.join.participant_timeout"
        ]
        self.assertEqual(len(timeout_errors), 1)
        self.assertIn(
            "exceeded its deadline", str(timeout_errors[0].get("message", ""))
        )
        # No blind retry: exactly one invocation.
        self.assertEqual(len(invocations), 1)

        # C07 (b) — managed-path seam: a refused participant (empty-metadata
        # outcome) is outcome-unknown, surfaced through the canonical typed
        # channel, never disguised as success and never retried, while the
        # succeeded member still projects.
        hub = _W2M2FanoutHub()
        _register_population(hub)
        executor = ClusterExecutor(PersonaExecutor(hub))
        cluster_ir = _cluster_ir_with_members(["Analyst@1.0", "Critic@1.0"])

        refused_record = ParticipantRecord(
            key="persona:Analyst@1.0",
            authored_order=0,
            status="refused",
            outcome=ParticipantOutcome(status="refused"),
        )
        succeeded_record = ParticipantRecord(
            key="persona:Critic@1.0",
            authored_order=1,
            status="succeeded",
            outcome=ParticipantOutcome(
                status="succeeded",
                native_result=PersonaResult(
                    output="from-critic",
                    memory_written=[],
                    safety_violations=[],
                    provider_metadata={},
                    logs=[],
                ),
                metadata={"member_key": "Critic@1.0", "kind": "result"},
            ),
        )
        synthetic = JoinResult(
            status="error",
            strategy="all",
            quorum_n=None,
            merged_outputs={},
            records=(refused_record, succeeded_record),
            winner=None,
            errors=(),
            join_evidence={},
            decision_kind="complete",
        )

        def fake_join(coordinator: ParallelCoordinator, participants: list, **kwargs: Any):
            del coordinator, participants, kwargs
            return synthetic

        # Drive the private post-join projection seam directly with the
        # synthetic join result (D1 §3 decision 5: the projection is a private
        # seam, unit-testable with synthetic records).
        context = ExecutionContext()
        routed = executor._route_personas(cluster_ir, context)
        logs: list[str] = []
        safety: list[str] = []
        with mock.patch.object(ParallelCoordinator, "join", fake_join):
            persona_results, persona_errors = executor._execute_members(
                routed, "input", context, logs, safety
            )

        self.assertEqual(sorted(persona_results), ["Critic@1.0"])
        self.assertEqual(sorted(persona_errors), ["Analyst@1.0"])
        refused_error = persona_errors["Analyst@1.0"]
        self.assertIsInstance(refused_error, PersonaExecutionError)
        self.assertIn("outcome-unknown", str(refused_error))
        self.assertIn("not retried", str(refused_error))
        # Classification evidence: the refused record is outcome_unknown.
        kind, _outcome = executor._classify_record(refused_record)
        self.assertEqual(kind, "outcome_unknown")

    def test_c08_mixed_failures_project_deterministically(self) -> None:
        # C08: two members fail (one typed execution failure, one typed safety
        # refusal), one succeeds — deterministic result projection with
        # per-member failure metadata and existing arbitration policy.
        hub = _W2M2FanoutHub()
        _register_population(hub, members=dict(_ThreeMemberMembers.MEMBERS))

        class _MixedFailureExecutor(PersonaExecutor):
            def __init__(self, inner_hub: Any) -> None:
                super().__init__(inner_hub)

            def execute(self, persona_ir: Any, arguments: Any, context: Any) -> PersonaResult:
                if persona_ir.name == "Alpha":
                    raise PersonaExecutionError("alpha routed to a dead provider")
                if persona_ir.name == "Gamma":
                    raise PersonaSafetyError("pre_dispatch", ["gov-denied:gamma"])
                return super().execute(persona_ir, arguments, context)

        executor = ClusterExecutor(_MixedFailureExecutor(hub))
        cluster_ir = _cluster_ir_with_members(
            ["Alpha@1.0", "Beta@1.0", "Gamma@1.0"]
        )
        result = executor.execute(cluster_ir, "input", ExecutionContext())

        self.assertEqual(sorted(result.persona_results), ["Beta@1.0"])
        self.assertEqual(result.arbitration_metadata["selected_persona"], "Beta@1.0")
        self.assertEqual(result.output, "from-beta")
        self.assertEqual(
            result.arbitration_metadata["failed_personas"], ["Alpha@1.0", "Gamma@1.0"]
        )
        self.assertEqual(result.arbitration_metadata["successful_personas"], ["Beta@1.0"])
        self.assertIn("gov-denied:gamma", result.safety_violations)
        self.assertIn("cluster.persona.execute.error persona=Alpha@1.0", result.logs)
        self.assertIn(
            "cluster.persona.execute.safety_error persona=Gamma@1.0", result.logs
        )
        invoked = {call["model"] for call in hub.backend.calls}
        self.assertEqual(invoked, {"model.c"})


# ---------------------------------------------------------------------------
# I — real-route integration (no fake ClusterExecutor anywhere)
# ---------------------------------------------------------------------------


class TestRealRouteIntegration(unittest.TestCase):
    """I01..I05: real managed Scena→Cluster→Persona→Registry→provider route."""

    def _spec(self, run_id: str, step: dict[str, Any]) -> dict[str, Any]:
        return {"run_id": run_id, "steps": [step]}

    def test_i01_flagship_real_route_concurrent_overlap_proof(self) -> None:
        # I01 (flagship): real managed Scena cluster stage with a declared
        # versioned cluster and providers; BOTH members must actually overlap
        # (threading.Barrier(2)) — a serial member loop breaks the barrier and
        # fails this test. No fake ClusterExecutor anywhere in the route.
        barrier = threading.Barrier(2, timeout=5)
        declared_texts = {"model.a": "from-analyst", "model.b": "from-critic"}

        def side_effect(model: str, args: dict, context: Any) -> Any:
            barrier.wait()
            return {"text": declared_texts[model]}

        hub = _W2M2FanoutHub(backend=MockProviderBackend(side_effect=side_effect))
        _register_population(hub)
        executor = ScenaExecutor(hub)
        spec = self._spec(
            "run-w2m2-i01",
            {
                "id": "c1",
                "kind": "cluster",
                "cluster": "ReviewCluster@1.0",
                "prompt": "review",
                "output_name": "out",
            },
        )

        result = executor.execute_spec(spec, initial_context={"variables": {}})

        self.assertEqual(result.status, "success")
        node_result = result.node_results["c1"]
        self.assertEqual(node_result.status, "success")
        self.assertEqual(node_result.output, "from-analyst")
        executed_models = {call["model"] for call in hub.backend.calls}
        self.assertEqual(executed_models, {"model.a", "model.b"})
        messages = " ".join(str(diag.get("message", "")) for diag in node_result.diagnostics)
        self.assertIn("cluster.persona.execute.ok persona=Analyst@1.0", messages)
        self.assertIn("cluster.persona.execute.ok persona=Critic@1.0", messages)

    def test_i02_real_route_slow_and_normal_members_both_execute(self) -> None:
        # I02: real route with one slow provider and one normal — deadline-free
        # managed path (D1 decision 6): both members execute, sorted
        # first_non_empty arbitration preserved, no member lost.
        declared_texts = {"model.a": "from-analyst", "model.b": "from-critic"}

        def side_effect(model: str, args: dict, context: Any) -> Any:
            if model == "model.a":
                time.sleep(0.1)
            return {"text": declared_texts[model]}

        hub = _W2M2FanoutHub(backend=MockProviderBackend(side_effect=side_effect))
        _register_population(hub)
        executor = ScenaExecutor(hub)
        spec = self._spec(
            "run-w2m2-i02",
            {
                "id": "c1",
                "kind": "cluster",
                "cluster": "ReviewCluster@1.0",
                "prompt": "review",
                "output_name": "out",
            },
        )

        result = executor.execute_spec(spec, initial_context={"variables": {}})

        self.assertEqual(result.status, "success")
        node_result = result.node_results["c1"]
        self.assertEqual(node_result.output, "from-analyst")
        executed_models = {call["model"] for call in hub.backend.calls}
        self.assertEqual(executed_models, {"model.a", "model.b"})
        messages = " ".join(str(diag.get("message", "")) for diag in node_result.diagnostics)
        self.assertIn("cluster.persona.execute.ok persona=Analyst@1.0", messages)
        self.assertIn("cluster.persona.execute.ok persona=Critic@1.0", messages)

    def test_i03_accepted_output_journal_integrity_and_zero_reinvocation(self) -> None:
        # I03: accepted-output journal + recorded replay. The canonical CLI
        # fixture route is used (JUSTIFIED SUBSTITUTION, recorded): member-
        # level accepted-output journalling writes live in stage_executor.py
        # (NOT in the W2-M2-modified cluster_executor.py), and full zero-call
        # recorded replay semantics are evidenced by R03 (WS-7 M1–M4, 178
        # tests). This case evidences that the canonical cluster execution
        # still journals member-level accepted outputs with verifiable
        # integrity, and that integrity verification re-invokes nothing.
        before = {id(journal) for journal in journals_for_execution_id("trace:Demo")}
        stdout, stderr = io.StringIO(), io.StringIO()
        with redirect_stdout(stdout), redirect_stderr(stderr):
            rc = chord_cli_main([
                "run",
                "tests/fixtures/cluster/ws6a_cluster_execution.chord",
                "--output",
                "json",
                "--no-color",
            ])
        self.assertEqual(rc, 0, stderr.getvalue()[:400])
        payload = json.loads(re.search(r"\{.*\}", stdout.getvalue(), re.S).group(0))
        self.assertEqual(payload["status"], "terminated")

        journals = [
            journal
            for journal in journals_for_execution_id("trace:Demo")
            if id(journal) not in before
        ]
        self.assertGreaterEqual(len(journals), 1)
        member_records = [
            record
            for journal in journals
            for record in journal.records()
            if record.stage_id == "stage_Deliberate"
        ]
        self.assertGreaterEqual(len(member_records), 2)
        self.assertEqual(
            sorted({record.persona_name for record in member_records}),
            ["Analyst", "Skeptic"],
        )
        for record in member_records:
            self.assertEqual(record.execution_id, "trace:Demo")
            self.assertEqual(record.acceptance, "accepted")

        # Zero-call integrity verification: verifying recorded evidence creates
        # no new journal records and re-invokes no provider effect.
        records_before = sum(len(j.records()) for j in journals)
        for journal in journals:
            for record in journal.records():
                self.assertTrue(journal.verify_integrity(record))
        records_after = sum(len(j.records()) for j in journals)
        self.assertEqual(records_before, records_after)

    def test_i04_ws6_arbitration_authority_unchanged(self) -> None:
        # I04: WS6-C/D authored agreement route unaffected — the canonical
        # authored-cluster dispatch keeps deterministic first_non_empty
        # arbitration, honest classification, and no quorum/consensus fields.
        rows = [
            _cluster_row(),
            _persona_row("Analyst", question="hi"),
            _persona_row("Skeptic", question="hi"),
        ]
        result = _run_cluster(rows, PersonaExecutor(_registry()))
        self.assertEqual(result.status, "success")
        arbitration = result.outputs["arbitration"]
        self.assertEqual(arbitration["strategy"], "first_non_empty")
        self.assertEqual(
            arbitration["classification"], "deterministic_minimal_arbitration"
        )
        self.assertEqual(arbitration["selected_participant"], "persona:Analyst#0")
        for forbidden in ("quorum", "consensus", "vote", "synthesis"):
            self.assertNotIn(forbidden, arbitration)

    def test_i05_versioned_declaration_and_precedence_end_to_end(self) -> None:
        # I05: versioned declaration, declared cognition carriage and member
        # identity end-to-end through the real Scena route (W2-M1 flagship
        # shape preserved under W2-M2 concurrency).
        hub = _W2M2FanoutHub()
        _register_population(hub)
        executor = ScenaExecutor(hub)
        spec = self._spec(
            "run-w2m2-i05",
            {
                "id": "c1",
                "kind": "cluster",
                "cluster": "ReviewCluster@1.0",
                "prompt": "review",
                "output_name": "out",
            },
        )

        result = executor.execute_spec(spec, initial_context={"variables": {}})

        self.assertEqual(result.status, "success")
        node_result = result.node_results["c1"]
        self.assertEqual(node_result.output, "from-analyst")
        executed_models = {call["model"] for call in hub.backend.calls}
        self.assertEqual(executed_models, {"model.a", "model.b"})
        messages = " ".join(str(diag.get("message", "")) for diag in node_result.diagnostics)
        for member_key in ("Analyst@1.0", "Critic@1.0"):
            self.assertIn(f"cluster.persona.execute.ok persona={member_key}", messages)
        # Declared cognition carriage survives end-to-end (W2-M1 contract).
        cluster_ir = executor._resolve_stage_cluster("ReviewCluster@1.0")
        persona_ids = cluster_ir.cognition["persona_ids"]
        self.assertEqual(
            [item.value for item in persona_ids.items], ["Analyst@1.0", "Critic@1.0"]
        )


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
