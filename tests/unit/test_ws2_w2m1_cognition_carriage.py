"""W2-M1 focused acceptance tests — WS-2 Cognitive Orchestration Realisation.

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS2-M1-COGNITIVE-ORCHESTRATION-IMPLEMENTATION-COMMISSION-01.

Coverage:
- AC-01/AC-02: declared cognition/config carriage across the four managed-path
  loss points (cluster route, assembly persona/cluster reconstruction, scena
  stage dispatch), with no fabricated values and binding config-overrides-
  cognition precedence.
- AC-03: real managed Scena cluster-stage executability through the REAL
  ClusterExecutor/PersonaExecutor/Registry route — no fake executor injection.
- AC-04: explicit typed failures for missing/ambiguous/unresolvable targets,
  and exact preservation of the pre-W2-M1 fallback shape for stub-executor
  populations (no registry available).
"""

from __future__ import annotations

import unittest
from dataclasses import dataclass
from typing import Any

from chord.ir.types import (
    AssemblyIR,
    BooleanIR,
    ClusterIR,
    GraphIR,
    ListIR,
    MapIR,
    NodeIR,
    NullIR,
    NumberIR,
    PersonaIR,
    StringIR,
    UseIR,
)
from chorais.cluster.registry import ClusterRegistry
from chorais.execution.compat import LegacyProviderRegistryShim
from chorais.execution.mock_engine import MockProviderBackend, MockProviderRegistry
from chorais.memory.registry import MemoryRegistry
from chorais.persona.registry import PersonaRegistry
from chorais.runtime.assembly_executor import AssemblyExecutor, AssemblyNodeError
from chorais.runtime.cluster_executor import ClusterExecutor
from chorais.execution.types import ExecutionContext
from chorais.runtime.persona_executor import PersonaExecutor
from chorais.runtime.scena_executor import ScenaExecutor
from chorais.safety.registry import SafetyRegistry
from tests.mvp.scena._snapshot_hub_stub import SnapshotAuthorityHubMixin


# ---------------------------------------------------------------------------
# Shared helpers
# ---------------------------------------------------------------------------


@dataclass
class _FakeEntry:
    metadata_extensions: dict[str, Any]


class _FakeScenaRegistry:
    def __init__(self, run_id: str) -> None:
        self._run_id = run_id
        self._entry = _FakeEntry(
            metadata_extensions={
                "governance_contract": {},
                "security_contract": {"trust_level": "trusted", "workspace_id": "ws-w2m1"},
                "provenance_contract": {"source_type": "runtime", "source_id": f"scena:{run_id}"},
                "federation_contract": {},
                "precedence_contract": {},
                "scena_lifecycle_contract": {"state": "PENDING", "storage_tier": "HOT"},
            }
        )

    def get_entry(self, run_id: str) -> _FakeEntry:
        if run_id != self._run_id:
            raise KeyError(run_id)
        return self._entry

    def list(self) -> list[str]:
        return [self._run_id]

    def _transition(self, run_id: str, target: Any) -> None:
        del run_id, target


class _W2M1RealRouteHub(SnapshotAuthorityHubMixin):
    """Hub backing the REAL managed execution route.

    Exposes providers/memory/safety/personas/clusters so
    ``coerce_runtime_registry_hub`` returns it unchanged — the persona/cluster
    registries are REAL (``get()`` and ``list()`` both functional, so bare-name
    scena resolution works) and provider invocation runs through the legacy
    provider shim over a ``MockProviderRegistry`` backend. No fake persona or
    cluster executor is injected anywhere (commission AC-03).
    """

    def __init__(self, backend: MockProviderBackend | None = None) -> None:
        self._init_snapshot_state("run-w2m1")
        self._scena_registry = _FakeScenaRegistry("run-w2m1")
        mock = MockProviderRegistry()
        self.backend = backend or MockProviderBackend(
            response={"text": "echo-default"},
            model_responses={"model.a": {"text": "from-analyst"}, "model.b": {"text": "from-critic"}},
        )
        mock.register_backend("echo", self.backend, identity_version="1.0")
        self.providers = LegacyProviderRegistryShim(mock)
        self.memory = MemoryRegistry()
        self.safety = SafetyRegistry()
        self.personas = PersonaRegistry()
        self.clusters = ClusterRegistry()

    def get_provider(self, name: str) -> Any:
        return self.providers.get(name)

    def get_scena(self, run_id: str) -> Any:
        if run_id != self._run_id:
            raise KeyError(run_id)
        return object()

    def get_registry(self, category: str) -> Any:
        if category == "scenas":
            return self._scena_registry
        raise KeyError(category)

    def evaluate_scena_execution_envelope(self, **kwargs: Any) -> tuple[dict[str, Any], dict[str, Any]]:
        del kwargs
        return ({"allowed": True}, {"trace": []})

    def get_pipe(self, name: str) -> Any:
        raise KeyError(name)


