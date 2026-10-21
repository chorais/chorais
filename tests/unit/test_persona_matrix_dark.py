from __future__ import annotations

import unittest

from chorais.persona import (
    PersonaScenaIRSurface,
    CapabilityBindings,
    CapabilityIdentity,
    CapabilityInference,
    CapabilityLineage,
    CapabilityRecord,
    CapabilityResolution,
    PersonaRouteEdge,
    PersonaRouteNode,
    PersonaRoutingGraph,
    enforce_persona_semantic_safety,
)


CASE_TO_DESIGN_DOCS = {
    "D1": ["routing:2.2", "safety:2"],
    "D2": ["routing:2.2", "safety:2"],
    "D3": ["routing:3.2", "safety:2"],
    "D4": ["capability:3", "safety:3"],
    "D5": ["capability:4", "safety:3"],
    "D6": ["capability:7", "safety:4"],
    "D7": ["routing:5.3", "safety:5"],
    "D8": ["capability:6", "safety:7"],
    "D9": ["routing:7", "capability:8", "safety:3"],
}


def _base_graph() -> PersonaRoutingGraph:
    return PersonaRoutingGraph(
        nodes=(
            PersonaRouteNode(persona_id="persona.root@1.0", capabilities=("tool.search",), metadata={"persona": {"scope": "root"}}),
            PersonaRouteNode(persona_id="persona.child@1.0", capabilities=("tool.child",), metadata={"persona": {"scope": "child"}}),
        ),
        edges=(
            PersonaRouteEdge(edge_id="edge.child", from_persona_id="persona.root@1.0", to_persona_id="persona.child@1.0", precedence=1, match_all={"domain": "x"}),
        ),
    )


def _assert_deterministic(report_a, report_b) -> None:
    first = [
        (d.code, d.family, d.severity, d.surface, d.path, d.message, tuple(sorted(d.metadata.items())))
        for d in report_a.diagnostics
    ]
    second = [
        (d.code, d.family, d.severity, d.surface, d.path, d.message, tuple(sorted(d.metadata.items())))
        for d in report_b.diagnostics
    ]
    assert first == second
    assert report_a.summary["digest"] == report_b.summary["digest"]