def _register_declared_population(hub: _W2M1RealRouteHub) -> None:
    """Register the standard declared persona/cluster population."""
    hub.personas.register_persona_payload(
        "Analyst",
        "1.0",
        {"provider": "echo", "model": "model.a", "cognition": {"role": "analyst"}},
    )
    hub.personas.register_persona_payload(
        "Critic",
        "1.0",
        {"provider": "echo", "model": "model.b", "cognition": {"role": "critic"}},
    )
    hub.clusters.register_cluster_payload(
        "ReviewCluster",
        "1.0",
        {
            "persona_ids": ["Analyst@1.0", "Critic@1.0"],
            "cognition": {"consensus": "none"},
        },
    )


def _cluster_ir_with_members(members: list[str]) -> ClusterIR:
    return ClusterIR(
        name="ReviewCluster",
        version="1.0",
        cognition={"persona_ids": ListIR([StringIR(ref) for ref in members])},
        config={},
        profile="major",
    )


def _make_node(
    node_id: str,
    using: str,
    *,
    provider: str | None = "echo",
    model: str | None = "model.a",
    args: dict[str, Any] | None = None,
) -> NodeIR:
    providers = {provider: StringIR(provider)} if provider else {}
    models = {model: StringIR(model)} if model else {}
    return NodeIR(
        id=node_id,
        using=using,
        args=args or {},
        routing={},
        providers=providers,
        models=models,
        execution={},
        memory={},
        generic_blocks={},
        hooks={},
        signals={},
    )


# ---------------------------------------------------------------------------
# Loss point 1 — ClusterExecutor registry route (direct)
# ---------------------------------------------------------------------------


class TestClusterRouteCognitionCarriage(unittest.TestCase):
    def setUp(self) -> None:
        self.hub = _W2M1RealRouteHub()
        self.executor = ClusterExecutor(PersonaExecutor(self.hub))
        self.context = ExecutionContext()

    def test_registry_route_carries_declared_cognition(self) -> None:
        """Loss point 1: routed PersonaIR carries declared cognition (was {})."""
        self.hub.personas.register_persona_payload(
            "Deep",
            "1.0",
            {
                "provider": "echo",
                "model": "model.a",
                "cognition": {"role": "analyst", "depth": 3, "strict": True, "note": None},
            },
        )
        cluster_ir = ClusterIR(
            name="C",
            version="1.0",
            cognition={"persona_ids": ListIR([StringIR("Deep@1.0")])},
            config={},
            profile="major",
        )

        routed = self.executor._route_personas(cluster_ir, self.context)

        self.assertIn("Deep@1.0", routed)
        persona_ir = routed["Deep@1.0"]
        self.assertIsInstance(persona_ir, PersonaIR)
        self.assertEqual(persona_ir.cognition["role"], StringIR("analyst"))
        self.assertEqual(persona_ir.cognition["depth"], NumberIR(3))
        self.assertEqual(persona_ir.cognition["strict"], BooleanIR(True))
        self.assertEqual(persona_ir.cognition["note"], NullIR())
        # Provider/model config carriage is unchanged.
        self.assertEqual(persona_ir.config["provider"], StringIR("echo"))
        self.assertEqual(persona_ir.config["model"], StringIR("model.a"))
        # No fabricated values: only declared fields are present.
        self.assertEqual(set(persona_ir.cognition), {"role", "depth", "strict", "note"})

    def test_registry_route_config_overrides_cognition_on_collision(self) -> None:
        """Binding consumer semantics: cognition merges first, config wins."""
        self.hub.personas.register_persona_payload(
            "Collide",
            "1.0",
            {"provider": "echo", "model": "model.a", "cognition": {"provider": "echo-cognition"}},
        )
        cluster_ir = ClusterIR(
            name="C",
            version="1.0",
            cognition={"persona_ids": ListIR([StringIR("Collide@1.0")])},
            config={},
            profile="major",
        )

        routed = self.executor._route_personas(cluster_ir, self.context)
        persona_ir = routed["Collide@1.0"]

        # Carriage keeps both fields separate — no override applied in carriage.
        self.assertEqual(persona_ir.cognition["provider"], StringIR("echo-cognition"))
        self.assertEqual(persona_ir.config["provider"], StringIR("echo"))

        # Consumer merge (cognition then config) resolves config on collision.
        merged = PersonaExecutor(self.hub)._persona_fields(persona_ir)
        self.assertEqual(merged["provider"], StringIR("echo"))

    def test_registry_route_harvests_persona_ids_and_personas_vocabularies(self) -> None:
        """Member lists route from both the declared `persona_ids` vocabulary
        and the authored `personas` vocabulary, additively."""
        self.hub.personas.register_persona_payload("Analyst", "1.0", {"provider": "echo", "model": "model.a"})
        self.hub.personas.register_persona_payload("Critic", "1.0", {"provider": "echo", "model": "model.b"})
        self.hub.personas.register_persona_payload("Solo", "1.0", {"provider": "echo", "model": "model.a"})
        cluster_ir = ClusterIR(
            name="C",
            version="1.0",
            cognition={
                "persona_ids": ListIR([StringIR("Analyst@1.0"), StringIR("Critic@1.0")]),
                "personas": ListIR([StringIR("Solo@1.0")]),
            },
            config={},
            profile="major",
        )

        routed = self.executor._route_personas(cluster_ir, self.context)

        self.assertEqual(set(routed), {"Analyst@1.0", "Critic@1.0", "Solo@1.0"})
        for persona_ir in routed.values():
            self.assertEqual(persona_ir.cognition.get("role", StringIR("analyst")), StringIR("analyst"))

    def test_registry_route_skips_non_convertible_declared_values(self) -> None:
        """Non-convertible declared values are skipped — never fabricated."""
        self.hub.personas.register_persona_payload(
            "Odd",
            "1.0",
            {"provider": "echo", "model": "model.a", "cognition": {"nested": {"a": "b"}, "bad": object()}},
        )
        cluster_ir = ClusterIR(
            name="C",
            version="1.0",
            cognition={"persona_ids": ListIR([StringIR("Odd@1.0")])},
            config={},
            profile="major",
        )

        routed = self.executor._route_personas(cluster_ir, self.context)
        persona_ir = routed["Odd@1.0"]

        self.assertIsInstance(persona_ir.cognition["nested"], MapIR)
        self.assertEqual(persona_ir.cognition["nested"].entries["a"], StringIR("b"))
        self.assertNotIn("bad", persona_ir.cognition)

    def test_registry_route_with_no_refs_resolves_zero(self) -> None:
        """A declared cluster with no member vocabulary still routes zero
        personas — the caller (execute) raises the canonical ClusterRoutingError."""
        cluster_ir = ClusterIR(name="C", version="1.0", cognition={}, config={}, profile="major")
        routed = self.executor._route_personas(cluster_ir, self.context)
        self.assertEqual(routed, {})


# ---------------------------------------------------------------------------
# Loss points 2/3 — AssemblyExecutor declared-payload carriage
# ---------------------------------------------------------------------------