class TestPersonaMatrixDark(unittest.TestCase):
    def test_d1_invalid_routing_edge(self) -> None:
        graph = PersonaRoutingGraph(
            nodes=(PersonaRouteNode(persona_id="persona.root@1.0", capabilities=(), metadata={"persona": {"scope": "x"}}),),
            edges=(PersonaRouteEdge(edge_id="edge.bad", from_persona_id="persona.root@1.0", to_persona_id="persona.ghost@1.0", precedence=1),),
        )
        report = enforce_persona_semantic_safety(graph=graph, source_persona_id="persona.root@1.0", distributed_metadata={})
        self.assertIn("E-PSAF-ROUTING-INVALID-TARGET", {d.code for d in report.diagnostics})

    def test_d2_cyclic_routing_graph(self) -> None:
        graph = _base_graph()
        lineage = CapabilityLineage(
            root_persona_id="persona.root@1.0",
            resolved_persona_id="persona.root@1.0",
            persona_path=("persona.root@1.0", "persona.child@1.0", "persona.root@1.0"),
            edge_path=("edge.child", "edge.child"),
            capability_path=("tool.search",),
            lineage_digest="bad",
        )
        resolution = CapabilityResolution(
            root_persona_id="persona.root@1.0",
            resolved_persona_id="persona.root@1.0",
            ordered_capabilities=(CapabilityRecord(identity=CapabilityIdentity(capability_id="tool.search"), lineage=lineage, precedence=0),),
            lineage=lineage,
            metadata={"capability": {"resolved_count": 1, "resolved_ids": ["tool.search"]}, "lineage": {"lineage_digest": "bad"}},
        )
        report = enforce_persona_semantic_safety(
            graph=graph,
            source_persona_id="persona.root@1.0",
            resolution=resolution,
            distributed_metadata={},
        )
        self.assertIn("E-PSAF-LINEAGE-INVALID-INHERITANCE-CHAIN", {d.code for d in report.diagnostics})

    def test_d3_invalid_lineage_reference(self) -> None:
        graph = _base_graph()
        lineage = CapabilityLineage(
            root_persona_id="persona.root@1.0",
            resolved_persona_id="persona.child@1.0",
            persona_path=("persona.root@1.0", "persona.ghost@1.0"),
            edge_path=("edge.missing",),
            capability_path=("tool.search",),
            lineage_digest="bad",
        )
        resolution = CapabilityResolution(
            root_persona_id="persona.root@1.0",
            resolved_persona_id="persona.child@1.0",
            ordered_capabilities=(CapabilityRecord(identity=CapabilityIdentity(capability_id="tool.search"), lineage=lineage, precedence=0),),
            lineage=lineage,
            metadata={"capability": {"resolved_count": 1, "resolved_ids": ["tool.search"]}, "lineage": {"lineage_digest": "bad"}},
        )
        report = enforce_persona_semantic_safety(
            graph=graph,
            source_persona_id="persona.root@1.0",
            resolution=resolution,
            distributed_metadata={},
        )
        self.assertIn("E-PSAF-LINEAGE-INVALID-REFERENCE", {d.code for d in report.diagnostics})

    def test_d4_capability_inference_failure(self) -> None:
        graph = _base_graph()
        inferred = (CapabilityInference(capability_id="", source="persona.metadata", evidence="bad"),)
        report = enforce_persona_semantic_safety(
            graph=graph,
            source_persona_id="persona.root@1.0",
            inferred=inferred,
            distributed_metadata={},
        )
        self.assertIn("E-PSAF-CAP-INFERENCE-EMPTY", {d.code for d in report.diagnostics})

    def test_d5_capability_resolution_ambiguity(self) -> None:
        graph = _base_graph()
        lineage = CapabilityLineage(
            root_persona_id="persona.root@1.0",
            resolved_persona_id="persona.child@1.0",
            persona_path=("persona.root@1.0", "persona.child@1.0"),
            edge_path=("edge.child",),
            capability_path=("tool.b", "tool.a"),
            lineage_digest="bad",
        )
        resolution = CapabilityResolution(
            root_persona_id="persona.root@1.0",
            resolved_persona_id="persona.child@1.0",
            ordered_capabilities=(
                CapabilityRecord(identity=CapabilityIdentity(capability_id="tool.b"), lineage=lineage, precedence=1),
                CapabilityRecord(identity=CapabilityIdentity(capability_id="tool.a"), lineage=lineage, precedence=0),
            ),
            lineage=lineage,
            metadata={"capability": {"resolved_count": 2, "resolved_ids": ["tool.b", "tool.a"]}, "lineage": {"lineage_digest": "bad"}},
        )
        report = enforce_persona_semantic_safety(
            graph=graph,
            source_persona_id="persona.root@1.0",
            resolution=resolution,
            distributed_metadata={},
        )
        codes = {d.code for d in report.diagnostics}
        self.assertIn("E-PSAF-DET-CAPABILITY-ORDER", codes)
        self.assertIn("E-PSAF-CAP-RESOLUTION-PRECEDENCE", codes)

    def test_d6_forbidden_persona_capability_combination(self) -> None:
        graph = _base_graph()
        lineage = CapabilityLineage(
            root_persona_id="persona.root@1.0",
            resolved_persona_id="persona.child@1.0",
            persona_path=("persona.root@1.0", "persona.child@1.0"),
            edge_path=("edge.child",),
            capability_path=("tool.child",),
        )
        resolution = CapabilityResolution(
            root_persona_id="persona.root@1.0",
            resolved_persona_id="persona.child@1.0",
            ordered_capabilities=(CapabilityRecord(identity=CapabilityIdentity(capability_id="tool.child"), lineage=lineage, precedence=0),),
            lineage=lineage,
            metadata={"capability": {"resolved_count": 1, "resolved_ids": ["tool.child"]}, "lineage": {"lineage_digest": lineage.lineage_digest}},
        )
        report = enforce_persona_semantic_safety(
            graph=graph,
            source_persona_id="persona.root@1.0",
            resolution=resolution,
            forbidden_persona_capabilities=(("persona.child@1.0", "tool.child"),),
            distributed_metadata={},
        )
        self.assertIn("E-PSAF-COMPAT-FORBIDDEN-COMBINATION", {d.code for d in report.diagnostics})

    def test_d7_metadata_determinism_violation(self) -> None:
        graph = _base_graph()
        bindings = CapabilityBindings(
            persona_binding={"z": 1, "a": 2},
            scena_binding={"metadata": {"z": 1, "a": 2}, "invocation_bindings": []},
            ir_binding={"extra": {"z": 1, "a": 2}},
        )
        report = enforce_persona_semantic_safety(
            graph=graph,
            source_persona_id="persona.root@1.0",
            bindings=bindings,
            distributed_metadata={},
        )
        self.assertIn("E-PSAF-DET-METADATA-ORDER", {d.code for d in report.diagnostics})

    def test_d8_distributed_persona_safety_violation(self) -> None:
        graph = _base_graph()
        report = enforce_persona_semantic_safety(
            graph=graph,
            source_persona_id="persona.root@1.0",
            distributed_metadata={"partition_key": "only"},
        )
        self.assertIn("E-PSAF-DIST-MISSING-KEY", {d.code for d in report.diagnostics})

    def test_d9_persona_scena_binding_mismatch(self) -> None:
        graph = _base_graph()
        lineage = CapabilityLineage(
            root_persona_id="persona.root@1.0",
            resolved_persona_id="persona.child@1.0",
            persona_path=("persona.root@1.0", "persona.child@1.0"),
            edge_path=("edge.child",),
            capability_path=("tool.child",),
        )
        resolution = CapabilityResolution(
            root_persona_id="persona.root@1.0",
            resolved_persona_id="persona.child@1.0",
            ordered_capabilities=(CapabilityRecord(identity=CapabilityIdentity(capability_id="tool.child"), lineage=lineage, precedence=0),),
            lineage=lineage,
            metadata={"capability": {"resolved_count": 1, "resolved_ids": ["tool.child"]}, "lineage": {"lineage_digest": lineage.lineage_digest}},
        )
        bindings = CapabilityBindings(
            persona_binding={"persona_id": "persona.child@1.0", "lineage_digest": lineage.lineage_digest, "capability_ids": ["tool.child"], "metadata": {}},
            scena_binding={"invocation_bindings": [{"invocation_id": "invoke", "capability_id": "tool.unknown", "lineage_digest": lineage.lineage_digest}]},
            ir_binding={"capability": {"capability_id": "tool.unknown", "provider_candidates": ["builtin"]}, "extra": {"lineage": {"lineage_digest": lineage.lineage_digest}}},
        )
        report = enforce_persona_semantic_safety(
            graph=graph,
            source_persona_id="persona.root@1.0",
            resolution=resolution,
            bindings=bindings,
            scena_invocations=({"id": "invoke", "kind": "tool", "target": "child", "capability_id": "tool.child"},),
            distributed_metadata={},
        )
        self.assertIn("E-PSAF-BIND-SCENA-CAPABILITY", {d.code for d in report.diagnostics})

    def test_dark_deterministic_envelope_ordering(self) -> None:
        graph = PersonaRoutingGraph(
            nodes=(PersonaRouteNode(persona_id="persona.root@1.0", capabilities=(), metadata={}),),
            edges=(),
        )
        first = enforce_persona_semantic_safety(graph=graph, source_persona_id="persona.root@1.0", distributed_metadata={})
        second = enforce_persona_semantic_safety(graph=graph, source_persona_id="persona.root@1.0", distributed_metadata={})
        _assert_deterministic(first, second)

    def test_design_doc_traceability_map_complete(self) -> None:
        self.assertEqual(sorted(CASE_TO_DESIGN_DOCS.keys()), ["D1", "D2", "D3", "D4", "D5", "D6", "D7", "D8", "D9"])


if __name__ == "__main__":
    unittest.main()