class TestAssemblyDeclaredPayloadCarriage(unittest.TestCase):
    def _hub_with_declared_persona(self) -> _W2M1RealRouteHub:
        hub = _W2M1RealRouteHub()
        hub.personas.register_persona_payload(
            "Declared",
            "1.0",
            {
                "provider": "echo",
                "model": "model.a",
                "cognition": {"role": "declared"},
                "config": {"model": "model.declared"},
            },
        )
        return hub

    def test_persona_node_carries_declared_cognition_and_provider(self) -> None:
        """Loss point 2: node without provider uses declared payload binding;
        declared cognition is carried (was {})."""
        hub = self._hub_with_declared_persona()
        executor = AssemblyExecutor(PersonaExecutor(hub))
        node = _make_node("n1", "Declared@1.0", provider=None, model=None)

        persona_ir = executor._build_persona_ir(node)

        self.assertEqual(persona_ir.cognition["role"], StringIR("declared"))
        # Declared provider/model config fills in where the node declares none.
        self.assertEqual(persona_ir.config["provider"], StringIR("echo"))
        self.assertEqual(persona_ir.config["model"], StringIR("model.a"))
        # Declared config did not override node config (node declared none, so
        # the top-level declared provider/model win over the config block).

    def test_persona_node_execution_uses_declared_provider(self) -> None:
        """Full assembly execution: the node declares no provider/model, so the
        declared payload binding drives the real provider invocation."""
        hub = self._hub_with_declared_persona()
        executor = AssemblyExecutor(PersonaExecutor(hub))
        node = _make_node("n1", "Declared@1.0", provider=None, model=None)
        assembly = AssemblyIR(
            name="Main",
            version="1.0",
            description="",
            inputs={},
            outputs={},
            uses=[UseIR(kind="persona", name="Declared", version="1.0", alias="d")],
            graph=GraphIR(nodes={"n1": node}, edges=[], directives=[], event_routes=[], error_routes=[]),
            nodes={"n1": node},
            overrides=[],
            hooks={},
            signals={},
            memory={},
            metadata={},
        )

        result = executor.execute(assembly, "input", ExecutionContext())

        self.assertEqual(result.output, "from-analyst")
        self.assertEqual(hub.backend.last_model, "model.a")

    def test_node_config_overrides_declared_config(self) -> None:
        hub = self._hub_with_declared_persona()
        executor = AssemblyExecutor(PersonaExecutor(hub))
        node = _make_node("n1", "Declared@1.0", provider="echo", model="model.a")

        persona_ir = executor._build_persona_ir(node)

        # Node-declared config wins over the payload config block.
        self.assertEqual(persona_ir.config["model"], StringIR("model.a"))
        # Declared cognition is still carried.
        self.assertEqual(persona_ir.cognition["role"], StringIR("declared"))

    def test_persona_payload_absent_preserves_prior_behaviour(self) -> None:
        """No declared payload → no fabricated cognition, prior behaviour."""
        hub = _W2M1RealRouteHub()
        executor = AssemblyExecutor(PersonaExecutor(hub))
        node = _make_node("n1", "Unregistered@1.0")

        persona_ir = executor._build_persona_ir(node)

        self.assertEqual(persona_ir.cognition, {})
        self.assertEqual(persona_ir.config["provider"], StringIR("echo"))
        self.assertEqual(persona_ir.config["model"], StringIR("model.a"))

    def test_versionless_using_still_rejected(self) -> None:
        hub = _W2M1RealRouteHub()
        executor = AssemblyExecutor(PersonaExecutor(hub))
        node = _make_node("n1", "Declared")

        with self.assertRaises(AssemblyNodeError) as ctx:
            executor._build_persona_ir(node)
        self.assertIn("versionless", str(ctx.exception))

    def test_cluster_node_carries_declared_members_and_executes(self) -> None:
        """Loss point 3: declared cluster cognition (incl. `persona_ids`) is
        carried and the cluster executes through the real registry route."""
        hub = _W2M1RealRouteHub()
        _register_declared_population(hub)
        persona_executor = PersonaExecutor(hub)
        executor = AssemblyExecutor(persona_executor, ClusterExecutor(persona_executor))
        node = _make_node("n1", "ReviewCluster@1.0", provider=None, model=None)

        cluster_ir = executor._build_cluster_ir(node)

        # Declared member list carried verbatim under its declared key.
        persona_ids = cluster_ir.cognition["persona_ids"]
        self.assertIsInstance(persona_ids, ListIR)
        self.assertEqual([item.value for item in persona_ids.items], ["Analyst@1.0", "Critic@1.0"])
        self.assertEqual(cluster_ir.cognition["consensus"], StringIR("none"))

        # Full execution through the real route: both members run.
        assembly = AssemblyIR(
            name="Main",
            version="1.0",
            description="",
            inputs={},
            outputs={},
            uses=[UseIR(kind="cluster", name="ReviewCluster", version="1.0", alias="rc")],
            graph=GraphIR(nodes={"n1": node}, edges=[], directives=[], event_routes=[], error_routes=[]),
            nodes={"n1": node},
            overrides=[],
            hooks={},
            signals={},
            memory={},
            metadata={},
        )
        result = executor.execute(assembly, "input", ExecutionContext())
        self.assertEqual(result.output, "from-analyst")
        executed_models = {call["model"] for call in hub.backend.calls}
        self.assertEqual(executed_models, {"model.a", "model.b"})


# ---------------------------------------------------------------------------
# Loss point 4 — Scena stage dispatch (real route; no fake executor)
# ---------------------------------------------------------------------------


class _BareStubPersonaExecutor:
    """Pre-W2-M1 style stub with no registry_hub attribute (compatibility)."""

    def execute(self, persona_ir: Any, input_data: Any, context: Any) -> Any:
        del persona_ir, context
        return type("PersonaResult", (), {"output": str(input_data), "logs": []})()


class _BareStubClusterExecutor:
    def execute(self, cluster_ir: Any, input_data: Any, context: Any) -> Any:
        del cluster_ir, context
        return type("ClusterResult", (), {"output": str(input_data), "logs": []})()


class TestScenaStageTargetResolution(unittest.TestCase):
    def _hub(self) -> _W2M1RealRouteHub:
        hub = _W2M1RealRouteHub()
        _register_declared_population(hub)
        return hub

    def _executor(self, hub: _W2M1RealRouteHub) -> ScenaExecutor:
        # Real PersonaExecutor + real ClusterExecutor over the real hub —
        # commission AC-03: no fake executor stands in for the real route.
        return ScenaExecutor(hub)

    def _spec(self, run_id: str, step: dict[str, Any]) -> dict[str, Any]:
        return {"run_id": run_id, "steps": [step]}

    def test_persona_stage_bare_name_resolves_declared_version(self) -> None:
        """Loss point 4: bare-name persona stage previously rebuilt an empty
        PersonaIR and failed provider resolution; it now resolves the declared
        payload and executes through the real PersonaExecutor."""
        hub = self._hub()
        executor = self._executor(hub)
        spec = self._spec(
            "run-w2m1-p-bare",
            {"id": "s1", "kind": "persona", "persona": "Analyst", "prompt": "hello", "output_name": "out"},
        )

        result = executor.execute_spec(spec, initial_context={"variables": {}})

        self.assertEqual(result.status, "success")
        node_result = result.node_results["s1"]
        self.assertEqual(node_result.status, "success")
        self.assertEqual(node_result.output, "from-analyst")
        # The declared payload binding drove the real provider invocation.
        self.assertEqual(hub.backend.last_model, "model.a")

    def test_persona_stage_name_version_exact(self) -> None:
        hub = self._hub()
        executor = self._executor(hub)
        spec = self._spec(
            "run-w2m1-p-exact",
            {"id": "s1", "kind": "persona", "persona": "Critic@1.0", "prompt": "hello", "output_name": "out"},
        )

        result = executor.execute_spec(spec, initial_context={"variables": {}})

        self.assertEqual(result.status, "success")
        self.assertEqual(result.node_results["s1"].output, "from-critic")
        self.assertEqual(hub.backend.last_model, "model.b")

    def test_persona_stage_unresolvable_target_typed_failure(self) -> None:
        hub = self._hub()
        executor = self._executor(hub)
        spec = self._spec(
            "run-w2m1-p-missing",
            {"id": "s1", "kind": "persona", "persona": "Ghost@1.0", "prompt": "hello", "output_name": "out"},
        )

        result = executor.execute_spec(spec, initial_context={"variables": {}})

        self.assertEqual(result.status, "failed")
        node_result = result.node_results["s1"]
        self.assertEqual(node_result.status, "failed")
        outcome = node_result.provenance["outcome"]
        self.assertEqual(outcome["error_code"], "runtime.scena.execution_failed")
        self.assertIn("not resolvable", str(node_result.diagnostics[0]["message"]))

    def test_persona_stage_ambiguous_bare_name_typed_failure(self) -> None:
        hub = self._hub()
        hub.personas.register_persona_payload("Drift", "1.0", {"provider": "echo", "model": "model.a"})
        hub.personas.register_persona_payload("Drift", "2.0", {"provider": "echo", "model": "model.b"})
        executor = self._executor(hub)
        spec = self._spec(
            "run-w2m1-p-ambiguous",
            {"id": "s1", "kind": "persona", "persona": "Drift", "prompt": "hello", "output_name": "out"},
        )

        result = executor.execute_spec(spec, initial_context={"variables": {}})

        self.assertEqual(result.status, "failed")
        node_result = result.node_results["s1"]
        self.assertEqual(node_result.status, "failed")
        self.assertIn("ambiguous", str(node_result.diagnostics[0]["message"]))
        self.assertIn("Drift@1.0", str(node_result.diagnostics[0]["message"]))
        self.assertIn("Drift@2.0", str(node_result.diagnostics[0]["message"]))

    def test_cluster_stage_real_route_executes_declared_members(self) -> None:
        """Commission AC-03 flagship: the managed Scena cluster stage resolves
        the declared member list and executes BOTH personas through the real
        ClusterExecutor → PersonaExecutor → registry/provider route. No fake
        executor is injected; the pre-W2-M1 behaviour
        (`ClusterRoutingError: Cluster routing resolved zero personas`) is
        superseded by real executability."""
        hub = self._hub()
        executor = self._executor(hub)
        spec = self._spec(
            "run-w2m1-c-real",
            {"id": "c1", "kind": "cluster", "cluster": "ReviewCluster@1.0", "prompt": "review", "output_name": "out"},
        )

        result = executor.execute_spec(spec, initial_context={"variables": {}})

        self.assertEqual(result.status, "success")
        node_result = result.node_results["c1"]
        self.assertEqual(node_result.status, "success")
        # Arbitration (first_non_empty, sorted persona order) selected Analyst.
        self.assertEqual(node_result.output, "from-analyst")
        # BOTH declared members executed through the real provider route.
        executed_models = {call["model"] for call in hub.backend.calls}
        self.assertEqual(executed_models, {"model.a", "model.b"})
        # Real-route diagnostics show both member executions.
        messages = " ".join(str(diag.get("message", "")) for diag in node_result.diagnostics)
        self.assertIn("cluster.persona.execute.ok persona=Analyst@1.0", messages)
        self.assertIn("cluster.persona.execute.ok persona=Critic@1.0", messages)

    def test_cluster_stage_unresolvable_target_typed_failure(self) -> None:
        hub = self._hub()
        executor = self._executor(hub)
        spec = self._spec(
            "run-w2m1-c-missing",
            {"id": "c1", "kind": "cluster", "cluster": "GhostCluster@1.0", "prompt": "x", "output_name": "out"},
        )

        result = executor.execute_spec(spec, initial_context={"variables": {}})

        self.assertEqual(result.status, "failed")
        node_result = result.node_results["c1"]
        self.assertEqual(node_result.status, "failed")
        self.assertIn("not resolvable", str(node_result.diagnostics[0]["message"]))

    def test_stub_executor_fallback_shape_preserved(self) -> None:
        """Pre-W2-M1 compatibility: stub persona executors (existing managed
        scena populations) carry no registry — the exact legacy fallback IR
        shape is preserved and execution is unaffected."""
        executor = ScenaExecutor(
            _W2M1RealRouteHub(),
            persona_executor=_BareStubPersonaExecutor(),
            cluster_executor=_BareStubClusterExecutor(),
        )

        # Legacy fallback IR shape (exact pre-W2-M1 values).
        persona_ir = executor._resolve_stage_persona("Analyst@2.0")
        self.assertEqual(persona_ir.name, "Analyst")
        self.assertEqual(persona_ir.version, "2.0")
        self.assertEqual(persona_ir.cognition, {})
        self.assertEqual(persona_ir.config, {})
        bare_ir = executor._resolve_stage_persona("Analyst")
        self.assertEqual(bare_ir.version, "1.0.0")

        cluster_ir = executor._resolve_stage_cluster("ReviewCluster")
        self.assertEqual(cluster_ir.name, "ReviewCluster")
        self.assertEqual(cluster_ir.version, "1.0.0")
        self.assertEqual(cluster_ir.cognition, {})
        self.assertEqual(cluster_ir.config, {})

        # And the stub-executor population still executes end-to-end.
        spec = self._spec(
            "run-w2m1-stub",
            {"id": "s1", "kind": "persona", "persona": "Analyst", "prompt": "hi", "output_name": "out"},
        )
        result = executor.execute_spec(spec, initial_context={"variables": {}})
        self.assertEqual(result.status, "success")
        self.assertEqual(result.node_results["s1"].output, "hi")


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
